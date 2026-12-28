"""Repeat the same-filter subtraction on independent WFI visits."""

from wfi_source import out as root
from wfi_color import mad
import wfi_pair as p
import numpy as np, pandas as pd


def exposure_table():
    q = pd.read_csv(root / "S084-estimates.csv").rename(
        columns=dict(mjd="mjd_utc_mid", filter="band", ra="ra_deg", dec="dec_deg")
    )
    q["phase"] = np.where(
        q.band == "F213", np.where(q.mjd_utc_mid < 61400.7, 751, 752), q.visit
    )
    q["id"] = "R1400-S084"
    return q


def offsets():
    x = np.arange(-4.50, 4.501, 0.50)
    xy = np.stack(np.meshgrid(x, x), axis=-1).reshape(-1, 2)
    r = np.linalg.norm(xy, axis=1)
    return np.vstack([np.zeros((1, 2)), xy[(r >= 0.75) & (r <= 4.5)]])


def measure(d, refs):
    n0 = len(d)
    center = d[["ra_deg", "dec_deg"]].values.mean(0)
    ons = [p.record(r, center) for r in d.itertuples(index=False)]
    off = [p.record(r, center) for r in refs.itertuples(index=False)]
    sh = offsets()
    n = len(sh)
    positions = np.stack([v[4] for v in ons])
    a = np.full((len(ons), 3, n), np.nan)
    b = np.full((len(ons), len(off), 3, n), np.nan)
    for j, z in enumerate(ons):
        x = p.pixels(z, z[-1](positions[j] + sh))
        for k, rad in enumerate([2.4, 1.6, 3.5]):
            a[j, k] = p.samples(x, rad)[:, 0]
    grid = (positions[:, None, :] + sh[None, :, :]).reshape(-1, 2)
    for j, z in enumerate(off):
        x = p.pixels(z, z[-1](grid))
        for k, rad in enumerate([2.4, 1.6, 3.5]):
            b[:, j, k] = p.samples(x, rad)[:, 0].reshape(n0, n)
    # Mean of covered references at the same L2 sky coordinates per exposure.
    c = np.nanmean(b, axis=1)
    return a, c, b


def run(complete=True):
    d = exposure_table()
    q = pd.read_csv(root / "S084-cross-plan.csv")
    c = pd.read_csv(root / "S084-corrections.csv").set_index("band")
    q["got"] = [
        (root / (r.id + "-" + r.exposure + ".npz")).exists()
        for r in q.itertuples(index=False)
    ]
    if complete:
        assert np.all(q.keep == q.got)
    groups = []
    obs = []
    stats = []
    for band in ["F106", "F129", "F087", "F146"]:
        paths = []
        for phase, u in d[d.band == band].groupby("phase"):
            h = q[(q.band == band) & (q.phase == phase)]
            if not h.got.any() or (h.keep & ~h.got).any():
                continue
            x = u[u.usable].copy().reset_index(drop=True)
            a, ref, b = measure(x, h[h.got])
            nref = np.isfinite(b[:, :, 0, 0]).sum(1)
            for j, r in x.iterrows():
                obs.append(
                    dict(
                        band=band,
                        phase=phase,
                        exposure=r.exposure,
                        images=nref[j],
                        on=a[j, 0, 0],
                        off=ref[j, 0, 0],
                        diff=(a - ref)[j, 0, 0],
                    )
                )
            for j, rad in enumerate([2.4, 1.6, 3.5]):
                clean = np.isfinite((a - ref)[:, j, :]).all(0)
                arr = np.where(clean, np.mean((a - ref)[:, j, :], axis=0), np.nan)
                control = arr[1:]
                value = arr[0] - np.nanmedian(control)
                err = mad(control)
                factor = c.loc[band, "cal_" + str(round(10 * rad))]
                if j == 0:
                    paths.append(arr * factor)
                groups.append(
                    dict(
                        band=band,
                        phase=phase,
                        n=len(x),
                        nr=nref.min(),
                        radius=rad,
                        on=a[:, j, 0].mean(),
                        off=ref[:, j, 0].mean(),
                        field=err,
                        nctrl=int(clean[1:].sum()),
                        nJy=value * factor,
                        err_nJy=err * factor,
                    )
                )
        if len(paths) == 2:
            t = np.stack(paths)
            g = t.mean(0)
            r = t[1] - t[0]
            stats.append(
                dict(
                    band=band,
                    rate=g[0] - np.nanmedian(g[1:]),
                    sd=mad(g[1:]),
                    delta=r[0] - np.nanmedian(r[1:]),
                    sd_delta=mad(r[1:]),
                    ctrl=np.isfinite(g[1:]).sum(),
                )
            )
    tab = pd.DataFrame(groups)
    frames = pd.DataFrame(obs)
    tests = pd.DataFrame(stats)
    if len(tab):
        print(tab[tab.radius == 2.4].round(2).to_string(index=False), flush=True)
    if len(tests):
        print(tests.round(2).to_string(index=False), flush=True)
    if complete:
        tab.to_csv(root / "S084-cross-groups.csv", index=False)
        frames.to_csv(root / "S084-cross-frames.csv", index=False)
        tests.to_csv(root / "S084-cross-summary.csv", index=False)
