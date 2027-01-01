"""Check the line ranges in the catalog and reproduce the distribution."""
from collections import Counter
import csv
from pathlib import Path

root = Path(__file__).parent
positions = (root / "positions.mpc").read_text().splitlines()
with (root / "catalog.csv").open() as stream:
    catalog = list(csv.DictReader(stream))
counts = Counter()
seen = set()
offset = 0
for item in catalog:
    first, last = int(item["first_line"]), int(item["last_line"])
    key = item["trkSub"], item["station"], item["date_utc"]
    group = positions[first - 1:last]
    if (first != offset + 1 or key in seen or len(group) != int(item["positions"])
            or group[0][15:25].replace(" ", "-") != key[2]
            or any(len(s) != 80 or (s[5:12].strip(), s[77:80]) != key[:2] for s in group)):
        raise ValueError(item)
    seen.add(key)
    offset = last
    counts[item["designation"]] += 1
if offset != len(positions) or len(positions) != len(set(positions)):
    raise ValueError("Incomplete coverage or repeated observations")
print(len(counts), "designations,", len(seen), "tracklets,", offset, "positions")
print("Station codes:", len({s[77:80] for s in positions}))
print("Observation dates:", min(s[15:25] for s in positions), max(s[15:25] for s in positions))
print("Tracklets per designation, number of designations")
for size, number in sorted(Counter(counts.values()).items()):
    print(size, number)
