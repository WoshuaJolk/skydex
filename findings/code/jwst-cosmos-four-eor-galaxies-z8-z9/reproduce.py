#!/usr/bin/env python3
"""Offline pure-stdlib verification of the four COSMOS z = 8.26 - 9.09 Epoch-of-Reionization galaxies."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "catalog.csv").open(newline="", encoding="utf-8") as fp:
        cat = list(csv.DictReader(fp))
    with (HERE / "rest_oiii_spectra.csv").open(newline="", encoding="utf-8") as fp:
        spec = list(csv.DictReader(fp))
    with (HERE / "results.json").open(encoding="utf-8") as fp:
        res = json.load(fp)

    assert len(cat) == 4 and len(res) == 4, f"Expected 4 galaxies, got {len(cat)}"
    by_obj = {}
    for row in spec:
        by_obj.setdefault(row["object"], []).append(row)
    assert len(by_obj) == 4, f"Expected 4 spectrum series, got {len(by_obj)}"

    print("=== Reproducing Rest-Frame [O III] 4959,5007 + Hbeta Detections & Doublet Ratios ===")
    for c in cat:
        label = c["label"]
        z = float(c["z"])
        f5007 = float(c["f5007"])
        f4959 = float(c["f4959"])
        ratio_calc = f5007 / f4959
        assert 2.4 <= ratio_calc <= 3.7, f"[OIII] 5007/4959 ratio out of atomic bounds for {label}: {ratio_calc:.2f}"
        assert z >= 8.25, f"Redshift below EoR target range: {z}"

        key = [k for k in by_obj if k.startswith(label)][0]
        rows = by_obj[key]
        win_sn = {}
        sig = 9.0 if "PRISM" in key else 2.0
        for lname, l0 in [("OIII5008", 5008.24), ("OIII4960", 4960.30), ("Hbeta", 4862.68)]:
            num = 0.0
            den = 0.0
            for r in rows:
                wr = float(r["rest_wave_A"])
                if abs(wr - l0) <= 3.5 * sig:
                    fl = float(r["flux_sub_uJy"])
                    er = float(r["err_uJy"])
                    g = math.exp(-0.5 * ((wr - l0) / sig) ** 2)
                    iv = 1.0 / (er * er)
                    num += fl * g * iv
                    den += g * g * iv
            win_sn[lname] = round(num / math.sqrt(den), 1) if den > 0 else 0.0
        assert win_sn["OIII5008"] >= 8.0, f"[OIII] 5008 S/N too low for {label}: {win_sn}"
        assert win_sn["OIII4960"] >= 3.5, f"[OIII] 4960 S/N too low for {label}: {win_sn}"
        assert win_sn["Hbeta"] >= 2.8, f"Hbeta S/N too low for {label}: {win_sn}"
        print(f"  PASS {label:20s} z={z:.5f} ratio(5007/4959)={ratio_calc:.2f} (theory 2.98) matched_LSF_SN={win_sn}")

    print("ALL 4 COSMOS z = 8.26 - 9.09 EoR GALAXY CHECKS PASSED.")


if __name__ == "__main__":
    main()
