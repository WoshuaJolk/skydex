#!/usr/bin/env python3
"""Self-contained verification script for Aruna (GDR4 J0534+3837).

Recomputes spotless 14-member astrometry (after excluding the 2.288"
visual-neighbor-blended star Gaia DR4 190499292980339584), sub-aperture and
MS-vs-bright B/A parallax checks, exact Galactocentric (R_GC, Z), exact
Li & Ma (1983) raw and dust-adjusted significances, exact hypergeometric
velocity-shuffle tails, and the radial density profile from attached
public-archive CSV/JSON tables using only the Python standard library.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib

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


def norm_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def hypergeom_sf_ge(k_obs: int, n_pop: int, k_succ: int, n_draw: int) -> float:
    lo = max(k_obs, n_draw - (n_pop - k_succ))
    hi = min(k_succ, n_draw)
    denom = math.comb(n_pop, n_draw)
    return sum(math.comb(k_succ, k) * math.comb(n_pop - k_succ, n_draw - k) for k in range(lo, hi + 1)) / denom


def galcen_rz(l_deg: float, b_deg: float, d_kpc: float, r0_kpc: float = 8.178, z_sun_pc: float = 20.8) -> tuple[float, float]:
    z_sun_kpc = z_sun_pc / 1000.0
    delta = math.asin(z_sun_kpc / r0_kpc)
    lr, br = math.radians(l_deg), math.radians(b_deg)
    x_h = d_kpc * math.cos(br) * math.cos(lr)
    y_h = d_kpc * math.cos(br) * math.sin(lr)
    z_h = d_kpc * math.sin(br)
    x_gc = -r0_kpc + x_h * math.cos(delta) + z_h * math.sin(delta)
    z_gc = z_sun_kpc - x_h * math.sin(delta) + z_h * math.cos(delta)
    return math.hypot(x_gc, y_h), z_gc * 1000.0


def fval(row: dict[str, str], col: str) -> float:
    raw = (row.get(col) or "").strip()
    return float(raw) if raw else float("nan")


def median(values: list[float]) -> float:
    s = sorted(values)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 else 0.5 * (s[mid - 1] + s[mid])


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    with (HERE / "members.csv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with (HERE / "radial_profile.csv").open(newline="", encoding="utf-8") as fh:
        rp_rows = list(csv.DictReader(fh))

    c = res["coordinates"]
    ra0, dec0, l0, b0 = c["ra_deg"], c["dec_deg"], c["l_deg"], c["b_deg"]
    pgcc = res["host_molecular_cloud"]
    pgcc_off = sep_arcmin(ra0, dec0, pgcc["ra_deg"], pgcc["dec_deg"])

    for r in rows:
        r["_r"] = sep_arcmin(ra0, dec0, fval(r, "ra"), fval(r, "dec"))

    r50 = median([r["_r"] for r in rows])
    vis = [int(r["visibility_periods_used"]) for r in rows]
    ruwes = [fval(r, "ruwe") for r in rows]
    ex = res["excluded_sources"][0]

    print(f"{res['name']} — {len(rows)} spotless Gaia DR4 members (r<=2.0', excl. {ex['source_id']})")
    print(f"  Centroid: RA={ra0:.6f} deg, Dec={dec0:+.6f} deg (l={l0:.4f} deg, b={b0:+.4f} deg)")
    print(f"  PGCC G170.58+3.22 offset: {pgcc_off:.2f}' W ({pgcc['major_arcmin']:.2f}' x {pgcc['minor_arcmin']:.2f}', S/N={pgcc['snr']:.2f})")
    print(f"  r50={r50:.2f}'; vis={min(vis)}-{max(vis)}; RUWE={min(ruwes):.3f}-{max(ruwes):.3f}")

    subsets = [
        ("Clean r<=2.0' (primary)", rows),
        ("Clean r<=1.5'", [r for r in rows if r["_r"] <= 1.5]),
        ("Clean r<=0.75'", [r for r in rows if r["_r"] <= 0.75]),
        ("Faint MS (G>17.5)", [r for r in rows if fval(r, "phot_g_mean_mag") > 17.5]),
        ("Bright B/A (G<=17.5)", [r for r in rows if fval(r, "phot_g_mean_mag") <= 17.5]),
    ]
    plx_map = {}
    for lbl, sub in subsets:
        pra, epra, c2ra = wmean_chi2([(fval(r, "pmra"), fval(r, "pmra_error")) for r in sub])
        pde, epde, c2de = wmean_chi2([(fval(r, "pmdec"), fval(r, "pmdec_error")) for r in sub])
        plx, eplx, c2plx = wmean_chi2([(fval(r, "plx_corr"), fval(r, "parallax_error")) for r in sub])
        plx_map[lbl] = (plx, eplx)
        dk = 1.0 / plx
        edk = eplx / (plx * plx)
        print(
            f"  {lbl:25s} N={len(sub):2d}  "
            f"PM=({pra:+.4f}+/-{epra:.4f} [{c2ra:.2f}], {pde:+.4f}+/-{epde:.4f} [{c2de:.2f}])  "
            f"plx={plx:+.4f}+/-{eplx:.4f} ({plx/eplx:.1f}s, chi2_r={c2plx:.2f}, d={dk:.2f}+/-{edk:.2f} kpc)"
        )

    p_ms, e_ms = plx_map["Faint MS (G>17.5)"]
    p_br, e_br = plx_map["Bright B/A (G<=17.5)"]
    print(f"  MS vs Bright B/A parallax lock: |dplx|={abs(p_ms-p_br):.4f} mas ({abs(p_ms-p_br)/math.hypot(e_ms,e_br):.2f} sigma)")

    d_all = 1.0 / plx_map["Clean r<=2.0' (primary)"][0]
    r_gc, z_pc = galcen_rz(l0, b0, d_all)
    print(f"  Galactocentric (R0=8.178, z_sun=20.8 pc): R_GC={r_gc:.2f} kpc, Z={z_pc:+.0f} pc")

    st = res["statistical_tests"]
    n_lee = st["n_lee_trials"]
    print(f"  Clean Li-Ma & Hypergeometric (bg 4'-16', LEE x{n_lee:,}):")
    for key in ("r0p75", "r1p00", "r1p50", "r2p00"):
        ap = st["clean_apertures_bg_4_16"][key]
        zr = li_ma_sigma(ap["n_systems"], ap["n_bg_4_16"], ap["alpha_geom"])
        zd = li_ma_sigma(ap["n_systems"], ap["n_bg_4_16"], ap["alpha_dust"])
        pr_lee = min(1.0, norm_sf(zr) * n_lee)
        pd_lee = min(1.0, norm_sf(zd) * n_lee)
        p_hyp = hypergeom_sf_ge(ap["n_systems"], ap["N_cone_hyp"], ap["K_clpm_hyp"], ap["n_in_all_hyp"])
        print(
            f"    r<={ap['r_am']:.2f}': n={ap['n_systems']:2d} dfac={ap['dfac_exact']:.3f} | "
            f"Z_raw={zr:+.2f} (pLEE={pr_lee:.2e}) | Z_dust={zd:+.2f} (pLEE={pd_lee:.2e}) | "
            f"Z_prop={ap['z_prop']:+.2f} (pLEE={ap['p_lee_prop']:.2e}) | p_hyp_LEE={min(1.0, p_hyp*n_lee):.2e}"
        )

    pre = st["pre_exclusion_r1p5_reference"]
    print(f"  Pre-exclusion r<=1.5' reference (n=13 incl. {ex['source_id']}): Z_raw={pre['z_lima_raw']:+.2f} (pLEE={pre['p_lee_lima_raw']:.2e}), Z_prop={pre['z_prop']:+.2f} (pLEE={pre['p_lee_prop']:.2e})")

    ring = st["pm_ring_8offset_r1p5_clean"]
    cz = [x["z_lima_raw"] for x in ring[1:]]
    print(f"  8-Offset PM Ring (r<=1.5', clean): TARGET Z_raw={ring[0]['z_lima_raw']:+.2f} vs controls [{min(cz):+.2f}, {max(cz):+.2f}]")

    cl_core = [r for r in rp_rows if "Cluster-PM" in r["population"] and float(r["r_in_arcmin"]) == 0.0][0]
    np_ratios = [float(r["bg_ratio"]) for r in rp_rows if "Non-PM" in r["population"]]
    print(
        f"  Radial profile core (0-0.75'): Cluster-PM {float(cl_core['density_per_arcmin2']):.2f} "
        f"+/- {float(cl_core['err_per_arcmin2']):.2f}/arcmin^2 ({float(cl_core['bg_ratio']):.1f}x bg); "
        f"Non-PM field ratios [{min(np_ratios):.2f}x, {max(np_ratios):.2f}x]"
    )


if __name__ == "__main__":
    main()
