"""Verify the TOI-2758 reduced tables with the Python standard library."""

from pathlib import Path
import csv
import hashlib
import statistics

ROOT = Path(__file__).resolve().parent
SECTORS = (87, 108, 109, 110)
CLOCKS = {
    "TOI": (2222.921639, 4.5302876, 2.713 / 24),
    "Gaia": (808.3924526530318, 1.4914020439586602, 0.04548379729476104),
}


def read(name):
    with (ROOT / (name + ".csv")).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate_files():
    manifest = (ROOT / "FILES.sha256").read_text(encoding="utf-8").splitlines()
    names = set()
    for line in manifest:
        digest, name = line.split("  ")
        assert name not in names and Path(name).name == name and name not in (".", "..")
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
        names.add(name)
    assert names == {
        "README.md",
        "verify.py",
        "recompute.py",
        "chart.csv",
        "chart-events.csv",
        "inputs.csv",
        "windows.csv",
        "visits.csv",
        "grid.csv",
        "injections.csv",
    }
    inputs = read("inputs")
    assert sorted(int(q["sector"]) for q in inputs) == list(SECTORS)
    assert sum(int(q["kept"]) for q in inputs) == 57670


def visit_test():
    visits = read("visits")
    assert [int(q["visit"]) for q in visits] == list(range(1, 137))
    assert all(
        float(q["g_btjd"]) < float(r["g_btjd"]) for q, r in zip(visits, visits[1:])
    )
    in_gaia = set()
    in_toi = set()
    strict = set()
    for v in visits:
        ix = int(v["visit"])
        proc = int(v["proc"])
        assert proc & 15 in (0, 4)
        if int(v["g_points"]) >= 8 and not int(v["af_flagged"]) and proc & 0xF800 == 0:
            strict.add(ix)
        for band in ["g", "bp", "rp"]:
            t = v[band + "_btjd"]
            if t == "":
                assert v[band + "_Gaia_min"] == v[band + "_TOI_min"] == ""
                continue
            for k, (origin, p, width) in CLOCKS.items():
                dt = float(t) - origin
                delta = dt - p * round(dt / p)
                assert abs(delta * 1440 - float(v[band + "_" + k + "_min"])) < 0.0001
                if abs(delta) < width / 2:
                    (in_gaia if k == "Gaia" else in_toi).add((ix, band))
    assert len(in_gaia) == 9 and len(in_toi) == 12
    assert in_gaia < in_toi
    keys = {k for k, b in in_gaia}
    assert keys == {9, 80, 110} and not (keys & strict) and len(strict) == 83
    print("Gaia prediction covers nine band measurements on three visits.")
    print(
        "All nine fall inside the TOI windows. None pass the strict per-visit flag cut."
    )


def depth_test():
    data = read("windows")
    assert len(data) == len({(x["clock"], x["cycle"]) for x in data}) == 95
    times = {}
    for k, (origin, p, width) in CLOCKS.items():
        rows = []
        for d in data:
            if d["clock"] != k:
                continue
            t = float(d["predicted_btjd"])
            assert abs(origin + int(d["cycle"]) * p - t) < 1e-7
            a, u, w = CLOCKS["TOI"]
            overlap = (
                k == "Gaia"
                and abs(t - a - round((t - a) / u) * u) <= 0.7 * w + 0.3 * width
            )
            assert int(d["near_toi"]) == int(overlap)
            # Integer cadence counts are enough here since the limits are away from integer boundaries.
            valid = (
                not overlap
                and min(int(d["left"]), int(d["right"])) >= 0.54 * width * 720
                and int(d["center"]) >= 0.42 * width * 720
            )
            assert int(d["usable"]) == int(valid)
            if valid:
                rows.append(d)
            else:
                assert d["pdc_ppm"] == d["sap_ppm"] == ""
        assert len(rows) == (12 if k == "TOI" else 52)
        assert [sum(int(q["sector"]) == s for q in rows) for s in SECTORS] == (
            [4, 1, 3, 4] if k == "TOI" else [15, 12, 13, 12]
        )
        times[k] = {(d["sector"], d["cycle"]) for d in rows}
        for flux in ["pdc", "sap"]:
            v = [float(r[flux + "_ppm"]) for r in rows]
            if k == "TOI":
                assert min(v) > 21000
            else:
                assert max(v) < 5100
            print(
                k,
                flux,
                len(v),
                "windows. Median, minimum and maximum drop in ppm",
                *[round(x, 1) for x in [statistics.median(v), min(v), max(v)]],
            )
    return times


def sensitivity():
    trial = read("grid")
    added = read("injections")
    assert len(trial) == 656 and len(added) == 96
    for flux in ["pdc", "sap"]:
        shifts = []
        maxima = []
        recovery = []
        for s in SECTORS:
            subset = [q for q in trial if q["flux"] == flux and int(q["sector"]) == s]
            gaia = [q for q in subset if q["clock"] == "Gaia"]
            assert sorted(int(q["index"]) for q in gaia) == list(range(-40, 41))
            (control,) = [q for q in subset if q["clock"] == "TOI"]
            assert float(control["best_ppm"]) > 16000
            for q in gaia:
                assert (
                    abs(
                        float(q["days"])
                        - CLOCKS["Gaia"][1] * (1 + int(q["index"]) * 0.0005)
                    )
                    < 1.0e-8
                )
                assert int(q["phases"]) == int(q["usable"])
                assert int(q["count"]) >= float(q["expected"]) / 3
                maxima.append(float(q["best_ppm"]))
            examples = [r for r in added if r["flux"] == flux and int(r["sector"]) == s]
            assert len(examples) == 12 and all(
                abs(float(r["phase"]) - k / 12) < 1.0e-8 for k, r in enumerate(examples)
            )
            for r in examples:
                assert (
                    abs(
                        float(r["injected_ppm"])
                        - (1.0 - 10 ** (-0.0004 * 23.387428)) * 5e5
                    )
                    < 0.01
                )
                shifts.append(abs(float(r["offset_min"])))
                recovery.append(float(r["best_ppm"]))
        assert max(maxima) < 2824 and min(recovery) > 8480 and max(shifts) < 14.1
        print(
            flux,
            "largest folded dip and smallest injection recovery in ppm",
            round(max(maxima), 1),
            round(min(recovery), 1),
            "across",
            len(shifts),
            "placements",
        )


def plot_test(times):
    points = read("chart-events")
    bins = read("chart")
    assert [int(q["minutes"]) for q in bins] == list(range(-120, 121, 15))
    assert (
        len(points)
        == len({(q["clock"], q["sector"], q["cycle"], q["minutes"]) for q in points})
        == 975
    )
    for r in points:
        assert (r["sector"], r["cycle"]) in times[r["clock"]] and int(
            r["cadences"]
        ) >= 4
    for q in bins:
        for k in CLOCKS:
            y = [
                float(r["drop_percent"])
                for r in points
                if r["minutes"] == q["minutes"] and r["clock"] == k
            ]
            assert len(y) == int(q[k + "_windows"])
            assert abs(statistics.median(y) - float(q[k + "_percent"])) < 0.00005001
    print("All 17 points in each series reproduce from the event bins.")


def main():
    if not __debug__:
        raise SystemExit("Run with checks enabled")
    validate_files()
    visit_test()
    times = depth_test()
    sensitivity()
    plot_test(times)
    print("Reduced tables verified. To remeasure the original data see README.md.")


if __name__ == "__main__":
    main()
