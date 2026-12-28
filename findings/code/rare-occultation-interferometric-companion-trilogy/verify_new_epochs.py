#!/usr/bin/env python3
"""Check the later system A measurements quoted on the page.

    python3 findings/code/rare-occultation-interferometric-companion-trilogy/verify_new_epochs.py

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


frames = load("cena_decam_eclipse_frames.csv", "17b47a9882ab3b55c8171cbcbdd843fb87186cbc56c150caec081f5a6cc90ab0")
new = load("cena_new_epochs.csv", "654e74cfbb0053c7ac2b217e159d344d2ba28c8453f7b55dd381d95c1fa92399")
for band, count, median in (("i", 7, 3.81), ("g", 9, 2.52)):
    values = [100 * float(r["flux_over_2025_reference"]) for r in frames if r["band"] == band]
    check(f"{band} frames in eclipse", len(values), count)
    check(f"{band} median, percent of normal", statistics.median(values), median, 0.01)
early = [r for r in new if r["band"] == "i" and r["date_utc"] in ("2016-05-03", "2016-05-14")]
check("May 2016 nights", len(early), 2)
check("May 2016 mean flux, percent of normal", 100 * statistics.mean(float(r["flux_over_baseline"]) for r in early), 79, 0.5)
period, half_light = 1956.8, 61455  # days; MJD of 2027 February 19
for r, days_before in zip(early, (30, 19)):
    check("days before half-light, two cycles later", round(half_light - (float(r["mjd"]) + 2 * period)), days_before)

print("Quoted from the full analysis, not recomputed here: the eclipse fit, the 95% date range and the 2017 March recovery point.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
