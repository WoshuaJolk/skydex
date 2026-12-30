#!/usr/bin/env python3
"""Self-contained verification script for Mitra (GDR4 J0815-2840).

Recomputes full r <= 0.85' (n = 9), physically clean n = 8 (excl. 0.431" binary
5692780448486081920), strict <2.5" n = 7, faint G >= 19 (n = 7), reddened-only
red_6 (BP-RP > 2.0, n = 6), and r <= 2.10' (n = 11) astrometry, parallax weight
concentration, 0.07-sigma match of 5692779696874081664 to red_6, pairwise binary
separation check, Galactocentric (R_GC, Z), PS1 DR2 & SkyMapper DR4 dust-vector
correlations, exact Li & Ma (1983), exact hypergeometric p_hyp, Rao-Blackwellized
Gamma-Poisson p_prop with N_LEE_DUAL = 79,600, and radial density profile using
only the Python standard library.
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
    seed: int = 247,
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

    all9 = [r for r in rows if r["in_r0p85"] == "True"]
    clean8 = [r for r in rows if r["is_clean_n8"] == "True"]
    strict7 = [r for r in rows if r["is_strict_n7"] == "True"]
    faint7 = [r for r in clean8 if fval(r, "phot_g_mean_mag") >= 19.0]
    red6 = [r for r in rows if r["is_red6"] == "True"]
    rim = [r for r in rows if r["source_id"] == "5692779696874081664"][0]

    print(f"{res['name']} — {len(all9)} DR4 stars in r<=0.85' (clean n={len(clean8)}, strict <2.5\" n={len(strict7)}, red_6 n={len(red6)}, r<=2.10' n={len(rows)})")
    print(f"  Refined centroid: RA={ra0:.6f} deg, Dec={dec0:+.6f} deg (l={l0:.4f} deg, b={b0:+.4f} deg)")
    print(f"  PGCC G247.83+3.61 offset: {pgcc_off:.2f}' SW (S/N={pgcc['snr']:.2f}, T_dust={pgcc['temperature_k']:.2f} K)")
    print(f"  r50(all9)={median([r['_r'] for r in all9]):.2f}'; pairs<2.0\"={n_pairs_lt2} (min internal sep={min_pair_as:.2f}\")")

    subsets = [
        ("all_9 (r<=0.85')", all9),
        ("no_0p43_pair_8 (clean)", clean8),
        ("strict_lt2p5_7", strict7),
        ("faint_7 (G>=19)", faint7),
        ("red_6 (BP-RP>2.0)", red6),
        ("r<=2.10' (all 11)", rows),
    ]
    plx_all9 = None
    plx_red6 = None
    for lbl, sub in subsets:
        pra, epra, c2ra = wmean_chi2([(fval(r, "pmra"), fval(r, "pmra_error")) for r in sub])
        pde, epde, c2de = wmean_chi2([(fval(r, "pmdec"), fval(r, "pmdec_error")) for r in sub])
        plx, eplx, c2plx = wmean_chi2([(fval(r, "plx_corr"), fval(r, "parallax_error")) for r in sub])
        if lbl.startswith("all_9"):
            plx_all9 = (plx, eplx)
        if lbl.startswith("red_6"):
            plx_red6 = (plx, eplx)
        dk = 1.0 / plx
        edk = eplx / (plx * plx)
        print(
            f"  {lbl:24s} N={len(sub):2d}  "
            f"PM=({pra:+.4f}+/-{epra:.4f} [{c2ra:.2f}], {pde:+.4f}+/-{epde:.4f} [{c2de:.2f}])  "
            f"plx={plx:+.4f}+/-{eplx:.4f} (chi2_r={c2plx:.2f}, d={dk:.2f}+/-{edk:.2f} kpc)"
        )

    # Parallax inverse-variance weight fraction of top 2 bright stars in all_9
    w_tot = sum(1.0 / (fval(r, "parallax_error") ** 2) for r in all9)
    top2_sids = {"5692780448486081920", "5692779696874081664"}
    w_top2 = sum(1.0 / (fval(r, "parallax_error") ** 2) for r in all9 if r["source_id"] in top2_sids)
    print(f"  Parallax weight concentration (all_9): top-2 stars (0.431\" pair + rim star) = {100.0 * w_top2 / w_tot:.1f}%")

    assert plx_all9 is not None and plx_red6 is not None
    rim_sig = abs(fval(rim, "plx_corr") - plx_red6[0]) / math.hypot(fval(rim, "parallax_error"), plx_red6[1])
    print(f"  Low-reddening rim star 5692779696874081664 vs red_6 plx: {rim_sig:.2f} sigma")

    d_r085 = 1.0 / plx_all9[0]
    r_gc_p, z_p = galcen_rz(l0, b0, 4.029, 8.178, 0.0)
    r_gc_t, z_t = galcen_rz(l0, b0, d_r085, 8.178, 20.8)
    print(f"  Galactocentric: planar (d=4.03 kpc, R0=8.178, z_sun=0) R_GC={r_gc_p:.2f} kpc, Z={z_p:+.1f} pc | tilted (d={d_r085:.2f} kpc, z_sun=20.8) R_GC={r_gc_t:.2f} kpc, Z={z_t:+.1f} pc")

    # Dust vectors directly from members_multiband.csv
    ps_iz = [(fval(r, "bp_rp"), fval(r, "ps1_imag") - fval(r, "ps1_zmag")) for r in mb_rows if r["ps1_imag"] and r["ps1_zmag"]]
    ps_ri = [(fval(r, "bp_rp"), fval(r, "ps1_rmag") - fval(r, "ps1_imag")) for r in mb_rows if r["ps1_rmag"] and r["ps1_imag"]]
    sm_ri = [(fval(r, "sm_r_psf") - fval(r, "sm_i_psf"), fval(r, "sm_i_psf") - fval(r, "sm_z_psf"))
             for r in mb_rows if r["sm_r_psf"] and r["sm_i_psf"] and r["sm_z_psf"]]
    print(
        f"  Dust vectors (n={len(mb_rows)}): PS1 BP-RP vs i-z r={pearson_r([x for x,_ in ps_iz], [y for _,y in ps_iz]):+.4f} | "
        f"BP-RP vs r-i r={pearson_r([x for x,_ in ps_ri], [y for _,y in ps_ri]):+.4f} | "
        f"SkyMapper r-i vs i-z (n={len(sm_ri)}) r={pearson_r([x for x,_ in sm_ri], [y for _,y in sm_ri]):+.4f}"
    )

    # Statistical tests (exact Li-Ma, hypergeometric, Gamma-Poisson stdlib MC, LEE x79,600)
    st = res["statistical_tests"]
    n_lee = st["n_lee_trials"]
    print(f"  Li-Ma, Hypergeometric & Gamma-Poisson (bg 4'-16', N_LEE_DUAL={n_lee:,}):")
    for key in ("r0p75", "r0p85", "r1p00", "r1p25", "r1p50", "r2p00", "r2p10", "r3p00"):
        ap = st["apertures_bg_4_16"][key]
        zr = li_ma_sigma(ap["n_systems"], ap["n_bg_4_bg"], ap["alpha_geom"])
        zd = li_ma_sigma(ap["n_systems"], ap["n_bg_4_bg"], ap["alpha_dust"])
        p_hyp = hypergeom_sf_ge(ap["n_systems"], ap["N_cone_hyp"], ap["K_clpm_hyp"], ap["n_in_all_hyp"])
        p_prop = gamma_poisson_prop_p(
            ap["n_systems"], ap["n_bg_4_bg"], ap["n_nonpm_in"], ap["n_nonpm_bg"],
            n_mc=25000, seed=200 + int(ap["r_am"] * 100),
        )
        print(
            f"    r<={ap['r_am']:.2f}': n={ap['n_systems']:2d} dfac={ap['dfac_exact']:.3f} | "
            f"Z_raw={zr:+.2f} Z_dust={zd:+.2f} | "
            f"p_prop={p_prop:.2e} (LEE={min(1.0, p_prop * n_lee):.2e}; aud50k={ap['p_prop_auditor_50k']:.2e}) | "
            f"p_hyp={p_hyp:.2e} (LEE={min(1.0, p_hyp * n_lee):.2e})"
        )

    for tag, key in [("Clean n=8 (excl. 0.431\")", "r0p85_clean_n8"), ("Strict <2.5\" n=7", "r0p85_strict_n7_no_blend_lt2p5")]:
        ap = st[key]
        print(
            f"  {tag:26s}: n={ap['n_systems']}, bg={ap['n_bg_4_bg']} | "
            f"p_bin_raw_LEE={ap['p_bin_raw_lee_dual']:.2e}, p_hyp_LEE={ap['p_hyp_lee_dual']:.2e}, "
            f"p_prop_LEE={ap['p_prop_lee_dual_50k']:.2e}"
        )

    cl_core = [r for r in rp_rows if "Cluster-PM" in r["population"] and float(r["r_in_arcmin"]) == 0.0][0]
    np_ratios = [float(r["bg_ratio"]) for r in rp_rows if "Non-PM" in r["population"]]
    print(
        f"  Radial profile core (0-0.50'): Cluster-PM {float(cl_core['density_per_arcmin2']):.2f} "
        f"+/- {float(cl_core['err_per_arcmin2']):.2f}/arcmin^2 ({float(cl_core['bg_ratio']):.1f}x bg); "
        f"Non-PM field ratios [{min(np_ratios):.2f}x, {max(np_ratios):.2f}x]"
    )

    aw_clean = [r for r in mb_rows if r["aw_ccf"] and r["aw_ccf"][:2] == "00"]
    print(f"  AllWISE ccf[:2]=='00' core matches: {len(aw_clean)}/{sum(1 for r in mb_rows if r['aw_ccf'])} (disclosed halo flags from IRAS 08137-2831)")
    print("  All stdlib checks completed cleanly.")


if __name__ == "__main__":
    main()
