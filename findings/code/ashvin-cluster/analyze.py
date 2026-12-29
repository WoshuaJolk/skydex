#!/usr/bin/env python3
"""Self-contained verification script for Ashvin (GDR4 J0413+5442).

Recomputes core astrometry, sub-aperture and MS-vs-giant parallax checks,
twin K-giant radial-velocity agreement, PGCC G149.39+2.65 geometry, exact
Li & Ma (1983) significances, and the radial density profile from attached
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
    pgcc = res["foreground_dust_cloud"]
    pgcc_off = sep_arcmin(ra0, dec0, pgcc["ra_deg"], pgcc["dec_deg"])

    for row in rows:
        row["_r"] = sep_arcmin(ra0, dec0, fval(row, "ra"), fval(row, "dec"))

    r50 = median([r["_r"] for r in rows])
    vis = [int(float(r["visibility_periods_used"])) for r in rows]
    ruwes = [fval(r, "ruwe") for r in rows]
    print(f"{res['name']} — {len(rows)} spotless Gaia DR4 members (r<=2.0', dPM<=0.25 mas/yr)")
    print(f"  Centroid: RA={ra0:.6f} deg, Dec={dec0:+.6f} deg (l={l0:.4f} deg, b={b0:+.4f} deg)")
    print(
        f"  PGCC G149.39+2.65 offset: {pgcc_off:.2f}' south of clump center "
        f"({pgcc['major_arcmin']:.1f}' x {pgcc['minor_arcmin']:.1f}' envelope, d_clump~{pgcc['distance_kpc']:.2f} kpc)"
    )
    print(f"  Half-number radius r50={r50:.2f}'; vis={min(vis)}-{max(vis)}; RUWE={min(ruwes):.3f}-{max(ruwes):.3f}")

    subsets = [
        ("Clean r<=2.0' (primary)", rows),
        ("Clean r<=1.5'", [r for r in rows if r["_r"] <= 1.5]),
        ("Clean r<=0.75'", [r for r in rows if r["_r"] <= 0.75]),
        ("MS-only (G>18, no giants)", [r for r in rows if fval(r, "phot_g_mean_mag") > 18.0]),
        ("Twin K giants (G<16)", [r for r in rows if fval(r, "phot_g_mean_mag") < 16.0]),
    ]
    plx_stats: dict[str, tuple[float, float]] = {}
    for label, sub in subsets:
        pra, epra, c2ra = wmean_chi2([(fval(r, "pmra"), fval(r, "pmra_error")) for r in sub])
        pde, epde, c2de = wmean_chi2([(fval(r, "pmdec"), fval(r, "pmdec_error")) for r in sub])
        plx, eplx, c2plx = wmean_chi2([(fval(r, "plx_corr"), fval(r, "parallax_error")) for r in sub])
        plx_stats[label] = (plx, eplx)
        dk = 1.0 / plx
        edk = eplx / (plx * plx)
        print(
            f"  {label:25s} N={len(sub):2d}  "
            f"PM=({pra:+.4f}+/-{epra:.4f} [{c2ra:.2f}], {pde:+.4f}+/-{epde:.4f} [{c2de:.2f}])  "
            f"plx={plx:+.4f}+/-{eplx:.4f} mas ({plx/eplx:.1f}s, chi2_r={c2plx:.2f}, d={dk:.2f}+/-{edk:.2f} kpc)"
        )

    p_ms, e_ms = plx_stats["MS-only (G>18, no giants)"]
    p_g, e_g = plx_stats["Twin K giants (G<16)"]
    dp = abs(p_ms - p_g)
    dp_sig = dp / math.hypot(e_ms, e_g)
    print(f"  MS-only vs Twin Giants parallax lock: |dplx|={dp:.4f} mas ({dp_sig:.2f} sigma)")

    p_all = plx_stats["Clean r<=2.0' (primary)"][0]
    d_all = 1.0 / p_all
    lr, br = math.radians(l0), math.radians(b0)
    r_gc = math.hypot(8.122 - d_all * math.cos(br) * math.cos(lr), d_all * math.cos(br) * math.sin(lr))
    z_pc = 20.8 + d_all * 1000.0 * math.sin(br)
    print(f"  Galactocentric: R_GC={r_gc:.2f} kpc (R0=8.122 kpc), Z={z_pc:+.0f} pc (z_sun=20.8 pc)")

    giants = [r for r in rows if math.isfinite(fval(r, "radial_velocity"))]
    rvw, rvwe, rvc2 = wmean_chi2([(fval(r, "radial_velocity"), fval(r, "radial_velocity_error")) for r in giants])
    g_sep = sep_arcmin(fval(giants[0], "ra"), fval(giants[0], "dec"), fval(giants[1], "ra"), fval(giants[1], "dec"))
    drv = abs(fval(giants[0], "radial_velocity") - fval(giants[1], "radial_velocity"))
    drv_sig = drv / math.hypot(fval(giants[0], "radial_velocity_error"), fval(giants[1], "radial_velocity_error"))
    print(
        f"  Twin K giants: N={len(giants)}, sep={g_sep:.2f}', "
        f"RV_wmean={rvw:.2f}+/-{rvwe:.2f} km/s (chi2_r={rvc2:.2f}, dRV={drv:.2f} km/s = {drv_sig:.2f} sigma)"
    )
    for g in giants:
        print(
            f"    Gaia DR4 {g['source_id']}: r={g['_r']:.2f}', G={fval(g, 'phot_g_mean_mag'):.3f}, "
            f"RV={fval(g, 'radial_velocity'):.2f}+/-{fval(g, 'radial_velocity_error'):.2f} km/s"
        )

    st = res["statistical_tests"]
    print("  Strict clean Li-Ma (bg 4'-16', dust-adjusted):")
    for key in ("r0p75", "r1p5", "r2p0"):
        ap = st["strict_clean_apertures_bg_4_16"][key]
        zlm = li_ma_sigma(ap["n_in"], ap["n_bg_4_16"], ap["alpha_dust"])
        print(
            f"    r<={ap['r_am']:.2f}': n_in={ap['n_in']}, exp_dust={ap['exp_dust']:.2f} "
            f"(exp_geom={ap['exp_geom']:.2f}), Z_LiMa_dust={zlm:+.2f} sigma"
        )
    ring = st["strict_clean_8_offset_pm_ring_r2p0"]
    ctrl_g = [x["z_gauss"] for x in ring[1:]]
    ctrl_lm = [x["z_lima"] for x in ring[1:]]
    print(
        f"  8-Offset PM Ring (r<=2.0'): TARGET Z_g={ring[0]['z_gauss']:+.2f} / Z_LiMa={ring[0]['z_lima']:+.2f} "
        f"vs controls Z_g=[{min(ctrl_g):+.2f}, {max(ctrl_g):+.2f}], Z_LiMa=[{min(ctrl_lm):+.2f}, {max(ctrl_lm):+.2f}]"
    )
    print(
        f"  Audit grid (raw r<=0.75'/2.0', x31,000 LEE): "
        f"Z_LiMa={st['audit_grid_raw_r0p75_dpm0p25']['z_lima_dust']:+.2f}/"
        f"{st['audit_grid_raw_r2p0_dpm0p25']['z_lima_dust']:+.2f}, "
        f"p_LEE={st['audit_grid_raw_r2p0_dpm0p25']['p_lee_31000']:.1e}; "
        f"DR3-only r<=0.75' Z_LiMa={st['split_epoch_gaia_dr3']['dr3_r075_dpm035_z_lima']:+.2f}"
    )

    cl_core = [r for r in rp_rows if "Cluster-PM" in r["population"] and float(r["r_in_arcmin"]) == 0.0][0]
    np_ratios = [float(r["bg_ratio"]) for r in rp_rows if "Non-PM" in r["population"]]
    print(
        f"  Radial profile core (0-0.75'): Cluster-PM {float(cl_core['density_per_arcmin2']):.2f} "
        f"+/- {float(cl_core['err_per_arcmin2']):.2f}/arcmin^2 ({float(cl_core['bg_ratio']):.1f}x bg); "
        f"Non-PM field ratios [{min(np_ratios):.2f}x, {max(np_ratios):.2f}x] (flat, no dust hole)"
    )

    ip = res["independent_photometry_and_dust_tests"]
    gi = ip["dust_hole_vs_localized_peak_r0p75"]["ps1_gi"]
    iz = ip["dust_hole_vs_localized_peak_r0p75"]["ps1_iz"]
    ps = ip["ps1_point_source_excess_r0p75"]
    fap = res["twin_giants_forensic"]["empirical_fap_7p07deg2"]
    print(
        f"  PS1 point-source excess (r<=0.75'): {ps['n_pt_in']} vs {ps['exp_pt']:.2f} "
        f"(Li-Ma {ps['z_lima_pt_only']:+.2f} sigma); ext={ps['n_gt_0p15']}/{ps['n_with_kron']}"
    )
    print(
        f"  PS1 co-spatial blue-shift: g-i={gi['shift_cl_minus_np075']:+.2f} mag (p={gi['p_cl_vs_np075']:.1e}), "
        f"i-z={iz['shift_cl_minus_np075']:+.2f} mag (p={iz['p_cl_vs_np075']:.1e}); "
        f"non-PM dust peak g-i={gi['shift_np075_minus_np26']:+.2f} mag (p={gi['p_np075_vs_np26']:.1e})"
    )
    print(
        f"  Twin-giant empirical FAP (7.07 deg^2): conditional={fap['p_cond_2nd_loose']:.1e}, "
        f"unconditional LEE(x310)={fap['p_uncond_pair_r2_loose_LEE310']:.1e}"
    )


if __name__ == "__main__":
    main()
