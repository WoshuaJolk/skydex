"""Test E of preregistration.md: known pairs measured with the corrected image model of the parent entry.

    python3 known_pairs.py                 the test, from known_pairs.csv
    python3 known_pairs.py measure DIR DATA     measures the pairs again (a few minutes). DIR holds pairs.csv (Marquart's catalogue columns source_id, g, bp_rp,
                                           parallax, rho, pa) and images_<source_id>.csv.gz (Gaia DR4 EPOCH_IMAGE); DATA is the folder that
                                           fetch.py of the parent entry fills with its comparison stars.
A bound pair cannot move faster than its escape speed. The speed limit uses 2 Suns in total for pairs within 500 parsecs and 4 beyond.
"""
import csv
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "code" / "hd-7977-missed-the-solar-system"))


def measure(folder, trained):
    import image_model as m
    tr, rows = m.Trained(trained), []
    first = {r["source_id"] for r in csv.DictReader(open(HERE.parents[3] / "code" / "hd-7977-missed-the-solar-system" / "real_pairs.csv"))}
    for r in csv.DictReader(open(folder / "pairs.csv")):
        s, path = r["source_id"], folder / f"images_{r['source_id']}.csv.gz"
        if not path.exists():
            continue
        colour = float(r["bp_rp"])
        w = m.read_windows(path, colour, float(r["g"]))
        w = m.take(w, np.isin(w.gate, (4, 7, 8, 9, 10)) & (w.profile.sum(1) > 1000))
        w, start = m.by_visit(w)
        t = m.companion_tables(w, start, tr, tr.models[5], colour=min(colour + 0.3, 3.0))
        grid = np.arange(-420, 421, 6.0)
        E, N = np.meshgrid(grid, grid)
        num, den = np.zeros(E.shape), np.zeros(E.shape)
        for k in range(len(t.year)):
            o = E * t.sin[k] + N * t.cos[k]
            num += np.interp(o, m.OFFSETS, t.b[k])
            den += np.interp(o, m.OFFSETS, t.a[k])
        j = np.unravel_index((np.where((num > 0) & (np.hypot(E, N) <= 420), num, 0) / np.sqrt(den)).argmax(), E.shape)
        q, weight = [E[j], N[j], 0, 0, num[j] / den[j]], np.ones(len(t.year))
        for _ in range(4):
            q, err = m.fit_companion(t, q, weight)
            o = m.path(q, t.year, t.sin, t.cos)
            c2 = (t.chi - 2 * q[4] * m.at_offset(t.b, o) + q[4]**2 * m.at_offset(t.a, o)) / (15 * t.size)
            weight = 1 / np.maximum(c2 / max(1, np.median(c2)), 1)
        rng, n = np.random.default_rng(1), len(t.year)
        boot = np.array([m.fit_companion(t, q, weight * np.bincount(rng.integers(0, n, n), minlength=n))[0] for _ in range(24)]).std(0)
        err = np.maximum(err * np.sqrt(max(1, np.median(c2))), boot)
        rows.append([s, "first eleven" if s in first else "added", r["parallax"], round(float(r["rho"]), 1), *(round(float(v), 2) for v in (*q[:4], err[2], err[3]))])
    w = csv.writer(open(HERE / "known_pairs.csv", "w"))
    w.writerow("source_id set parallax_mas catalogue_separation_mas east_mas north_mas motion_east_mas_yr motion_north_mas_yr motion_east_error motion_north_error".split())
    w.writerows(rows)


def test():
    apart, excess = [], {}
    for r in csv.DictReader(open(HERE / "known_pairs.csv")):
        plx, cat, e, n, ve, vn, se, sn = (float(r[k]) for k in list(r)[2:])
        sep, v = np.hypot(e, n), np.hypot(ve, vn)
        error = np.hypot(ve * se, vn * sn) / v
        escape = 2 * np.pi * np.sqrt(2 * (2.0 if plx > 2 else 4.0) * plx / sep) * plx
        apart.append(abs(sep - cat))
        excess[r["source_id"]] = max(0, v - escape) / error
        print(f"{r['source_id']}  {r['set']:12s} separation {sep:5.1f} (catalogue {cat:5.1f})  motion {v:.2f} +- {error:.2f}, limit {escape:.2f} mas/yr, too fast by {excess[r['source_id']]:.1f} sigma")
    print(f"median difference in separation {np.median(apart):.1f} mas; too fast by more than 2 sigma: {sum(x > 2 for x in excess.values())} of {len(excess)}")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "measure":
        measure(pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]))
    else:
        test()
