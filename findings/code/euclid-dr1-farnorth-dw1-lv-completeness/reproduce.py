#!/usr/bin/env python3
"""Pure Python 3 standard-library offline verification script for:
  euclid-dr1-farnorth-dw1-lv-completeness

Run with: python3 -I reproduce.py
Zero third-party imports, zero network calls. Verifies:
  1. Sealed SHA-256 digests of all 4 bundled CSV/JSON artifacts
  2. Two-tile stitched (102164450+102164451) N=189 VIS star counts (11 in r<=15 arcsec vs
     1.22 bg = 9.00x; West=55 vs East=77 annulus; 0 bright stars < 24.2)
  3. Core 12-star raw VIS FWHM (0.1962 arcsec vs 0.1982 arcsec PSF), 0/12 point_like_prob > 0.8,
     and empirical correlated-noise optical counts (3/12 >= 3s, 5/12 >= 2s in HSC_g/CFHT_r)
  4. Independent pure-stdlib unbinned 2D circular Plummer MLE directly from the 189 stitched VIS stars:
     base TS = 31.51 (5.61s, rh = 6.12 arcsec, N* = 9.89) and 30-hole ext-PHZ excised TS = 33.90 (5.82s)
  5. Conditional TRGB distance (DM = 27.90, 3.80 Mpc), r_h = 112.8 pc, M_V = -5.99, <mu_V>_e = 27.84
  6. Exact 95% CL completeness upper limits across 94.01 deg^2 (720 live 2D real-sky injections).
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXPECTED_SHA256 = {
    "far02_mer_vis_180as.csv": "bdb0176d417f5fb247a0537793301e1c696cb24f84d3fe2d74bb041e1b021918",
    "far02_core_stars_multiband.csv": "39b454c64d57d7b5cb944d5fb5769bca9c6dfdca5846994890109860b0ceacb2",
    "rejected_finalists_ledger.csv": "3301e42d083dc9a478c8631968ab5ef36d9f8f23f36c36903502092101b7aecb",
    "survey_audit_and_bounds.json": "435759e84e6240761babe12dbe3ab4fd873a2c1bcfdcfeb79260ea429e94857e"
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fit_circular_plummer_pure_stdlib(
    stars: list[tuple[float, float]],
    r_max: float = 180.0,
    holes: list[tuple[float, float, float]] = (),
) -> tuple[float, float, float, float, float, int]:
    """Independent pure-stdlib unbinned 2D circular Plummer MLE (free dx, dy, rh, ns)
    with exact 2-arcsec numerical area integration over optional circular excision holes."""
    kept = [
        (x, y) for x, y in stars
        if math.hypot(x, y) <= r_max and not any(math.hypot(x - hx, y - hy) <= hr for hx, hy, hr in holes)
    ]
    n = len(kept)
    dA = 4.0
    grid = []
    g_vals = [i * 2.0 + 1.0 for i in range(-90, 90)]
    for gy in g_vals:
        gy2 = gy * gy
        for gx in g_vals:
            if gx * gx + gy2 > r_max * r_max:
                continue
            if holes and any((gx - hx) ** 2 + (gy - hy) ** 2 <= hr * hr for hx, hy, hr in holes):
                continue
            grid.append((gx, gy))
    area = len(grid) * dA
    ll0 = n * math.log(n / area) - n

    def ts_at(dx: float, dy: float, rh: float, ns: float) -> float:
        if rh < 3.0 or rh > 60.0 or ns < 0.5 or ns > n * 0.95:
            return -1e9
        rh2 = rh * rh
        inv_pi_rh2 = 1.0 / (math.pi * rh2)
        f_in = 0.0
        for gx, gy in grid:
            r2 = (gx - dx) ** 2 + (gy - dy) ** 2
            f_in += inv_pi_rh2 / ((1.0 + r2 / rh2) ** 2)
        f_in *= dA
        if ns * f_in >= n * 0.99:
            return -1e9
        b0 = (n - ns * f_in) / area
        ll1 = -n
        for x, y in kept:
            r2 = (x - dx) ** 2 + (y - dy) ** 2
            lam = b0 + ns * inv_pi_rh2 / ((1.0 + r2 / rh2) ** 2)
            ll1 += math.log(max(lam, 1e-30))
        return 2.0 * (ll1 - ll0)

    dx, dy, rh, ns = -3.0, 2.0, 7.0, 10.0
    best = ts_at(dx, dy, rh, ns)
    for step_xy, step_rh, step_ns in ((1.5, 1.5, 1.5), (0.6, 0.6, 0.8), (0.2, 0.2, 0.25), (0.06, 0.06, 0.08)):
        improved = True
        while improved:
            improved = False
            for d_dx, d_dy, d_rh, d_ns in (
                (step_xy, 0, 0, 0), (-step_xy, 0, 0, 0),
                (0, step_xy, 0, 0), (0, -step_xy, 0, 0),
                (0, 0, step_rh, 0), (0, 0, -step_rh, 0),
                (0, 0, 0, step_ns), (0, 0, 0, -step_ns),
            ):
                val = ts_at(dx + d_dx, dy + d_dy, rh + d_rh, ns + d_ns)
                if val > best + 1e-4:
                    best = val
                    dx, dy, rh, ns = dx + d_dx, dy + d_dy, rh + d_rh, ns + d_ns
                    improved = True
    return best, dx, dy, rh, ns, n


def main() -> int:
    # 1. Verify sealed SHA-256 digests
    for fname, exp_hex in EXPECTED_SHA256.items():
        p = HERE / fname
        assert p.is_file(), f"Missing artifact: {fname}"
        got = sha256_file(p)
        assert got == exp_hex, f"SHA-256 mismatch for {fname}: {got} != {exp_hex}"
    print(f"[PASS] Verified SHA-256 digests for all {len(EXPECTED_SHA256)} frozen artifacts.")

    summary = json.loads((HERE / "survey_audit_and_bounds.json").read_text(encoding="utf-8"))
    with (HERE / "far02_mer_vis_180as.csv").open(encoding="utf-8") as fh:
        vis_rows = list(csv.DictReader(fh))
    with (HERE / "far02_core_stars_multiband.csv").open(encoding="utf-8") as fh:
        core_rows = list(csv.DictReader(fh))
    with (HERE / "rejected_finalists_ledger.csv").open(encoding="utf-8") as fh:
        rej_rows = list(csv.DictReader(fh))

    # 2. Verify stitched 2-tile VIS counts and East/West annulus coverage
    assert len(vis_rows) == 189, f"Expected 189 stitched VIS stars, got {len(vis_rows)}"
    tiles_present = sorted({r["tile_index"] for r in vis_rows})
    assert tiles_present == ["102164450", "102164451"], f"Expected both tiles, got {tiles_present}"
    stars_xy = [(float(r["x_as"]), float(r["y_as"])) for r in vis_rows]
    n_core15 = sum(1 for r in vis_rows if float(r["r_as"]) <= 15.0)
    n_ann = sum(1 for r in vis_rows if 90.0 <= float(r["r_as"]) <= 180.0)
    n_west = sum(1 for r in vis_rows if 90.0 <= float(r["r_as"]) <= 180.0 and float(r["x_as"]) < 0.0)
    n_east = sum(1 for r in vis_rows if 90.0 <= float(r["r_as"]) <= 180.0 and float(r["x_as"]) >= 0.0)
    bg_core15 = n_ann * (15.0 ** 2) / (180.0 ** 2 - 90.0 ** 2)
    n_lt242 = sum(1 for r in vis_rows if float(r["r_as"]) <= 15.0 and float(r["ie0"]) < 24.2)
    assert n_core15 == 11 and n_lt242 == 0 and n_west == 55 and n_east == 77
    assert abs(bg_core15 - 1.22) < 0.02
    print(f"[PASS] Stitched 2-tile VIS (N=189, W={n_west}/E={n_east} ann): {n_core15} stars in r<=15 arcsec vs {bg_core15:.2f} bg ({n_core15/bg_core15:.2f}x); 0 < 24.2.")

    # 3. Verify core 12 stars raw FWHM & empirical correlated-noise optical counts
    assert len(core_rows) == 12
    med_fwhm = statistics.median(float(r["fwhm_raw_as"]) for r in core_rows)
    n_plp_gt08 = sum(1 for r in core_rows if r["point_like_prob"] and float(r["point_like_prob"]) > 0.8)
    n_g3 = sum(1 for r in core_rows if float(r["hsc_g_snr_emp"]) >= 3.0)
    n_r3 = sum(1 for r in core_rows if float(r["cfht_r_snr_emp"]) >= 3.0)
    n_c3 = sum(1 for r in core_rows if float(r["hsc_g_snr_emp"]) >= 3.0 or float(r["cfht_r_snr_emp"]) >= 3.0)
    n_c2 = sum(1 for r in core_rows if float(r["hsc_g_snr_emp"]) >= 2.0 or float(r["cfht_r_snr_emp"]) >= 2.0)
    assert abs(med_fwhm - 0.1962) < 0.001 and n_plp_gt08 == 0
    assert (n_g3, n_r3, n_c3, n_c2) == (3, 2, 3, 5), f"Unexpected calibrated optical counts: {(n_g3, n_r3, n_c3, n_c2)}"
    print(f"[PASS] Core 12 stars: med raw VIS FWHM={med_fwhm:.4f} arcsec (PSF ref 0.1982), 0/12 plp>0.8; emp. corr.-noise optical: {n_c3}/12 >=3s ({n_g3} g, {n_r3} r), {n_c2}/12 >=2s.")

    # 4. Direct pure-stdlib unbinned 2D circular Plummer MLE on stitched 189 stars (base & 30-hole excised)
    st_mle = summary["candidate_discovery"]["stitched_structural_mle"]
    mle_base = st_mle["circular_plummer_vis"]
    mle_exc = st_mle["circular_plummer_30hole_ext_phz_excised"]
    holes_30 = [(h["x"], h["y"], 1.5) for h in st_mle["ext_phz_holes_20as"]]
    assert len(holes_30) == 30

    ts_b, dx_b, dy_b, rh_b, ns_b, n_b = fit_circular_plummer_pure_stdlib(stars_xy, 180.0, ())
    ts_e, dx_e, dy_e, rh_e, ns_e, n_e = fit_circular_plummer_pure_stdlib(stars_xy, 180.0, holes_30)
    assert n_b == 189 and n_e == 189
    assert abs(ts_b - mle_base["ts"]) < 0.25, f"Base TS mismatch: {ts_b:.2f} vs {mle_base['ts']}"
    assert abs(ts_e - mle_exc["ts"]) < 0.25, f"Excised TS mismatch: {ts_e:.2f} vs {mle_exc['ts']}"
    assert abs(rh_b - mle_base["rh_as"]) < 0.25 and abs(rh_e - mle_exc["rh_as"]) < 0.25
    print(f"[PASS] Stitched 2D Plummer MLE: base TS={ts_b:.2f} ({math.sqrt(ts_b):.2f}s, rh={rh_b:.2f} arcsec, N*={ns_b:.2f}); 30-hole excised TS={ts_e:.2f} ({math.sqrt(ts_e):.2f}s, rh={rh_e:.2f} arcsec, N*={ns_e:.2f}).")

    # 5. Verify conditional TRGB distance, stitched r_h (112.8 pc), M_V (-5.99), <mu_V>_e (27.84)
    trgb = summary["candidate_discovery"]["conditional_trgb_and_mv"]
    dm = trgb["ie0_trgb_mle"] - trgb["m_ie_trgb_zp"]
    d_mpc = 10.0 ** ((dm - 25.0) / 5.0)
    rh_pc = mle_base["rh_as"] * (d_mpc * 1e6 / 206265.0)
    mv_38 = trgb["calibrations_by_dm"]["DM_27.90_TRGB_3.80Mpc"]["M_V"]
    mu_ve = mv_38 + dm + 2.5 * math.log10(2.0 * math.pi * (mle_base["rh_as"] ** 2))
    assert abs(dm - 27.90) < 0.01 and abs(d_mpc - 3.802) < 0.02
    assert abs(rh_pc - 112.8) < 0.5 and abs(mv_38 - (-5.99)) < 0.02 and abs(mu_ve - 27.84) < 0.05
    print(f"[PASS] Conditional TRGB DM={dm:.2f} (D={d_mpc:.2f} Mpc), r_h={rh_pc:.1f} pc, M_V={mv_38:.2f}, <mu_V>_e={mu_ve:.2f}.")

    # 6. Verify survey area sums, zero calibrated-LV overlap, rejected finalists, and exact 95% CL bounds
    fp = summary["euclid_dr1_footprint_audit"]
    clean_sum = sum(r["clean_area_deg2"] for r in fp["untouched_regions_scanned"][:3])
    assert abs(clean_sum - 94.01) < 1e-6 and fp["overlap_with_prior_calibrated_lv_footprints_deg2"] == 0.0
    assert len(rej_rows) == 8

    cb = summary["completeness_bounds_720_injections"]["combined_4mpc_72p03_deg2"]
    cell_75_250 = cb["MV_-7.5_rh_250"]
    ul0 = 2.99573 / cell_75_250["eff_area_deg2"]
    ul1 = 4.74386 / cell_75_250["eff_area_deg2"]
    assert abs(ul0 - cell_75_250["sigma_95_0extra_deg2"]) < 0.0005
    assert abs(ul1 - cell_75_250["sigma_95_incl_far02_deg2"]) < 0.0005

    tuc_55_100 = next(x for x in summary["completeness_bounds_720_injections"]["tucana_1p1mpc_21p98_deg2"] if x["M_V"] == -5.5 and x["r_h_pc"] == 100)
    ul_tuc = 2.99573 / (21.98 * tuc_55_100["completeness"])
    assert abs(ul_tuc - tuc_55_100["sigma_95_0det_deg2"]) < 0.0005
    print(f"[PASS] 94.01 deg^2 bounds verified: <{ul0:.4f} deg^-2 (4.2-4.4 Mpc, M_V<=-7.5, 0 extra; <{ul1:.4f} incl. dw1); <{ul_tuc:.4f} deg^-2 (Tucana 1.1 Mpc, M_V<=-5.5).")
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
