"""Offline check of reduced tables for the TOI-7822.01 follow-up. Python 3.9+."""
import csv
import hashlib
import math
from pathlib import Path
from statistics import mean, median

BASE = Path(__file__).resolve().parent
EPOCH = 1544.86382
PERIOD = 4.498144094


def rows(name):
    with (BASE / (name + ".csv")).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def near(a, b, tol=2e-6):
    assert abs(float(a) - float(b)) < tol, (a, b)


def clock(t):
    k = round((t - EPOCH) / PERIOD)
    return (t - EPOCH - k * PERIOD) * 24


def gaia():
    data = rows("visits")
    assert len(data) == 250
    plot = []
    for star in ("neighbor", "target"):
        chosen = []
        for row in data:
            if row["star"] != star:
                continue
            flag = int(row["proc"])
            assert (flag & 15) in (0, 4)
            clean = int(row["n_af"]) >= 8 and int(row["bad_af"]) == 0 and not (flag & 0xF800)
            assert clean == bool(int(row["strict"]))
            chosen.append((clock(float(row["btjd"])), float(row["rel_mmag"]),
                           float(row["formal_pct"]), int(clean)))
        for strict in (0, 1):
            use = [r for r in chosen if r[3] >= strict]
            expected = {"neighbor": (107, 60), "target": (143, 0)}
            assert len(use) == expected[star][strict]
            if not use:
                print("No target observations pass the stricter screen.")
                continue
            ref = [m for x, m, e, good in use if 2.4 < abs(x) < PERIOD * 12 - 2.4]
            median_m = median(ref)
            def loss(m):
                return 100 * (1 - 10 ** (-0.0004 * (m - median_m)))
            core = [(x * 60, loss(m), e) for x, m, e, good in use if abs(x) <= 0.9]
            print(star, "strict" if strict else "base", len(use), "reference", len(ref),
                  "robust scatter (%)", round(1.4826 * median(abs(loss(m)) for m in ref), 3))
            for dt, deficit, error in sorted(core):
                print(f"  {dt:+.2f} min   {deficit:.3f}% loss   {error:.3f}% flux error")
            if star == "neighbor" and not strict:
                assert len(ref) == 101 and len(core) == 2
                near(sorted(core)[0][1], 0.514451)
                near(sorted(core)[1][1], 2.770601)
                plot = sorted((x, loss(m), e, g) for x, m, e, g in use if abs(x) <= 10)
            if star == "neighbor" and strict:
                assert len(ref) == 57 and len(core) == 1
                near(core[0][1], 0.601095)
                for shift in (-20, 0, 20):
                    for half in (0.65, 0.9, 1.1):
                        tr = [loss(m) for x, m, e, g in use if abs(x - shift / 60) <= half]
                        assert len(tr) == 1
                        near(tr[0], 0.601095)
    chart = rows("gaia-core")
    assert len(chart) == len(plot) == 18
    for record, actual in zip(chart, plot):
        for key, value in zip(("hours", "loss_pct", "formal_pct", "strict"), actual):
            near(record[key], value)


def pixel_cost(pix, column):
    weights = [1 / float(r["variance"]) for r in pix]
    w = [q / mean(weights) for q in weights]
    def centered(key):
        values = [float(r[key]) for r in pix]
        average = sum(q * f for q, f in zip(w, values)) / sum(w)
        return [v - average for v in values]
    x, y = centered(column), centered("difference")
    normal = sum(q * a * a for q, a in zip(w, x))
    amp = max(0.0, sum(q * a * b for q, a, b in zip(w, x, y)) / normal)
    return sum(q * (b - amp * a) ** 2 for q, a, b in zip(w, x, y))


def tess(sector, n):
    def get(name):
        return [r for r in rows(name) if int(r["sector"]) == sector]
    field = get("field")
    assert len(field) == len({r["tic"] for r in field}) == 38
    assert [q["tic"] for q in field[:2]] == ["146320244", "146320239"]
    light = []
    for row in field:
        weight = 10 ** (-0.4 * float(row["delta_tmag"])) * float(row["aperture_fraction"])
        near(weight, row["relative_light"])
        light.append(weight)
    fraction = light[1] / sum(light)
    maximum = 10 ** (-0.4 * float(field[1]["delta_tmag"])) / light[0]
    events = get("events")
    assert len(events) == len({e["cycle"] for e in events}) == n
    for e in events:
        near(float(e["mid_btjd"]), EPOCH + int(e["cycle"]) * PERIOD)
        assert min(int(e["nleft"]), int(e["nright"])) >= 47 and int(e["ncenter"]) >= 38
        near(float(e["sap_loss"]) / float(e["sap_base"]) * 1e6, e["sap_ppm"])
        near(e["sap_loss"], e["aperture_loss"], 0.002)
    ppm = median(float(e["sap_ppm"]) for e in events)
    pix = get("pixels")
    inside = [r for r in pix if int(r["selected"])]
    near(sum(float(r["difference"]) for r in inside),
         mean(float(e["aperture_loss"]) for e in events))
    for j, col in enumerate(("target", "companion")):
        near(sum(float(r[col]) for r in inside), field[j]["aperture_fraction"])
    tests = get("sensitivity")
    assert len(tests) == 60
    nominal, = [r for r in tests if r["model"] == "linear" and r["method"] == "time"
                and float(r["half_hr"]) == 0.9 and float(r["dx"]) == float(r["dy"]) == 0]
    near(ppm, nominal["aperture_ppm"])
    near(100 * fraction, nominal["neighbor_pct"])
    near(ppm / 1e4 / fraction, nominal["required_pct"])
    near(ppm / 1e4 / maximum, nominal["best_case_pct"])
    for column, key in (("target", "target_cost"), ("companion", "neighbor_cost")):
        near(pixel_cost(pix, column), nominal[key], 0.00005)
    for t in tests:
        near(float(t["aperture_ppm"]) / (100 * float(t["neighbor_pct"])), t["required_pct"])
    wins = sum(float(r["target_cost"]) < float(r["neighbor_cost"]) for r in tests)
    print(f"S{sector}   {n} events   {ppm:.1f} ppm   neighbor {fraction*100:.4f}% of light")
    print(f"  Required loss {ppm/1e4/fraction:.2f}%   favorable case {ppm/1e4/maximum:.2f}%")
    print("  Target lower cost", wins, "of", len(tests))
    for key in ("required_pct", "best_case_pct"):
        values = [float(row[key]) for row in tests]
        print(" ", key, round(min(values), 2), "to", round(max(values), 2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    for row in (BASE / "FILES.sha256").read_text(encoding="ascii").splitlines():
        digest, name = row.split("  ")
        assert Path(name).name == name
        assert hashlib.sha256((BASE / name).read_bytes()).hexdigest() == digest
    gaia()
    tess(100, 4)
    tess(110, 5)
