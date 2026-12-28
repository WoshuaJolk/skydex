"""Test DELVE colors with all highlighted spectra excluded from the distance calibration."""

import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
from geometry import read


class Iso:
    def __init__(self, k=0):
        z = read("colors")
        t = z[z.iso == k]
        self.gr = PchipInterpolator(t.Mr, t.gr)
        self.ri = PchipInterpolator(t.Mr, t.ri)
        self.min = t.Mr.min()
        self.max = t.Mr.max()

    def f(self, m):
        return self.gr(m), self.ri(m)

    def estimate(self, d, offsets=False):
        x = d.x.to_numpy()
        m = d.r0.to_numpy()
        gr = d.gr.to_numpy()
        ri = d.ri.to_numpy()
        grp = d.group.to_numpy()
        eg = np.sqrt(d.errg.to_numpy() ** 2 + d.errr.to_numpy() ** 2 + 0.020**2)
        ei = np.sqrt(d.errr.to_numpy() ** 2 + d.erri.to_numpy() ** 2 + 0.016**2)

        def err(p):
            mag = m - p[grp] - p[3] * x
            g0, i0 = self.f(np.clip(mag, self.min, self.max))
            if offsets:
                return np.r_[
                    (gr - g0 - p[4]) / eg, (ri - i0 - p[5]) / ei, p[4:] / 0.012
                ]
            return np.r_[(gr - g0) / eg, (ri - i0) / ei]

        p0 = np.r_[14.94, 14.86, 14.78, 0.02, 0.0, 0.0]
        b = np.r_[0.65, 0.65, 0.65, 0.08, 0.05, 0.05]
        if not offsets:
            p0 = p0[:4]
            b = b[:4]
        r = least_squares(err, p0, bounds=(p0 - b, p0 + b), loss="soft_l1", f_scale=1.1)
        return r.x, r.cost


def fid(p, x):
    return p[0] + x * (p[1] + x * (p[2] + x * p[3])), p[4] + x * (
        p[5] + x * (p[6] + x * p[7])
    )


def fit(d, method="soft_l1", slopes=False, fixed=False, norm=0.023):
    x = d.x.to_numpy()
    m = d.r0.to_numpy()
    gr = d.gr.to_numpy()
    ri = d.ri.to_numpy()
    grp = d.group.to_numpy()
    eg = np.sqrt(d.errg.to_numpy() ** 2 + d.errr.to_numpy() ** 2 + norm**2)
    ei = np.sqrt(d.errr.to_numpy() ** 2 + d.erri.to_numpy() ** 2 + (norm * 0.8) ** 2)
    p0 = np.r_[
        0.25,
        0.067,
        0.046,
        0.01,
        0.053,
        0.019,
        0.012,
        0.004,
        0.0,
        0.0,
        0.021,
        0.021,
        0.021,
    ]
    if not slopes:
        p0 = p0[:11]
    if fixed:
        p0 = p0[:8]

    def shift(p):
        if fixed:
            return 0.021 * x
        return np.r_[0.0, p[8:10]][grp] + (p[10:13][grp] if slopes else p[10]) * x

    def err(p):
        g0, i0 = fid(p, m - 19.16 - shift(p))
        return np.r_[(gr - g0) / eg, (ri - i0) / ei]

    b = np.r_[np.ones(8), np.repeat(0.7, 2), np.repeat(0.10, 3)][: len(p0)]
    r = least_squares(err, p0, bounds=(-b, b), loss=method, f_scale=1.16)
    return r.x, r.cost


def main():
    t = read("photomember")
    stars = read("stars")
    u = t[~t.source_id.isin(stars.source_id)]
    a = u[u.used]
    print(
        len(t), "crossmatches,", len(u), "after omissions,", len(a), "for calibration"
    )
    p, loss = fit(u)
    print(
        "Empirical B and C relative to A (mag)",
        p[8:10].round(4),
        "longitude gradient",
        round(p[10], 4),
    )
    checks = read("phototest")
    for k in range(6):
        iso = Iso(k)
        for off in [False, True]:
            x, loss = iso.estimate(a, off)
            for _, d in stars[
                stars.tag.isin(["control", "extra_A", "extra_C"])
            ].iterrows():
                dm = x[d.branch] + x[3] * d.x
                g0, i0 = iso.f(d.r0 - dm)
                if off:
                    g0 += x[4]
                    i0 += x[5]
                r = checks[
                    (checks.iso == k) & (checks.off == int(off)) & (checks.tag == d.tag)
                ].iloc[0]
                delta = [d.gr - g0, d.ri - i0]
                np.testing.assert_allclose(delta, [r.dgr, r.dri], atol=2.0e-5)
                if k == 0 and off:
                    print(
                        d.tag,
                        "distance modulus",
                        round(dm, 3),
                        "color residuals",
                        np.round(delta, 4),
                    )


if __name__ == "__main__":
    main()
