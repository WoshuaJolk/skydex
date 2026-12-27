"""Run the frozen metadata checks in plate-audit-protocol.md."""

import csv
import math
import os
import random
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import median


DATA = Path(os.environ.get("PLATE_AUDIT_DATA_DIR", Path(__file__).parent / "plate-audit-data"))
JD_EPOCH = 2440587.5
UNIX_EPOCH = datetime(1970, 1, 1)
SECONDS_PER_DAY = 86400
JD_NOTE = re.compile(r"\bJ\.?\s*D\.?\s*[:=]?\s*(2\d{6}(?:[.,]\d+)?)", re.I)
NON_SKY = re.compile(r"\b(sun|solar|soleil|sonne|moon|lunar|bias|flat|dark|calibration)\b", re.I)


def read_rows(name):
    with (DATA / f"{name}.csv").open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def julian_date(timestamp):
    return JD_EPOCH + (timestamp - UNIX_EPOCH).total_seconds() / SECONDS_PER_DAY


def altitude(ra, dec, jd, lat, lon):
    days = jd - 2451545.0
    centuries = days / 36525
    greenwich = (
        280.46061837 + 360.98564736629 * days
        + 0.000387933 * centuries**2 - centuries**3 / 38710000
    )
    hour_angle = math.radians((greenwich + lon - ra) % 360)
    lat, dec = map(math.radians, (lat, dec))
    sine = math.sin(lat) * math.sin(dec) + math.cos(lat) * math.cos(dec) * math.cos(hour_angle)
    return math.degrees(math.asin(max(-1, min(1, sine))))


def sun_altitude(jd, lat, lon):
    days = jd - 2451545
    anomaly = math.radians((357.529 + 0.98560028 * days) % 360)
    longitude = math.radians(
        (280.459 + 0.98564736 * days + 1.915 * math.sin(anomaly)
         + 0.020 * math.sin(2 * anomaly)) % 360
    )
    obliquity = math.radians(23.439 - 0.00000036 * days)
    ra = math.degrees(math.atan2(math.cos(obliquity) * math.sin(longitude), math.cos(longitude)))
    dec = math.degrees(math.asin(math.sin(obliquity) * math.sin(longitude)))
    return altitude(ra, dec, jd, lat, lon)


def parse_calendar(value, parser, field, checks, coverage):
    if value:
        try:
            parsed = parser(value)
        except ValueError:
            checks.append(f"invalid_{field}")
        else:
            coverage[field] += 1
            return parsed
    return None


def screen(row, coverage, solutions=()):
    checks = []
    original = {
        field: parse_calendar(row[field], date.fromisoformat, field, checks, coverage)
        for field in ("date_orig", "date_orig_start")
    }
    times = {
        phase: parse_calendar(row[f"ut_{phase}"], datetime.fromisoformat, f"ut_{phase}",
                              checks, coverage)
        for phase in ("start", "mid", "end")
    }
    start, mid, end = (times[phase] for phase in ("start", "mid", "end"))
    plate_day, exposure_day = original.values()
    if plate_day and exposure_day:
        coverage["date_pair"] += 1
        if abs((plate_day - exposure_day).days) > 1:
            checks.append("exposure_date_differs_from_plate")
    if exposure_day and start:
        coverage["ut_date_pair"] += 1
        if abs((start.date() - exposure_day).days) > 1:
            checks.append("ut_date_differs_from_original")
    for phase, timestamp in times.items():
        if timestamp and row[f"jd_{phase}"] and row["time_orig_start"]:
            coverage[f"jd_{phase}_pair"] += 1
            if abs(julian_date(timestamp) - float(row[f"jd_{phase}"])) * SECONDS_PER_DAY > 2:
                checks.append(f"ut_jd_{phase}_disagreement")

    duration = float(row["exptime"]) if row["exptime"] else 0
    if start and end and duration > 0 and row["num_sub"] == "1":
        coverage["duration"] += 1
        if abs((end - start).total_seconds() - duration) > max(120, 0.1 * duration):
            checks.append("logged_duration_disagreement")

    alts = ("", "")
    epoch = mid or start
    coordinates = solutions
    if row["ra_icrs"] and row["dec_icrs"]:
        coordinates = [(float(row["ra_icrs"]), float(row["dec_icrs"]))]
    if (epoch and row["time_orig_start"] and coordinates and row["site_latitude"]
            and row["site_longitude"] and not NON_SKY.search(row["object_name"])):
        phase = "mid" if mid else "start_only"
        coverage[f"geometry_{phase}"] += 1
        jd = julian_date(epoch)
        lat, lon = (float(row[field]) for field in ("site_latitude", "site_longitude"))
        sun = sun_altitude(jd, lat, lon)
        pointing = max(altitude(ra, dec, jd, lat, lon) for ra, dec in coordinates)
        alts = (round(sun, 2), round(pointing, 2))
        if sun > 5:
            checks.append(f"daylight_{phase}")
        if pointing < -5:
            checks.append(f"pointing_below_horizon_{phase}")

    note_jds = [float(value.replace(",", ".")) for value in JD_NOTE.findall(row["notes"])]
    if note_jds and start and end:
        coverage["jd_note"] += 1
        low = julian_date(start) - 15 / 1440
        high = julian_date(end) + 15 / 1440
        if all(not low <= jd <= high for jd in note_jds):
            checks.append("note_jd_outside_exposure")
    return checks, alts, note_jds


def clock_benchmark():
    logged = {row["plate_id"]: row for row in read_rows("dr4_logged_times")}
    matches = []
    observed_offsets = []
    for clock in read_rows("tautenburg_401_plate_clocks"):
        row = logged[clock["plate_id"]]
        archive_start = datetime.fromisoformat(row["ut_start"])
        original_clock = row["time_orig_start"].removeprefix("UT ").strip()
        matches.append(archive_start.time() == datetime.fromisoformat(
            f"2000-01-01 {original_clock}"
        ).time())
        observed_offsets.append(float(clock["dt_h"]))
    before = median(abs(offset) * 60 for offset in observed_offsets)
    after = median(abs(offset + 1) * 60 for offset in observed_offsets)
    print(f"Tautenburg benchmark: {sum(matches)}/{len(matches)} identical clock and UT start; "
          f"asteroid median true UT minus DR4 = {median(observed_offsets):+.3f} h; "
          f"median absolute residual {before:.2f} -> {after:.2f} min after -1 h")


def main():
    rows = read_rows("tartu_exposures")
    counts, = read_rows("tartu_counts")
    ids = {row["plate_id"] for row in rows}
    if (len(rows) != int(counts["exposures"]) or len(ids) != int(counts["plates"])
            or len({row["exposure_id"] for row in rows}) != len(rows)):
        raise RuntimeError("Harvest does not match archive counts or has duplicate exposures")

    prior = {row["plate_id"]: row for row in read_rows("clocks_applause")
             if row["archive_id"] == "301"}
    solutions = defaultdict(list)
    for row in read_rows("tartu_solutions"):
        if row["ra_icrs"] and row["dec_icrs"]:
            solutions[row["plate_id"]].append((float(row["ra_icrs"]), float(row["dec_icrs"])))
    starts = defaultdict(set)
    for row in rows:
        if row["ut_start"]:
            starts[row["ut_start"]].add(row["plate_id"])
    repeated = {stamp for stamp, plates in starts.items() if len(plates) >= 3}
    coverage = Counter()
    totals = Counter()
    hits = []
    clean = []
    for row in rows:
        if not row["time_orig_start"]:
            coverage["date_only_placeholders"] += 1
        checks, (sun, pointing), note_jds = screen(row, coverage, solutions.get(row["plate_id"], ()))
        if row["ut_start"] in repeated:
            checks.append("repeated_ut_start")
        totals.update(checks)
        if not checks:
            clean.append(row)
            continue
        prior_row = prior.get(row["plate_id"], {})
        hits.append([
            row["plate_id"], row["plate_num"], row["exposure_id"], row["object_name"],
            row["date_orig"], row["ut_start"], row["ut_mid"], row["ut_end"], sun,
            pointing, "|".join(checks), "|".join(map(str, note_jds)),
            prior_row.get("quality", ""), prior_row.get("dt_hours", ""),
        ])
    with (DATA / "tartu_flags.csv").open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream).writerows([
            ["plate_id", "plate_num", "exposure_id", "object_name", "plate_date",
             "ut_start", "ut_mid", "ut_end", "sun_alt_deg", "pointing_alt_deg",
             "flags", "note_jds", "prior_asteroid_quality", "prior_asteroid_offset_h"],
            *hits,
        ])

    print(f"Tartu: {len(rows)} exposures, {len(ids)} plates, "
          f"{len(read_rows('tartu_logpages'))} linked logpage rows")
    print(f"Coverage: {dict(sorted(coverage.items()))}")
    print(f"Flags: {dict(sorted(totals.items()))}; {len(hits)} exposures on "
          f"{len({hit[0] for hit in hits})} plates; {len(repeated)} repeated starts")
    long_exposures = [row for row in rows if float(row["exptime"] or 0) >= 6 * 3600]
    print(f"At least six hours in the catalog: {len(long_exposures)} exposures")
    eligible = [row for row in clean if row["ut_start"] and row["jd_start"]
                and row["time_orig_start"]]
    sample = random.Random(301).sample(eligible, k=32)
    recovered = 0
    for row in sample:
        updated = dict(row)
        updated["ut_start"] = (
            datetime.fromisoformat(row["ut_start"]) + timedelta(days=7)
        ).isoformat(" ")
        checks, _, _ = screen(updated, Counter())
        recovered += ("ut_date_differs_from_original" in checks
                      and "ut_jd_start_disagreement" in checks)
    if recovered != len(sample):
        raise RuntimeError("Injected UT start offsets did not all pass both date checks")
    print(f"Injection control: {recovered}/{len(sample)} seven-day UT-start offsets recovered "
          "by both date checks; controls selected from zero-flag rows")
    print(f"Prior asteroid audit: {len(prior)} Tartu plates tried, "
          f"{sum(bool(row['quality']) for row in prior.values())} with a clock")
    clock_benchmark()


if __name__ == "__main__":
    main()
