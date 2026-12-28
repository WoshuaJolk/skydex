#!/usr/bin/env python3
"""Download the raw Gaia DR4 files and write the small tables used by the other scripts.
Not needed to rerun the analysis: the tables are included. Needs astropy and a network connection.
    python3 fetch_gaia.py            star itself and the 8 comparison spectra
    python3 fetch_gaia.py --all      also all 89 comparison stars (for match_stars.py)
"""
import csv, io, os, sys, time, urllib.parse, urllib.request, warnings, zipfile
import numpy as np
from astropy.io.votable import parse
warnings.simplefilter("ignore")
STAR = "4306843262838331008"
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw")
KEEP = ["c33", "c47", "c51", "c53", "c59", "c64", "c86", "c87"]

def get(source, kind):
    path = os.path.join(RAW, f"{source}-{kind}.zip")
    url = "https://gea.esac.esa.int/data-server/data?" + urllib.parse.urlencode(dict(ID=f"Gaia DR4 {source}",
          RETRIEVAL_TYPE=kind, DATA_STRUCTURE="DATAMODEL_GAIA", FORMAT="votable", USE_ZIP_ALWAYS="true"))
    for _ in range(6):
        if os.path.exists(path): break
        try:
            data = urllib.request.urlopen(url, timeout=120).read()
            zipfile.ZipFile(io.BytesIO(data)); os.makedirs(RAW, exist_ok=True); open(path, "wb").write(data)
        except Exception as err: print(source, kind, err); time.sleep(10)
    z = zipfile.ZipFile(path); return parse(io.BytesIO(z.read(z.namelist()[0]))).get_first_table().to_table()

num = lambda x: np.ma.filled(np.ma.asarray(x, float), np.nan)

def positions():
    """One line per pass over the star: weighted mean of the CCD readings used by Gaia's own solution."""
    out = []
    for r in get(STAR, "EPOCH_ASTROMETRY"):
        y, e = num(r["centroid_pos_al"]), num(r["centroid_pos_error_al"])
        t = (num(r["obs_time_tcb"]) + float(r["obs_time_bary_corr"])) * 1e-9 / 86400 - 7.5 * 365.25   # days from 2017.5
        use = np.array([bool(u) for u in np.atleast_1d(r["used_by_agis_al"])]) & np.isfinite(y) & np.isfinite(e)
        if use.sum() < 3: continue
        bad = use & (np.abs(y - np.median(y[use])) / e >= 4); use &= ~bad          # rejects one reading (2018.65)
        w = 1 / e[use] ** 2; psi = np.radians(num(r["scan_pos_angle"])[use]); mean = lambda v: (w * v).sum() / w.sum()
        out.append((mean(t[use]), np.degrees(np.angle(np.exp(1j * psi).mean())) % 360, float(r["parallax_factor_al"]),
                    mean(y[use]), w.sum() ** -.5, int(use.sum()), int(bad.sum())))
    out.sort()
    with open(os.path.join(HERE, "gaia_passes.csv"), "w") as f:
        f.write("days_from_2017.5,scan_angle_deg,parallax_factor,position_mas,error_mas,readings,rejected\n")
        for o in out: f.write("%.5f,%.5f,%.6f,%.5f,%.5f,%d,%d\n" % o)

def spectra():
    t = get(STAR, "EPOCH_SPECTRUM_RVS"); order = np.argsort(num(t["obs_time_rv"]))
    F = np.array([num(t[int(i)]["flux"]) for i in order]); E = np.array([num(t[int(i)]["flux_error"]) for i in order])
    bad = ~np.isfinite(F) | ~np.isfinite(E) | (E <= 0); F[bad] = np.nan; E[bad] = np.nan
    for name, a in (("spectra_flux.csv", F), ("spectra_error.csv", E)):
        with open(os.path.join(HERE, name), "w") as f:
            f.write("wavelength_nm," + ",".join(f"s{i + 1}" for i in range(len(a))) + "\n")
            for k in range(a.shape[1]): f.write("%.3f," % (846 + .025 * k) + ",".join("" if np.isnan(v) else "%.3f" % v for v in a[:, k]) + "\n")
    with open(os.path.join(HERE, "spectra_times.csv"), "w") as f:
        f.write("spectrum,days_from_2017.5,transit_id,ccds_deblended\n")
        for i, j in enumerate(order): r = t[int(j)]; f.write("s%d,%.5f,%d,%d\n" % (i + 1, float(r["obs_time_rv"]) - 7.5 * 365.25, r["transit_id"], r["deblended_ccds"]))

def comparison(names):
    """Mean spectra of bright stars of known temperature, divided by a straight line through line-free windows."""
    wl = 846 + .025 * np.arange(961); out = {}
    win = (abs(wl - 852.6) < .4) | (abs(wl - 857.6) < .7) | (abs(wl - 862.9) < .7) | (abs(wl - 869.2) < .6) | (abs(wl - 848.8) < .3)
    for r in csv.DictReader(open(os.path.join(HERE, "comparison_stars.csv"))):
        if r["name"] not in names and names != "all": continue
        y = num(get(r["source_id"], "MEAN_SPECTRUM_RVS")[0]["flux"]); ok = np.isfinite(y); y = np.interp(wl, wl[ok], y[ok])
        out[r["name"]] = y / np.polyval(np.polyfit(wl[win] - 858, y[win], 1), wl - 858)
    return out

if __name__ == "__main__":
    positions(); spectra()
    for names, path in [(KEEP, "comparison_spectra.csv")] + ([("all", "raw/comparison_all.csv")] if "--all" in sys.argv else []):
        c = comparison(names)
        with open(os.path.join(HERE, path), "w") as f:
            f.write("wavelength_nm," + ",".join(c) + "\n")
            for k in range(961): f.write("%.3f," % (846 + .025 * k) + ",".join("%.4f" % v[k] for v in c.values()) + "\n")
