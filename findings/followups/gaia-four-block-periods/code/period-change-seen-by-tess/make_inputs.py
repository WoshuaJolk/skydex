"""Builds the tables of this folder from the public files. Not needed for clock.py; kept to show how the times were made.
Input folder (argument 1): snad.json.gz  ZTF light curves of the four object IDs, from https://db.ztf.snad.space (its times are heliocentric UTC, mid-exposure)
                           gaia.csv      Gaia DR4 epoch photometry of the star (time, G, flux error, flags)
                           ps1.csv       Pan-STARRS1 DR2 detections within 3 arcsec, from MAST
                           s34.fits ...  TESS cut-outs, 11 x 11 pixels, from MAST TESSCut
All times leave as BJD(TDB) - 2457000."""
import gzip, json, re, sys, numpy as np, astropy.units as u
from astropy.io import fits; from astropy.time import Time; from astropy.wcs import WCS
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.utils import iers; iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = "ignore"
import pandas as pd
D = sys.argv[1]; star = SkyCoord(127.969727*u.deg, -10.671619*u.deg); Z = Time(2457000., format="jd", scale="tdb")
PAL = EarthLocation.from_geodetic(-116.8650*u.deg, 33.3563*u.deg, 1712*u.m); HAL = EarthLocation.from_geodetic(-156.2559*u.deg, 20.7075*u.deg, 3055*u.m); GEO = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)
def bary(t): return (t.tdb + t.light_travel_time(star, "barycentric") - Z).to_value("day")
rows = []
# Gaia: barycentric TCB, days after JD 2455197.5. Kept: G present, three or more CCDs, no transit flag 0xF800, no bad CCD flag
g = pd.read_csv(D + "/gaia.csv"); g = g[g.clean]; t = (Time(2455197.5, g.day.to_numpy(), format="jd", scale="tcb").tdb - Z).to_value("day")
rows += [("gaia_G", *r) for r in zip(t, g.g, g.eg)]
# ZTF: heliocentric UTC -> arrival at Palomar -> BJD(TDB)
for oid, o in json.load(gzip.open(D + "/snad.json.gz")).items():
    L = pd.DataFrame(o["lc"]); h = Time(L.mjd.to_numpy(), format="mjd", scale="utc", location=PAL); e = h
    for _ in range(3): e = Time((h - e.light_travel_time(star, "heliocentric")).mjd, format="mjd", scale="utc", location=PAL)
    rows += [(f"ztf_{o['meta']['filter'][1]}_{oid}", *r) for r in zip(bary(e), L.mag, L.magerr)]
pd.DataFrame(rows, columns=["set", "bjd", "mag", "err"]).round({"bjd": 6, "mag": 4, "err": 4}).to_csv("gaia_ztf.csv", index=False)
# Pan-STARRS: obsTime is mid-exposure on the TAI scale (checked on the eclipses of ZTF J1539+5027)
p = pd.read_csv(D + "/ps1.csv"); r = np.hypot((p.ra - star.ra.deg)*np.cos(star.dec.rad), p.dec - star.dec.deg)*3600; p = p[(p.psfFlux > 0) & (p.psfQfPerfect > .9) & (r < .7)]
pd.DataFrame(dict(band=[" grizy"[i] for i in p.filterID], bjd=bary(Time(p.obsTime.to_numpy(), format="mjd", scale="tai", location=HAL)), mag=8.9 - 2.5*np.log10(p.psfFlux), err=1.0857*p.psfFluxErr/p.psfFlux)).sort_values("bjd").round(5).to_csv("ps1.csv", index=False)
# TESS: the cut-out's own barycentre correction is for the CCD centre: undo it, apply the star's. Light in the pixels, weighted by a round image of 0.9 pixel (sigma), sky removed, slow changes (0.5 day) removed
for s in (34, 61, 88, 99):
    h = fits.open(f"{D}/s{s}.fits"); q = h[1].data; X = q["FLUX"].astype(float); px, py = WCS(h[2].header).all_world2pix(star.ra.deg, star.dec.deg, 0)
    ok = (q["QUALITY"] == 0) & np.isfinite(q["TIME"]) & np.isfinite(X).all((1, 2)); X = X[ok]; sc = (q["TIME"] - q["TIMECORR"])[ok]
    t = bary(Time(sc + 2457000., format="jd", scale="tdb", location=GEO)); yy, xx = np.mgrid[:X.shape[1], :X.shape[2]]
    A = np.exp(-((xx - px)**2 + (yy - py)**2)/2/.9**2).ravel(); med = np.median(X, 0); sky = med < np.percentile(med, 30)
    Y = X - np.median(X[:, sky], 1)[:, None, None]; Y = (Y - np.median(Y, 0)).reshape(len(X), -1)
    f = np.linalg.lstsq(np.column_stack([A, np.ones_like(A)]), Y.T, rcond=None)[0][0]; cad = np.median(np.diff(t))
    f = f - pd.Series(f).rolling(int(.5/cad) | 1, center=True, min_periods=5).median().to_numpy(); sd = 1.4826*np.median(np.abs(f)); k = np.abs(f) < 4.5*sd
    print("sector", s, "exposure step %.0f s" % (cad*86400), "points", k.sum(), "star minus CCD centre %.1f s" % np.median((t - q["TIME"][ok])*86400), "star at pixel %.2f %.2f" % (px, py))
    pd.DataFrame(dict(bjd=np.round(t[k], 5), flux=np.round(f[k]/sd, 2))).to_csv(f"tess_s{s}.csv", index=False)
