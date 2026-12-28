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
further = load("further_dr4_encounters.csv", "b99b1fa340fb6321cd15acf40a0f21df4c68c9960397c6b65335965b47fc3425")
nine = load("already_public_dr4_encounters.csv", "5bb64af284172cd7ab79d080adad6653ffc3bb56b0ec3573ef072e9c09971865")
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
groups = {"public inside 1 pc": 9, "public at other distances": 5, "not in the lists checked": 7}
for group, n in groups.items():
    check(group, sum(r["group"] == group for r in further), n)
check("further stars, different identifiers", len({r["gaia_dr4_source_id"] for r in further}), 21)
check("nine-star table agrees with the longer one", sum(r["this_work_distance_pc"] == s["distance_pc"] for r in nine for s in further if r["gaia_dr4_source_id"] == s["gaia_dr4_source_id"] and s["group"] == "public inside 1 pc"), 9)
check("further stars also among the 61", len({r["gaia_dr4_source_id"] for r in further} & {r["gaia_dr3_source_id"] for r in stars}), 0)
check("further stars inside 1 pc in the adopted model", sum(float(r["distance_pc"]) < 1 for r in further), 21)
models = ("distance_pc", "distance_mwpotential2014_pc", "distance_irrgang2013_pc", "distance_mcmillan2017_pc")
for r in further:
    values = [float(r[m]) for m in models]
    if abs(min(values) - float(r["smallest_of_four_models_pc"])) > 0.0011 or abs(max(values) - float(r["largest_of_four_models_pc"])) > 0.0011:
        raise SystemExit("FAIL  model range is wrong for " + r["gaia_dr4_source_id"])
    others = [float(r[k]) for k in ("taylor_2026_pc", "exploring_the_universe_pc", "vats_pc", "guillochon_pc") if r[k]]
    if (len(others) == 0) != (r["group"] == "not in the lists checked"):
        raise SystemExit("FAIL  group and published values disagree for " + r["gaia_dr4_source_id"])
new = [r for r in further if r["group"] == "not in the lists checked"]
largest = [float(r["largest_of_four_models_pc"]) for r in new]
check("unlisted stars inside 1 pc in all four models", sum(x < 1 for x in largest), 1)
check("unlisted stars well outside in some model (above 1.5 pc)", sum(x > 1.5 for x in largest), 5)
check("unlisted stars near the line", sum(1 <= x < 1.1 for x in largest), 1)
check("steady red dwarf, distance (pc)", pick(further, "distance_pc", gaia_dr4_source_id="1386025636213681280"), 0.88, 0.005)
check("steady red dwarf, time (Myr)", pick(further, "time_myr", gaia_dr4_source_id="1386025636213681280"), 1.31, 0.005)
check("HD 32816 distance (pc)", pick(further, "distance_pc", gaia_dr4_source_id="3228991219548947328"), 0.25, 0.005)
check("rate within 1 Myr of today (per Myr)", pick(rates, "stars_inside_1pc", quantity="observed within 1 Myr") / 2, 4.0)
check("corrected rate (per Myr)", pick(rates, "rate_per_myr", quantity="corrected for missed stars"), 11.8)

print("Quoted from the full analysis, not recomputed here: orbit integrations in the four Galaxy models, recovery tests, the completeness correction and the crater comparison.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
