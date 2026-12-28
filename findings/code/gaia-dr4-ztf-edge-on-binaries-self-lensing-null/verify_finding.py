#!/usr/bin/env python3
"""Recompute the counts and upper limits quoted on the page.

    python3 findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/verify_finding.py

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


counts = load("survey_counts.csv", "9801ea22e4c04aa1ef8077fa4a943aba8f26028dd7848130881e328b0ecd20df")
tests = load("test_results.csv", "f811cef3fe02081b521cd791fcf6353b739debc2719a66a0aa85b22b72f994f5")
known = load("known_binaries.csv", "7c3ef0b302b7d0729ce3151ac7276e7fd8853f42d2bf1d795aacc3cc1a583c81")
cells = load("random_time_recovery.csv", "8fb1a5e160d91d01491e636e19fb12af00e8f1228686971abdf28a56a4984130")
covered = load("covered_binaries_by_period.csv", "004d4c4abef9082792f7d77b589717d7fb41433de86bd7128a7a637125864582")
sizes = load("predicted_flash_sizes.csv", "773b24e3f04a9801e590b50ea53d7252d080eb1e08d9a4460573b98e9f7b0dac")
errors = load("flash_time_errors.csv", "614e8efc7d15cc815b33ba422207f8d00857053fc3b99ef7e4865fc90dc5bd72")
limits = load("upper_limits.csv", "f6b835387df61f96c7d7cb5e23ccf7a1bfcc41eff8cc6bffb5f261eea03e7616")
rejected = load("rejected_triggers.csv", "d5ca580d229d418637e23825e01e8cf0800285236edfc30bdf7cf97b485860ea")


def ceiling(number):
    """Exact two-sided 95% upper limit, in percent, when none is seen among `number` binaries."""
    return 100 * (1 - 0.025 ** (1 / number))


for quantity, n in (("searched", 8441), ("with ZTF data", 4152), ("with Gaia epoch photometry", 8441), ("with TESS data", 66),
                    ("observed at two or more predicted flash times", 1665), ("of those, lined up well enough to flash", 473),
                    ("passed the detection rules", 2), ("confirmed after inspection", 0)):
    check(quantity, pick(counts, "binaries", quantity=quantity), n)
check("in Gaia's black hole table", pick(counts, "in_gaia_black_hole_table", quantity="searched"), 38)
check("rejected cases", len(rejected), 2)
check("known binaries found", sum(r["found"] == "yes" for r in known), 6)
found, tried = (pick(tests, k, test="simulated flashes found") for k in ("passed", "tried"))
check("simulated bright flashes found (percent)", 100 * found / tried, 97.7, 0.05)
check("false alarms", pick(tests, "passed", test="false alarms in signal-free data"), 0)
check("simulated 10 mmag flashes found", sum(int(r["found"]) for r in cells if r["flash_mmag"] == "10"), 0)
rate = {(r["flash_mmag"], r["period_from_days"]): int(r["found"]) / int(r["seen_in_two_cycles"]) for r in cells}
for group, n, bright, random_time in (("all", 1665, 0.227, 0.79), ("companion of 3 or more solar masses", 57, 6.42, 19.6), ("Gaia black hole table", 18, 18.97, 37.1)):
    rows = [r for r in covered if r["group"] == group]
    check(f"{group}: binaries", sum(int(r["with_ztf"]) + int(r["without_ztf"]) for r in rows), n)
    check(f"{group}: limit, bright flash at the predicted time (percent)", ceiling(n) / (found / tried), bright, 0.005)
    # Periods under 50 days were not simulated; they get the 50 to 200 day value.
    number = sum(rate["100", "50" if r["period_from_days"] == "0" else r["period_from_days"]] * (int(r["with_ztf"]) + 0.65 * int(r["without_ztf"])) for r in rows)
    check(f"{group}: limit, 100 mmag flash at a random time (percent)", ceiling(number), random_time, 0.05)
    check(f"{group}: table value agrees", pick(limits, "limit_percent", group=group, assumption="100 mmag flash at a random time"), ceiling(number), 0.01)
check("binaries with an expected flash size", sum(int(r["binaries"]) for r in sizes), 1665)
check("lined up well enough", sum(int(r["lined_up_well_enough"]) for r in sizes), 473)
check("lined up well enough, 10 mmag or more", sum(int(r["lined_up_well_enough"]) for r in sizes if float(r["from_mmag"]) >= 10), 0)
check("flash time error above two days", sum(int(r["binaries"]) for r in errors if float(r["error_from_days"]) >= 2), 1601)

print("Quoted from the full analysis, not recomputed here: the light-curve search, the orbit errors, the largest (5.1 mmag) and typical (0.02 mmag) expected flash.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
