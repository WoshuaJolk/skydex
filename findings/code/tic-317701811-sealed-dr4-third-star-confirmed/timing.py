"""Eclipse times of TIC 317701811 (Gaia DR3/DR4 3139169816871390976) from TESS FFI cutouts and ZTF.

Reference ephemeris (Meads, DR4_PREDICTION.md): BJD_TDB 2458504.38648 + 0.6764915 E.
Each chunk (one TESS sector, or one ZTF observing season) is fitted with a Gaussian primary eclipse
at phase 0 and a Gaussian secondary at phase 0.5, sharing one time shift; the eclipse width is fixed
to the value fitted to all TESS data; depths are free per chunk (and per ZTF band).
Output: times.csv (chunk, mean BJD, cycle E, O-C in minutes, error).
"""
import glob, os, sys, json
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares

H = os.path.dirname(os.path.abspath(__file__))
T0, P = 2458504.38648, 0.6764915

def tess_sector(s):
    f = glob.glob(os.path.join(H, 'lc', f't{s}', '*.fits'))[0]
    with fits.open(f) as h:
        d = h[1].data
        t = d['TIME'] + 2457000.0; fl = d['FLUX']; q = d['QUALITY']
    ny, nx = fl.shape[1:]; cy, cx = ny // 2, nx // 2
    ap = np.zeros((ny, nx), bool); ap[cy-1:cy+2, cx-1:cx+2] = True
    ring = np.ones((ny, nx), bool); ring[cy-3:cy+4, cx-3:cx+4] = False
    bkg = np.nanmedian(fl[:, ring], axis=1)
    flux = np.nansum(fl[:, ap], axis=1) - ap.sum() * bkg
    ok = (q == 0) & np.isfinite(t) & np.isfinite(flux) & (flux > 0)
    t, flux = t[ok], flux[ok]
    # detrend: running median over 1 d, eclipses masked
    ph = ((t - T0) / P) % 1
    ine = (np.minimum(ph, 1 - ph) < 0.09) | (np.abs(ph - 0.5) < 0.09)
    tr = np.empty_like(flux)
    for i, ti in enumerate(t):
        m = (np.abs(t - ti) < 0.5) & ~ine
        tr[i] = np.median(flux[m]) if m.sum() > 10 else np.nan
    y = flux / tr; ok = np.isfinite(y)
    t, y = t[ok], y[ok]
    # clip outliers out of eclipse
    r = y - 1; s = 1.4826 * np.median(np.abs(r[~ine[ok]]))
    k = np.abs(r) < 6 * s
    return t[k], y[k]

def ztf():
    d = pd.read_csv(os.path.join(H, 'lc', 'ztf.csv'))
    d = d[(d.catflags == 0)]
    d['bjd'] = d.mjd + 2400000.5  # light-time to barycentre handled below
    # barycentric correction for this position
    from astropy.time import Time
    from astropy.coordinates import SkyCoord, EarthLocation
    import astropy.units as u
    c = SkyCoord(110.26903, 3.25397, unit='deg')
    loc = EarthLocation.of_site('palomar') if False else EarthLocation.from_geodetic(-116.8597, 33.3563, 1712)
    tt = Time(d.mjd.values, format='mjd', scale='utc', location=loc)
    d['bjd'] = (tt.tdb + tt.light_travel_time(c)).jd
    d['flux'] = 10 ** (-0.4 * (d.mag - d.groupby(['oid'])['mag'].transform('median')))
    d['ferr'] = d.magerr * 0.921 * d.flux
    d['season'] = np.floor((d.bjd - 2458300) / 365.25).astype(int)  # seasons start ~ July
    return d

def model(t, dt, depths, w, band=None):
    ph = ((t - T0 - dt) / P + 0.5) % 1 - 0.5
    ph2 = ((t - T0 - dt) / P) % 1 - 0.5
    return 1 - depths[0] * np.exp(-0.5 * (ph / w) ** 2) - depths[1] * np.exp(-0.5 * (ph2 / w) ** 2)

def fit_chunk(t, y, e, w, bands=None):
    nb = 1 if bands is None else len(np.unique(bands))
    ub = [0] if bands is None else list(np.unique(bands))
    idx = np.zeros(len(t), int) if bands is None else np.searchsorted(ub, bands)
    def res(p):
        dt = p[0]; out = np.empty_like(y)
        for j in range(nb):
            m = idx == j
            out[m] = (y[m] - p[3 + 3*j] * model(t[m], dt, (p[1+3*j], p[2+3*j]), w)) / e[m]
        return out
    best = None
    for dt0 in np.linspace(-0.03, 0.03, 13):
        p0 = [dt0]
        for j in range(nb): p0 += [0.05, 0.01, 1.0]
        r = least_squares(res, p0, x_scale=[0.003] + [0.01, 0.01, 0.01] * nb)
        if best is None or r.cost < best.cost: best = r
    J = best.jac; cov = np.linalg.pinv(J.T @ J)
    dof = len(y) - len(best.x); rchi = 2 * best.cost / dof
    return best.x, np.sqrt(cov[0, 0] * max(rchi, 1)), rchi

def main():
    rows = []; tes = {}
    for s in (7, 33, 87):
        t, y = tess_sector(s); tes[s] = (t, y)
    # global width from all TESS sectors (depths per sector)
    def resw(p):
        out = []
        for k, s in enumerate((7, 33, 87)):
            t, y = tes[s]
            out.append(y - p[1 + 3*k + 2] * model(t, p[1 + 3*k + 3] if False else 0.0, (p[1 + 3*k], p[2 + 3*k]), p[0]))
        return np.concatenate(out)
    pw = least_squares(resw, [0.03] + [0.03, 0.005, 1.0] * 3)
    w = abs(pw.x[0]); print('width (phase sigma)', round(w, 4))
    for s in (7, 33, 87):
        t, y = tes[s]; e = np.full(len(t), 1.4826 * np.median(np.abs(y - np.median(y))))
        p, err, rc = fit_chunk(t, y, e, w)
        tm = np.mean(t); E = np.round((tm - T0) / P)
        rows.append(dict(chunk=f'TESS S{s}', bjd=tm, E=E, oc_min=p[0] * 1440, err_min=err * 1440, n=len(t), depth1=p[1], depth2=p[2], rchi2=rc))
    d = ztf()
    for se, g in d.groupby('season'):
        if len(g) < 60: continue
        bands = g.filtercode.values
        p, err, rc = fit_chunk(g.bjd.values, g.flux.values, g.ferr.values, w, bands)
        tm = g.bjd.mean(); E = np.round((tm - T0) / P)
        rows.append(dict(chunk=f'ZTF {2018 + se}-{2019 + se}', bjd=tm, E=E, oc_min=p[0] * 1440, err_min=err * 1440, n=len(g), depth1=p[1], depth2=p[2], rchi2=rc))
    out = pd.DataFrame(rows).sort_values('bjd')
    out.to_csv(os.path.join(H, 'times.csv'), index=False)
    print(out.round(4).to_string())

if __name__ == '__main__':
    main()
