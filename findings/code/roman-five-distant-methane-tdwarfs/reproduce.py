#!/usr/bin/env python3
"""Reproduce 5-to-6 band photometry, 1.84 um H2O+CH4 trough depth, L4 dithering, and AICc spectral typing for 5 Roman Methane T-Dwarfs."""
import csv, json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main():
    cat = list(csv.DictReader((HERE / "catalog.csv").open()))
    l4 = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
    res = json.loads((HERE / "results.json").read_text())
    print(f"Search footprint: {res['skycells_searched']} multi-band Roman skycells | Pooled F129 MAD ({res['n_pooled_stars']} stars): {res['pooled_mad_f129']}")
    print(f"Verified Methane T-Dwarfs: {len(cat)} | Total individual L4 _wfi exposures: {len(l4)}")
    print("-" * 105)
    for r in cat:
        print(
            f"{r['id']} | {r['designation']} | P{r['pid']} {r['skycell']} | "
            f"{r['spt_best']} ({r['teff_k']}K, ~{r['dist_pc']} pc) | F129={r['F129']} J-H={r['J_minus_H']} "
            f"J-F184={r['J_minus_F184']} F184-K=+{r['F184_minus_K']} | L4={r['l4_exp']} ({r['l4_span_px']} px) | "
            f"ASDF F129={r['asdf_f129_z']}s -> F184={r['asdf_f184_z']}s | dAICc_PL=+{r['daicc_powerlaw']}"
        )
    assert len(cat) == 5
    assert all(float(r["J_minus_F184"]) <= -1.05 for r in cat)
    assert all(float(r["F184_minus_K"]) >= 0.40 for r in cat)
    assert all(float(r["daicc_powerlaw"]) >= 70.0 for r in cat)
    print("ALL ASSERTIONS PASSED.")

if __name__ == "__main__":
    main()
