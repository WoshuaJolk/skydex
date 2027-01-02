import gzip

import extinction
import numpy as np
import pandas as pd
import sncosmo
from astropy.io import fits
from scipy.optimize import least_squares


def setup(root):
    parts = {
        "m0file": "template_0",
        "m1file": "template_1",
        "clfile": "color_correction",
        "cdfile": "color_dispersion",
        "errscalefile": "lc_dispersion_scaling",
        "lcrv00file": "lc_relative_variance_0",
        "lcrv11file": "lc_relative_variance_1",
        "lcrv01file": "lc_relative_covariance_01",
    }
    with fits.open(root / "land.fits") as f:
        wave = f[5].data.field(0).astype(float)
        # The primary spectrum sets a common flux scale. Its normalization cancels.
        sed = f[6].data.field(1).astype(float)
        filters = {
            k: (f[5].data.field(i + 1).astype(float), float(f[1].data.field(2)[i]))
            for i, k in enumerate("UBVRI")
        }
    import contextlib

    with contextlib.ExitStack() as stack:
        src = sncosmo.SALT2Source(
            **{
                k: stack.enter_context(gzip.open(root / f"salt2_{v}.dat.gz", "rt"))
                for k, v in parts.items()
            }
        )
    data = pd.DataFrame(
        [
            l.split()[1:7]
            for l in (root / "1981B.dat").read_text().splitlines()
            if l.startswith("OBS:")
        ],
        columns=["mjd", "band", "field", "flux", "err", "mag"],
    )
    data = data.astype({"mjd": float, "flux": float, "err": float})
    return data, src, wave, sed, filters


def fit(s, z, bands="BVR", tmax=45, floor=0.025, ebv=0.015715, weight=1):
    data, src, w, sed, f = s
    mask = data.band.isin(list(bands)) & (data.mjd - 44672.6 < tmax)
    a = data[mask]
    t = a.mjd.to_numpy()
    y = a.flux.to_numpy()
    e = np.hypot(a.err.to_numpy(), floor * y)
    dust = 10 ** (-0.4 * extinction.fitzpatrick99(w, 3.1 * ebv))
    mat = []
    for k in a.band:
        tr, mag = f[k]
        filt = tr * w**weight
        mat.append(dust * filt * 10 ** (0.4 * (27.5 - mag)) / (sed @ filt))
    mat = np.stack(mat)
    use = (mat != 0).any(axis=0)
    ww = w[use] / (1 + z)

    def res(p):
        t0, amp, x1, c = p
        src.set(x0=10**amp, x1=x1, c=c)
        model = src.flux((t - t0) / (1 + z), ww) / (1 + z)
        return (np.einsum("ij,ij->i", model, mat[:, use]) - y) / e

    m = least_squares(res, [44672.6, -0.4, -0.45, 0], xtol=1e-13, ftol=1e-12)
    peak, amp, x1, c = m.x
    return [
        len(a),
        peak,
        amp,
        x1,
        c,
        2 * m.cost / (len(a) - 4),
        -2.5 * amp + 0.148 * x1 - 3.09 * c,
    ]


def stress(root):
    s = setup(root)
    rows = []
    # Nominal first. Identical data and fitted parameters at each redshift.
    for bands, end, floor, w in [
        ("BVR", 45, 0.025, 1),
        ("BVR", 40, 0.025, 1),
        ("BVR", 45, 0, 1),
        ("BV", 45, 0.025, 1),
        ("UBVR", 45, 0.025, 1),
        ("BVR", 45, 0.025, 0),
    ]:
        for z in [0.00236, 0.006011]:
            rows.append(
                [
                    bands,
                    end,
                    floor,
                    w,
                    z,
                    *fit(s, z, bands, tmax=end, floor=floor, weight=w),
                ]
            )
    out = pd.DataFrame(
        rows,
        columns=[
            "bands",
            "end_day",
            "floor",
            "power",
            "z",
            "n",
            "peak",
            "log10_x0",
            "x1",
            "color",
            "reduced_chi2",
            "standardized",
        ],
    )
    out.to_csv("lightcurve.csv", index=False, float_format="%.11g")
    return out.standardized.iloc[1] - out.standardized.iloc[0]
