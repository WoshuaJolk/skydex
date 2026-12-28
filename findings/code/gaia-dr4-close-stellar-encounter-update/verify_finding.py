#!/usr/bin/env python3
"""Check the encounter counts and distances quoted on the page.

    python3 findings/code/gaia-dr4-close-stellar-encounter-update/verify_finding.py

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


stars = load("published_encounters_dr4_update.csv", "db7eb6cfe63713adbed6e017cf5400802b79d0aaf3232a088ab2707619c8e60b")
public = load("already_public_dr4_encounters.csv", "5bb64af284172cd7ab79d080adad6653ffc3bb56b0ec3573ef072e9c09971865")
rates = load("encounter_rates.csv", "f99a4c40474c1566b51acf16a8758c13f86cccb8682fed770e85d46c08cb0a0b")
check("published encounters", len(stars), 61)
for result, n in (("clean, inside 1 pc", 17), ("clean, outside 1 pc", 14), ("excluded by quality checks", 9),
                  ("no usable DR4 distance or beyond 4 pc", 14), ("identifier not in DR4", 7)):
    check(result, sum(r["dr4_result"] == result for r in stars), n)
clean = [r for r in stars if r["dr4_result"].startswith("clean")]
for r in clean:
    if (float(r["dr4_distance_pc"]) < 1) != (r["dr4_result"] == "clean, inside 1 pc"):
        raise SystemExit("FAIL  distance and result disagree for row " + r["row"])
check("clean stars now closer", sum(float(r["dr4_distance_pc"]) < float(r["dr3_distance_pc"]) for r in clean), 12)
check("clean stars now farther", sum(float(r["dr4_distance_pc"]) > float(r["dr3_distance_pc"]) for r in clean), 19)
check("Gliese 710 distance (pc)", pick(stars, "dr4_distance_pc", row="1"), 0.053, 0.0005)
check("Gliese 710 change (percent closer)", 100 * (1 - pick(stars, "dr4_distance_pc", row="1") / pick(stars, "dr3_distance_pc", row="1")), 17, 0.6)
check("HD 7977 distance with a DR3 velocity (pc)", pick(stars, "dr4_distance_pc", row="2"), 0.61, 0.005)
check("further stars already public", len(public), 9)
check("rate within 1 Myr of today (per Myr)", pick(rates, "stars_inside_1pc", quantity="observed within 1 Myr") / 2, 4.0)
check("corrected rate (per Myr)", pick(rates, "rate_per_myr", quantity="corrected for missed stars"), 11.8)

print("Quoted from the full analysis, not recomputed here: orbit integrations, recovery tests, the completeness correction and the crater comparison.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
