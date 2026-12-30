"""Check the five-night subset against a dated inventory or the live MPC record."""
import argparse
import datetime
import hashlib
import json
import math
from pathlib import Path
import urllib.request
from xml.etree import ElementTree

DESIGNATION = "2026 WV10"
API = "https://data.minorplanetcenter.net/api/get-obs"
TRACKLETS = {
    "CF41KU2": ("G96", "2026-11-29", 4),
    "P12t08n": ("F51", "2026-12-01", 4),
    "P22tikx": ("F52", "2026-12-04", 3),
    "MZA3DD8": ("N94", "2026-12-05", 3),
    "CF5PAD2": ("G96", "2026-12-07", 4),
}


def check(condition, why):
    if not condition:
        raise ValueError(why)


def fetch():
    body = {"desigs": [DESIGNATION], "output_format": ["OBS80", "XML"]}
    request = urllib.request.Request(
        API, method="GET", data=json.dumps(body).encode("ascii"),
        headers={"Content-Type": "application/json", "User-Agent": "Skydex-WV10/1.0"},
    )
    with urllib.request.urlopen(request, timeout=45) as stream:
        raw = stream.read(4000001)
        check(len(raw) <= 4000000, "Unexpected response length")
    record, = json.loads(raw)
    return record


def key(row):
    check(row.isascii() and len(row) == 80, "Expected one MPC 80-column record")
    return hashlib.sha256((row[15:56] + row[77:80]).encode("ascii")).hexdigest()


def verify_live(record, expected):
    rows = {}
    for line in record["OBS80"].splitlines():
        digest = key(line)
        if digest in expected:
            check(line[5:12] == "K26W10V", "Check for a new designation")
            check(digest not in rows, "Repeated MPC position")
            rows[digest] = line
    check(set(expected) == set(rows), "MPC subset changed")
    xml = ElementTree.fromstring(record["XML"])
    by_id = {}
    for entry in xml.iter("optical"):
        oid = entry.findtext("obsID")
        if oid:
            check(oid not in by_id, "Repeated ADES ID")
            by_id[oid] = entry
    for digest, (track, oid) in expected.items():
        line = rows[digest]
        station, day, _ = TRACKLETS[track]
        obs = by_id[oid]
        check((line[77:], line[15:25].replace(" ", "-")) == (station, day), "Date or site mismatch")
        info = tuple(obs.findtext(k) for k in ("provID", "trkSub", "stn"))
        check(info == (DESIGNATION, track, station), "ADES attribution changed")
        t = datetime.datetime.fromisoformat(obs.findtext("obsTime").replace("Z", "+00:00"))
        dt = datetime.datetime.fromisoformat(day + "T00:00:00+00:00")
        delta = (t - dt).total_seconds() - float(line[25:32]) * 86400
        check(abs(delta) < 0.5, "Date precision mismatch between ADES and OBS80")


def verify(doc, live):
    check(doc["designation"] == DESIGNATION, "Wrong object")
    snapshot = set(doc["mpc_snapshot_keys"])
    check(len(snapshot) == len(doc["mpc_snapshot_keys"]) == 22, "Bad reference inventory")
    for h in snapshot:
        check(len(h) == 64 and len(bytes.fromhex(h)) == 32, "Bad reference digest")
    check(set(doc["selected"]) == set(TRACKLETS), "Different tracklet set")
    expected, identities, errors = {}, set(), []
    for name, (site, day, n) in TRACKLETS.items():
        subset = doc["selected"][name]
        check(len(subset) == n, "Count changed for " + name)
        for row in subset:
            h, oid = row["key"], row["obs_id"]
            check(h in snapshot and h not in expected, "Missing or reused measurement")
            check(oid and oid not in identities, "Missing or reused ADES ID")
            expected[h] = (name, oid)
            identities.add(oid)
            errors.append(row["horizons_separation_arcsec"])
        print(day, site, name, n)
    check(len(expected) == 18 and len(snapshot - expected.keys()) == 4, "Bad partition")
    rms = math.sqrt(sum(x * x for x in errors) / len(errors))
    check(round(rms, 3) == 0.203 and round(max(errors), 3) == 0.443, "Residual summary changed")
    if live:
        verify_live(fetch(), expected)
    print("18 distinct positions match", "MPC OBS80 and ADES" if live else "the dated inventory")
    print(f"Recorded Horizons offsets, RMS {rms:.3f} arcsec, peak {max(errors):.3f} arcsec")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Also retrieve current MPC observations")
    args = parser.parse_args()
    verify(json.loads(Path(__file__).with_name("dossier.json").read_text(encoding="utf-8")), args.live)
