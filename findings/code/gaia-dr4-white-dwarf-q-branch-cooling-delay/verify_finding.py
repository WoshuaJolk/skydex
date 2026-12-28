#!/usr/bin/env python3
"""Check the speed step and cooling-delay fits quoted on the page.

    python3 findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/verify_finding.py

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


profile = load("speed_profile.csv", "940e83740ecb067ffc7df63b4185cf00cba8554dfca141a3342bb5a13571560e")
zones = load("speed_zones.csv", "736432edd22827e313761a5ca3dbc79300b87c49addd4f68e1da13183185f4b8")
fits = load("cooling_delay_fits.csv", "031a08a3471353f4e566e0c71a053cade3ec037c82a4f8915bc3a00f30c2f1e4")
above, on = ({k: pick(zones, k, zone=z) for k in ("mean_speed_km_s", "error")} for z in ("above the branch", "on the branch"))
check("speed step (km/s)", on["mean_speed_km_s"] - above["mean_speed_km_s"], 13.8, 0.05)
check("error on the step (km/s)", math.hypot(on["error"], above["error"]), 1.5, 0.01)
check("brightness steps in the profile", len(profile), 14)
first = [r for r in fits if r["run"] == "first, as fixed in advance"]
second = [r for r in fits if r["run"] == "second, with matched faint limit"]
check("first-run versions", len(first), 12)
check("first-run versions with no delay", sum(float(r["delay_sigma"]) == 0 for r in first), 9)
core = [float(r["delay_gyr"]) for r in second if r["variant"] != "oxygen-neon cores"]
check("carbon-oxygen versions with matched limits", len(core), 12)
check("shortest delay (Gyr)", min(core), 7.4, 0.05)
check("longest delay (Gyr)", max(core), 9.0, 0.05)
for name, delay, share in (("standard, 250 pc", 8.2, 8), ("150 pc", 8.8, 20), ("100 pc", 9.0, 47)):
    where = dict(run="second, with matched faint limit", variant=name)
    check(f"{name}: delay (Gyr)", pick(fits, "delay_gyr", **where), delay, 0.05)
    check(f"{name}: delayed share (percent)", 100 * pick(fits, "delayed_fraction", **where), share, 0.5)
check("oxygen-neon delay (Gyr)", pick(fits, "delay_gyr", run="second, with matched faint limit", variant="oxygen-neon cores"), 0)

print("Quoted from the full analysis, not recomputed here: the 6.2 sigma shuffle test, the 3.1 sigma speed-only fit and the model fits themselves.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
