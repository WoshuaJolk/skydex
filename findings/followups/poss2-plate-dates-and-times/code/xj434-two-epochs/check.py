"""Offline arithmetic from the retained measurements. Only Python 3 is needed."""

from pathlib import Path
import csv, math, statistics, hashlib

root = Path(__file__).resolve().parent


def table(name):
    with (root / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def main():
    pairs = table("baseline/pixels")
    assert len(pairs) == 7 and all(
        r["eso_pixel_sha256"] == r["stsci_pixel_sha256"]
        and r["pixels"] == r["identical"]
        for r in pairs
    )
    strip = {}
    for p in pairs:
        x, y, w, h = [
            int(p[k]) for k in ["original_x", "original_y", "width", "height"]
        ]
        for j in range(y, y + h):
            strip.setdefault(j, []).append((x, x + w))
    n = 0
    for spans in strip.values():
        high = -1
        for a, b in sorted(spans):
            n += max(0, b - max(high, a))
            high = max(b, high)
    assert n == 1355848
    print(n, "distinct scan pixels in 7 pairs")
    for mode in ["motion-2", "motion-3", "motion-4", "tangent"]:
        stars = table("baseline/" + mode)
        assert len(stars) == 5
        assert all(float(r["distance_1988"]) > float(r["distance_1998"]) for r in stars)
        e = [
            math.sqrt(statistics.mean(float(r["distance_" + k]) ** 2 for r in stars))
            for k in ["1988", "1998"]
        ]
        print(mode, "root mean squared residuals", *[round(q, 3) for q in e])
        if mode == "motion-3":
            assert [round(q, 3) for q in e] == [1.631, 0.25]
    assert (
        hashlib.sha256((root / "orbits/plan1998.md").read_bytes()).hexdigest()
        == (root / "orbits/p98.sha").read_text().split()[0]
    )
    records = {
        (int(r["asteroid"]), int(r["offset"])): r for r in table("orbits/switched")
    }
    nominal = {n for n, d in records if d == 0}
    assert len(nominal) == 8 and len(records) == 22
    complete = []
    for n in sorted(nominal):
        r = records[n, 0]
        assert float(r["score"]) > float(r["strongest"]) and int(r["ge"]) == 0
        days = [float(records[n, d]["score"]) for d in [-1, 1] if (n, d) in records]
        assert float(r["score"]) > max(days)
        if len(days) == 2:
            complete.append(n)
    assert len(complete) == 6
    assert nominal - set(complete) == {8379, 2801}
    print(len(complete), "complete passes with two days and 38 lateral tests", complete)
    paths = table("orbits/paths")
    assert {int(r["number"]) for r in paths} == nominal
    med = [
        statistics.median(float(r[k]) for r in paths)
        for k in ["start_shifted_min", "stop_shifted_min", "duration_min"]
    ]
    print("Start, end, elapsed in minutes", *[round(m, 2) for m in med])
    assert [round(m) for m in med] == [691, 730, 39]


if __name__ == "__main__":
    main()
