#!/usr/bin/env python3
"""Recompute the tidal amplitudes quoted on the page.

    python3 findings/code/two-short-period-white-dwarfs-not-shown-to-be-binaries/verify_finding.py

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


stars = load("observed_amplitudes.csv", "a1a8feae077cbc0091306b013f361c647097ec97ca66409616c4ea5aad684222")
grid = load("tidal_amplitude_grid.csv", "74f84464a5927ddbf585bccc1a4c9978c5c71f600c65c2fec5a96787292eaa72")


def radius(mass):
    """Radius of a cold white dwarf in solar radii (Eggleton formula, quoted by Verbunt & Rappaport 1988)."""
    x = mass / 1.44
    return 0.0114 * math.sqrt(x ** (-2/3) - x ** (2/3)) * (1 + 3.5 * (mass / 0.00057) ** (-2/3) + 0.00057 / mass) ** (-2/3)


def swing(m1, m2, minutes, factor, limb=0.35, gravity=1.0):
    """Edge-on peak-to-peak tidal signal in magnitudes, leading-order term."""
    a = (6.674e-11 * (m1 + m2) * 1.98847e30 * (minutes * 60) ** 2 / (4 * math.pi ** 2)) ** (1/3) / 6.957e8
    e = 0.15 * (15 + limb) * (1 + gravity) / (3 - limb) * (m2 / m1) * (radius(m1) * factor / a) ** 3
    return 2.5 * math.log10((1 + e) / (1 - e))


check("grid rows", len(grid), 270)
check("largest grid difference (mag)", max(abs(float(r["peak_to_peak_mag"]) - swing(*(float(r[k]) for k in ("distorted_star_msun", "companion_msun", "period_min", "radius_factor")))) for r in grid), 0, 1e-6)
for star, period, seen, limit, ratio, typical, swollen in ((stars[0], "26.34563", 0.138, 0.008, 18, 0.0002, 0.061), (stars[1], "22.99973", 0.163, 0.010, 16, 0.0003, 0.080)):
    value = lambda factor, mass=None: max(float(r["peak_to_peak_mag"]) for r in grid if r["period_min"] == period and r["radius_factor"] == factor and (mass is None or r["distorted_star_msun"] == mass))
    name, amplitude = star["object"], float(star["peak_to_peak_mag"])
    check(f"{name}: observed swing (mag)", amplitude, seen)
    check(f"{name}: largest cold tidal signal (mag)", value("1"), limit, 0.0005)
    check(f"{name}: ratio", amplitude / value("1"), ratio, 0.5)
    check(f"{name}: 0.6 solar-mass pair (mag)", swing(0.6, 0.6, float(period), 1), typical, 0.00005)
    check(f"{name}: swollen to twice the radius (mag)", value("2"), swollen, 0.001)
check("95% upper limit for zero found (per cubic kpc)", -math.log(0.05) / (0.344 * 0.90), 9.7, 0.05)

print("Quoted from the full analysis, not recomputed here: periods and amplitudes from the photometry, distances, and the search volume of 0.344 cubic kpc at 90% completeness.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
