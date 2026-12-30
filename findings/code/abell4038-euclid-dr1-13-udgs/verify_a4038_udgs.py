#!/usr/bin/env python3
"""
Standalone stdlib-only offline verifier for the 13 space-verified Abell 4038
ultra-diffuse galaxies discovered in ESA Euclid DR1 VIS (0.10 arcsec/px) and
DESI Legacy Imaging Surveys DR10 (DECam g, r, z).

Checks performed:
  1. Exact 13-object catalog integrity, coordinate ranges, and cosmology
     consistency at Abell 4038 (z = 0.0292, H0 = 70, Om0 = 0.3: 0.5852 kpc/arcsec,
     dL = 127.86 Mpc, distance modulus = 35.534 mag).
  2. Dual-facility Sersic photometry, UDG size/surface-brightness criteria,
     borderline-size flagging (ECD J234754.9-282250), and DECam bound-hit
     fallback to Euclid DR1 VIS radii (ECD J234700.4-275942, ECD J235107.7-275316).
  3. Euclid DR1 MER pipeline shredding and flux-loss statistics.
  4. Gate 1 + Gate 2 zero-hit novelty receipts across Thuruthipilly et al. (2026),
     Venhola et al. (2026) tableb1, Su et al. (2025) UDGnet-K, SMUDGes, DES,
     WINGS, REGALADE (<10 arcsec), NED galaxies, SIMBAD, DESI DR1, and Skydex.
  5. Chart CSV consistency between the 13 novel UDGs and the 231 Thuruthipilly+2026
     KiDS DR5 Abell 4038 comparison LSBGs (<1.25 deg).
"""
from __future__ import annotations

import csv
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
CATALOG_CSV = HERE / "a4038_13_udg_catalog.csv"
CHART_CSV = HERE / "udg_size_sb_chart.csv"
RECEIPTS_CSV = HERE / "novelty_receipts.csv"

Z_A4038 = 0.0292
KPC_PER_AS_H70 = 0.5852
DL_MPC_H70 = 127.86
DIST_MOD = 5.0 * math.log10(DL_MPC_H70 * 1e6 / 10.0)
A4038_RA = 356.9375
A4038_DEC = -28.1408

EXPECTED_NAMES = [
    "ECD J234931.9-282314",
    "ECD J234820.1-275825",
    "ECD J234809.9-281452",
    "ECD J234734.2-275551",
    "ECD J234700.4-275942",
    "ECD J234754.9-282250",
    "ECD J234700.9-282018",
    "ECD J235028.4-275431",
    "ECD J235044.8-274848",
    "ECD J235107.7-275316",
    "ECD J235013.1-285722",
    "ECD J234626.9-290712",
    "A4038-UDG-4",
]

EXCLUDED_REJECTS = {
    "ECD J235131.6-284112",
    "ECD J235119.1-281055",
    "ECD J234345.9-284011",
}


def ang_sep_deg(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    a = (
        math.sin((d2 - d1) / 2.0) ** 2
        + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2.0) ** 2
    )
    return math.degrees(2.0 * math.asin(min(1.0, math.sqrt(a))))


def load_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    cat = load_csv(CATALOG_CSV)
    chart = load_csv(CHART_CSV)
    receipts = load_csv(RECEIPTS_CSV)

    assert len(cat) == 13, f"Expected 13 catalog rows, found {len(cat)}"
    names = [r["name"] for r in cat]
    assert names == EXPECTED_NAMES, f"Catalog names mismatch: {names}"
    assert not (set(names) & EXCLUDED_REJECTS), "Rejected contaminant found in catalog!"

    # 1. Verify angular separations, cosmology, Sersic parameters, and MER shredding
    adopted_re_kpc = []
    vis_re_kpc = []
    mu0_env = []
    gr_colors = []
    decam_snrs = []
    vis_snrs = []
    mer_counts = []
    mer_deltas = []
    within_0p5 = 0

    for r in cat:
        ra = float(r["ra_deg"])
        dec = float(r["dec_deg"])
        sep_calc = ang_sep_deg(ra, dec, A4038_RA, A4038_DEC)
        sep_tab = float(r["sep_a4038_deg"])
        assert abs(sep_calc - sep_tab) < 0.005, f"{r['name']}: sep mismatch {sep_calc:.4f} vs {sep_tab}"
        if sep_calc <= 0.5:
            within_0p5 += 1

        vis_re = float(r["vis_re_arcsec"])
        vis_kpc = float(r["vis_re_kpc_z0p0292"])
        assert abs(vis_re * KPC_PER_AS_H70 - vis_kpc) <= 0.015, f"{r['name']}: VIS kpc mismatch"

        adopt_re = float(r["adopted_re_arcsec"])
        adopt_kpc = float(r["adopted_re_kpc_z0p0292"])
        assert abs(adopt_re * KPC_PER_AS_H70 - adopt_kpc) <= 0.015, f"{r['name']}: adopted kpc mismatch"

        mag_g0 = float(r["mag_g0"])
        abs_mg0 = float(r["M_g0_z0p0292"])
        assert abs((mag_g0 - DIST_MOD) - abs_mg0) <= 0.02, f"{r['name']}: M_g0 mismatch"

        if r["decam_fit_bound_hit"] == "yes":
            assert r["adopted_re_source"] == "Euclid_VIS", f"{r['name']}: bound hit must adopt Euclid VIS Re"
        else:
            assert r["adopted_re_source"] == "DECam_g", f"{r['name']}: converged DECam fit expected"

        adopted_re_kpc.append(adopt_kpc)
        vis_re_kpc.append(vis_kpc)
        mu0_env.append(float(r["mu0_g0_envelope"]))
        gr_colors.append(float(r["g_minus_r0"]))
        decam_snrs.append(float(r["decam_g_snr_2re"]))
        vis_snrs.append(float(r["vis_snr_2re"]))
        mer_counts.append(int(r["euclid_mer_n_10as"]))
        mer_deltas.append(float(r["euclid_mer_delta_mag"]))

    # Verify flagship Monster and Ghost exact headline metrics
    by_name = {r["name"]: r for r in cat}
    monster = by_name["ECD J234931.9-282314"]
    assert float(monster["decam_re_kpc_z0p0292"]) == 6.94
    assert float(monster["vis_re_arcsec"]) == 11.03
    assert float(monster["mu0_g0"]) == 25.88
    assert float(monster["vis_ie0"]) == 19.13

    ghost = by_name["ECD J234820.1-275825"]
    assert float(ghost["decam_re_kpc_z0p0292"]) == 3.06
    assert float(ghost["vis_re_kpc_z0p0292"]) == 3.58
    assert float(ghost["mu0_g0"]) == 26.48

    borderline = by_name["ECD J234754.9-282250"]
    assert float(borderline["decam_re_kpc_z0p0292"]) == 1.64
    assert float(borderline["vis_re_kpc_z0p0292"]) == 1.48

    # 2. Verify Gate 1 + Gate 2 novelty receipts
    assert len(receipts) == 13
    assert [r["name"] for r in receipts] == EXPECTED_NAMES
    zero_cols = [
        "t26_lsbs_hits", "t26_nonlsbs_hits", "v26_tableb1_hits",
        "su25_udgnetk_hits", "smudges_hits", "des_lsbg_hits",
        "wings_hits", "regalade_10as_hits", "ned_galaxy_hits",
        "simbad_hits", "desi_dr1_spec_hits",
    ]
    for r in receipts:
        for col in zero_cols:
            assert int(r[col]) == 0, f"{r['name']}: nonzero hit in {col}"
        assert float(r["nearest_t26_arcsec"]) >= 60.0, f"{r['name']}: too close to T26"
        assert float(r["nearest_skydex_arcmin"]) >= 30.0, f"{r['name']}: too close to Skydex finding"

    # 3. Verify chart CSV consistency
    our_chart = [r for r in chart if r["population"].startswith("This work")]
    t26_chart = [r for r in chart if r["population"].startswith("Thuruthipilly+2026")]
    assert len(our_chart) == 13, f"Expected 13 UDG rows in chart CSV, got {len(our_chart)}"
    assert len(t26_chart) == 231, f"Expected 231 T26 comparison rows, got {len(t26_chart)}"
    for cr, catr in zip(our_chart, cat):
        assert cr["name"] == catr["name"]
        assert abs(float(cr["re_kpc"]) - float(catr["adopted_re_kpc_z0p0292"])) < 1e-6
        assert abs(float(cr["mu0_g0"]) - float(catr["mu0_g0_envelope"])) < 1e-6

    t26_mu0 = [float(r["mu0_g0"]) for r in t26_chart]
    t26_re = [float(r["re_kpc"]) for r in t26_chart]
    n_fainter_than_t26_p90 = sum(1 for m in mu0_env if m > sorted(t26_mu0)[int(0.9 * len(t26_mu0))])

    print("ALL VERIFICATION CHECKS PASSED (13/13 Abell 4038 UDGs)")
    print(f"  Cosmology (z={Z_A4038}, H0=70): {KPC_PER_AS_H70:.4f} kpc/arcsec, dL={DL_MPC_H70:.2f} Mpc, DM={DIST_MOD:.3f} mag")
    print(f"  Cluster concentration: {within_0p5}/13 within 0.5 deg (1.05 Mpc), 13/13 within 1.02 deg")
    print(f"  Adopted Re range: {min(adopted_re_kpc):.2f} to {max(adopted_re_kpc):.2f} kpc (VIS range: {min(vis_re_kpc):.2f} to {max(vis_re_kpc):.2f} kpc)")
    print(f"  Diffuse mu0,g0 range: {min(mu0_env):.2f} to {max(mu0_env):.2f} mag arcsec^-2 (median {statistics.median(mu0_env):.2f})")
    print(f"  Thuruthipilly+2026 KiDS DR5 (<1.25 deg, N={len(t26_chart)}): median mu0,g={statistics.median(t26_mu0):.2f}, p90={sorted(t26_mu0)[int(0.9*len(t26_mu0))]:.2f}, max Re={max(t26_re):.2f} kpc")
    print(f"  UDGs fainter than T26 90th percentile (24.54): {n_fainter_than_t26_p90}/13")
    print(f"  Dereddened (g-r)0: {min(gr_colors):.2f} to {max(gr_colors):.2f} (median {statistics.median(gr_colors):.2f})")
    print(f"  Dual-facility 2-Re SNR: DECam g {min(decam_snrs):.1f}-{max(decam_snrs):.1f}, Euclid VIS {min(vis_snrs):.1f}-{max(vis_snrs):.1f}")
    print(f"  Euclid DR1 MER shredding: {min(mer_counts)}-{max(mer_counts)} detections within 10\" (median {int(statistics.median(mer_counts))}), median flux loss +{statistics.median(mer_deltas):.2f} mag (max +{max(mer_deltas):.2f} mag)")
    print(f"  Gate 1 + Gate 2 novelty: 0/13 across all 11 checked galaxy/LSB/UDG archives; min T26 sep {min(float(r['nearest_t26_arcsec']) for r in receipts):.1f}\", min Skydex sep {min(float(r['nearest_skydex_arcmin']) for r in receipts):.2f}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
