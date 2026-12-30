"""From TESS image cutouts (TESScut, 11 x 11 pixels) to the light curves around the dips.
Usage: python3 tess_photometry.py CUTOUT_FOLDER OUT_FOLDER     (cutouts named STAR_sSECTOR.zip)
Brightness: sum of 3 x 3 pixels around the star minus the sky (median of the darkest 30 percent of the pixels farther than 3 pixels).
Each dip: divided by a parabola through the light before and after it. Times are corrected to the centre of mass of the Solar System."""
import csv, glob, io, os, re, sys, warnings, zipfile
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))


def stars():
    return {r["star"].replace("TOI-", ""): r for r in csv.DictReader(open(os.path.join(HERE, "stars.csv")))}


def light_curve(path, ra, dec):
    z = zipfile.ZipFile(path)
    h = fits.open(io.BytesIO(z.read([x for x in z.namelist() if x.endswith(".fits")][0])))
    d, w = h[1].data, WCS(h[2].header)
    t, tc, F = d["TIME"].astype(float), d["TIMECORR"].astype(float), d["FLUX"].astype(float)
    ok = (d["QUALITY"] == 0) & np.isfinite(t) & (np.nansum(F, (1, 2)) != 0)
    t, tc, F = t[ok], tc[ok], F[ok]
    k = max(1, len(t) // 60)
    r = get_body_barycentric("earth", Time(t[::k] + 2457000, format="jd", scale="tdb")).xyz.to_value("m") / 2.99792458e8
    a, b = np.radians(ra), np.radians(dec)
    n = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
    if np.nanmax(abs(tc)) > 0:  # the cutout's correction is for the image centre: replace it by the star's own
        t = t - tc + np.interp(t, t[::k], r.T @ n) / 86400
    x0, y0 = map(float, w.all_world2pix(ra, dec, 0))
    med = np.nanmedian(F, 0)
    yy, xx = np.mgrid[:F.shape[1], :F.shape[2]]
    far = np.hypot(xx - x0, yy - y0) > 3
    dark = far & (med <= np.nanpercentile(med[far], 30))
    ap = (abs(xx - round(x0)) <= 1) & (abs(yy - round(y0)) <= 1)
    return t, np.nansum((F - np.nanmedian(F[:, dark], 1)[:, None, None])[:, ap], 1)


def around_dips(t, f, P, T0, length, off=0.0):
    """hours from the expected dip, brightness change in ppm, its error, number of the dip, time"""
    h, E = length / 2, np.round((t - T0 - off) / P)
    X, out = (t - T0 - off - E * P) * 24, []
    for e in np.unique(E):
        m = (E == e) & (abs(X) < 3.5 * h)
        x, o = X[m], abs(X[m]) > 1.3 * h
        if (abs(x) < .6 * h).sum() < 2 or (x[o] < 0).sum() < 3 or (x[o] > 0).sum() < 3:
            continue
        y, g = f[m] / np.median(f[m][o]), np.ones(len(x), bool)
        for _ in range(3):
            r = y / np.polyval(np.polyfit(x[o & g], y[o & g], 2), x) - 1
            s = 1.4826 * np.median(abs(r[o & g]))
            g = ~(o & (abs(r) > 4 * s))
        out += list(zip(x[g], r[g] * 1e6, [s * 1e6] * g.sum(), [int(e)] * g.sum(), t[m][g]))
    return out


if __name__ == "__main__":
    level = []
    for k, r in stars().items():
        P, T0, L = float(r["period_d"]), float(r["dip_time_btjd"]), float(r["length_h"])
        curves, rows = {}, []
        for p in glob.glob(f"{sys.argv[1]}/{k}_s*.zip"):
            curves[int(re.search(r"_s(\d+)\.", p)[1])] = light_curve(p, float(r["ra"]), float(r["dec"]))
        typical = np.median([np.median(f) for t, f in curves.values()])
        for sec, (t, f) in sorted(curves.items()):
            # a sector whose light in the 3 x 3 pixels is off by more than 20 percent has a neighbour spilling in or the star at an edge
            rel = np.median(f) / typical
            used = abs(rel - 1) < .2
            level.append((r["star"], sec, f"{rel:.3f}", "yes" if used else "no"))
            if not used:
                continue
            q = around_dips(t, f, P, T0, L)
            cad = np.median(np.diff(t)) * 1440
            rows += [(sec, n, f"{a:.6f}", f"{x:.4f}", f"{y:.0f}", f"{s:.0f}", f"{cad:.1f}") for x, y, s, n, a in q]
        with open(f"{sys.argv[2]}/dips_toi{k}.csv", "w", newline="") as g:
            w = csv.writer(g); w.writerow("sector,dip_number,time_btjd,hours_from_expected_dip,change_ppm,error_ppm,cadence_min".split(",")); w.writerows(rows)
    with open(f"{sys.argv[2]}/brightness.csv", "w", newline="") as g:
        w = csv.writer(g); w.writerow(["star", "sector", "light_in_aperture", "used"]); w.writerows(level)
