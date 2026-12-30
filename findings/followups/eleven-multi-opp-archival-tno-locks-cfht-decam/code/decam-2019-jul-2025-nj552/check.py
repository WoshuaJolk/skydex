#!/usr/bin/env python3
import json
from pathlib import Path
here = Path(__file__).resolve().parent
m = json.loads((here / "measurements.json").read_text(encoding="utf-8"))
assert m["blind_oc_vs_pr2661_de440s"]["sep_arcsec"] < 0.30
assert m["sigma_a_after_au"] < m["sigma_a_before_au"]
assert m["joint_fit_with_2019_jul_23obs"]["rms_arcsec"] <= m["pr2661_only_fit_22obs"]["rms_arcsec"]
print(f"OK: 2025 NJ552 blind O-C={m['blind_oc_vs_pr2661_de440s']['sep_arcsec']:.4f}\", sigma_a {m['sigma_a_before_au']} -> {m['sigma_a_after_au']} AU")
