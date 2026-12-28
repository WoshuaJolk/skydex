#!/usr/bin/env python3
"""Check the dark-energy fit changes and DESI distances quoted on the page.

    python3 findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/verify_finding.py

Standard library only, no network. Exit status 0 only if every check passes.
"""
import csv
import hashlib
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
OK = []


def check(label, value, expected, tolerance=0.0):
    good = abs(value - expected) <= tolerance + 1e-12
    OK.append(good)
    print(f"{'PASS' if good else 'FAIL'}  {label}: {value:.6g} (quoted {expected:g})")


def load(name, digest):
    data = (HERE / name).read_bytes()
    good = hashlib.sha256(data).hexdigest() == digest
    OK.append(good)
    print(f"{'PASS' if good else 'FAIL'}  {name} matches the released file")
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def pick(rows, column, **where):
    found = [r for r in rows if all(r[k] == v for k, v in where.items())]
    if len(found) != 1:
        raise SystemExit(f"FAIL  expected one row for {where}, found {len(found)}")
    return float(found[0][column])


sn = load("supernova_fits.csv", "7e9cf17ae4e86492966c1323f4b84bd453d4276d66557f0100a32c1e041426a0")
overlap = load("overlap_offsets.csv", "704cbf4a9a09d6644630794bf1f64a2dd60b5aee8d17a26a8ac34eff148e9616")
bao = load("desi_dr1_bao_distances.csv", "20c4521ce884d66508c305bc06e3b3958d4d26b9fa33a32087be453e4c468372")
tests = load("bao_dark_energy_tests.csv", "f989e969b705bbfeae765998707f0d0d8ce7d6e753c0dc7148bc4f6dfa3b5809")
for name, plain, offset, high in (("DES-Y5", 15.40, 3.47, 2.97), ("DES-Dovekie", 9.56, 3.27, 2.69), ("Pantheon+", 6.38, 4.43, 4.75), ("Union3", 11.78, 12.11, 6.65)):
    for treatment, quoted in (("published distances", plain), ("free offset below z 0.1", offset), ("only z above 0.1", high)):
        got = pick(sn, "chi2_constant", compilation=name, treatment=treatment) - pick(sn, "chi2_evolving", compilation=name, treatment=treatment)
        check(f"{name}, {treatment}: improvement", got, quoted, 0.0065)
plain, offset = (pick(sn, "improvement", compilation="DES-Y5", treatment=t) for t in ("published distances", "free offset below z 0.1"))
check("DES-Y5 share removed (percent)", 100 * (1 - offset / plain), 77.5, 0.05)
low, high = (pick(overlap, "mean_mag", comparison="DES-Y5 minus Pantheon+", redshift=z) for z in ("below 0.1", "above 0.1"))
check("overlap difference, low minus high (mag)", low - high, 0.037, 0.0005)
check("DESI objects", sum({r["sample"]: int(r["objects"]) for r in bao}.values()), 5727573)
worst = max(abs(float(r["this_work"]) - float(r["published"])) / math.hypot(float(r["error"]), float(r["published_error"])) for r in bao)
check("DESI distances within one combined error (1 = yes)", worst < 1, 1)
normal = statistics.NormalDist()
for r in tests:
    sigma = normal.inv_cdf(1 - math.exp(-float(r["improvement"]) / 2) / 2)
    check(f"{r['bao_input']}, {r['supernovae']}: sigma", sigma, float(r["significance_sigma"]), 0.006)

print("Quoted from the full analysis, not recomputed here: the likelihood fits, the DESI pair counts, the control tests and the north-south difference.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
