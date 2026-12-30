#!/usr/bin/env python3
"""Standalone verification of ZTF20acymymc (Gaia DR4 395867552294738432) in CWNU 2348.

Reads the attached derived CSV tables in this directory and reproduces all key
optical baseline, dipping-episode, post-event recovery, dust-reddening,
mid-infrared unWISE tile 0024p530, and cluster-membership diagnostics.
"""
from __future__ import annotations

import csv
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def read_rows(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def linear_slope(xs: list[float], ys: list[float]) -> float:
    mx = statistics.fmean(xs)
    my = statistics.fmean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den > 0 else 0.0


def main() -> int:
    print("=== 1. 11.2-Year Optical Light Curve Summary ===")
    lc = read_rows("lightcurve_optical_11yr.csv")
    gaia_g = [float(r["mag"]) for r in lc if r["series"].startswith("Gaia DR4")]
    gaia_mjd = [float(r["mjd"]) for r in lc if r["series"].startswith("Gaia DR4")]
    print(
        f"Gaia DR4 G: N={len(gaia_g)} transits, MJD {min(gaia_mjd):.2f} to {max(gaia_mjd):.2f}, "
        f"med={statistics.median(gaia_g):.4f}, std={statistics.stdev(gaia_g):.4f} mag"
    )

    irsa_r = [(float(r["mjd"]), float(r["mag"])) for r in lc if r["series"].startswith("IRSA ZTF-r")]
    pre_r = [m for t, m in irsa_r if t < 59202.0]
    act_r = [m for t, m in irsa_r if 59202.0 <= t <= 60358.5]
    post_r = [m for t, m in irsa_r if t > 60358.5]
    post_t = [t for t, m in irsa_r if t > 60358.5]
    print(
        f"IRSA ZTF-r nightly medians: pre N={len(pre_r)} (med={statistics.median(pre_r):.4f}, std={statistics.stdev(pre_r):.4f}), "
        f"active N={len(act_r)} (max={max(act_r):.3f}), "
        f"post N={len(post_r)} (MJD {min(post_t):.1f} to {max(post_t):.1f}, "
        f"med={statistics.median(post_r):.4f}, std={statistics.stdev(post_r):.4f}, max={max(post_r):.3f})"
    )

    print("\n=== 2. Optical Color-Magnitude Dust Reddening ===")
    cm = read_rows("color_magnitude_dust.csv")
    irsa_gr = [
        (float(r["r_mag"]), float(r["color"]))
        for r in cm
        if r["source"] == "IRSA_ZTF_gr" and 18.3 <= float(r["r_mag"]) < 19.6
    ]
    sl_gr = linear_slope([x for x, _ in irsa_gr], [y for _, y in irsa_gr])
    irsa_ri = [(float(r["r_mag"]), float(r["color"])) for r in cm if r["source"] == "IRSA_ZTF_ri"]
    sl_ri = linear_slope([x for x, _ in irsa_ri], [y for _, y in irsa_ri])
    al_mod = [
        (float(r["r_mag"]), float(r["color"]))
        for r in cm
        if r["source"] == "ALeRCE_ZTF_gr" and 18.7 < float(r["r_mag"]) < 21.0
    ]
    print(f"IRSA ZTF (g-r) vs r (18.3<=r<19.6, N={len(irsa_gr)}): slope = {sl_gr:+.4f}")
    print(f"IRSA ZTF (r-i) vs r (all pairs, N={len(irsa_ri)}): slope = {sl_ri:+.4f}")
    print(
        f"ALeRCE same-night (18.7<r<21.0, N={len(al_mod)}): "
        f"med r={statistics.median([x for x, _ in al_mod]):.3f}, "
        f"med g-r={statistics.median([y for _, y in al_mod]):.3f}"
    )

    print("\n=== 3. unWISE Tile 0024p530 Time-Resolved Mid-IR (2-Star PSF Deblended) ===")
    uw = read_rows("unwise_0024p530_slices.csv")
    by_key = {(r["band"], r["slice"]): r for r in uw}
    for sl in ["2010", "2014-2019", "2020", "2021", "2022", "2023-2024", "active_2021-2024"]:
        r1 = by_key[("W1", sl)]
        r2 = by_key[("W2", sl)]
        w1m, w2m = float(r1["target_mag_vega"]), float(r2["target_mag_vega"])
        d1, d2 = float(r1["dmag_vs_neo7"]), float(r2["dmag_vs_neo7"])
        s1, s2 = float(r1["diff_snr"]), float(r2["diff_snr"])
        nb2 = float(r2["neighbor_dmag"])
        print(
            f"  {sl:16s}: dW1={d1:+.3f} ({s1:+5.1f} sig), dW2={d2:+.3f} ({s2:+5.1f} sig), "
            f"W1-W2={w1m - w2m:+.3f}, 11.9\" nb dW2={nb2:+.3f}"
        )

    print("\n=== 4. CWNU 2348 Gaia DR4 Membership & Astrometry ===")
    cl = read_rows("cwnu2348_membership_and_prior_art.csv")
    trow = next(r for r in cl if r["role"] == "target_ZTF20acymymc")
    nbrow = next(r for r in cl if r["role"] == "bright_11.94arcsec_B9A0_neighbor")
    plx_raw = float(trow["parallax"])
    plx_err = float(trow["parallax_error"])
    plx_corr = plx_raw - (-0.0540)
    z_plx = abs(plx_corr - 0.6076) / plx_err
    print(
        f"Target DR4 {trow['source_id']}: plx_raw={plx_raw:.4f}, plx_corr={plx_corr:.4f}+/-{plx_err:.4f} mas "
        f"(d={1000.0/plx_corr:.0f} pc, {z_plx:.2f} sigma from CWNU 2348 0.6076 mas), RUWE={trow['ruwe']}"
    )
    print(
        f"11.94\" B9/A0 neighbor DR4 {nbrow['source_id']}: G={nbrow['phot_g_mean_mag']}, "
        f"BP-RP={nbrow['bp_rp']}, pm=({nbrow['pmra']}, {nbrow['pmdec']}) mas/yr"
    )
    print(f"Co-moving CWNU 2348 members within 60\": N={len(cl)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
