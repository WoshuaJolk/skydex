"""Independent check of the dips of TIC 308208919 (SSSPM J0030-3427), written separately from make_light_curve.py and analyze.py.
usage: python3 independent_check.py <folder with TESScut files of 11 x 11 pixels named *_sNNN.fits>; writes independent_check.json, independent_dips.csv and independent_light.npz (input of independent_search.py, not published). About a minute.
Light: 200-second, 10-minute or 30-minute images as they are (quality flag 0); in every image a plane is fitted to the darker pixels more than 2.7 pixels from the dwarf and subtracted; the rest is summed with Gaussian weights (0.8 pixels) within 2.3 pixels; a running median of one day is taken off; points beyond 5 sigma are dropped. No image is dropped for a bright background.
Depth: least squares with the share of each image that falls inside a dip of 0.40 hours, so that long and short images count fairly. Noise: the scatter of the same measurement at 400 other moments of the orbit, per sector.
Period and mid-dip are those of results.json; they are not fitted here.
Test on unused images: make_light_curve.py leaves out images with a bright background, and so did the light curves in which the signal was found. 11 dips fall in such images. They are measured here on those images alone, with the scatter of those images alone."""
import sys, glob, re, json, csv, warnings; import numpy as np; from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings("ignore"); R0 = json.load(open("results.json"))["fit"]; P, T0 = R0["period_days"], R0["mid_dip_bjd_tdb"] - 2457000
RA, DEC, PMRA, PMDEC, TMAG, ZERO, LONG = 7.542088, -34.449942, -105.7, -281.9, 16.212, 20.44, .40
def light(path):
    with fits.open(path) as h: s = h[0].header["SECTOR"]; d = h[1].data; t, F, q, w = np.array(d["TIME"], float), np.array(d["FLUX"], float), np.array(d["QUALITY"], int), WCS(h[2].header)
    y = 2018.6 + (np.nanmedian(t) - 1354) / 365.25 - 2016; x, y = w.all_world2pix(RA + PMRA / 3.6e6 * y / np.cos(np.radians(DEC)), DEC + PMDEC / 3.6e6 * y, 0)
    g = (q == 0) & np.isfinite(t) & np.isfinite(F).all((1, 2)); t, F = t[g], F[g]; Y, X = np.mgrid[:F.shape[1], :F.shape[2]]; r = np.hypot(X - x, Y - y); med = np.median(F, 0); far = (r > 2.7) & (med < np.percentile(med[r > 2.7], 55))
    C = np.linalg.lstsq(np.column_stack([np.ones(far.sum()), X[far] - x, Y[far] - y]), F[:, far].T, rcond=None)[0]; G = F - C[0][:, None, None] - C[1][:, None, None] * (X - x) - C[2][:, None, None] * (Y - y)
    W = np.exp(-r**2 / 2 / .8**2) * (r < 2.3); f = (G * W).sum((1, 2)); f -= np.median(f); step = 20 if len(t) > 4000 else 1; m = np.interp(t, t[::step], [np.median(f[np.abs(t - a) < .5]) for a in t[::step]])
    psf = np.exp(-r**2 / 2 / .75**2); psf /= psf.sum(); f = (f - m) / ((psf * W).sum() * 10**(.4 * (ZERO - TMAG))); sd = 1.4826 * np.median(np.abs(f - np.median(f))); k = np.abs(f) < 5 * sd
    return s, t[k], f[k], np.median(np.diff(t)) * 24
L = {s: (t, f, e) for s, t, f, e in map(light, sorted(glob.glob(sys.argv[1] + "/*_s*.fits")))}
U = {}      # the images that the light_curve_sNNN.csv files leave out
for s, (t, y, e) in L.items():
    a = np.sort(np.genfromtxt(f"light_curve_s{s:03d}.csv", delimiter=",", names=True)["bjd_tdb"]) - 2457000; i = np.clip(np.searchsorted(a, t), 1, len(a) - 1); u = np.minimum(np.abs(t - a[i]), np.abs(t - a[i - 1])) > (.3 if e > .4 else .4) / 24; U[s] = (t[u], y[u], e)
def dips(shift, data=None):      # one row per dip: sector, cycle, loss, weight
    rows = []
    for s, (t, y, e) in (data or L).items():
        n = np.round((t - T0 - shift) / P); h = (t - T0 - shift - n * P) * 24; g = np.clip(np.minimum(h + e / 2, LONG / 2) - np.maximum(h - e / 2, -LONG / 2), 0, None) / e
        for c in np.unique(n[g > 0]):
            q = (n == c) & (np.abs(h) < 3); m = q & (g > 0); o = q & (g == 0)
            if g[m].sum() * e < .5 * LONG: continue
            w = g[m]; rows.append((s, int(c), -((y[m] - (np.median(y[o]) if o.sum() > 5 else 0)) * w).sum() / (w * w).sum(), (w * w).sum()))
    return rows
rng = np.random.default_rng(5); other = [dips(x) for x in rng.uniform(.05, P - .05, 400)]; noise = {s: 1.4826 * np.median(np.abs([a[2] * a[3]**.5 for x in other for a in x if a[0] == s])) for s in L}
def total(rows): a = np.array([r[2] for r in rows]); w = np.array([r[3] / noise[r[0]]**2 for r in rows]); return (a * w).sum() / w.sum(), w.sum()**-.5
def show(rows, wider=1): d, e = total(rows); e *= wider; return dict(dips=len(rows), depth=round(float(d), 4), error=round(float(e), 4), sigma=round(float(d / e), 1))
A = dips(0); z = np.array([(lambda v: v[0] / v[1])(total(x)) for x in other]); listed = {int(r["cycle"]) for r in csv.DictReader(open("dips.csv"))}; d = total(A)[0]
B = dips(0, U); zu = np.array([(lambda v: v[0] / v[1])(total(x)) for x in (dips(x, U) for x in rng.uniform(.05, P - .05, 400)) if len(x) >= 5]); wide = max(1, float(zu.std()))      # error widened to the scatter of these images
out = dict(all_dips=show(A), dark=int(sum(a[2] > 0 for a in A)), chi2_one_depth=round(float(sum((a[2] - d)**2 * a[3] / noise[a[0]]**2 for a in A)), 1), by_sector={str(s): show([a for a in A if a[0] == s]) for s in L}, even_dips=show([a for a in A if a[1] % 2 == 0]), odd_dips=show([a for a in A if a[1] % 2]), half_an_orbit_later=show(dips(P / 2)),
    other_moments=dict(tried=len(z), scatter_sigma=round(float(z.std()), 2), strongest_sigma=round(float(z.max()), 1)), unused_images=dict(show(B, wide), cycles=[a[1] for a in B], other_moments=dict(tried=len(zu), scatter_before_widening=round(float(zu.std()), 2), strongest_sigma=round(float(zu.max() / wide), 1))))
json.dump(out, open("independent_check.json", "w"), indent=1); print(json.dumps(out, indent=1))
with open("independent_dips.csv", "w", newline="") as f: c = csv.writer(f); c.writerow(["cycle", "bjd_tdb", "sector", "loss", "error", "in_first_light_curve"]); c.writerows([(a[1], round(T0 + 2457000 + a[1] * P, 4), a[0], round(a[2], 4), round(noise[a[0]] / a[3]**.5, 4), "yes" if a[1] in listed else "no") for a in A])
np.savez_compressed("independent_light.npz", **{f"t{k}": v[0] for k, v in L.items()}, **{f"y{k}": v[1] for k, v in L.items()}, **{f"s{k}": noise[k] for k in L})
