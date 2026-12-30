"""Where on the sky the light is missing: one common position for all TESS sectors, relative to the dwarf at the time of each sector, compared with the Gaia sources nearby. Reads results.json, neighbours.csv and stars.csv, writes position.json.
1. Star images are NASA's own measured shapes (SPOC pixel response files) for the dwarf's place on each detector. 2. TESS's sky coordinates are off by up to a fraction of a pixel (21 arcsec), so the steady image of all catalogue stars around the dwarf is fitted first, with one common shift per sector.
3. Every pixel within 4.6 pixels of the dwarf is cleaned by itself (steady image, sky from a ring around the dwarf, running median of half a day, sky trend), then the depth of the dip is measured in it; its error is the scatter of the same measurement at 150 other times in the orbit (0.4 hours away or more).
usage: python3 position.py <folder with the TESScut files used by make_light_curve.py> <folder with the pixel response files and use.json>"""
import sys, glob, json, warnings; import numpy as np, pandas as pd; from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import minimize; from scipy.ndimage import map_coordinates
warnings.filterwarnings("ignore"); RA, DEC, PMRA, PMDEC = 128.754674, 12.485578, -106.26, -13.61; COS = np.cos(np.radians(DEC)); F = json.load(open("results.json"))["fit"]; P, T, W1, W2 = F["period_days"], F["mid_dip_bjd_tdb"], F["deepest_part_hours"] / 2, F["whole_hours"] / 2; N = pd.read_csv("neighbours.csv"); C = pd.read_csv("stars.csv"); USE = json.load(open(sys.argv[2] + "/use.json")); Z = []; SUB = np.linspace(-.5, .5, 7)[:, None]; steady = {}
def shape(h, c): return np.clip((W2 - np.abs(h + SUB * c)) / max(W2 - W1, .02), 0, 1).mean(0)
def star_image(sector):                          # NASA's shape, interpolated between the four nearest places where it was measured
    u = USE[str(sector)]; A = 0; tot = 0
    for f, row, col in u["files"]: w = 1 / (np.hypot(row - u["row"], col - u["col"]) + 30); A = A + w * fits.getdata(sys.argv[2] + "/" + f).astype(float); tot += w
    A = A / tot; A /= A.sum() / 81; return lambda dx, dy: map_coordinates(A, [58 + 9 * dy, 58 + 9 * dx], order=1, cval=0.)      # share of the light in a pixel whose centre lies dx, dy pixels from the star
for f in sorted(glob.glob(sys.argv[1] + "/*_s*.fits")):
    k = int(f.split("_s")[-1][:3]); H = fits.open(f); d = H[1].data; g = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]); t = d["TIME"][g] + 2457000; I = d["FLUX"][g].astype(float); yr = (t.mean() - 2457388.5) / 365.25; de, dn = PMRA * yr / 1000, PMDEC * yr / 1000; w = WCS(H[2].header); x, y = [float(v) for v in w.all_world2pix(RA + de / 3600 / COS, DEC + dn / 3600, 0)]; Y, X = np.mgrid[:I.shape[1], :I.shape[2]]; r = np.hypot(X - x, Y - y); S = np.nanmedian(I, 0); I = I - S; sky = np.nanmedian(I[:, (r > 2.6) & (r < 5.5)], 1); spot = star_image(k)
    xs, ys = w.all_world2pix(C.ra + C.pmra * (yr + 16) / 3.6e6 / COS, C.dec + C.pmdec * (yr + 16) / 3.6e6, 0); B = 10**(-.4 * (C.tmag.values - 20.44)); own = np.argmin(np.hypot(xs - x, ys - y)); z = r < 3.2
    def model(p, tall=1): return sum((tall if j == own else 1) * b * spot(X - a - p[0], Y - c - p[1]) for j, (a, c, b) in enumerate(zip(xs, ys, B)) if np.hypot(a - x, c - y) < 9)
    def misfit(p, full=False):
        M = np.c_[model(p)[z], np.ones(z.sum()), X[z] - x, Y[z] - y]; q = np.linalg.lstsq(M, S[z], rcond=None)[0]; e = S[z] - M @ q; return (q[0], e.std() / S[z].std()) if full else (e**2).sum()
    b = minimize(misfit, (0, 0), method="Nelder-Mead"); sc, bad = misfit(b.x, True); steady[k] = dict(shift_pixels=[round(float(v), 2) for v in b.x], light_found_over_expected=round(float(sc), 2), unexplained_share=round(float(bad), 2))
    ok = np.abs(sky - np.nanmedian(sky)) < 6 * 1.4826 * np.nanmedian(np.abs(sky - np.nanmedian(sky))); q = r < 4.6; A = pd.DataFrame((I - sky[:, None, None])[:, q]); A = (A - A.rolling(int(.5 / np.median(np.diff(t))) | 1, center=True, min_periods=12).median()).values; D = np.c_[np.ones(len(t)), sky, sky**2]; ok &= np.isfinite(A).all(1)
    A = A - D @ np.linalg.lstsq(D[ok], A[ok], rcond=None)[0]; sd = 1.4826 * np.median(np.abs(A[ok]), 0); A, tt = np.clip(A[ok], -6 * sd, 6 * sd), t[ok]; c = np.median(np.diff(t)) * 24
    def dip(shift):                              # light missing in every pixel, for a dip placed <shift> hours after the real one
        m = shape(((tt - shift / 24 - T + P / 2) % P - P / 2) * 24, c); m = m - m.mean(); return -(m @ A) / (m @ m)
    lost = dip(0); other = np.array([dip(s) for s in np.linspace(.4, P * 24 - .4, 150)]); e = 1.4826 * np.median(np.abs(other - np.median(other, 0)), 0); Z.append((lost, e, X[q] - x, Y[q] - y, np.linalg.inv(w.pixel_scale_matrix * 3600), de, dn, k, spot, b.x))
def chi2(p, moving=True, only=None, shift=1):    # p: arcsec east and north of the dwarf (moving) or of its place in 2016 (fixed on the sky)
    s = 0
    for lost, e, X, Y, M, de, dn, k, spot, sh in Z:
        if only and k != only: continue
        u, v = M @ (np.asarray(p) - (0 if moving else np.array([de, dn]))) + sh * shift; B = np.c_[spot(X - u, Y - v), np.ones(len(X))] / e[:, None]; c = np.linalg.lstsq(B, lost / e, rcond=None)[0]; c = c if c[0] > 0 else np.array([0, c[1]]); s += ((lost / e - B @ c)**2).sum()
    return s
def locate(only=None, shift=1):
    g = np.arange(-40, 41, 2.5); start = min(((chi2((a, b), True, only, shift), a, b) for a in g for b in g))[1:]; b = minimize(chi2, start, args=(True, only, shift), method="Nelder-Mead"); dof = sum(len(z[0]) - 2 for z in Z if not only or z[7] == only) - 2; f = max(1, b.fun / dof); g = np.arange(-15, 15.1, 1.); C = np.array([[chi2((b.x[0] + e, b.x[1] + n), True, only, shift) for e in g] for n in g]); C = np.exp(-.5 * (C - b.fun) / f); C /= C.sum(); err = [np.sqrt((C.sum(k) * g**2).sum() - (C.sum(k) * g).sum()**2) for k in (0, 1)]
    return dict(east_arcsec=round(b.x[0], 1), east_error=round(err[0], 1), north_arcsec=round(b.x[1], 1), north_error=round(err[1], 1), chi2=round(b.fun, 1), degrees_of_freedom=dof, dwarf_chi2_worse_than_best=round((chi2((0, 0), True, only, shift) - b.fun) / f, 1)), f
b, f = locate(); none = sum((((z[0] - np.average(z[0], weights=1 / z[1]**2)) / z[1])**2).sum() for z in Z); N["chi2_worse_than_dwarf"] = [round((chi2((e, n), False) - chi2((0, 0))) / f, 1) for e, n in zip(N.east_arcsec, N.north_arcsec)]
R = dict(sectors=len(Z), **b, light_missing_sigma=round(np.sqrt((none - chi2((0, 0))) / f), 1), without_the_shift=locate(shift=0)[0], steady_images=steady, neighbours=N.astype(str).to_dict("records")); json.dump(R, open("position.json", "w"), indent=1); print(json.dumps({k: v for k, v in R.items() if k != "neighbours"}, indent=1)); print(N.to_string(index=False))
