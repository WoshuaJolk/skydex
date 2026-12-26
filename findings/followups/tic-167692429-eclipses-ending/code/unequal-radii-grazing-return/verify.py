"""Numerical diagnostics and summaries from the machine-readable tables."""

import argparse
from pathlib import Path
import numpy as np
from analyse import PARAM_NAMES, DEFAULT, HERE
from eclipses import C, EPOCH, start, predict, data, rows, model, block


def profiles(folder, sol):
    y = np.array([float(sol[col]) for col in PARAM_NAMES])
    t, second, _, _, j, h, _ = data(folder)
    p = predict(y, t, exact=True)
    predicted = model(p, second, j, h, y)
    # Re-integrate at all sub-exposure times. Delay both stars individually.
    delays = np.array([-1.0, 0.0, 1.0]) / (72 * 3)
    times = p[j, 0, None] + h[:, None] / 24 + delays
    s, a = start(y, 1e-9)
    pp, qq, _ = s.particles
    fluxes = np.empty(times.size)
    star = second[j].repeat(3).astype(int)
    obs = times.ravel()
    for k in np.argsort(obs):
        s.integrate(obs[k] - EPOCH)
        x = qq.x - pp.x - (qq.vx * qq.z - pp.vx * pp.z) / C
        z = qq.y - pp.y - (qq.vy * qq.z - pp.vy * pp.z) / C
        b = np.hypot(x, z) / a
        back = star[k]
        fluxes[k] = y[18 + back] * block(
            b, y[14 + back], y[15 - back], y[16 + back], y[20]
        )
    diff = (fluxes.reshape(len(h), 3).mean(axis=1) - predicted) * 1e6
    print(
        "Local arc v integration, RMS / max flux difference in ppm",
        np.mean(diff**2) ** 0.5,
        max(abs(diff)),
    )


def check(folder):
    groups = {}
    for r in rows(folder, "crosscheck.csv"):
        groups.setdefault(float(r["k"]), []).append(r)

    def rms(group):
        return (
            np.sqrt(
                sum(float(r["sse"]) for r in group) / sum(int(r["n"]) for r in group)
            )
            * 1e3
        )

    pooled = {k: rms(g) for k, g in groups.items()}
    print(
        "Pooled profile grid", len(groups), "ratios, best", min(pooled, key=pooled.get)
    )
    print(
        "Pooled RMS ppt",
        pooled[0.775],
        pooled[1.0],
        "best near equal",
        min(v for k, v in pooled.items() if 0.95 <= k <= 1.05),
    )
    twins = np.array(
        [[float(r["sse"]) for r in g] for k, g in groups.items() if 0.95 <= k <= 1.05]
    )
    ratios = np.sqrt(twins.min(axis=0) / [float(r["sse"]) for r in groups[0.775]])
    print(
        "Ratio of near-equal to .775 RMS per event, min/max", min(ratios), max(ratios)
    )
    a = rows(folder, "grazing.csv")
    assert len(a) == 24
    for flag in (True, False):
        sub = [r for r in a if (int(r["sector"]) <= 90) == flag]
        obs = np.array([float(r["sap_mmag"]) for r in sub])
        pred = np.array([float(r["predicted_mmag"]) for r in sub])
        print(
            "QLP grazes" if flag else "QLP misses",
            len(sub),
            "predicted / observed mean & residual MAE (mmag)",
            pred.mean(),
            obs.mean(),
            np.mean(abs(obs - pred)),
        )
    m = rows(folder, "forecast.csv")
    for cyc in (20, 21, 22, 23, 24, 25, 26, 27, 36):
        sub = [r for r in m if int(r["cycle"]) == cyc]
        b = [float(r["separation_sum_radii"]) for r in sub]
        d = [float(r["model_mmag"]) for r in sub]
        print(
            sub[0]["barycentric_calendar"],
            "min/max b",
            min(b),
            max(b),
            "mmag range",
            min(d),
            max(d),
        )
    assert all(float(r["separation_sum_radii"]) > 1 for r in m if int(r["cycle"]) >= 27)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path, default=HERE)
    parser.add_argument("--parent", type=Path, default=DEFAULT)
    args = parser.parse_args()
    check(args.tables)
    profiles(args.parent, rows(args.tables, "solutions.csv")[0])
