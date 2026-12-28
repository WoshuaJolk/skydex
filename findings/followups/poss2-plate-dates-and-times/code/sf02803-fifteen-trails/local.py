"""Repeat the pointing correction independently on local stars around each path."""

from check import BASE, rows
from fit import tracks, rough, frame, summary
import numpy as np
import csv

D = tracks()
guess, _ = rough(D)
along, normal = frame(D, guess)
raw = {r["number"]: r for r in rows("paths")}
pos = {r["target"]: r for r in rows("calibration/shifts")}
left = np.array(
    [[float(raw[tr.number][x]) for x in ["start_raw_min", "stop_raw_min"]] for tr in D]
)
vel = np.array([tr.pos(left[i], 1) @ along[i] for i, tr in enumerate(D)])
for label in ["C", "translation", "faint", "bright"]:
    delta = np.array(
        [[float(pos[tr.number][label + "_" + key]) for key in "xy"] for tr in D]
    )
    shift = (along * delta).sum(axis=1)
    corr = left - shift[:, None] / vel
    print(label, np.round(summary(corr), 3), np.round(summary(corr[:9]), 3))
    if label == "translation":
        with (BASE / "local.csv").open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(
                [
                    "number",
                    "predicted_cross_px",
                    "measured_cross_px",
                    "start_min",
                    "stop_min",
                    "duration_min",
                ]
            )
            for i, tr in enumerate(D):
                w.writerow(
                    [
                        tr.number,
                        *np.round(
                            [
                                normal[i] @ delta[i],
                                float(raw[tr.number]["cross_px"]),
                                *corr[i],
                                corr[i, 1] - corr[i, 0],
                            ],
                            5,
                        ),
                    ]
                )
