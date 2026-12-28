#!/usr/bin/env python3
"""Check the binary rates, odds ratios and valley depths quoted on the page.

    python3 findings/code/gaia-dr4-exoplanet-hosts-binary-check/verify_finding.py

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


depth = load("valley_depth.csv", "5ee9ea68a81e7455930541dd08bdbb3c875f0f208cace90b8e9ac658a65fff50")
counts = load("desert_binary_counts.csv", "0d8244fac629ee570c7637c749e2c53df05b6943cbc89a6eb66c44a344fa4337")
slopes = load("valley_slopes.csv", "ff903e06889fd112d8c8f7246a35d4a0d646b0480a02188218e328c4a922194b")


def fisher(a, n1, b, n2):
    """Two-sided Fisher exact test for a of n1 against b of n2."""
    total = a + b
    weight = [math.comb(n1, k) * math.comb(n2, total - k) if 0 <= total - k <= n2 else 0 for k in range(min(n1, total) + 1)]
    return sum(w for w in weight if w <= weight[a]) / sum(weight)


for planets, rule, p1, p2, odds, p in (
        ("candidates and confirmed", "fixed in advance", 64.2, 53.9, 1.53, 3.6e-4),
        ("unconfirmed candidates", "recalibrated on DR4", 53.4, 28.7, 2.85, 9.2e-13),
        ("confirmed planets", "recalibrated on DR4", 24.0, 24.3, 0.99, 1.0),
        ("unconfirmed candidates", "RUWE above 1.2", 20.7, 5.1, None, None),
        ("unconfirmed candidates", "DR4 orbit or acceleration solution", 26.4, 12.9, None, None),
        ("unconfirmed candidates", "bright companion inside 4 arcsec", 30.5, 13.1, None, None)):
    a, n1, b, n2 = (int(pick(counts, c, planets=planets, binary_filter=rule, region=g))
                    for g in ("desert", "comparison") for c in ("n_flagged", "n_planets"))
    check(f"{planets}, {rule}: desert (percent)", 100 * a / n1, p1, 0.06)
    check(f"{planets}, {rule}: wider orbits (percent)", 100 * b / n2, p2, 0.06)
    if odds:
        check("  odds ratio", a * (n2 - b) / (b * (n1 - a)), odds, 0.01)
        check("  Fisher p", fisher(a, n1, b, n2), p, 0.03 * p)
for sample, rule, percent, p in (("Kepler", "recalibrated on DR4", 17, 0.012), ("Kepler", "fixed in advance", 9, 0.192),
                                 ("Combined", "recalibrated on DR4", 7, 0.06), ("Combined", "fixed in advance", 2, 0.434)):
    before, after = (pick(depth, c, sample=sample, binary_filter=rule) for c in ("depth_before", "depth_after"))
    check(f"{sample}, {rule}: valley deeper by (percent)", 100 * (after / before - 1), percent, 0.5)
    check("  random-removal p", pick(depth, "p_random_removal", sample=sample, binary_filter=rule), p)
check("period slope", pick(slopes, "slope", filter="recalibrated on DR4", estimator="two-component mixture", parameter="period"), -0.097, 0.0005)
check("period slope, fixed filter", pick(slopes, "slope", filter="fixed in advance", estimator="two-component mixture", parameter="period"), -0.078, 0.0005)
check("stellar-mass slope", pick(slopes, "slope", filter="recalibrated on DR4", estimator="two-component mixture", parameter="stellar mass"), 0.155, 0.0005)

print("Quoted from the full analysis, not recomputed here: the star matching, slope fits, random-removal tests and the rates inside and outside the valley.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
