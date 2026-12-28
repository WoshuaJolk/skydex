"""Compare STScI POSS-I blue timestamps with the Palomar exposure catalogue."""

import argparse
import csv
import hashlib
import math
import random
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
SOURCES = {
    "dss-plate-list.txt": "https://gsss.stsci.edu/skysurveys/SurveyPlateList.txt",
    "nposs.dat": "https://vizier.cfa.harvard.edu/ftp/cats/VI/25/nposs.dat",
    "hill-red-date-corrections.csv": (
        "https://raw.githubusercontent.com/donalhill/poss-transients/main/"
        "data/plate_date_corrections.csv"
    ),
}
POINTING_LIMIT = 1.2
MINIMUM_MARGIN = 0.4
CLOCK_TOLERANCE = 120
J2000 = datetime(2000, 1, 1, 12)
LOG_CHECKS = {
    "O115": ("1950-05-16", "Caltech log vol. 1, PDF p. 62; blue plate observing night"),
    "O263": ("1951-07-05", "Caltech log vol. 1, PDF p. 153; blue plate observing night"),
    "O289": ("1951-07-14", "Caltech log vol. 1, PDF p. 155; blue plate observing night"),
    "O567": ("1952-08-22", "Caltech log vol. 1, PDF p. 234; plate label and north pole"),
    "O570": ("1952-08-23", "Caltech log vol. 1, PDF p. 234; plate label and north pole"),
    "O596": ("1952-09-16", "Caltech log vol. 1, PDF p. 241; blue plate observing night"),
    "O846": ("1953-10-08", "Caltech log vol. 2, PDF p. 21; blue plate observing night"),
    "O866": ("1953-10-14", "Caltech log vol. 2, PDF p. 22; blue plate observing night"),
    "O894": ("1953-11-12", "Caltech log vol. 2, PDF p. 28; blue plate observing night"),
    "O1011": ("1954-03-27", "Caltech log vol. 2, PDF p. 57; catalogue date contradicted"),
    "O1079": ("1954-06-01", "Caltech log vol. 2, PDF p. 69; blue plate observing night"),
    "O1151": ("1954-07-29", "Caltech log vol. 2, PDF p. 80; blue plate observing night"),
    "O1199": ("1954-09-05", "Caltech log vol. 2, PDF p. 88; blue plate observing night"),
    "O1368": ("1955-03-25", "Caltech log vol. 2, PDF p. 125; blue plate observing night"),
    "O1425": ("1955-05-17", "Caltech log vol. 2, PDF p. 136; catalogue month contradicted"),
    "O1595": ("1956-04-09", "Caltech log vol. 2, PDF p. 165; blue plate observing night"),
    "O933": ("1954-01-01", "Caltech log vol. 2, PDF p. 40; blue plate observing night"),
    "O934": ("1954-01-01", "Caltech log vol. 2, PDF p. 40; blue plate observing night"),
    "O935": ("1954-01-01", "Caltech log vol. 2, PDF p. 40; blue plate observing night"),
    "O947": ("1954-01-04", "Caltech log vol. 2, PDF p. 41; blue plate observing night"),
    "1607": ("1956-05-11", "Caltech log vol. 2, PDF p. 167; repeat pointing, O-1607"),
}
POLAR_PLATES = {"O570": "570", "O567": "567"}
ROW = re.compile(
    r"^(?P<id>\S+).*?\s+(?P<label>\S+)\s+POSSI-O\s+(?P<region>\S+)"
    r"\s+(?P<ra>-?[\d.]+)\s+(?P<dec>-?[\d.]+).*?"
    r"\s+(?P<date>\d{4}-\d\d-\d\d)T(?P<hour>\d\d):(?P<minute>\d\d)"
)


def direction(ra, dec):
    return math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)


def catalogue_rows(lines):
    for line in lines:
        mlp = int(line[5:9])
        if mlp > 937 or not line[97:102].strip():
            continue
        evening = datetime.strptime(line[72:83], "%Y %b %d")
        hour, minute = int(line[97:99]), int(line[100:102])
        local_date = evening + timedelta(days=hour < 12)
        utc = local_date + timedelta(hours=hour + 8, minutes=minute)
        yield (
            mlp,
            line[:4].strip(),
            float(line[9:20]),
            float(line[20:31]),
            utc,
            line[119:124].strip(),
        )


def match(point, catalogue):
    ranked = sorted(
        (
            math.dist(point, direction(ra, dec)),
            mlp,
            original_id,
            ra,
            dec,
            utc,
            exposures,
        )
        for mlp, original_id, ra, dec, utc, exposures in catalogue
    )
    nearest = ranked[0]
    separation, next_separation = [
        math.degrees(2 * math.asin(row[0] / 2)) for row in ranked[:2]
    ]
    if separation <= POINTING_LIMIT and next_separation - separation >= MINIMUM_MARGIN:
        return nearest, separation
    return None


def hour_angle_error_minutes(utc, ra, archive_hour_angle):
    # IAU 1982 sidereal angle near the plate epoch. Catalogue B1950 RA is
    # close enough for a coarse clock check away from the pole.
    days = (utc - J2000).total_seconds() / 86400
    centuries = days / 36525
    gmst = 280.46061837 + 360.98564736629 * days + 0.000387933 * centuries**2
    predicted = (gmst - 116.863 - math.degrees(ra)) / 15
    return 60 * ((predicted - archive_hour_angle + 12) % 24 - 12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "poss1_blue_audit.csv")
    parser.add_argument("--fetch", action="store_true", help="Download missing public inputs")
    args = parser.parse_args()
    if args.fetch:
        args.input_dir.mkdir(parents=True, exist_ok=True)
    for name, source in SOURCES.items():
        path = args.input_dir / name
        if args.fetch and not path.exists():
            with urlopen(source, timeout=45) as response:
                path.write_bytes(response.read())
        print(f"{path.name} SHA-256 {hashlib.sha256(path.read_bytes()).hexdigest()}")

    archive_path = args.input_dir / "dss-plate-list.txt"
    catalogue_path = args.input_dir / "nposs.dat"
    catalogue = list(catalogue_rows(catalogue_path.read_text().splitlines()))
    polar_catalogue = {row[1]: row for row in catalogue if math.degrees(row[3]) > 89.9}
    red_path = args.input_dir / "hill-red-date-corrections.csv"
    with red_path.open(encoding="utf-8", newline="") as file:
        red_dates = {row["plate"]: row for row in csv.DictReader(file)}
    archive = [
        line for line in archive_path.read_text(encoding="utf-16").splitlines()
        if " POSSI-O " in line
    ]
    counts = Counter()
    rows = []
    for line in archive:
        plate = ROW.match(line)
        if plate is None:
            counts["unparsed STScI rows"] += 1
            continue
        ra, dec = math.radians(float(plate["ra"])), math.radians(float(plate["dec"]))
        result = match(direction(ra, dec), catalogue)
        # Antipodal positions preserve the angular spacing while destroying
        # the identity of the plate. Require the historical ID as well.
        displaced = match(direction(ra + math.pi, -dec), catalogue)
        label = plate["label"].removeprefix("O")
        counts["antipodal positional matches"] += displaced is not None
        if displaced and label == displaced[0][2]:
            counts["antipodal matches with same label"] += 1
        if result:
            (_, mlp, original_id, log_ra, _, utc, exposures), separation = result
            match_basis = "unique pointing"
        elif plate["label"] in POLAR_PLATES and math.degrees(dec) > 89.5:
            mlp, original_id, log_ra, _, utc, exposures = polar_catalogue[
                POLAR_PLATES[plate["label"]]
            ]
            separation = 90 - math.degrees(dec)
            match_basis = "polar plate label"
        else:
            counts["unmatched pointings"] += 1
            print(f"Unmatched STScI row {plate['id']} {plate['label']} {plate['region']}")
            continue
        counts[match_basis] += 1
        same_id = label == original_id
        counts["same label" if same_id else "different label"] += 1
        midnight = datetime.fromisoformat(plate["date"])
        hour = int(plate["hour"])
        minute = int(plate["minute"])
        decimal_clock = midnight + timedelta(hours=hour, seconds=36 * minute)
        literal_clock = midnight + timedelta(hours=hour, minutes=minute) if minute < 60 else None
        shift = (utc.date() - midnight.date()).days
        decimal_error = (utc - decimal_clock - timedelta(days=shift)).total_seconds()
        literal_error = (
            (utc - literal_clock - timedelta(days=shift)).total_seconds()
            if literal_clock else None
        )
        archive_hour_angle = float(line.split()[-3])
        red = red_dates.get(plate["region"].replace("XO", "XE", 1), {})
        red_date = red.get("corrected_date", "")
        status = "catalogue comparison"
        if abs(decimal_error) > CLOCK_TOLERANCE:
            status = "catalogue and decoded archive clocks differ by more than two minutes"
        log_date, log_evidence = LOG_CHECKS.get(plate["label"], ("", ""))
        if red_date and red_date != utc.date().isoformat():
            status = "paired red date disagrees with blue catalogue"
        if log_date:
            status = (
                "blue date supported by original observing log"
                if log_date == utc.date().isoformat()
                else "catalogue match or date contradicted by original observing log"
            )
        counts[f"day offset {shift:+d}"] += 1
        counts["decimal clock within two minutes"] += abs(decimal_error) <= CLOCK_TOLERANCE
        if literal_error is not None:
            counts["literal clock within two minutes"] += abs(literal_error) <= CLOCK_TOLERANCE
            counts["literal clock parseable"] += 1
            counts["decimal clock within two minutes on parseable subset"] += (
                abs(decimal_error) <= CLOCK_TOLERANCE
            )
        else:
            counts["encoded minute at least 60"] += 1
        rows.append({
            "stsci_id": plate["id"],
            "plate_label": plate["label"],
            "region": plate["region"],
            "palomar_mlp": mlp,
            "palomar_red_plate_number": original_id,
            "catalogue_ids_agree": same_id,
            "pointing_separation_deg": round(separation, 4),
            "match_basis": match_basis,
            "archive_timestamp": f'{plate["date"]}T{plate["hour"]}:{plate["minute"]}',
            "decimal_clock_same_date": decimal_clock.isoformat(),
            "palomar_catalogue_start_ut": utc.isoformat(),
            "catalogue_minus_archive_days": shift,
            "catalogue_minus_decimal_clock_seconds": int(decimal_error),
            "catalogue_minus_literal_clock_seconds": literal_error,
            "paired_red_corrected_date": red_date,
            "paired_red_date_evidence": red.get("source", ""),
            "original_blue_log_date_ut": log_date,
            "original_blue_log_evidence": log_evidence,
            "catalogue_hour_angle_error_minutes": (
                round(hour_angle_error_minutes(utc, log_ra, archive_hour_angle), 2)
                if abs(math.degrees(dec)) < 75 else None
            ),
            "decimal_hour_angle_error_minutes": (
                round(hour_angle_error_minutes(
                    decimal_clock + timedelta(days=shift), log_ra, archive_hour_angle
                ), 2) if abs(math.degrees(dec)) < 75 else None
            ),
            "status": status,
        })
        if plate["label"] == "O1619":
            measured_start = datetime(1958, 12, 11, 9, 49, 30)
            shifted = decimal_clock + timedelta(days=shift)
            error = (shifted - measured_start).total_seconds()
            rows[-1]["status"] = "published asteroid benchmark"
            print(f"O1619 log exposure fields {exposures!r}, decoded clock error {error:+.1f} s")
            assert shift == 1 and abs(error) <= 60
            assert abs((decimal_clock - measured_start).total_seconds()) > 23 * 3600

    groups = defaultdict(list)
    for row in rows:
        groups[row["archive_timestamp"][:7]].append(row)
    randomizer = random.Random(1619)
    null_counts = []
    for _ in range(15):
        recovered = 0
        for group in groups.values():
            if len(group) < 2:
                continue
            # Rotate by a nonzero offset within each archive month, keeping
            # duplicates and seasonal sampling in the comparison.
            offset = randomizer.randrange(1, len(group))
            for row, donor in zip(group, group[offset:] + group[:offset]):
                archive_date = datetime.fromisoformat(row["archive_timestamp"][:10])
                donor_date = datetime.fromisoformat(donor["palomar_catalogue_start_ut"][:10])
                recovered += (donor_date - archive_date).days in (0, 1)
        null_counts.append(recovered)
    eligible = [row for group in groups.values() if len(group) > 1 for row in group]
    true_count = sum(row["catalogue_minus_archive_days"] in (0, 1) for row in eligible)
    print(f"Date control: real {true_count}/{len(eligible)}; 15 within-month rotations "
          f"{min(null_counts)}–{max(null_counts)}/{len(eligible)}")

    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"STScI blue rows {len(archive)}; Palomar blue catalogue rows {len(catalogue)}")
    print(f"Accepted comparisons {len(rows)}")
    unique_pointings = [
        row["pointing_separation_deg"] for row in rows if row["match_basis"] == "unique pointing"
    ]
    print(f"Median pointing-match separation {median(unique_pointings):.3f} deg")
    for label, count in sorted(counts.items()):
        print(f"{label}: {count}")
    print(f"Antipodal matches with the same label: {counts['antipodal matches with same label']}")
    print("Paired red evidence:", dict(Counter(
        ("agrees" if row["paired_red_corrected_date"] == row["palomar_catalogue_start_ut"][:10]
         else "disagrees", row["paired_red_date_evidence"])
        for row in rows if row["paired_red_corrected_date"]
    )))


if __name__ == "__main__":
    main()
