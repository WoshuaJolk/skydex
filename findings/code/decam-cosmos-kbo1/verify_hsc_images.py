"""Local HSC image checks at eight predictions made with the entire night omitted.

Inputs are public HSC PDR3 cutouts. The diagonal variance is a working weight.
No inference of Gaussian detection significance or survey completeness is made.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import warnings

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.ndimage import binary_erosion, gaussian_filter, map_coordinates
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
PIX = .168
Y, X = np.mgrid[-59:60, -59:60].astype(float)
R = np.hypot(X, Y) * PIX
CRITICAL = ("BAD", "SAT", "CR", "EDGE", "INTRP", "NO_DATA")


def mad(values):
    return 1.4826 * np.nanmedian(np.abs(values - np.nanmedian(values)))


def load(path):
    with fits.open(path, memmap=False) as ff:
        image, mask, var = (f.data.astype(t) for f, t in zip(ff[1:4], (float, np.int64, float)))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FITSFixedWarning)
            w = WCS(ff[1].header)
        m = ff[2].header
        critical = sum(1 << m["MP_" + flag] for flag in CRITICAL)
        detected = sum(1 << m["MP_" + flag] for flag in ("DETECTED", "DETECTED_NEGATIVE") if "MP_" + flag in m)
        keep = np.isfinite(image) & np.isfinite(var) & (var > 0) & ((mask & critical) == 0)
        h = ff[0].header
        # Coadds give FLUXMAG0 directly. Visit MAGZERO refers to a count rate.
        flux0 = h["FLUXMAG0"] if "FLUXMAG0" in h else h["EXPTIME"] * 10**(.4*h["MAGZERO"])
        return image, var, keep, keep & ((mask & detected) == 0), w, flux0


def high_pass(data):
    image, var, _, keep, _, _ = data
    x = np.where(keep, image, 0)
    bg = gaussian_filter(x, 1.2) / np.maximum(gaussian_filter(keep.astype(float), 1.2), 1.e-6)
    hp = np.where(keep, (x - bg) / np.sqrt(np.maximum(var, 1.e-6)), 0.)
    return hp, binary_erosion(keep, iterations=2) & (abs(hp) < 3)


def correlation(science, template):
    a, ok = high_pass(science)
    b, valid = high_pass(template)
    y, x = np.indices(a.shape)
    u, v = template[4].world_to_pixel_values(*science[4].pixel_to_world_values(x, y))
    valid = map_coordinates(valid.astype(float), [v, u], order=1) > .99
    b = map_coordinates(b, [v, u], order=3)
    scores = []
    for dx, dy in [(0, 0), (3, 2), (-3, -2), (5, -1), (-5, 1), (3, -5), (-3, 5), (6, 6), (-6, -6)]:
        m = ok & np.roll(valid, (dy, dx), axis=(0, 1))
        m[:8] = m[-8:] = m[:, :8] = m[:, -8:] = False
        scores.append(np.corrcoef(a[m], np.roll(b, (dy, dx), axis=(0, 1))[m])[0, 1])
    return scores[0], max(abs(x) for x in scores[1:])


def resample(data, ra, dec):
    im, var, valid, _, wcs, _ = data
    x, y = wcs.world_to_pixel_values(ra, dec)
    def warp(arr):
        return map_coordinates(arr, [y, x], order=1, mode="constant", cval=0.)
    # Every contributing native pixel must be good. Interpolated variance is
    # a weight proxy only. Account for residual noise with local controls.
    mask = warp(valid.astype(float)) > .99999
    amp = np.where(mask, warp(np.where(valid, im, 0.)), np.nan)
    weight_var = np.where(mask, warp(np.where(valid, var, 0.)), np.nan)
    return amp - np.nanmedian(amp), weight_var


def match(sci, ref, scale):
    valid = np.isfinite(sci) & np.isfinite(ref)
    rms = mad(ref)
    source = valid & (R >= .72) & (R <= 10.) & (ref > 3.5 * rms)
    if source.sum() < 12:
        source = valid & (R >= 1.2) & (R <= 10.) & (ref > 2. * rms)
    bg = valid & (R >= 2.5) & (R < 9.5) & (abs(ref) < 2.5 * rms)
    if source.sum() < 8 or bg.sum() < 30:
        raise ValueError("Insufficient field signal for template scaling")
    best = None
    for blur in (0., .5, .9, 1.3, 1.8, -.5, -.9, -1.3, -1.8):
        s = gaussian_filter(np.nan_to_num(sci), max(0., -blur))
        t = gaussian_filter(np.nan_to_num(ref), max(0., blur))
        good = valid & (gaussian_filter(valid.astype(float), abs(blur)) > .999)
        fg, sky = good & source, good & bg
        if fg.sum() < 8 or sky.sum() < 30:
            continue
        diff = s - scale*t
        bias = np.median(diff[sky])
        diff -= bias
        merit = np.sqrt(np.mean(diff[fg]**2)) / max(mad(diff[sky]), 1.e-10)
        if best is None or merit < best[0]:
            best = (merit, scale, blur, *[np.where(good, z, np.nan) for z in (s, scale*t+bias, diff)])
    if best is None:
        raise ValueError("No suitable PSF match")
    return best[1:]


def filter_score(diff, var, sigma, cx, cy):
    dist = (X-cx)**2 + (Y-cy)**2
    m = (dist < (3.5*sigma)**2) & np.isfinite(diff) & np.isfinite(var) & (var > 0)
    if m.sum() < 15:
        return np.nan
    p = np.exp(-.5 * dist[m] / sigma**2)
    return np.sum(diff[m] * p / var[m]) / np.sqrt(np.sum(p*p / var[m]))


def fit_offset(diff, sigma, cat):
    # Fit the residual independently of the catalogue centroid, restricted to the central area.
    m = (R < 1.2) & np.isfinite(diff)
    def residual(p):
        a, x, y, b = p
        return a * np.exp(-.5 * ((X[m]-x)**2 + (Y[m]-y)**2) / sigma**2) + b - diff[m]
    sol = least_squares(residual, [np.max(diff[m]), 0., 0., 0.],
                        bounds=([0., -3.5, -3.5, -np.inf], [np.inf, 3.5, 3.5, np.inf]))
    if not sol.success:
        raise ValueError(sol.message)
    return np.linalg.norm(np.array([-sol.x[1], sol.x[2]]) * PIX - cat)


def measure(row, path, prediction, rng, check_hash):
    frames = []
    for key in ["science", "template"]:
        p = path / row[key + "_file"]
        if check_hash and hashlib.sha256(p.read_bytes()).hexdigest() != row[key + "_sha256"]:
            raise ValueError(f"Different cutout bytes for {p.name}")
        frames.append(load(p))
    corr, control = correlation(*frames)
    # Convert the Gaia-frame prediction back to the native HSC WCS.
    ra0, dec0 = prediction["ra_pred"], prediction["dec_pred"]
    ra = ra0 - (X*PIX + float(row["med_dra_gaia_minus_hsc_as"])) / (3600*np.cos(np.deg2rad(dec0)))
    dec = dec0 + (Y*PIX - float(row["med_ddec_gaia_minus_hsc_as"])) / 3600.
    (sc, vs), (tm, vt) = [resample(v, ra, dec) for v in frames]
    scale, blur, sci, ref, diff = match(sc, tm, frames[0][5] / frames[1][5])
    sigma = np.hypot(float(row["seeing_arcsec"])/(2.35482*PIX), min(blur, 0.))
    var = vs + scale**2 * vt
    raw = filter_score(diff, var, sigma, 0., 0.)
    if not np.isfinite(raw):
        raise ValueError("Masked prediction")
    null = []
    for _ in range(2500):
        dx, dy = rng.uniform(-42., 42., size=2)
        if 14 <= np.hypot(dx, dy) <= 42:
            value = filter_score(diff, var, sigma, dx, dy)
            if np.isfinite(value):
                null.append(value)
        if len(null) == 300:
            break
    null = np.array(null)
    if len(null) < 300 or mad(null) == 0:
        raise ValueError("Insufficient controls")
    local = (raw - np.median(null)) / mad(null)
    cat = np.array([prediction["obs_minus_pred_ra_as"], prediction["obs_minus_pred_dec_as"]])
    fields = dict(day=row["day"], filter=row["filter"], reference="off-date" if row["reference"].startswith("CORR") else "coadd",
                  separation_arcsec=round(prediction["sep_2d_as"], 4),
                  raw_diagonal_score=round(raw, 2), local_MAD_score=round(local, 2),
                  control_median=round(np.median(null), 4), control_scale=round(mad(null), 4),
                  controls=len(null), at_least_target=int((null >= raw).sum()),
                  zero_lag_corr=round(corr, 4), max_abs_shifted_corr=round(control, 4),
                  invalid_pixels_inner_1as=int(np.sum((R < 1) & ~np.isfinite(diff))),
                  catalog_minus_diff_arcsec=round(fit_offset(diff, sigma, cat), 4),
                  template_scale=round(scale, 6), signed_blur_pixels=blur)
    return fields, (sci, ref, diff)


def stretch(frame):
    return np.clip(.20 + (frame - np.nanmedian(frame)) / (10*mad(frame)), 0., 1.)


def render(out, records, frames):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    cmap = plt.get_cmap("inferno").copy()
    cmap.set_bad("#4e545d")
    fig, axes = plt.subplots(3, 8, figsize=(14, 6.35), dpi=108)
    fig.subplots_adjust(left=.085, bottom=.155, right=.985, top=.755, wspace=.045, hspace=.06)
    ink = "#162e44"
    fig.text(.028, .925, "CKB1301    /    Eight Subaru nights", fontsize=18, color=ink, weight="bold")
    fig.text(.028, .861, "Each panel is centred on the orbit prediction with that night omitted.  North is up and east is left.",
             color="#485d74", fontsize=11)
    for i, (row, images) in enumerate(zip(records, frames)):
        for j, frame in enumerate(images):
            ax = axes[j, i]
            ax.imshow(stretch(frame)[30:89, 30:89], cmap=cmap, origin="lower", vmin=0., vmax=1.)
            ax.set(xticks=[], yticks=[])
            for sp in ax.spines.values():
                sp.set_visible(False)
            if i == 0:
                ax.set_ylabel(["Science", "Reference", "Difference"][j], rotation=0, ha="right", va="center",
                              color=ink, fontsize=11, labelpad=5)
        axes[0,i].set_title(f"{row['day'][5:]}   {row['filter'][4:]}", color=ink, fontsize=11, weight="bold")
        axes[2,i].set_xlabel(f"{row['reference']}   ·   {row['local_MAD_score']:.1f}", fontsize=10, color=ink)
        if row["day"] in ("2020-01-03", "2020-01-22"):
            name = row["day"].replace("-", "")
            suffix = row["filter"][4]
            s = stretch(images[2])[::-1]
            rgb = (cmap(np.ma.masked_invalid(s))[:, :, :3] * 255).astype("uint8")
            Image.fromarray(rgb).resize((512, 512), Image.Resampling.BILINEAR).save(
                out/f"subaru_{name}_{suffix}_diff.webp", quality=86, method=6)
    fig.text(.028, .038, "December 2019 and January 2020   •   10″ fields   •   Grey shows masked pixels. Labels give reference type and local MAD score (six coadds share science-frame noise).",
             fontsize=9.5, color="#485d74")
    path = out / "subaru_8night_heldout_diff_qa.webp"
    for quality in (86, 78, 70, 60, 50):
        fig.savefig(path, format="webp", pil_kwargs={"quality":quality, "method":6})
        if path.stat().st_size <= 150*1024:
            break
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fits-dir", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--check-hashes", action="store_true")
    args = parser.parse_args()
    args.out_dir.mkdir(exist_ok=True, parents=True)
    data = json.loads((HERE / "results_7yr_recovery.json").read_text())
    predictions = data["leave_one_night_out_subaru"]
    rng = np.random.default_rng(20200122)
    records, frames = [], []
    with (HERE / "hsc_observations.csv").open() as fp:
        for row in csv.DictReader(fp):
            info, pixels = measure(row, args.fits_dir, predictions[row["day"]], rng, args.check_hashes)
            records.append(info)
            frames.append(pixels)
            print(row["day"], info["raw_diagonal_score"], info["local_MAD_score"], info["zero_lag_corr"])
    with (args.out_dir / "hsc_pixel_checks.csv").open("w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=records[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(records)
    render(args.out_dir, records, frames)


if __name__ == "__main__":
    main()
