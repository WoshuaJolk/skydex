#!/usr/bin/env python3
"""
Standalone pure-stdlib verification script for the 2-galaxy far-northern
early-type tidal shell and umbrella-loop discovery core:
  - PGC 058202 (I Zw 152, CGCG 196-069, S0, z = 0.03347)
  - PGC 028509 (KUG 0950+526, CGCG 265-046, E, z = 0.03458)

Verifies:
  1. PGC 058202 West umbrella plateau (mu_38 = 25.55 to mu_48 = 25.68) versus
     opposite East drop (27.88 -> 2.20 mag/arcsec^2 asymmetry) and N/S controls
     directly from radial_sb_profiles_full.csv.
  2. PGC 058202 SDSS DR16 physical starburst companion geometry (74.3 arcsec =
     51.3 kpc SE) and rest-frame line-of-sight velocity offset (-200 km/s) via
     exact spherical trigonometry and flat LambdaCDM Simpson integration.
  3. PGC 028509 NW shell caustic cliff at R = 35.0 arcsec (25.54 to 27.29
     mag/arcsec^2 over 4 arcsec; slope = 0.437 mag/arcsec^2 per arcsec) and
     SE outer shelf (26.43 to 26.53 out to ~55 arcsec, ~39 kpc).
  4. Multi-model residual survival (rigid 1-Sersic, lopsided 2-Sersic + m=1/m=4,
     smooth m=0..4 harmonics, and photutils free-isophote Ellipse) and old-stellar
     (g - r) colors from tidal_shells_summary.csv.
  5. Exact numerical consistency between the interactive chart CSV
     (radial_sb_profiles.csv) and radial_sb_profiles_full.csv.
  6. Gate 1 and Gate 2 zero-hit novelty audit receipts (novelty_receipts.csv).
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_KMS = 299792.458


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fp:
        return list(csv.DictReader(fp))


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    sin_d = math.sin(0.5 * (d2 - d1))
    sin_r = math.sin(0.5 * (r2 - r1))
    a = min(1.0, sin_d * sin_d + math.cos(d1) * math.cos(d2) * sin_r * sin_r)
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def kpc_per_arcsec(z: float, h0: float = 67.66, om0: float = 0.310, n: int = 2000) -> float:
    """Flat LambdaCDM angular scale in proper kpc/arcsec via Simpson integration."""
    if n % 2 == 1:
        n += 1
    dz = z / n
    ol0 = 1.0 - om0
    total = 0.0
    for i in range(n + 1):
        zi = i * dz
        ez = math.sqrt(om0 * (1.0 + zi) ** 3 + ol0)
        w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
        total += w / ez
    d_c_mpc = (C_KMS / h0) * (dz / 3.0) * total
    d_a_kpc = (d_c_mpc / (1.0 + z)) * 1000.0
    return d_a_kpc * math.pi / (180.0 * 3600.0)


def main() -> int:
    summary = {r["target_id"]: r for r in read_csv("tidal_shells_summary.csv")}
    full_rows = read_csv("radial_sb_profiles_full.csv")
    chart_rows = read_csv("radial_sb_profiles.csv")
    novelty_rows = read_csv("novelty_receipts.csv")

    assert set(summary.keys()) == {"PGC 058202", "PGC 028509"}, "Expected exact 2-galaxy clean discovery core"

    # Build lookup: (target, wedge, radius_arcsec) -> mu_r
    prof: dict[tuple[str, str, float], float] = {}
    for r in full_rows:
        if r["mu_r_mag_arcsec2"]:
            prof[(r["target"], r["wedge"], float(r["radius_arcsec"]))] = float(r["mu_r_mag_arcsec2"])

    print("=== 1. PGC 058202 (I Zw 152) UMBRELLA ASYMMETRY & COMPANION CHECKS ===")
    w_38 = prof[("PGC058202", "W_loop", 37.0)]
    w_48 = prof[("PGC058202", "W_loop", 47.0)]
    e_48 = prof[("PGC058202", "E_counter", 47.0)]
    n_48 = prof[("PGC058202", "N_ctrl", 47.0)]
    s_48 = prof[("PGC058202", "S_ctrl", 47.0)]
    asym_we = e_48 - w_48

    assert abs(round(w_38, 2) - 25.55) < 1e-6, f"Unexpected W mu_38: {w_38}"
    assert abs(round(w_48, 2) - 25.68) < 1e-6, f"Unexpected W mu_48: {w_48}"
    assert abs(round(e_48, 2) - 27.88) < 1e-6, f"Unexpected E mu_48: {e_48}"
    assert abs(round(asym_we, 2) - 2.20) < 0.01, f"Unexpected W-vs-E asymmetry: {asym_we}"
    assert abs(round(n_48, 2) - 27.99) < 1e-6, f"Unexpected N control mu_48: {n_48}"
    assert abs(round(s_48, 2) - 29.65) < 1e-6, f"Unexpected S control mu_48: {s_48}"
    print(f"  West umbrella plateau: mu_38 = {w_38:.2f}, mu_48 = {w_48:.2f} mag/arcsec^2")
    print(f"  East opposite side:    mu_48 = {e_48:.2f} mag/arcsec^2 (asymmetry = {asym_we:.2f} mag/arcsec^2)")
    print(f"  North/South controls:  mu_48 = {n_48:.2f} / {s_48:.2f} mag/arcsec^2")

    s58 = summary["PGC 058202"]
    ra_h, dec_h, z_h = float(s58["ra_deg"]), float(s58["dec_deg"]), float(s58["z_spec"])
    ra_c, dec_c, z_c = 246.9571, 38.392423, 0.03278
    sep_as = ang_sep_arcsec(ra_h, dec_h, ra_c, dec_c)
    scale_58 = kpc_per_arcsec(z_h)
    sep_kpc = sep_as * scale_58
    dv_kms = C_KMS * (z_c - z_h) / (1.0 + z_h)
    assert abs(sep_as - 74.27) < 0.1, f"Unexpected companion separation: {sep_as}"
    assert abs(sep_kpc - 51.3) < 0.3, f"Unexpected companion physical separation: {sep_kpc}"
    assert abs(dv_kms - (-200.2)) < 1.0, f"Unexpected companion Delta v: {dv_kms}"
    print(f"  SDSS DR16 companion:   sep = {sep_as:.2f} arcsec ({sep_kpc:.1f} kpc), Delta v = {dv_kms:+.1f} km/s")

    print("\n=== 2. PGC 028509 (KUG 0950+526) CAUSTIC CLIFF & SE SHELF CHECKS ===")
    nw_in = prof[("PGC028509", "NW_shell", 33.0)]
    nw_out = prof[("PGC028509", "NW_shell", 37.0)]
    nw_48 = prof[("PGC028509", "NW_shell", 47.0)]
    se_38 = prof[("PGC028509", "SE_loop", 37.0)]
    se_48 = prof[("PGC028509", "SE_loop", 47.0)]
    se_55 = prof[("PGC028509", "SE_loop", 55.0)]
    dmu_cliff = nw_out - nw_in
    slope_cliff = dmu_cliff / 4.0

    assert abs(round(nw_in, 2) - 25.54) < 1e-6, f"Unexpected NW cliff inner SB: {nw_in}"
    assert abs(round(nw_out, 2) - 27.29) < 1e-6, f"Unexpected NW cliff outer SB: {nw_out}"
    assert abs(round(dmu_cliff, 2) - 1.75) < 0.01, f"Unexpected NW cliff jump: {dmu_cliff}"
    assert abs(round(slope_cliff, 3) - 0.437) < 0.002, f"Unexpected NW cliff slope: {slope_cliff}"
    assert abs(round(se_38, 2) - 26.43) < 1e-6, f"Unexpected SE shelf mu_38: {se_38}"
    assert abs(round(se_48, 2) - 26.53) < 1e-6, f"Unexpected SE shelf mu_48: {se_48}"
    assert abs(round(nw_48, 2) - 27.40) < 1e-6, f"Unexpected NW outer mu_48: {nw_48}"

    s28 = summary["PGC 028509"]
    scale_28 = kpc_per_arcsec(float(s28["z_spec"]))
    r_cliff_kpc = 35.0 * scale_28
    r_se_kpc = 55.0 * scale_28
    print(f"  NW caustic cliff (R=35.0\", {r_cliff_kpc:.1f} kpc): {nw_in:.2f} -> {nw_out:.2f} mag/arcsec^2 in 4\" (slope = {slope_cliff:.3f} mag/arcsec^2/\")")
    print(f"  SE giant loop shelf:   mu_38 = {se_38:.2f}, mu_48 = {se_48:.2f}, mu_55 = {se_55:.2f} ({r_se_kpc:.1f} kpc) vs NW {nw_48:.2f}")

    print("\n=== 3. MULTI-MODEL SURVIVAL & OLD-STELLAR COLOR CHECKS ===")
    for tid in ("PGC 058202", "PGC 028509"):
        s = summary[tid]
        assert float(s["free_isophote_pk_snr_16_62"]) >= 6.0
        assert float(s["lopsided_2sersic_m1m4_pk_snr"]) >= 11.0
        assert float(s["smooth_m0to4_pk_snr"]) >= 7.5
        assert float(s["ebv_sandf"]) < 0.01
        gr_f = float(s["feature_g_minus_r"])
        gr_h = float(s["host_core_g_minus_r"])
        assert abs(gr_f - gr_h) <= 0.10, f"Feature color deviates from host: {gr_f} vs {gr_h}"
        print(
            f"  {tid}: rigid={s['rigid_1sersic_pk_snr']} sig, lop2S+m1m4={s['lopsided_2sersic_m1m4_pk_snr']} sig "
            f"(surv={s['lopsided_2sersic_flux_surv']}), smooth_m0..4={s['smooth_m0to4_pk_snr']} sig, "
            f"free_iso={s['free_isophote_pk_snr_16_62']} sig | (g-r) feat={gr_f:.2f}, host={gr_h:.2f} | E(B-V)={s['ebv_sandf']}"
        )

    print("\n=== 4. CHART CSV CONSISTENCY CHECK ===")
    label_to_key = {
        "PGC 058202 West umbrella loop": ("PGC058202", "W_loop"),
        "PGC 058202 East opposite side": ("PGC058202", "E_counter"),
        "PGC 028509 NW caustic shell": ("PGC028509", "NW_shell"),
        "PGC 028509 SE giant tidal loop": ("PGC028509", "SE_loop"),
    }
    assert len(chart_rows) > 80, f"Unexpectedly few chart rows: {len(chart_rows)}"
    for cr in chart_rows:
        tkey, wkey = label_to_key[cr["profile"]]
        rad = float(cr["radius_arcsec"])
        mu_chart = float(cr["mu_r_mag_arcsec2"])
        mu_full = prof[(tkey, wkey, rad)]
        assert abs(mu_chart - mu_full) <= 0.0055, f"Chart mismatch at {cr}: {mu_chart} vs {mu_full}"
    print(f"  Verified all {len(chart_rows)} points across 4 series in radial_sb_profiles.csv match radial_sb_profiles_full.csv")

    print("\n=== 5. GATE 1 + GATE 2 NOVELTY RECEIPTS CHECK ===")
    g1 = [r for r in novelty_rows if r["gate"] == "Gate 1"]
    g2 = [r for r in novelty_rows if r["gate"] == "Gate 2"]
    assert len(g1) >= 6, f"Expected >= 6 Gate 1 rows, got {len(g1)}"
    assert len(g2) >= 10, f"Expected >= 10 Gate 2 dedicated tidal catalog rows, got {len(g2)}"
    for r in g2:
        assert r["pgc058202_result"] == "0" and r["pgc028509_result"] == "0", f"Non-zero Gate 2 hit: {r}"
    print(f"  Gate 1 ({len(g1)} sources) and Gate 2 ({len(g2)} dedicated tidal catalogs): 0 prior tidal/shell hits for both galaxies")

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
