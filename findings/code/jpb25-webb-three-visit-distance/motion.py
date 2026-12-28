"""Within-visit test with a free position, keeping the fitted pixel masks fixed."""

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from geometry import BASE, Arc, read
from photometry import patches


def alternatives():
    v = read()
    patch = patches()
    arc = Arc(v)
    _, b = arc.pair(45.0174)
    sub = Arc(pd.DataFrame([dict(tdb=q.t, ra=q.pos[0], de=q.pos[1]) for q in patch]))
    offsets, rates = sub.predict(b, 45.0174)
    rows = []
    for j, visit in enumerate("ABC"):
        sl = slice(j * 6, j * 6 + 6)
        g = patch[sl]
        o = offsets[sl]
        r = rates[sl]
        center = o.mean(0)
        for sign in [1, 0, -1]:

            def fit(delta, show=False):
                design = [
                    p.calc(center + sign * (a - center) + delta, sign * w)
                    for p, a, w in zip(g, o, r)
                ]
                a = np.concatenate(design)
                y = np.concatenate([p.Y for p in g])
                amp = max(0.0, a @ y / (a @ a))
                res = y - amp * a
                if show:
                    return amp, amp * np.linalg.norm(a), res @ res
                return res

            opt = min(
                (
                    least_squares(
                        fit, np.array([dx, dy]), bounds=(-0.05, 0.05), ftol=1e-9
                    )
                    for dx in [-0.020, 0.0, 0.020]
                    for dy in [-0.015, 0.0, 0.015]
                ),
                key=lambda v: v.cost,
            )
            amp, snr, chi = fit(opt.x, True)
            rows.append(
                dict(
                    visit=visit,
                    sign=sign,
                    east=opt.x[0],
                    north=opt.x[1],
                    flux=amp,
                    S=snr,
                    chi2=chi,
                )
            )
    x = pd.DataFrame(rows)
    x["delta"] = x.chi2 - x.groupby("visit").chi2.transform("first")
    return x


if __name__ == "__main__":
    print(alternatives().round(4).to_string(index=False))
