#!/usr/bin/env python3
"""Offline pure-stdlib verification of the three high-z Broad-Line Halpha Little Red Dot AGNs."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "catalog.csv").open(newline="", encoding="utf-8") as fp:
        cat = list(csv.DictReader(fp))
    with (HERE / "ha_velocity_profiles.csv").open(newline="", encoding="utf-8") as fp:
        prof = list(csv.DictReader(fp))
    with (HERE / "results.json").open(encoding="utf-8") as fp:
        res = json.load(fp)

    assert len(cat) == 3 and len(res) == 3, f"Expected 3 objects, got {len(cat)}"
    by_obj = {}
    for row in prof:
        by_obj.setdefault(row["object"], []).append(row)
    assert len(by_obj) == 3, f"Expected 3 profile series, got {len(by_obj)}"

    print("=== Reproducing High-Velocity Broad Halpha Wing Significance & Virial log(M_BH) ===")
    for c in cat:
        label = c["label"]
        z = float(c["z"])
        fwhm = float(c["fwhm_int_kms"])
        l42 = float(c["l_ha_broad_1e42"])
        dbic = float(c["dbic_vs_nii"])
        # Verify Reines+2013 virial BH mass scaling: log(M_BH/Msun) = 6.57 + 0.47*log10(L_42) + 2.06*log10(FWHM/1000)
        log_mbh_calc = 6.57 + 0.47 * math.log10(l42) + 2.06 * math.log10(fwhm / 1000.0)
        log_mbh_tab = float(c["log_mbh"])
        assert abs(log_mbh_calc - log_mbh_tab) < 0.03, f"M_BH mismatch for {label}: {log_mbh_calc:.2f} vs {log_mbh_tab:.2f}"
        assert dbic >= 130.0 and fwhm >= 1500.0, f"Broad-line threshold failed for {label}"

        # Compute symmetric high-velocity wing S/N directly from attached G395M CSV
        key = [k for k in by_obj if k.startswith(label)][0]
        rows = by_obj[key]
        wing_sns = {}
        for lo, hi in [(-1500, -600), (600, 1500)]:
            num = 0.0
            den = 0.0
            for r in rows:
                v = float(r["velocity_kms"])
                if lo <= v <= hi:
                    fl = float(r["flux_sub_uJy"])
                    er = float(r["err_uJy"])
                    iv = 1.0 / (er * er)
                    num += fl * iv
                    den += iv
            sn = num / math.sqrt(den) if den > 0 else 0.0
            wing_sns[f"{lo}..{hi}"] = round(sn, 1)
            assert sn >= 6.0, f"Symmetric broad wing S/N < 6 for {label} in {lo}..{hi}: {sn:.1f}"

        print(
            f"  PASS {label:25s} z={z:.5f} FWHM_int={fwhm:.0f} km/s "
            f"dBIC_vs_NII=+{dbic:.1f} log(M_BH)={log_mbh_calc:.2f} wings_SN={wing_sns}"
        )

    print("ALL 3 BROAD-LINE LRD AGN VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
