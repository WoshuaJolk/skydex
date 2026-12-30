"""2025 LP2 | Re-measure five DECam exposures. Python 3.10+, NumPy, SciPy, Astropy, requests.

    python measure.py > measurements.csv
    python measure.py --gaia > recalibrated.csv
    python measure.py --offline --cache path/to/2025 --cache path/to/2026

The first command downloads only the five public NOIRLab detector extensions
and uses the measured local Gaia DR3 translations below. --gaia recomputes
the translations using public Gaia DR3 or gaia.csv beside each year's FITS
files. Use separate directories for the two years if supplying gaia.csv.
--offline forbids requests. Cache defaults to ./lp2-inputs.

The search coordinates came from the MPC + Rubin fit. This is a retrospective
measurement check on five selected exposures, not a blind search or orbit fit.
S/N is forced at the prediction. The coordinates come from a separate free
centroid fit. The final June visit is marginal and excluded from the main fit.
"""
import argparse
import csv
import io
import sys
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

# NOIRLab archive stem, parent file identifier, HDU, detector, predicted
# RA and Dec (deg), measured Gaia shift from header WCS (zero-based pixels).
VISITS = [
    ("c4d_251010_022101_ooi_i_dts", "3f867c7fe1d02f5c13a086cb05fc5081", 6, "S27",
     318.6343686586019, -11.971473095115712, -0.2082958230, 0.0798663891),
    ("c4d_260512_083232_ooi_r_dts", "622e52f99bf57ec79eb8096bd8cf5f42", 26, "S2",
     321.94988231834924, -10.985199185235253, -0.2385444678, -0.1622958236),
    ("c4d_260512_085200_ooi_i_dts", "79e3470d97c52dae812b1a4f9bbe645e", 26, "S2",
     321.9499242299551, -10.985163629471020, -0.2318880255, -0.1001036262),
    ("c4d_260626_060810_ooi_r_dts", "3344cbb03c87d0931054889464e89fea", 25, "S1",
     321.7309220403697, -10.992166553500601, -0.3468320233, 0.0543464938),
    ("c4d_260626_064949_ooi_r_dts", "782e5fc668f5e0178354f452f3d67ce6", 25, "S1",
     321.73055591341085, -10.992249751146220, -0.2944885157, 0.0268598745),
]


def input_file(args, names, url, form=None):
    for folder in args.cache:
        for name in names:
            if (folder / name).is_file():
                return folder / name
    if args.offline:
        raise FileNotFoundError(names[0])
    res = requests.get(url, timeout=180) if form is None else requests.post(url, data=form, timeout=180)
    res.raise_for_status()
    if form is None:
        with fits.open(io.BytesIO(res.content)) as hd:
            if len(hd) != 2 or res.content[:6] != b"SIMPLE" or len(res.content) % 2880:
                raise ValueError("Expected primary header and a single complete detector")
    elif not res.text.lower().startswith("ra,dec,"):
        raise ValueError("Unexpected Gaia response")
    dest = args.cache[0] / names[0]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(res.content)
    return dest


def calibration(args, folder, year, wcs, image, centre, mjd, fwhm):
    """Median displacement of the 40 nearest eligible proper-motion stars."""
    ra0, de0, radius = {2025: (318.6, -12., .35), 2026: (321.8, -11., .55)}[year]
    query = ("SELECT ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaiadr3.gaia_source "
             f"WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra0},{de0},{radius}))")
    path = folder / "gaia.csv"
    if not path.exists():
        path = input_file(args, [f"gaia-{year}.csv"], "https://gea.esac.esa.int/tap-server/tap/sync",
                          dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=query, MAXREC=50000))
    with path.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    ra, de, pmx, pmy, mag, valid = np.array([
        (float(r["ra"]), float(r["dec"]), float(r["pmra"] or 0), float(r["pmdec"] or 0),
         float(r["phot_g_mean_mag"] or 99), bool(r["pmra"] and r["pmdec"])) for r in rows]).T
    dt = (mjd - 57388) / 365.25 / 3600000
    x, y = wcs.world_to_pixel_values(ra + pmx*dt/np.cos(np.radians(de)), de + pmy*dt)
    coords = np.column_stack([x, y])
    isolated = cKDTree(coords).query(coords, k=2)[0][:, 1] > 26
    ok = isolated & (valid > 0) & (mag > 16.3) & (mag < 19.9)
    shifts = []
    yy, xx = np.mgrid[-11:12, -11:12]
    for i in np.argsort(np.linalg.norm(coords-centre, axis=1)):
        if not ok[i] or not (14 < x[i] < image.shape[1]-14 and 14 < y[i] < image.shape[0]-14):
            continue
        u, v = round(x[i]), round(y[i])
        patch = image[v-11:v+12, u-11:u+12]
        d = np.hypot(xx+u-x[i], yy+v-y[i])
        z = (patch - np.median(patch[d > 9])) * (d < min(8, 1.55*fwhm))
        if patch.max() > 31000 or not np.isfinite(z).all() or z.sum() <= 0:
            continue
        shift = np.array([(z*xx).sum(), (z*yy).sum()])/z.sum() + [u,v] - coords[i]
        if np.linalg.norm(shift) < 2:
            shifts.append(shift)
        if len(shifts) == 40:
            break
    if len(shifts) < 8:
        raise ValueError("Insufficient isolated Gaia references")
    return np.median(shifts, axis=0)


def measure(args, visit):
    name, md5, hdu, detector, ra0, de0, dx, dy = visit
    path = input_file(args, [f"{name}_{hdu}.fits", f"{name}.fits"],
                      f"https://astroarchive.noirlab.edu/api/retrieve/{md5}/?hdus=0,{hdu}")
    with fits.open(path) as hd:
        primary = hd[0].header
        ccd = hd[detector]
        image = ccd.data.astype(float)
        wcs = WCS(ccd.header)
        fwhm = ccd.header["FWHM"]
    mid = Time(Time(primary["DATE-OBS"], scale="utc").mjd + primary["EXPTIME"]/172800,
               format="mjd", scale="utc")
    if mid.strftime("%y%m%d") != name[4:10]:
        raise ValueError(f"Unexpected observation date in {path}")
    centre = np.array(wcs.world_to_pixel_values(ra0, de0))
    if args.gaia:
        dx, dy = calibration(args, path.parent, mid.datetime.year, wcs, image, centre, mid.mjd, fwhm)
    a, b = centre + [dx,dy]
    iy, ix = np.mgrid[-15:16, -15:16]
    x, y = ix+round(a)-a, iy+round(b)-b
    radius = np.hypot(x, y)
    sigma = fwhm/2.35482

    def psf(u=0., v=0., scale=1.):
        g = np.exp(-((x-u)**2 + (y-v)**2)/(2*(scale*sigma)**2))
        return g/g.sum()

    def stamp(i, j):
        u, v = round(a)+32*i, round(b)+32*j
        if 15 <= u < image.shape[1]-15 and 15 <= v < image.shape[0]-15:
            patch = image[v-15:v+16, u-15:u+16]
            if np.isfinite(patch).all():
                return patch - np.median(patch[radius > 10])
        return None

    kernel = psf()
    weights = kernel / (kernel*kernel).sum()
    target = stamp(0, 0)
    if target is None:
        raise ValueError(f"No usable target stamp in {path}")
    grid = range(-20, 21)
    controls = np.array([(p*weights).sum() for i in grid for j in grid
                         if (i or j) and (p := stamp(i,j)) is not None])
    baseline = np.median(controls)
    noise = 1.4826*np.median(abs(controls-baseline))
    flux = (target*weights).sum() - baseline
    core = radius < min(8, 4*sigma)

    def residual(q):
        return (target - q[0]*psf(q[1], q[2], q[4] if len(q)==5 else 1.) - q[3])[core]

    lower, upper = [0,-6,-6,-np.inf], [np.inf,6,6,np.inf]
    fixed = least_squares(residual, [max(1.,flux),0,0,0], bounds=(lower,upper))
    free = least_squares(residual, [*fixed.x,1.], bounds=(lower+[.25],upper+[3.]))
    if not fixed.success or not free.success:
        raise RuntimeError(f"Fit failed for {name}")
    ra, dec = wcs.pixel_to_world_values(*(centre + fixed.x[1:3]))
    snr, width = flux/noise, free.x[4]
    return [name, mid.isot, detector, f"{ra:.9f}", f"{dec:.9f}", f"{snr:.4f}",
            f"{width:.4f}", len(controls), int(np.sum(controls>=flux+baseline)),
            "selected" if snr >= 6 and .7 < width < 1.5 else "excluded"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, action="append", help="Local CCD directory, repeatable")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--gaia", action="store_true", help="Re-estimate local Gaia translations")
    args = parser.parse_args()
    args.cache = args.cache or [Path("lp2-inputs")]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["image","mid_utc","chip","ra_deg","dec_deg","forced_snr","width_ratio",
                     "controls","as_bright","main_fit"])
    for item in VISITS:
        writer.writerow(measure(args,item))
