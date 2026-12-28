"""Offline arithmetic. No network, FITS files, or Python dependencies."""

import csv
from statistics import median
from pathlib import Path

BASE = Path(__file__).resolve().parent


def rows(name):
    with (BASE / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def check():
    first, second, fit = map(rows, ["inspection", "held-out", "paths"])
    assert len(first) == 9 and len(second) == 6 and len(fit) == 15
    assert len({r["number"] for r in first + second}) == 15
    assert {r["number"] for r in first + second} == {r["number"] for r in fit}
    assert len(rows("sources")) == 60
    for batch in (first, second):
        passed = 0
        for r in batch:
            win = float(r["nominal"]) > max(
                float(r[k]) for k in ("minus_1", "plus_1", "control_max")
            )
            assert win == (r["win"] == "yes")
            passed += win
        print("Path checks", passed, "of", len(batch))
    assert passed == 5
    for r in fit:
        assert (
            abs(
                float(r["stop_shifted_min"])
                - float(r["start_shifted_min"])
                - float(r["duration_min"])
            )
            < 0.0002
        )
    times = [
        median(float(r[k]) for r in fit)
        for k in [
            "start_raw_min",
            "start_shifted_min",
            "stop_shifted_min",
            "duration_min",
        ]
    ]
    print(
        "Minutes, raw start, corrected start, stop and duration",
        *[round(a, 2) for a in times],
    )
    assert [round(a) for a in times[1:]] == [648, 732, 84]
    local = rows("local")
    assert len(local) == 15
    assert (
        {r["number"] for r in fit}
        == {r["number"] for r in local}
        == {r["target"] for r in rows("calibration/shifts")}
    )
    assert sum(int(r["n"]) for r in rows("calibration/shifts")) == 1257
    for r in local:
        assert (
            abs(float(r["stop_min"]) - float(r["start_min"]) - float(r["duration_min"]))
            < 0.00002
        )
    med = [
        median(float(r[k]) for r in local)
        for k in ["start_min", "stop_min", "duration_min"]
    ]
    assert [round(v) for v in med] == [648, 732, 84]
    assert sorted([r["number"] for r in first + second if r["win"] == "no"]) == [
        "12836",
        "19315",
    ]
    assert all(
        float(r["nominal"]) > max(float(r[k]) for k in ("minus_1", "plus_1"))
        for r in first + second
    )
    print("Local star solution", *[round(v, 3) for v in med])
    return times


if __name__ == "__main__":
    check()
