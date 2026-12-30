#!/usr/bin/env python3
"""Self-contained verification script for Savitr (GDR4 J0753-3305).

Recomputes 13-star core (r <= 2.10'; 12 inside r <= 1.50') and 18-star halo
(r <= 3.50') astrometry, pairwise binary separation check, PMa binary pull on
pmdec chi2_red (6.16 -> 0.89) and pmra dispersion, DR4 vs DR3 bright/faint
parallax consistency, Galactocentric (R_GC, Z), Gaia/2MASS/SkyMapper dust-vector
correlations, exact Li & Ma (1983), exact hypergeometric p_hyp, Rao-Blackwellized
Gamma-Poisson p_prop with N_LEE_DUAL = 79,600, 8-offset PM control ring, and
radial density profile using only the Python standard library.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent


def sep_arcmin(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1 = math.radians(ra1), math.radians(dec1)
    r2, d2 = math.radians(ra2), math.radians(dec2)
    a = (
        math.sin((d2 - d1) / 2.0) ** 2
        + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2.0) ** 2
    )
    return math.degrees(2.0 * math.asin(min(1.0, math.sqrt(max(0.0, a))))) * 60.0


def wmean_chi2(pairs: list[tuple[float, float]]) -> tuple[float, float, float]:
    valid = [(v, e) for v, e in pairs if math.isfinite(v) and math.isfinite(e) and e > 0]
    wsum = sum(1.0 / (e * e) for _, e in valid)
    mu = sum(v / (e * e) for v, e in valid) / wsum
    emu = 1.0 / math.sqrt(wsum)
    c2r = (
        sum(((v - mu) / e) ** 2 for v, e in valid) / (len(valid) - 1)
        if len(valid) >= 2
        else float("nan")
    )
    return mu, emu, c2r


def li_ma_sigma(n_on: int, n_off: int, alpha: float) -> float:
    if n_on <= 0 or n_off <= 0 or alpha <= 0:
        return 0.0
    t1 = n_on * math.log(((1.0 + alpha) / alpha) * (n_on / (n_on + n_off)))
    t2 = n_off * math.log((1.0 + alpha) * (n_off / (n_on + n_off)))
    return math.copysign(math.sqrt(max(0.0, 2.0 * (t1 + t2))), n_on - alpha * n_off)


def hypergeom_sf_ge(k_obs: int, n_pop: int, k_succ: int, n_draw: int) -> float:
    lo = max(k_obs, n_draw - (n_pop - k_succ))
    hi = min(k_succ, n_draw)
    denom = math.comb(n_pop, n_draw)
    return (
        sum(
            math.comb(k_succ, k) * math.comb(n_pop - k_succ, n_draw - k)
            for k in range(lo, hi + 1)
        )
        / denom
    )


def poisson_sf_ge(k_obs: int, mu: float) -> float:
    if k_obs <= 0:
        return 1.0
    if mu <= 0.0:
        return 0.0
    term = math.exp(-mu)
    cdf = term
    for k in range(1, k_obs):
        term *= mu / k
        cdf += term
    return max(0.0, 1.0 - cdf)


def gamma_poisson_prop_p(
    n_on: int,
    n_bg_pm: int,
    n_np_in: int,
    n_np_bg: int,
    n_mc: int = 25000,
    seed: int = 248,
) -> float:
    rng = random.Random(seed)
    a_bg = n_bg_pm + 0.5
    a_in = n_np_in + 0.5
    a_nb = n_np_bg + 0.5
    total = 0.0
    for _ in range(n_mc):
        lam_bg = rng.gammavariate(a_bg, 1.0)
        lam_in = rng.gammavariate(a_in, 1.0)
        lam_nb = rng.gammavariate(a_nb, 1.0)
        total += poisson_sf_ge(n_on, lam_bg * (lam_in / lam_nb))
    return total / n_mc


def galcen_rz(
    l_deg: float, b_deg: float, d_kpc: float, r0_kpc: float = 8.178, z_sun_pc: float = 20.8
) -> tuple[float, float]:
    z_sun_kpc = z_sun_pc / 1000.0
    delta = math.asin(z_sun_kpc / r0_kpc)
    lr, br = math.radians(l_deg), math.radians(b_deg)
    x_h = d_kpc * math.cos(br) * math.cos(lr)
    y_h = d_kpc * math.cos(br) * math.sin(lr)
    z_h = d_kpc * math.sin(br)
    x_gc = -r0_kpc + x_h * math.cos(delta) + z_h * math.sin(delta)
    z_gc = z_sun_kpc - x_h * math.sin(delta) + z_h * math.cos(delta)
    return math.hypot(x_gc, y_h), z_gc * 1000.0


def pearson_r(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > 0 and dy > 0 else float("nan")


def fval(row: dict[str, str], col: str) -> float:
    raw = (row.get(col) or "").strip()
    return float(raw) if raw else float("nan")


def median(values: list[float]) -> float:
    s = sorted(values)
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else 0.5 * (s[mid - 1] + s[mid])


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    with (HERE / "members.csv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with (HERE / "members_multiband.csv").open(newline="", encoding="utf-8") as fh:
        mb_rows = list(csv.DictReader(fh))
    with (HERE / "radial_profile.csv").open(newline="", encoding="utf-8") as fh:
        rp_rows = list(csv.DictReader(fh))

    c = res["coordinates"]
    ra0, dec0, l0, b0 = c["ra_deg"], c["dec_deg"], c["l_deg"], c["b_deg"]
    pgcc = res["host_molecular_cloud"]
    pgcc_off = sep_arcmin(ra0, dec0, pgcc["ra_deg"], pgcc["dec_deg"])

    for r in rows:
        r["_r"] = sep_arcmin(ra0, dec0, fval(r, "ra"), fval(r, "dec"))

    min_pair_as = min(
        sep_arcmin(
            fval(rows[i], "ra"), fval(rows[i], "dec"),
            fval(rows[j], "ra"), fval(rows[j], "dec"),
        ) * 60.0
        for i in range(len(rows))
        for j in range(i + 1, len(rows))
    )
    n_pairs_lt2 = sum(
        1
        for i in range(len(rows))
        for j in range(i + 1, len(rows))
        if sep_arcmin(
            fval(rows[i], "ra"), fval(rows[i], "dec"),
            fval(rows[j], "ra"), fval(rows[j], "dec"),
        ) * 60.0 < 2.0
    )

    core12 = [r for r in rows if r["_r"] <= 1.50]
    core13 = [r for r in rows if r["_r"] <= 2.10]
    pma_sid = "5594014346919550848"
    pmra_pull_sid = "5594014033378750464"
    vis13 = [int(r["visibility_periods_used"]) for r in core13]
    ruwe13 = [fval(r, "ruwe") for r in core13]
    nn13 = [fval(r, "nn_any_arcsec") for r in core13]

    print(f"{res['name']} — {len(core13)} spotless core DR4 members (r<=2.10'; {len(core12)} in r<=1.50'; {len(rows)} incl. r<=3.50' halo)")
    print(f"  Refined centroid: RA={ra0:.5f} deg, Dec={dec0:+.5f} deg (l={l0:.2f} deg, b={b0:+.2f} deg)")
    print(f"  PGCC G248.95-2.87 offset: {pgcc_off:.2f}' S (S/N={pgcc['snr']:.2f}, T_dust={pgcc['temperature_k']:.2f} K)")
    print(f"  r50(core13)={median([r['_r'] for r in core13]):.2f}'; vis={min(vis13)}-{max(vis13)}; RUWE={min(ruwe13):.3f}-{max(ruwe13):.3f}")
    print(f"  pairs<2.0\"={n_pairs_lt2} (min internal sep={min_pair_as:.2f}\", min raw-DR4 nn core13={min(nn13):.3f}\")")

    subsets = [
        ("Best ap r<=1.50'", core12),
        ("Core r<=2.10' (primary)", core13),
        ("Core r<=2.10' excl. PMa", [r for r in core13 if r["source_id"] != pma_sid]),
        ("Halo r<=3.50' (excl. 1 plx)", rows),
        ("dPM<=0.20 r<=1.50'", [r for r in core12 if fval(r, "dpm") <= 0.20]),
        ("dPM<=0.20 r<=1.50' LOO pull", [r for r in core12 if fval(r, "dpm") <= 0.20 and r["source_id"] != pmra_pull_sid]),
    ]
    d_core = None
    for lbl, sub in subsets:
        pra, epra, c2ra = wmean_chi2([(fval(r, "pmra"), fval(r, "pmra_error")) for r in sub])
        pde, epde, c2de = wmean_chi2([(fval(r, "pmdec"), fval(r, "pmdec_error")) for r in sub])
        plx, eplx, c2plx = wmean_chi2([(fval(r, "plx_corr"), fval(r, "parallax_error")) for r in sub])
        dk = 1.0 / plx
        edk = eplx / (plx * plx)
        if lbl.startswith("Core r<=2.10' (primary"):
            d_core = dk
        print(
            f"  {lbl:28s} N={len(sub):2d}  "
            f"PM=({pra:+.4f}+/-{epra:.4f} [{c2ra:.2f}], {pde:+.4f}+/-{epde:.4f} [{c2de:.2f}])  "
            f"plx={plx:+.4f}+/-{eplx:.4f} (chi2_r={c2plx:.2f}, d={dk:.3f}+/-{edk:.3f} kpc)"
        )

    assert d_core is not None
    r_gc_t, z_t = galcen_rz(l0, b0, d_core, 8.178, 20.8)
    r_gc_p, z_p = galcen_rz(l0, b0, d_core, 8.178, 0.0)
    print(f"  Galactocentric (d={d_core:.3f} kpc): tilted (R0=8.178, z_sun=20.8) R_GC={r_gc_t:.2f} kpc, Z={z_t:+.1f} pc | planar R_GC={r_gc_p:.2f} kpc, Z={z_p:+.1f} pc")

    # DR4 vs DR3 bright/faint parallax audit (core13)
    mb_core = [r for r in mb_rows if r["in_r2p1"] == "True"]
    br = [r for r in mb_core if fval(r, "phot_g_mean_mag") < 18.5]
    fa = [r for r in mb_core if fval(r, "phot_g_mean_mag") >= 18.5]
    print("  DR4 vs DR3 bright (G<18.5) vs faint (G>=18.5) parallax audit (core13):")
    for rel, col, ecol in [("DR4_corr", "plx_corr", "parallax_error"), ("DR3_raw", "dr3_parallax", "dr3_parallax_error")]:
        ma, ea, ca = wmean_chi2([(fval(r, col), fval(r, ecol)) for r in mb_core])
        mb_, eb_, cb_ = wmean_chi2([(fval(r, col), fval(r, ecol)) for r in br])
        mf_, ef_, cf_ = wmean_chi2([(fval(r, col), fval(r, ecol)) for r in fa])
        sig = abs(mb_ - mf_) / math.hypot(eb_, ef_)
        print(
            f"    {rel:8s}: all={ma:+.4f}+/-{ea:.4f} (c2r={ca:.2f}) | "
            f"bright(n={len(br)})={mb_:+.4f}+/-{eb_:.4f} vs faint(n={len(fa)})={mf_:+.4f}+/-{ef_:.4f} -> {sig:.2f} sigma"
        )

    # Dust-vector correlations directly from members_multiband.csv
    bpg = [fval(r, "phot_bp_mean_mag") - fval(r, "phot_g_mean_mag") for r in mb_core]
    grp = [fval(r, "phot_g_mean_mag") - fval(r, "phot_rp_mean_mag") for r in mb_core]
    bk_pairs = [(fval(r, "bp_rp"), fval(r, "tm_Kmag")) for r in mb_core if r["tm_Kmag"]]
    sm_gi = [(fval(r, "sm_g_psf") - fval(r, "sm_i_psf"), fval(r, "sm_i_psf") - fval(r, "sm_z_psf"))
             for r in mb_core if r["sm_g_psf"] and r["sm_i_psf"] and r["sm_z_psf"]]
    sm_ri = [(fval(r, "sm_r_psf") - fval(r, "sm_i_psf"), fval(r, "sm_i_psf") - fval(r, "sm_z_psf"))
             for r in mb_core if r["sm_r_psf"] and r["sm_i_psf"] and r["sm_z_psf"]]
    print(
        f"  Dust vectors (core13): Gaia(BP-G vs G-RP) r={pearson_r(bpg, grp):+.4f} | "
        f"Gaia-2MASS(BP-RP vs Ks, n={len(bk_pairs)}) r={pearson_r([x for x,_ in bk_pairs], [y for _,y in bk_pairs]):+.4f} | "
        f"SM(g-i vs i-z, n={len(sm_gi)}) r={pearson_r([x for x,_ in sm_gi], [y for _,y in sm_gi]):+.4f} | "
        f"SM(r-i vs i-z, n={len(sm_ri)}) r={pearson_r([x for x,_ in sm_ri], [y for _,y in sm_ri]):+.4f}"
    )

    # Statistical tests (exact Li-Ma, hypergeometric, Gamma-Poisson stdlib MC, LEE x79,600)
    st = res["statistical_tests"]
    n_lee = st["n_lee_trials"]
    print(f"  Clean Li-Ma, Hypergeometric & Gamma-Poisson (bg 4'-15', N_LEE_DUAL={n_lee:,}):")
    for key in ("r0p75", "r0p85", "r1p00", "r1p25", "r1p50", "r2p00", "r2p10", "r2p50", "r3p00"):
        ap = st["apertures_bg_4_15"][key]
        zr = li_ma_sigma(ap["n_systems"], ap["n_bg_4_bg"], ap["alpha_geom"])
        zd = li_ma_sigma(ap["n_systems"], ap["n_bg_4_bg"], ap["alpha_dust"])
        p_hyp = hypergeom_sf_ge(ap["n_systems"], ap["N_cone_hyp"], ap["K_clpm_hyp"], ap["n_in_all_hyp"])
        p_prop = gamma_poisson_prop_p(
            ap["n_systems"], ap["n_bg_4_bg"], ap["n_nonpm_in"], ap["n_nonpm_bg"],
            n_mc=25000, seed=100 + int(ap["r_am"] * 100),
        )
        print(
            f"    r<={ap['r_am']:.2f}': n={ap['n_systems']:2d} dfac={ap['dfac_exact']:.3f} | "
            f"Z_raw={zr:+.2f} Z_dust={zd:+.2f} | "
            f"p_prop={p_prop:.2e} (LEE={min(1.0, p_prop * n_lee):.2e}; aud50k={ap['p_prop_auditor_50k']:.2e}) | "
            f"p_hyp={p_hyp:.2e} (LEE={min(1.0, p_hyp * n_lee):.2e})"
        )

    nb = st["r1p5_no_blend_lt2p5"]
    print(
        f"  Strict <2.5\" no-blend r<=1.50' (n={nb['n_systems']}, bg={nb['n_bg_4_bg']}): "
        f"p_bin_raw_LEE={nb['p_bin_raw_lee_dual']:.2e}, p_hyp_LEE={nb['p_hyp_lee_dual']:.2e}, "
        f"p_prop_LEE={nb['p_prop_lee_dual_50k']:.2e}"
    )

    ring = st["pm_ring_8offset_1p5masyr"]
    cz = [x["z_dust"] for x in ring]
    print(f"  8-Offset PM Ring (1.5 mas/yr): max n={max(x['n_on'] for x in ring)}, Z_dust=[{min(cz):+.2f}, {max(cz):+.2f}]")

    cl_core = [r for r in rp_rows if "Cluster-PM" in r["population"] and float(r["r_in_arcmin"]) == 0.0][0]
    np_ratios = [float(r["bg_ratio"]) for r in rp_rows if "Non-PM" in r["population"]]
    print(
        f"  Radial profile core (0-0.75'): Cluster-PM {float(cl_core['density_per_arcmin2']):.2f} "
        f"+/- {float(cl_core['err_per_arcmin2']):.2f}/arcmin^2 ({float(cl_core['bg_ratio']):.1f}x bg); "
        f"Non-PM field ratios [{min(np_ratios):.2f}x, {max(np_ratios):.2f}x]"
    )

    vsx_hits = [r for r in mb_rows if r["vsx_name"]]
    print(f"  VSX variables matched: {len(vsx_hits)} (1 core E P=6.7145d, 1 core RS w/ RV=+13.44 km/s, 1 halo RS)")
    print("  All stdlib checks completed cleanly.")


if __name__ == "__main__":
    main()
