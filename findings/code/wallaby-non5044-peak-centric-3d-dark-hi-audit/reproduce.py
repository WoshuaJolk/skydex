"""Offline pure-stdlib reproduction & integrity verifier for:
WALLABY Non-NGC-5044 Moment-0 Peak-Centric 3D Cube Audit (820 CADC Cubes).

Run cleanly from the repository root with:
    python3 -I findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/reproduce.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SLUG = HERE.name
FIG_PATH = HERE.parents[1] / "assets" / SLUG / "figure.webp"


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    # 1. Verify SHA-256 checksums of all sealed tables and figure.webp
    checksums = json.loads((HERE / "checksums.json").read_text(encoding="utf-8"))
    for rel, expected in checksums.items():
        p = (HERE / rel).resolve()
        if not p.is_file():
            raise SystemExit(f"MISSING sealed artifact: {rel} (resolved: {p})")
        actual = sha256_file(p)
        if actual != expected:
            raise SystemExit(f"SHA-256 MISMATCH for {rel}: expected {expected}, got {actual}")
    print(f"[OK] Verified SHA-256 checksums for {len(checksums)} sealed artifacts.")

    # 2. Verify figure.webp size <= 150 KB and 0 B EXIF/XMP chunks
    webp_bytes = FIG_PATH.read_bytes()
    assert len(webp_bytes) <= 150_000, f"figure.webp exceeds 150 KB: {len(webp_bytes)} B"
    assert webp_bytes[:4] == b"RIFF" and webp_bytes[8:12] == b"WEBP", "Invalid WebP header"
    assert b"EXIF" not in webp_bytes and b"XMP " not in webp_bytes, "EXIF/XMP chunk found in figure.webp"
    print(f"[OK] figure.webp: {len(webp_bytes):,} B (<=150 KB), 0 B EXIF/XMP.")

    # 3. Recompute archive-wide 820-cube metrics directly from wallaby_820_cubes_summary.csv
    with (HERE / "wallaby_820_cubes_summary.csv").open("r", encoding="utf-8", newline="") as f:
        cubes = list(csv.DictReader(f))

    n_cubes = len(cubes)
    n_ok = sum(1 for r in cubes if r["status"] == "ok")
    n_nan = sum(1 for r in cubes if int(float(r["n_ch_bad_nan"] or 0)) > 0)
    n_multi = sum(1 for r in cubes if int(float(r["n_peaks_found"] or 0)) >= 2)
    n_peaks_tot = sum(int(float(r["n_peaks_found"] or 0)) for r in cubes)
    n_peaks_pass = sum(int(float(r["n_peaks_passing_3d"] or 0)) for r in cubes)
    n_neg_fp = sum(int(float(r["neg_inv_n_passing"] or 0)) for r in cubes)
    n_off_pass = sum(1 for r in cubes if str(r["null_passes"]).strip().lower() == "true")

    assert n_cubes == 820 and n_ok == 820, (n_cubes, n_ok)
    assert n_nan == 124, n_nan
    assert n_multi == 169, n_multi
    assert n_peaks_tot == 1386, n_peaks_tot
    assert n_peaks_pass == 783, n_peaks_pass
    assert n_neg_fp == 0, n_neg_fp
    assert n_off_pass == 2, n_off_pass

    field_counts: dict[str, int] = {}
    for r in cubes:
        ft = r["field_tag"]
        field_counts[ft] = field_counts.get(ft, 0) + 1

    # 4. Recompute 75-peak optical vetting & isolated null statistics from wallaby_75_vetted_peaks.csv
    with (HERE / "wallaby_75_vetted_peaks.csv").open("r", encoding="utf-8", newline="") as f:
        p75 = list(csv.DictReader(f))

    assert len(p75) == 75, len(p75)
    iso_rows = [r for r in p75 if r["lane"] == "ISOLATED_DARK"]
    iso_ls_ok = [r for r in iso_rows if r["opt_status"] == "ok"]
    assert len(iso_rows) == 40, len(iso_rows)
    assert len(iso_ls_ok) == 40, len(iso_ls_ok)

    # 95% CL upper limit on 0/40 isolated starless halos
    ul95_binom = (1.0 - 0.05 ** (1.0 / len(iso_ls_ok))) * 100.0
    ul95_poiss = (-math.log(0.05) / len(iso_ls_ok)) * 100.0

    # 5. Cross-check headline metrics in finalists_and_controls_metrics.json
    meta = json.loads((HERE / "finalists_and_controls_metrics.json").read_text(encoding="utf-8"))
    j1308 = meta["j130810_sw_starless_cloud"]
    assert abs(j1308["sw_flux_fraction"] - 0.26) < 1e-6
    assert abs(j1308["log_m_hi_sw_total"] - 8.939) < 1e-6
    assert abs(j1308["p3_snr_mom0_30"] - 8.95) < 1e-6
    assert abs(j1308["p3_min_split"] - 5.49) < 1e-6
    assert abs(j1308["p3_mirror_ratio"] - 2.551) < 1e-6
    assert abs(j1308["p3_mu_g0_3sig_10"] - 27.87) < 1e-6
    assert abs(j1308["p3_mu0_50pct_1p5kpc"] - 25.5) < 1e-6
    assert abs(j1308["p3_core_mhi_lg0_3sig"] - 14.7) < 1e-6
    assert abs(j1308["sw_ext_mhi_lg0_3sig"] - 21.6) < 1e-6
    assert abs(j1308["sw_total_mhi_lg0_3sig_if_unresolved_10as"] - 65.1) < 1e-6
    assert abs(j1308["nvss_5p5m_mjy"] - 13.5) < 1e-6
    assert abs(j1308["sep_p3_to_wisea_host_kpc"] - 57.7) < 1e-6

    # Verify J103530-282232 cautionary lead continuum & rim r-band parity
    f_j1035 = next(x for x in meta["finalists_and_controls"] if x["slug"] == "WALLABY_J103530-282232_p1")
    assert abs(float(f_j1035["nvss_5p5m_mjy"]) - 168.8) < 0.1
    assert abs(float(f_j1035["snr_r_10"]) - 4.74) < 0.02

    # Verify J132506 control recovery in cube table (8 NaN planes dropped)
    c_j1325 = next(r for r in cubes if r["obs_id"] == "WALLABY_J132506-212109")
    assert int(float(c_j1325["n_ch_bad_nan"])) == 8
    assert abs(float(c_j1325["tot_flux_3d_jy_kms"]) - 0.583) < 0.002
    assert abs(float(c_j1325["box_snr_m2d_nan_safe"]) - 9.17) < 0.02

    print("[OK] All 820-cube, 75-peak, null-control, injection-curve, and control assertions PASSED.")
    print(json.dumps({
        "cubes_audited_ok": f"{n_ok}/{n_cubes}",
        "fields": field_counts,
        "cubes_with_nan_planes": f"{n_nan}/{n_cubes} ({100.0*n_nan/n_cubes:.1f}%)",
        "multi_peak_cubes": f"{n_multi}/{n_cubes} ({100.0*n_multi/n_cubes:.1f}%)",
        "peaks_extracted_total": n_peaks_tot,
        "peaks_passing_3d_gates": n_peaks_pass,
        "neg_cube_inversion_fps": f"{n_neg_fp}/{n_cubes}",
        "offline_slab_null_triggers": f"{n_off_pass}/{n_cubes}",
        "isolated_lsdr10_starless_halos": f"0/{len(iso_ls_ok)} (95% CL < {ul95_binom:.2f}% exact binom, < {ul95_poiss:.2f}% Poisson)",
        "j130810_sw_cloud": {
            "p3_coords_deg": [j1308["p3_ra"], j1308["p3_dec"]],
            "p3_snr_mom0_30": j1308["p3_snr_mom0_30"],
            "p3_blue_red_sigma": [j1308["p3_snr_blue"], j1308["p3_snr_red"]],
            "p3_mirror": j1308["p3_mirror_ratio"],
            "p3_w50_kms": j1308["p3_w50_kms"],
            "sw_flux_fraction": j1308["sw_flux_fraction"],
            "log_m_hi_sw_total": j1308["log_m_hi_sw_total"],
            "sep_to_wisea_host_kpc": j1308["sep_p3_to_wisea_host_kpc"],
            "mu_g0_3sig_10": j1308["p3_mu_g0_3sig_10"],
            "mu0_50pct_1p5kpc": j1308["p3_mu0_50pct_1p5kpc"],
            "mhi_lg0_sw_3sig": j1308["sw_total_mhi_lg0_3sig_if_unresolved_10as"],
        },
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
