"""Re-extract public TESScut photometry and recompute the small summary tables."""
import io
import sys
import zipfile
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.constants import c
from astropy.time import Time
from astropy import units as u
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from scipy.ndimage import median_filter
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
TARGET = SkyCoord(226.5824609, -65.0587154, unit="deg")
DAY_ZERO = 2456900.697661742
F = 14.1394
CENTRE = 0.5677
SECTORS = [12, 38, 39, 65, 99, 100, 101, 102]


def source(sec, folder):
    if folder:
        return folder / f"5872_s{sec}.fits"
    params = dict(ra=226.582461, dec=-65.058715, x=7, y=7, units="px", sector=sec)
    r = requests.get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                     params=params, timeout=180)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        name = next(n for n in z.namelist() if n.endswith(".fits"))
        return io.BytesIO(z.read(name))


def extract(sec, folder):
    with fits.open(source(sec, folder)) as hd:
        a = hd[1].data
        x, y = WCS(hd[2].header).all_world2pix([[TARGET.ra.deg, TARGET.dec.deg]], 0)[0]
        z = a["FLUX"].astype(float).reshape(-1, 49)
        t = a["TIME"].astype(float) - a["TIMECORR"]
        ok = (a["QUALITY"] == 0) & np.isfinite(z).all(1) & np.isfinite(t)
        t, z = t[ok], z[ok]
    sample = np.linspace(t.min(), t.max(), 150)
    earth = get_body_barycentric("earth", Time(2457000 + sample, format="jd", scale="tdb"))
    delay = TARGET.cartesian.xyz.value @ (earth.xyz / c).to_value(u.day)
    t = Time(2457000 + t + np.interp(t, sample, delay), format="jd", scale="tdb").tcb.jd - DAY_ZERO
    yy, xx = np.indices((7, 7))
    radius = np.hypot(xx - x, yy - y).ravel()
    n = int(.22 / np.median(np.diff(t))) // 2 * 2 + 1
    z -= np.median(z, axis=0)
    z -= np.median(z[:, radius > 2.4], axis=1)[:, None]
    z -= median_filter(z, (n, 1))
    v = z @ np.exp(-.5 * (radius / .75) ** 2)
    mad = np.median(abs(v - np.median(v)))
    usable = abs(v - np.median(v)) < 5 * 1.4826 * mad
    v, t, z = v[usable], t[usable], z[usable]
    ph = (t * F) % 1
    k = abs(ph - CENTRE) < .04
    diff = z[~k].mean(0) - z[k].mean(0)
    pixel = np.argmin(radius)
    controls = [z[:, pixel], z[:, radius <= 1.5].sum(1), z[:, radius > 2.4].mean(1)]
    delta = [a[~k].mean() - a[k].mean() for a in controls]
    return t, v, ph, int(pixel), int(diff.argmax()), delta


def search(t, v, count=4):
    # Scan without using the candidate frequency. Rank by the sum of GLS
    # powers at the first 'count' harmonics. Refine only the strongest grid peak.
    ls = LombScargle(t, v)
    grid = np.arange(3., 45., 1. / (24 * np.ptp(t)))
    score = sum(ls.power(j * grid, method="fast", assume_regular_frequency=True)
                for j in range(1, count + 1))
    fc = grid[np.argmax(score)]
    def loss(f):
        return -ls.power(f * np.arange(1, count + 1), method="cython").sum()
    step = grid[1] - grid[0]
    return minimize_scalar(loss, bounds=(fc-step, fc+step), method="bounded").x


def timing(t, flux):
    # No period filtering or prior on the period from Gaia. Use the same
    # time origin in both surveys so no adjustment of phase is needed.
    grid = np.arange(3., 45., 1 / (16 * np.ptp(t)))
    ls = LombScargle(t, flux)
    score = sum(ls.power(j * grid, method="fast", assume_regular_frequency=True)
                for j in range(1, 5))
    def neg(f):
        return -ls.power(f * np.arange(1, 5), method="cython").sum()
    rows = []
    for k in np.argsort(score)[-60:][::-1]:
        fc = grid[k]
        if any(abs(fc-r[0]) < .0005 for r in rows):
            continue
        sol = minimize_scalar(neg, method="bounded", bounds=(fc-.0001,fc+.0001),
                              options={"xatol":1e-11})
        bins = np.floor((t*sol.x % 1)*100).astype(int)
        bin_mean = np.bincount(bins, weights=flux)/np.bincount(bins)
        centre = (np.argmin(bin_mean)+.5)/100
        rows.append([sol.x,1440/sol.x,-sol.fun,centre])
        if len(rows)==3:
            break
    pd.DataFrame(rows, columns=["frequency","minutes","score","centre"]).to_csv(
        HERE/"timing.csv",index=False,float_format="%.12f")


def main(folder=None):
    times, fluxes = [], []
    rows, dates, folded = [], [], []
    for sec in SECTORS:
        t, v, ph, pixel, peak, delta = extract(sec, folder)
        cadence = round(np.median(np.diff(t)) * 86400)
        freq, power = LombScargle(t, v).autopower(
            minimum_frequency=3., maximum_frequency=min(65., .49 / np.median(np.diff(t))),
            samples_per_peak=12)
        f4 = search(t, v) if cadence == 200 else np.nan
        rows.append([sec, cadence, len(t), freq[power.argmax()], f4, pixel, peak, *delta])
        day = np.floor(t).astype(int)
        zone = np.select([abs(ph-CENTRE)<.04, abs(ph-(CENTRE-.5))<.04], [1,2], default=0)
        odd = np.floor(t * F).astype(int) % 2
        for j in np.unique(day):
            def mean(mask):
                pick = (day == j) & mask
                return v[pick].mean() if pick.any() else np.nan
            dates.append([sec, j, mean(zone==1), mean(zone==2), mean(zone==0),
                          mean(zone!=1)-mean(zone==1),
                          *[mean((zone!=1)&(odd==i))-mean((zone==1)&(odd==i)) for i in [0,1]]])
        if cadence == 200:
            times.append(t)
            fluxes.append(v)
            x = pd.DataFrame(dict(bin=np.floor(ph*100).astype(int), flux=v))
            b = x.groupby("bin").flux.agg(["count", "sum"])
            b["sq"] = x.flux.pow(2).groupby(x.bin).sum()
            b["sector"] = sec
            folded.append(b.reset_index())
        print(rows[-1], flush=True)
    timing(np.concatenate(times),np.concatenate(fluxes))
    pd.DataFrame(rows, columns="sector cadence N peak_f f4 pixel peak_pixel single box outer".split()).to_csv(
        HERE/"sectors.csv", index=False, float_format="%.9f")
    pd.DataFrame(dates, columns="sector day dip opposite other depth even odd".split()).to_csv(
        HERE/"days.csv", index=False, float_format="%.7f")
    pd.concat(folded).to_csv(HERE/"bins.csv", index=False, float_format="%.7f")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else None)
