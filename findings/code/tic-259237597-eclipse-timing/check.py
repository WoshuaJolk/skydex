# SPDX-FileCopyrightText: 2026 Sepehr Karimi
# SPDX-License-Identifier: MIT
# See LICENSES.txt for terms and mission credits.

"""TIC 259237597. Replay of three archival tests from event times and saved forecasts.

Use Python 3.10+ with the standard library. Data are derived from public NASA
TESS full-frame images (MAST, 10.17909/0cp4-2j79). Gaia DR4 source
2261505172761087872 supplied the independent outer orbit. Sepehr Karimi
directed the project. OpenAI Codex performed the analysis and wrote this code.

Each row of events.csv has test batch, TESS sector, integer cycle number,
a BJD(TDB) - 2400000 window centre in days and timing columns in seconds.
The measured centre is window_tdb + observed_s/86400. The local timing error
is error_s. The first test compares shape only, so offsets and slopes in the
two predictions are arbitrary. The later predictions are absolute offsets
from their own windows. delay_s means integrated mass-centre propagation (8),
fixed Keplerian propagation (28) or a Gaia-penalised fit (4). free_s is
filled only for the four-sector prospective comparison. The three-body
prediction is dynamics_s. This file does not retrieve images or refit orbits.
"""

import csv
from pathlib import Path
from statistics import median


def curvature(events, model):
    means = []
    for s in sorted({r["sector"] for r in events}):
        rows = [r for r in events if r["sector"] == s]
        w = [1 / (r["error_s"] ** 2 + 125**2) for r in rows]

        def mean(key, w=w, rows=rows):
            return sum(u * r[key] for u, r in zip(w, rows)) / sum(w)

        means.append((mean("cycle"), mean("observed_s") - mean(model), 1 / (1 / sum(w) + 45**2)))
    sw = sum(w for _, _, w in means)
    x0 = sum(w * x for x, _, w in means) / sw
    y0 = sum(w * y for _, y, w in means) / sw
    slope = sum(w * (x - x0) * (y - y0) for x, y, w in means) / sum(
        w * (x - x0) ** 2 for x, _, w in means
    )
    return sum(w * (y - y0 - slope * (x - x0)) ** 2 for x, y, w in means)


def main():
    with Path(__file__).with_name("events.csv").open(encoding="utf8") as f:
        rows = [{k: float(v) for k, v in row.items() if v} for row in csv.DictReader(f)]
    for batch, n, expected in [
        (8, 69, [3.99, 53.71]),
        (28, 258, [81.5, 241.0]),
        (4, 33, [69.0, 207.2, 66.6]),
    ]:
        group = [r for r in rows if r["batch"] == batch]
        if len(group) != n or len({r["sector"] for r in group}) != batch:
            raise ValueError("Wrong event mask")
        models = ["dynamics_s", "delay_s"] + (["free_s"] if batch == 4 else [])
        if batch == 8:
            metric = "projected chi-square, 6 degrees of freedom"
            scores = [round(curvature(group, key), 2) for key in models]
        else:
            metric = "median absolute error in seconds"
            scores = [
                round(median(abs(r["observed_s"] - r[key]) for r in group), 1) for key in models
            ]
        print(batch, "sectors,", n, "primaries,", metric, dict(zip(models, scores)))
        if scores != expected:
            raise ValueError("Score changed")


if __name__ == "__main__":
    main()
