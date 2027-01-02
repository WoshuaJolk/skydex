#!/usr/bin/env python3
"""Downloads the public data behind the three attached light curves and rewrites them into ./refetched/.
Needs numpy, pandas, astropy and network access (ESA Gaia archive, IRSA, MAST)."""
import io, os, urllib.parse, urllib.request, zipfile
import numpy as np, pandas as pd
import astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
SID, RA, DEC = 6240909779729601792, 235.4586, -22.6957      # RA, Dec rounded as used in the search
PMRA, PMDEC, TMAG = -47.77936, -101.97819, 15.22
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "refetched"); os.makedirs(OUT, exist_ok=True)
def get(url, data=None): return urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=300).read()
save = lambda d, n: pd.DataFrame(d).to_csv(os.path.join(OUT, n), index=False)

# Gaia DR4 epoch photometry (times are BJD in TCB from 2010.0; converted to TDB)
q = urllib.parse.urlencode(dict(RETRIEVAL_TYPE="EPOCH_PHOTOMETRY", RELEASE="Gaia DR4", FORMAT="csv", ID=SID)).encode()
b = get("https://gea.esac.esa.int/data-server/data", q); z = zipfile.ZipFile(io.BytesIO(b)) if b[:2] == b"PK" else None
x = pd.read_csv(z.open(z.namelist()[0]) if z else io.BytesIO(b))
med = np.nanmedian(x.g_flux); f = x.g_flux / med; e = np.maximum(x.g_flux_error / med, .004); t = x.g_obs_time + 2455197.5
ok = np.isfinite(t) & np.isfinite(f) & (f > .05) & (f < 1.3); f, e, t = f[ok], e[ok], t[ok]; m = np.nanmedian(f)
save(dict(bjd_tdb=np.round(t - 1.550519768e-8 * (t - 2443144.5003725) - 6.55e-5 / 86400, 6), rel_flux=(f / m).round(5), rel_err=e.round(5)), "gaia_g.csv")

# ZTF (mid-exposure, barycentric TDB)
ra, dec = RA + PMRA * 4 / 3.6e6 / np.cos(np.radians(DEC)), DEC + PMDEC * 4 / 3.6e6
z = pd.read_csv(io.BytesIO(get(f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+{ra:.6f}+{dec:.6f}+{1.8/3600:.6f}&FORMAT=csv&BAD_CATFLAGS_MASK=32768")))
tm = Time(z.mjd.values + z.exptime.values / 2 / 86400, format="mjd", scale="utc", location=EarthLocation.from_geodetic(-116.8597 * u.deg, 33.3563 * u.deg, 1712 * u.m))
z["bjd"] = (tm.tdb + tm.light_travel_time(SkyCoord(RA * u.deg, DEC * u.deg))).jd; parts = []
for _, g in z.groupby("oid"):
    if len(g) >= 15:
        g = g.copy(); g["f"] = 10 ** (-.4 * (g.mag - np.median(g.mag))); g["e"] = np.maximum(g.magerr * .921 * g.f, .004); parts.append(g)
z = pd.concat(parts); z = z[(z.f < 1.25) & (z.f > .05)].sort_values("bjd")
save(dict(bjd_tdb=z.bjd.round(6), band=z.filtercode, rel_flux=z.f.round(5), rel_err=z.e.round(5)), "ztf.csv")

# TESS sector 91 full-frame cutout: small aperture, local sky removed, 0.5 d running median removed,
# divided by the flux expected for the star's TESS magnitude (so neighbours do not water down the depth)
b = get(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=15&x=15&sector=91"); zf = zipfile.ZipFile(io.BytesIO(b))
h = fits.open(io.BytesIO(zf.read(zf.namelist()[0]))); d = h[1].data; fl = d["FLUX"].astype(float); t = d["TIME"] + 2457000
x0, y0 = WCS(h[2].header).all_world2pix(RA, DEC, 0); yy, xx = np.mgrid[:15, :15]; ap = np.hypot(xx - x0, yy - y0) < 1.6
med = np.nanmedian(fl, 0); sky = ~ap & (med < np.nanpercentile(med, 35)); bg = np.nanmedian(fl[:, sky], 1)
raw = np.nansum(fl[:, ap], 1) - bg * ap.sum(); ok = (d["QUALITY"] == 0) & np.isfinite(raw) & np.isfinite(t); t, raw, bg = t[ok], raw[ok], bg[ok]
rel = (raw - np.array([np.median(raw[abs(t - a) < .25]) for a in t])) / 10 ** (-.4 * (TMAG - 20.44))
s = 1.4826 * np.median(abs(rel)); k = (rel < 5 * s) & (abs(bg - np.median(bg)) < 6 * 1.4826 * np.median(abs(bg - np.median(bg))))
save(dict(bjd_tdb=np.round(t[k], 6), rel_flux=(1 + rel[k]).round(5)), "tess_s91.csv")

# Brightness of ordinary nearby stars of the same colour
q = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY="select top 4000 parallax,phot_g_mean_mag from gaiadr4.gaia_source where parallax>30 and parallax_over_error>50 and bp_rp between 3.45 and 3.66")).encode()
c = pd.read_csv(io.BytesIO(get("https://gea.esac.esa.int/tap-server/tap/sync", q))); print("median M_G, same colour:", round(float((c.phot_g_mean_mag + 5 * np.log10(c.parallax / 100)).median()), 2), "from", len(c), "stars")

# Independent catalogue check. Keep all solutions for inspection.
q = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv",
    QUERY=f"SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id={SID}")).encode()
orbit = pd.read_csv(io.BytesIO(get("https://gea.esac.esa.int/tap-server/tap/sync", q)), dtype=str)
if orbit.empty:
    raise ValueError("No matching Gaia orbit")
save(orbit, "gaia_orbit.csv")
print(orbit.to_string(index=False))
