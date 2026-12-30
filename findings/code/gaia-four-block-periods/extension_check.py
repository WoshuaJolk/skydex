"""Run from any working directory with Python 3 and NumPy."""
from collections import defaultdict
from pathlib import Path
import csv
import numpy as np
from verify import score

here = Path(__file__).resolve().parent


def read(filename):
    with (here / filename).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream))


def fit_pair(t, y, e, f, g):
    phase = 2 * np.pi * np.outer(t - t.min(), [f, 2*f, 3*f, g])
    base = np.column_stack([np.ones_like(t), np.cos(phase), np.sin(phase)])
    w = base / e[:, None]
    beta = np.linalg.lstsq(w, y / e, rcond=None)[0]
    null = w[:, [0, 1, 2, 3, 5, 6, 7]]
    r0 = y / e - null @ np.linalg.lstsq(null, y / e, rcond=None)[0]
    r = (y - base @ beta) / e
    return 2*np.hypot(beta[1], beta[5]), 2*np.hypot(beta[4], beta[8]), 1-r@r/(r0@r0)


def main():
    visits = defaultdict(list)
    for file in ["extension_g1.csv", "extension_g2.csv"]:
        for row in read(file):
            visits[row["source_id"]].append([float(row[k]) for k in ("day", "mmag", "error")])
    external = defaultdict(set)
    searched = set()
    for row in read("extension_external.csv"):
        sid = row["source_id"]
        searched.add(sid)
        ok = bool(row["delta_bins"]) and float(row["delta_bins"]) < .5
        if row["survey"] == "TESS":
            ok &= float(row["local_ratio"]) >= 5 and float(row["offset_pix"]) <= 1
        assert ok == bool(int(row["passed"]))
        if ok:
            external[sid].add(row["survey"])
    table = read("extension.csv")
    assert set(visits) == {row["source_id"] for row in table}
    for row in table:
        sid = row["source_id"]
        t, y, e = np.array(visits[sid]).T
        p = float(row["period_min"])
        result = score(t, y, e, p)
        for key, value in result.items():
            assert abs(value - float(row[key])) < 0.00002, (sid, key, value)
        assert bool(external.get(sid)) == bool(int(row["external_match"]))
        if row["second_trial_min"]:
            f, g = 1440 / p, 1440 / float(row["second_trial_min"])
            print(sid, "Gaia G (mmag, mmag, conditional gain)", fit_pair(t, y, e, f, g))
            ground = defaultdict(list)
            for line in read("extension_ztf_pairs.csv"):
                if line["source_id"] == sid:
                    ground[line["band"]].append([float(line[k]) for k in ("day", "mag", "error")])
            for band, points in ground.items():
                x, z, err = np.array(points).T
                print("  ZTF", band, "(mag, mag, conditional gain)", fit_pair(x, z, err, f, g))
            series = defaultdict(list)
            for line in read("tess_" + sid + ".csv"):
                series[line["sector"]].append([float(line[k]) for k in ("btjd", "flux")])
            for sector, points in series.items():
                x, z = np.array(points).T
                print("  sector", sector, "(electron/s, electron/s, conditional gain)",
                      fit_pair(x, z, np.ones_like(x), f, g))
    print(len(table), "fields,", sum(map(len, visits.values())), "G visits,",
          len(searched), "fields compared,", len(external), "with support")


if __name__ == "__main__":
    main()
