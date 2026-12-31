#!/usr/bin/env python3
"""Make the four input tables from public data. Not needed to rerun the analysis (audit.py).
Downloads Gaia DR4 tables and two CFHT images (370 MB each) into raw/, then measures every star near the target.
Needs numpy, scipy, pandas, astropy and a network connection."""
import io, os, sys, time, urllib.parse, urllib.request, warnings
import numpy as np, pandas as pd
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.io.votable import parse
from astropy.time import Time
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import least_squares, minimize
from scipy.spatial import cKDTree
warnings.simplefilter("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw"); out = lambda f: os.path.join(HERE, f)
STAR, RA, DEC, D = 5626179528799058176, 130.87183801749137, -36.42897738728026, np.pi / 180
IMAGES, HDU, BIAS = ("2867281p", "2867282p"), 33, .0615                          # BIAS: Gaia's tentative parallax correction for this star
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
QUERY = {
 "field": "SELECT source_id,ra,dec,parallax,pmra,pmdec,pmra_error,pmdec_error,ruwe,phot_g_mean_mag AS g,bp_rp,ipd_frac_multi_peak AS mp FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',130.87981195582276,-36.385395996247404,0.15))",
 "similar": "SELECT g.source_id,g.phot_g_mean_mag AS g,g.bp_rp,g.parallax,g.parallax_error,g.tentative_parallax_bias AS zp,g.ruwe,x.teff_gspphot AS teff,x.azero_gspphot AS a0 FROM gaiadr4.gaia_source AS g JOIN gaiadr4.ap_xp AS x USING (source_id) WHERE 1=CONTAINS(POINT('ICRS',g.ra,g.dec),CIRCLE('ICRS',130.871838,-36.428977,3)) AND g.bp_rp BETWEEN 1.15 AND 1.31 AND g.parallax BETWEEN 0.4 AND 1.3 AND g.phot_g_mean_mag<18.3"}

def read(url, data=None):
    for _ in range(12):
        try: r = urllib.request.urlopen(url, data=data, timeout=300); return r.geturl(), r.read()
        except Exception as err: print(url[:80], err); time.sleep(10)
    raise SystemExit("download failed")

def keep(name, make):
    path = os.path.join(RAW, name); os.makedirs(RAW, exist_ok=True)
    if not os.path.exists(path): b = make(); open(path, "wb").write(b)
    return path

def query(name):
    def run():
        job = read(TAP, urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=QUERY[name])).encode())[0].rstrip("/").split("/")[-1]
        while read(f"{TAP}/{job}/phase")[1] not in (b"COMPLETED", b"ERROR", b"ABORTED"): time.sleep(5)
        return read(f"{TAP}/{job}/results/result")[1]
    return pd.read_csv(keep(name + ".csv", run))

def passes():
    url = "https://gea.esac.esa.int/data-server/data?" + urllib.parse.urlencode(dict(RELEASE="Gaia DR4", RETRIEVAL_TYPE="EPOCH_ASTROMETRY", ID=f"Gaia DR4 {STAR}", DATA_STRUCTURE="DATAMODEL_GAIA", FORMAT="votable"))
    num, rows = (lambda x: np.ma.filled(np.ma.asarray(x, float), np.nan)), []
    for r in parse(keep("epochs.vot", lambda: read(url)[1])).get_first_table().array:
        y, e = num(r["centroid_pos_al"]), num(r["centroid_pos_error_al"]); use = np.ma.filled(r["used_by_agis_al"], False).astype(bool) & np.isfinite(y) & np.isfinite(e)
        if not use.any(): continue
        w = use / np.where(use, e, 1) ** 2; mean = lambda v: float((w * np.where(use, v, 0)).sum() / w.sum())      # no reading of this star is an outlier
        rows.append((mean(num(r["obs_time_tcb"]) + float(r["obs_time_bary_corr"])) / 1e9 / 86400 - 7.5 * 365.25, num(r["scan_pos_angle"])[use].mean(), float(r["parallax_factor_al"]), mean(y), w.sum() ** -.5, use.sum()))
    pd.DataFrame(sorted(rows), columns="days_from_2017.5 scan_angle_deg parallax_factor position_mas error_mas readings".split()).round(6).to_csv(out("gaia_passes.csv"), index=False)

def similar_stars():
    q = query("similar"); q["plx"] = q.parallax - q.zp.fillna(-BIAS)
    q = q[(q.plx > .55) & (q.plx / q.parallax_error > 10) & (q.ruwe < 1.4) & q.teff.between(6100, 7000) & (abs(q.a0 - 1.531) < .41) & (abs(q.bp_rp - 1.227) < .051)]
    pd.DataFrame(dict(G=q.g.round(3), BP_RP=q.bp_rp.round(4), parallax_mas=q.plx.round(4), parallax_error_mas=q.parallax_error.round(4), temperature_K=q.teff.round(1), dust_A0=q.a0.round(4))).to_csv(out("similar_stars.csv"), index=False)

# ---- the images
def tangent(a, d):
    a, d, d0 = a * D, d * D, DEC * D; a = a - RA * D; c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a)
    return np.cos(d) * np.sin(a) / c / D * 3.6e6, (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a)) / c / D * 3.6e6

def moffat(p, x, y): return p[7] + p[0] * (1 + p[3] * (x - p[1]) ** 2 + p[4] * (y - p[2]) ** 2 + p[5] * (x - p[1]) * (y - p[2])) ** -p[6]

def load(name, field):
    path = keep(name + ".fits.fz", lambda: read(f"https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:CFHT/{name}.fits.fz")[1]); h = fits.open(path)
    im, wcs = h[HDU].data.astype(float), WCS(h[HDU].header); T = Time(h[0].header["MJD-OBS"] + 60 / 86400, format="mjd", scale="utc"); year = T.tdb.jyear
    b, a, d = get_body_barycentric("earth", T).xyz.to_value("AU"), RA * D, DEC * D
    pe, pn = b[0] * np.sin(a) - b[1] * np.cos(a), b[0] * np.cos(a) * np.sin(d) + b[1] * np.sin(a) * np.sin(d) - b[2] * np.cos(d)
    f = field; dt, plx = year - 2017.5, (f.parallax + BIAS).fillna(0).to_numpy(); E0, N0 = tangent(f.ra.to_numpy(), f.dec.to_numpy())
    E, N = E0 + f.pmra.fillna(0).to_numpy() * dt + plx * pe, N0 + f.pmdec.fillna(0).to_numpy() * dt + plx * pn                # where Gaia's straight path puts each star
    x, y = wcs.all_world2pix(f.ra + (E - E0) / 3.6e6 / np.cos(f.dec * D), f.dec + (N - N0) / 3.6e6, 0)
    return dict(im=im, wcs=wcs, year=year, pe=pe, pn=pn, E=E, N=N, x=np.asarray(x), y=np.asarray(y))

def measure(I, f, R=9):
    """centre of every star, two ways: a Moffat profile and a Gaussian-weighted mean (sigma 2.2 pixels)"""
    im, x, y = I["im"], I["x"], I["y"]; tree = cKDTree(np.c_[x, y]); yy, xx = np.mgrid[-R:R + 1, -R:R + 1]; m = np.hypot(xx, yy) <= R - .5; rows = []; g = f.g.to_numpy()
    for i in np.flatnonzero((x > 45) & (x < 2070) & (y > 15) & (y < 4600) & (g < 19.6)):
        X, Y = int(round(x[i])), int(round(y[i])); c = im[Y - R:Y + R + 1, X - R:X + R + 1]
        if c.shape != (2 * R + 1,) * 2 or c.max() > 50000 or c.min() <= 0: continue
        s = np.percentile(np.r_[c[0], c[-1], c[:, 0], c[:, -1]], 35); e = np.sqrt(np.maximum(c, 1) / 1.67 + (4 / 1.67) ** 2 + (.004 * np.maximum(c - s, 0)) ** 2); k, l = np.unravel_index(np.argmax(np.where(np.hypot(xx, yy) < 4, c, -1)), c.shape)
        try: r = least_squares(lambda p: ((moffat(p, xx, yy) - c) / e)[m], [c.max() - s, l - R, k - R, .09, .09, 0, 2.8, s], bounds=([0, -5, -5, .005, .005, -.5, 1.1, 0], [1e6, 5, 5, 1, 1, .5, 8, 1e5]), x_scale=[c.max() - s + 1, 1, 1, .05, .05, .05, 1, s + 1], max_nfev=60)
        except Exception: continue
        p = r.x; light = np.where(m, c - p[7], 0); u, v = p[1], p[2]
        for _ in range(25): W = np.exp(-((xx - u) ** 2 + (yy - v) ** 2) / (2 * 2.2 ** 2)) * light; u, v = u + 2 * (W * (xx - u)).sum() / W.sum(), v + 2 * (W * (yy - v)).sum() / W.sum()
        near = [j for j in tree.query_ball_point([x[i], y[i]], 19) if j != i]; dist = tree.query([x[i], y[i]], k=2)[0][1] * .185
        rows.append((f.source_id[i], g[i], f.bp_rp[i], f.ruwe[i], f.mp[i], np.hypot(f.pmra_error[i], f.pmdec_error[i]), dist, sum(10 ** (-.4 * (g[j] - g[i])) for j in near), I["E"][i], I["N"][i], X + p[1], Y + p[2], X + u, Y + v,
                     np.linalg.pinv(r.jac.T @ r.jac)[1, 1] ** .5, 2 * r.cost / (m.sum() - 8), c.max()))
    return pd.DataFrame(rows, columns="source_id G BP_RP ruwe gaia_multi_peak motion_error_mas_yr nearest_gaia_star_arcsec light_of_neighbours gaia_east_mas gaia_north_mas x_moffat y_moffat x_weighted y_weighted centre_error_pix fit_chi2 peak_counts".split())

def hidden(I, t, targets, clean, H=8):
    """add a second star image at fixed places around each star: which share of the light does it get?"""
    im, cd = I["im"], I["wcs"].pixel_scale_matrix * 3600; t = t.set_index("source_id"); psfs = t[t.index.isin(clean) & (t.G < 17.4)]; B = H + 8; q = np.arange(-B, B + 1); yb, xb = np.meshgrid(q, q, indexing="ij"); q = np.arange(-H, H + 1); yy, xx = np.meshgrid(q, q, indexing="ij"); mk = np.hypot(xx, yy) <= 7; res = {}
    for i in targets:
        r = t.loc[i]; p = psfs[psfs.index != i]; p = p.assign(d=np.hypot(p.x_moffat - r.x_moffat, p.y_moffat - r.y_moffat)).nsmallest(25, "d"); stack = []
        for s in p.itertuples():
            a, b = int(s.x_moffat), int(s.y_moffat)
            if a < 40 or b < 40 or a + 41 > im.shape[1] or b + 41 > im.shape[0]: continue
            z = map_coordinates(spline_filter(im[b - 40:b + 41, a - 40:a + 41], order=3), [yb + 40 + s.y_moffat - b, xb + 40 + s.x_moffat - a], order=3, prefilter=False); z = z - np.median(np.r_[z[0], z[-1], z[:, 0], z[:, -1]]); stack.append(z / z[B - 5:B + 6, B - 5:B + 6].sum())
        P = spline_filter(np.median(stack, 0), order=3); a, b = int(round(r.x_moffat)), int(round(r.y_moffat)); c = im[b - H:b + H + 1, a - H:a + H + 1]; e = np.sqrt(np.maximum(c, 1) / 1.67 + 6 + (.01 * np.maximum(c - 950, 0)) ** 2)[mk]; v = c[mk] / e
        psf = lambda x0, y0: map_coordinates(P, [yy - y0 + B, xx - x0 + B], order=3, prefilter=False)[mk] / e
        def solve(x0, y0, ex=None): A = np.array([psf(x0, y0), 1 / e] + ([psf(x0 + ex[0], y0 + ex[1])] if ex is not None else [])).T; k = np.linalg.lstsq(A, v, rcond=None)[0]; return ((A @ k - v) ** 2).sum(), k
        f = minimize(lambda w: solve(*w)[0], [r.x_moffat - a, r.y_moffat - b], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-3)); share = []
        for sep in SEPS:
            for th in ANGLES * D: ex = np.linalg.solve(cd, [sep * np.sin(th), sep * np.cos(th)]); k = minimize(lambda w: solve(*w, ex)[0], f.x, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-2, maxiter=80)); c2 = solve(*k.x, ex)[1]; share.append(c2[2] / c2[0])
        res[i] = np.array(share).reshape(len(SEPS), len(ANGLES))
    return res
SEPS, ANGLES = (.45, .6, .8, 1., 1.3), np.arange(12) * 30

def images():
    f = query("field"); I = {n: load(n, f) for n in IMAGES}; T = {n: measure(I[n], f) for n in IMAGES}
    t = pd.concat([T[n].assign(image=n[:-1]) for n in IMAGES]); t = t[(t.G < 18.8) & t.BP_RP.notna()]; col = ["image"] + [c for c in t if c != "image"]
    digits = dict(G=3, BP_RP=3, ruwe=3, motion_error_mas_yr=4, nearest_gaia_star_arcsec=2, light_of_neighbours=4, gaia_east_mas=3, gaia_north_mas=3, x_moffat=5, y_moffat=5, x_weighted=5, y_weighted=5, centre_error_pix=5, fit_chi2=2, peak_counts=0)
    t[col].round(digits).to_csv(out("cfht_stars.csv"), index=False)
    print("mid-exposure years and parallax factors", [(I[n]["year"], I[n]["pe"], I[n]["pn"]) for n in IMAGES])
    a, b = T[IMAGES[0]], T[IMAGES[1]]; ok = a[a.G.between(15.9, 17.3) & (a.ruwe < 1.2) & (a.gaia_multi_peak <= 5) & (a.light_of_neighbours < .05) & a.BP_RP.notna() & a.x_moffat.between(200, 1900) & a.y_moffat.between(300, 4300) & a.source_id.isin(b.source_id)]
    clean = ok[ok.nearest_gaia_star_arcsec > 2]; clean = clean[clean.source_id != 5626179249621353600]; me = a[a.source_id == STAR].iloc[0]; near = list(clean.assign(d=np.hypot(clean.x_moffat - me.x_moffat, clean.y_moffat - me.y_moffat)).nsmallest(24, "d").source_id)
    blends = [5626182311937807616, 5626176230264178432]; H = [hidden(I[n], T[n], [STAR] + blends + near, set(clean.source_id)) for n in IMAGES]; mean = lambda i: (H[0][i] + H[1][i]) / 2; O = np.array([mean(i) for i in near]); mid = np.median(O, 0); sd = 1.4826 * np.median(abs(O - mid), 0); rows = []
    for i in [STAR] + blends:
        for j, s in enumerate(SEPS):
            for k, th in enumerate(ANGLES): rows.append((i, s, th, round(100 * mean(i)[j, k], 3), round(100 * mid[j, k], 3), round(100 * sd[j, k], 3)))
    pd.DataFrame(rows, columns="source_id separation_arcsec angle_from_north_to_east_deg light_percent same_for_24_ordinary_stars_percent their_scatter_percent".split()).to_csv(out("hidden_star_search.csv"), index=False)

if __name__ == "__main__": passes(); similar_stars(); images()
