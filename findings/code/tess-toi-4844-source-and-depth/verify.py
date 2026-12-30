"""Check the five TESS sectors from the reduced data. Only Python 3.9+ is needed."""
import csv
import math
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
SECTORS = [61, 62, 88, 89, 110]
TARGET, WEST, EAST = 143994382, 143848899, 143994379


def table(name):
    with (HERE / (name + ".csv")).open(newline="") as source:
        return list(csv.DictReader(source))


def sample(rows, sector):
    return [r for r in rows if int(r["sector"]) == sector]


def vector(rows, key):
    a = [float(r[key]) for r in rows]
    assert all(math.isfinite(t) for t in a)
    return a


def position(row):
    return int(row["row"]), int(row["col"])


def residual(loss, sigma, template):
    # Fit one nonnegative amplitude and a free constant. Use pixel errors
    # for relative weighting only. Costs are not probabilistic odds.
    w = [1 / e**2 for e in sigma]
    sw = sum(w)
    x0 = sum(u * x for u, x in zip(w, template)) / sw
    y0 = sum(u * y for u, y in zip(w, loss)) / sw
    xy = sum(u * (x - x0) * (y - y0) for u, x, y in zip(w, template, loss))
    xx = sum(u * (x - x0)**2 for u, x in zip(w, template))
    assert xx > 0
    slope = max(0.0, xy / xx)
    return sum(u * (y - y0 - slope * (x - x0))**2
               for u, x, y in zip(w, template, loss))


def reproduce():
    if not __debug__:
        raise RuntimeError("Use normal Python mode so all checks are active")
    summary, apertures, profiles, pixels, windows, graph = [
        table(k) for k in ("sectors", "apertures", "profiles", "dimming", "windows", "light-share")
    ]
    assert [int(r["sector"]) for r in summary] == SECTORS
    assert len(windows) == 25 and len(apertures) == 325
    assert len(profiles) == 245 and len(pixels) == 1223 and len(graph) == 5
    print("Sector   file %   field %   west %   loss e-/s   single wins   omit wins")
    for row in summary:
        sector = int(row["sector"])
        stars = sample(apertures, sector)
        ids = [int(t["tic"]) for t in stars]
        assert ids[:3] == [TARGET, WEST, EAST] and len(set(ids)) == len(ids) == 65
        mag, frac = vector(stars, "tm"), vector(stars, "captured")
        assert all(0 < f <= 1 for f in frac)
        flux = [10 ** (-0.4 * (m - mag[0])) * f for m, f in zip(mag, frac)]
        share, west = [100 * v / sum(flux) for v in flux[:2]]
        reported = float(row["c_aperture"]) * 100
        point, = sample(graph, sector)
        assert abs(float(point["file_percent"]) - reported) < .00051
        assert abs(float(point["field_percent"]) - share) < .00051
        if sector == 110:
            assert 28.9 < share < 29.1 and reported > 99.
        else:
            assert abs(share - reported) < 1.
        area = sample(profiles, sector)
        use = vector(area, "selected")
        keys = [position(p) for p in area]
        assert len(keys) == len(set(keys))
        frames = sample(windows, sector)
        dim = sample(pixels, sector)
        n = int(row["n"])
        assert n == len(frames) == len(set(v["cycle"] for v in frames))
        assert len(dim) == n * len(keys)
        drops, errors = [], []
        for v in frames:
            cycle = int(v["cycle"])
            assert abs(float(v["btjd"]) - (2964.125957119 + cycle * 4.542499202)) < 2.e-6
            pix = [z for z in dim if int(z["cycle"]) == cycle]
            assert [position(p) for p in pix] == keys
            y, e = vector(pix, "loss"), vector(pix, "error")
            assert all(u > 0 for u in e)
            total = sum(vv for vv, keep in zip(y, use) if keep)
            assert abs(total - float(v["pointing_drop"])) < 1.e-5
            drops.append(y)
            errors.append(e)

        def prefer(which):
            scale = len(which)
            loss = [sum(drops[j][i] for j in which) / scale for i in range(len(keys))]
            err = [math.sqrt(sum(errors[j][i]**2 for j in which)) / scale for i in range(len(keys))]
            costs = [residual(loss, err, vector(area, key)) for key in ("target", "west", "east")]
            return costs[0] < min(costs[1:])

        assert prefer(list(range(n)))
        single = sum(prefer([j]) for j in range(n))
        omit = sum(prefer([k for k in range(n) if k != j]) for j in range(n))
        assert single == omit == n
        loss = median(vector(frames, "sap_drop")) / float(row["f_aperture"])
        pdc = median(vector(frames, "pdc_drop"))
        assert 17 < loss < 21 and 17 < pdc < 20
        print(f"{sector:6}  {reported:7.3f}   {share:7.3f}  {west:7.3f}  {loss:10.3f}"
              f"      {single}/{n}          {omit}/{n}")
    print("The three-position test cannot distinguish an unresolved blend or confirm a planet.")


if __name__ == "__main__":
    reproduce()
