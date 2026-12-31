#!/usr/bin/env python3
"""Recompute every number quoted on the page from the CSV files in this folder (standard library only)."""
import csv, math, os

here = os.path.dirname(os.path.abspath(__file__))
load = lambda n: list(csv.DictReader(open(os.path.join(here, n), newline="")))
stars, clouds, spectra = load("catalog.csv"), load("ten_cloud_summary.csv"), load("spectra.csv")
f = lambda r, k: float(r[k]) if r[k] else math.nan
span = lambda k: "%.2f to %.2f" % (min(f(r, k) for r in stars), max(f(r, k) for r in stars))
total = lambda k: sum(int(r[k]) for r in clouds)

print("sightlines searched:", total("n_swept"), "| Gold:", total("n_gold"), "| Silver:", total("n_silver"))
print("Gold after flipping the sign of every spectrum:", total("n_inv_gold"))
print("Gold sightlines with CO ice:", total("n_co_det"), "| with OCN-:", total("n_ocn_det"))
print("stars listed:", len(stars), "| channels per spectrum:", len(spectra) // len(stars))
for k in ("tau_h2o_3p05", "tau_co2_4p27", "tau_co_4p67"):
    print(k, "range", span(k))
worst = max(max(f(r, "scan1_tau_h2o"), f(r, "scan2_tau_h2o")) / min(f(r, "scan1_tau_h2o"), f(r, "scan2_tau_h2o")) for r in stars)
print("largest H2O scan-to-scan ratio: %.2f" % worst)
print("CO significance range (6.15 arcsec images): %s" % span("l2_snr_co"))
print("largest OCN- significance (6.15 arcsec images): %.2f" % max(f(r, "l2_snr_ocn") for r in stars))
print("CO2 single scan or >2x apart:", [r["id"] for r in stars if not r["co2_scans"].startswith("agree")])
print("known young star within 60 arcsec:", [r["id"] for r in stars if f(r, "nearest_young_star_arcsec") < 60])
print("no known young star within 180 arcsec:", [r["id"] for r in stars if not r["nearest_young_star_arcsec"]])
print("known dense core within 31 arcsec:", [r["id"] for r in stars if f(r, "nearest_core_arcsec") < 31])
