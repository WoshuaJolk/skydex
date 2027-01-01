"""Count distinct stars in the published tables, without refitting any data.

Run from the directory containing candidates_46337.csv, stars.csv and
correction.csv from https://doi.org/10.5281/zenodo.25637048.
Write the cumulative counts to stdout. Keep Gaia identifiers as strings.
"""
import csv
import sys
from collections import Counter


def keyed(path, field="source_id"):
    result = {}
    with open(path, newline="", encoding="utf-8-sig") as src:
        for row in csv.DictReader(src):
            key = row[field]
            if not key.isdecimal() or key in result:
                raise ValueError(f"{path}: invalid or duplicate source {key!r}")
            result[key] = row
    return result


def require(condition, label):
    if not condition:
        raise ValueError(f"Unexpected catalogue contents: {label}")


def main():
    all_rows = keyed("candidates_46337.csv")
    details = keyed("stars.csv")
    audit = keyed("correction.csv", "release1_source_id")
    first = {k for k, r in all_rows.items() if r["in_review_1914"] == "1"}
    second = {k for k, r in details.items() if r["examined"] == "yes"}
    require(first == set(audit), "first review")
    require(first <= details.keys() <= all_rows.keys(), "source coverage")
    require(second == {k for k, r in all_rows.items() if r["examined"] == "yes"},
            "second review")
    require(first & second == {k for k, r in audit.items()
                               if r["examined_one_by_one"] == "yes"}, "overlap")
    require((len(all_rows), len(details), len(first), len(second)) ==
            (46337, 18585, 1914, 2649), "input sizes")
    require(all(int(r["n_marked_transits"]) >= 0 for r in all_rows.values()),
            "marked transits")
    levels = Counter(details[k]["level"] for k in second)
    print("Release 1 only, both, release 2 only, union:",
          len(first - second), len(first & second), len(second - first),
          len(first | second), file=sys.stderr)
    print("Release 2 levels:", sorted(levels.items()), file=sys.stderr)
    print("Event labels:", sorted(Counter(r["event_sign"] for r in all_rows.values()).items()),
          file=sys.stderr)
    print("Guide, outside detailed table:", len(details) - len(second),
          len(all_rows) - len(details), file=sys.stderr)
    counts = csv.writer(sys.stdout, lineterminator="\n")
    counts.writerow(["minimum_marked_transits", "all_sources", "reviewed_either_round"])
    for n in range(21):
        keys = {k for k, r in all_rows.items() if int(r["n_marked_transits"]) >= n}
        counts.writerow([n, len(keys), len(keys & (first | second))])


if __name__ == "__main__":
    main()
