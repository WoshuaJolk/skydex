#!/usr/bin/env python3
"""Download the Gaia DR4 data and write the four tables used by the other scripts. Not needed to rerun the analysis.
Needs numpy, scipy, pandas, astropy and a network connection. Raw downloads are kept in raw/."""
import io, os, time, urllib.parse, urllib.request, warnings, zipfile
import numpy as np, pandas as pd
from astropy.io.votable import parse
from scipy.spatial import cKDTree
warnings.simplefilter("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw"); out = lambda f: os.path.join(HERE, f)
STAR, NEIGHBOUR, RA, DEC = 5703765158055858944, 5703765158055859456, 129.038856, -20.063212
CONE = "1=contains(point(ra,dec),circle(129.0389,-20.0632,%g))"; COLS = "source_id,ra,dec,parallax,parallax_error,tentative_parallax_bias,pmra,pmdec,pmra_error,pmdec_error,phot_g_mean_mag,bp_rp,ruwe"
QUERY = {
 "colour_near": f"select {COLS} from gaiadr4.gaia_source where {CONE % 4} and parallax between 0.68 and 1.25 and bp_rp between 0.8 and 1.2 and phot_g_mean_mag<18.5",
 "colour_far": f"select {COLS} from gaiadr4.gaia_source where {CONE % 4} and parallax between 0.3 and 0.68 and bp_rp between 0.9 and 1.08 and phot_g_mean_mag<17.3 and parallax_over_error>8",
 "field": f"select {COLS} from gaiadr4.gaia_source where {CONE % 2} and phot_g_mean_mag between 14.5 and 18.6 and parallax between -0.3 and 1.2"}

def download(url, path, data=None):
    for _ in range(8):
        if os.path.exists(path): return path
        try:
            b = urllib.request.urlopen(url, data=data, timeout=180).read()
            if b.lstrip()[:1] == b"<": raise OSError("server busy")
            os.makedirs(RAW, exist_ok=True); open(path, "wb").write(b)
        except Exception as err: print(path, err); time.sleep(12)
    raise SystemExit("download failed: " + path)

def table(name):
    form = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=200000, QUERY=QUERY[name])).encode()
    q = pd.read_csv(download("https://gea.esac.esa.int/tap-server/tap/sync", os.path.join(RAW, name + ".csv"), form))
    q["plx"] = q.parallax - q.tentative_parallax_bias.fillna(-.058); return q          # Gaia's own correction, star by star

def passes():
    url = "https://gea.esac.esa.int/data-server/data?" + urllib.parse.urlencode(dict(ID=f"Gaia DR4 {STAR}", RETRIEVAL_TYPE="EPOCH_ASTROMETRY", DATA_STRUCTURE="DATAMODEL_GAIA", FORMAT="votable", USE_ZIP_ALWAYS="true"))
    z = zipfile.ZipFile(download(url, os.path.join(RAW, f"{STAR}-EPOCH_ASTROMETRY.zip"))); num = lambda x: np.ma.filled(np.ma.asarray(x, float), np.nan); rows = []
    for r in parse(io.BytesIO(z.read(z.namelist()[0]))).get_first_table().to_table():
        y, e = num(r["centroid_pos_al"]), num(r["centroid_pos_error_al"]); use = np.array([bool(u) for u in np.atleast_1d(r["used_by_agis_al"])]) & np.isfinite(y) & np.isfinite(e)
        if use.sum() < 3: continue
        use &= ~(np.abs(y - np.median(y[use])) / e >= 4); w = 1 / e[use] ** 2; mean = lambda v: (w * v).sum() / w.sum(); psi = np.radians(num(r["scan_pos_angle"])[use])
        t = (num(r["obs_time_tcb"])[use] + float(r["obs_time_bary_corr"])) * 1e-9 / 86400 - 7.5 * 365.25
        rows.append((mean(t), np.degrees(np.angle(np.exp(1j * psi).mean())), float(r["parallax_factor_al"]), mean(y[use]), w.sum() ** -.5, use.sum()))
    pd.DataFrame(sorted(rows), columns="days_from_2017.5 scan_angle_deg parallax_factor position_mas error_mas readings".split()).round(6).to_csv(out("gaia_passes.csv"), index=False)

def colour_stars():
    keep = []
    for name, lo, hi, width in (("near", .8, 1.25, .06), ("far", .5, .68, .03)):
        q = table("colour_" + name); q = q[q.plx.between(lo, hi) & (abs(q.bp_rp - .98694) < width) & (q.phot_g_mean_mag < 18)]
        keep.append(pd.DataFrame(dict(sample=name, parallax_mas=q.plx.round(4), parallax_error_mas=q.parallax_error.round(4), G=q.phot_g_mean_mag.round(3), BP_RP=q.bp_rp.round(4))))
    pd.concat(keep).to_csv(out("same_colour_stars.csv"), index=False)

def neighbours():
    f = table("field"); x, y = (f.ra - RA) * np.cos(np.radians(f.dec)) * 3600, (f.dec - DEC) * 3600
    ok = ~f.source_id.isin([STAR, NEIGHBOUR]) & (f.ruwe < 1.4) & (f.phot_g_mean_mag < 18.5) & (np.hypot(x, y) < 7200); f, xy = f[ok].reset_index(drop=True), np.c_[x, y][ok.to_numpy()]
    near = np.hypot(f.pmra + 4.2017, f.pmdec - 3.0351) < .5
    f[near][["source_id", "phot_g_mean_mag", "plx", "parallax_error", "pmra", "pmdec"]].round(4).to_csv(out("stars_with_similar_motion.csv"), index=False)
    i, j = cKDTree(xy).query_pairs(60, output_type="ndarray").T; g = f.phot_g_mean_mag.to_numpy(); swap = g[i] > g[j]; i, j = np.where(swap, j, i), np.where(swap, i, j)      # i is the brighter one
    a, b = f.iloc[i].reset_index(drop=True), f.iloc[j].reset_index(drop=True)
    p = pd.DataFrame(dict(separation_arcsec=np.hypot(*(xy[i] - xy[j]).T), G_bright=a.phot_g_mean_mag, G_faint=b.phot_g_mean_mag, parallax_bright=a.plx, motion_difference=np.hypot(a.pmra - b.pmra, a.pmdec - b.pmdec), parallax_difference=abs(a.plx - b.plx), parallax_difference_error=np.hypot(a.parallax_error, b.parallax_error)))
    p = p[(p.G_bright < 17.4) & (p.G_faint > 16.5) & (p.motion_difference < .3) & (p.parallax_difference < 2 * p.parallax_difference_error) & p.parallax_bright.between(.2, .55)]
    p.round(4).sort_values("separation_arcsec").to_csv(out("close_pairs.csv"), index=False)

if __name__ == "__main__": passes(); colour_stars(); neighbours()
