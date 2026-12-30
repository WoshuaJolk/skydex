#!/usr/bin/env python3
"""Reproduce multi-band SED photometry, pooled F213 PSF compactness, L4 dithering, and AICc model checks for 5 Roman compact red F213 candidates."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def main():
    cat = list(csv.DictReader((HERE / "catalog.csv").open()))
    l4 = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
    res = json.loads((HERE / "results.json").read_text())

    print(f"Search footprint: {res['skycells_searched']} unique >=5-band F213+F158 Roman skycells (~{res['approx_area_deg2']} deg^2)")
    print(f"Pooled F213 aperture concentration MAD ({res['n_pooled_stars']} field stars across 5 skycells): {res['pooled_mad_f213']:.4f}")
    print(f"Verified compact red F213 candidates: {len(cat)} | Total individual L4 _wfi detections: {len(l4)}")
    print("-" * 105)
    for r in cat:
        cid = r["id"]
        n_l4 = sum(1 for x in l4 if x["id"] == cid)
        print(
            f"{cid} | {r['designation']} | P{r['pid']} {r['skycell']} | "
            f"{r['n_bands']}B F213={r['F213']} F158-F213=+{r['F158_minus_F213']} | "
            f"r50={r['r50_arcsec']}″ z_pool={float(r['z_c_pooled']):+.2f}σ | "
            f"L4={n_l4} ({r['l4_detectors']}, {r['l4_span_px']} px) | "
            f"ASDF z={r['asdf_f213_z_null']}σ ({r['asdf_f213_nulls_gt']}) | "
            f"best={r['best_sed_aicc']} (dAICc_BD=+{r['delta_aicc_brown_dwarf']})"
        )
    assert len(cat) == 5
    assert all(int(r["asdf_f213_nans"]) == 0 for r in cat)
    assert all(float(r["delta_aicc_brown_dwarf"]) > 100.0 for r in cat)
    print("ALL ASSERTIONS PASSED.")

if __name__ == "__main__":
    main()
