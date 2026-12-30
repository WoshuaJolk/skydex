"""A test on images that the search never used. make_light_curve.py drops images with strong stray light from Earth or Moon (sky more than 8 times its usual scatter away from normal). Do the predicted dips show in them as well?
Same star fit as in make_light_curve.py on every image with quality flag 0; the steady image comes from the good images; slow changes go out with a running median of 6 hours; the error of an image is the scatter of the stray-light images within half a day, never below that of the good images.
The light within a window around the predicted times (from results.json) is compared with the rest, then the same is done at 4,000 other periods and times. usage: python3 unused_images.py <folder with the TESScut files>; writes unused_images.json"""
import sys, glob, json, re, warnings; import numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from make_light_curve import star_fit, running_median, mad, RA, DEC, PMRA, PMDEC, TMAG, ZERO
warnings.filterwarnings("ignore"); R = json.load(open("results.json"))["fit"]; P, T = R["period_days"], R["mid_dip_bjd_tdb"] - 2457000; O = []
for path in sorted(glob.glob(sys.argv[1] + "/*_s*.fits")):
    h = fits.open(path); d = h[1].data; good = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]); t = d["TIME"][good] + 0.; F = d["FLUX"][good].astype(float); s = int(re.search(r"_s(\d+)", path)[1]); step = max(1, round(600 / (np.median(np.diff(t)) * 86400))); m = len(t) // step * step; F = F[:m].reshape(-1, step, *F.shape[1:]).mean(1); t = t[:m].reshape(-1, step).mean(1)
    yr = (t.mean() - 388.5) / 365.25; x, y = [float(v) for v in WCS(h[2].header).all_world2pix(RA + PMRA * yr / 3.6e6 / np.cos(np.radians(DEC)), DEC + PMDEC * yr / 3.6e6, 0)]; i, j = round(y), round(x); F = F[:, i - 2:i + 3, j - 2:j + 3]; k = np.isfinite(F).all((1, 2)); t, F = t[k], F[k]; M = np.median(F, 0)
    for _ in range(2):      # steady image from the good images only: star_fit subtracts the median of what it gets, so the good images' median is taken out first and the fit's own put back
        star, sky, sx, sy, misfit = star_fit(np.concatenate([F, np.repeat(M[None], len(F) + 1, 0)]), x - j + 2, y - i + 2); star, sky, misfit = [v[:len(F)] for v in (star, sky, misfit)]; quiet = np.abs(sky - np.median(sky)) < 8 * mad(sky); M = np.median(F[quiet], 0)
    f = star / 10**(-.4 * (TMAG - ZERO)); ok = misfit < np.median(misfit) + 8 * mad(misfit); r = np.full(len(t), np.nan); r[ok] = f[ok] - running_median(t[ok], f[ok], .25, .03, 4); base = mad(np.diff(f[quiet & ok])) / 2**.5; q = ok & ~quiet & np.isfinite(r); a, b = t[q], r[q]
    if q.sum() < 4: continue
    e = np.array([max(base, mad(b[np.abs(a - u) < .25]) if (np.abs(a - u) < .25).sum() >= 6 else 1.5 * base) for u in a]); k = np.abs(b) < 6 * e; O.append(np.c_[a, b, e, np.full(len(a), s)][k]); print("sector", s, k.sum(), "unused images of", len(t))
t, y, e, S = np.concatenate(O).T; w = 1 / e**2; rng = np.random.default_rng(1); out = dict(unused_images=len(t))
def loss(p, m, hw, q=slice(None)):
    k = np.abs((t[q] - m + p / 2) % p - p / 2) * 24 < hw; a, b, W, Y = w[q][k], y[q][k], w[q].sum(), (w[q] * y[q]).sum(); A = a.sum()
    if k.sum() < 3: return np.nan, 1, k.sum()
    return (Y - (a * b).sum()) / (W - A) - (a * b).sum() / A, (1 / A + 1 / (W - A))**.5, int(k.sum())
for hw in (.10, .13, .16):
    v = loss(P, T, hw); z = []
    for _ in range(4000): p = P * np.exp(rng.uniform(-.5, .5)); u = loss(p, T + rng.uniform(0, p), hw); z.append(u[0] / u[1])
    z = np.array(z); z = z[np.isfinite(z)]; out[f"within_{hw}_hours"] = dict(images=v[2], loss=round(v[0], 4), error=round(v[1] * max(1, z.std()), 4), sigma=round(v[0] / v[1] / max(1, z.std()), 1), share_of_wrong_times_as_strong=round(float(np.mean(z >= v[0] / v[1])), 4), by_sector={int(s): [round(c, 4) for c in loss(P, T, hw, S == s)[:2]] for s in np.unique(S) if loss(P, T, hw, S == s)[2] > 2})
json.dump(out, open("unused_images.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
