"""Difference-image light curves of every TESS eclipse of TIC 461757698, stray-light frames included.

For each frame:  frame - reference = -loss * PSF + smooth sky (quadratic) + small pointing shifts.
The PSF is the star's own image: reference minus eclipse, so only light that vanishes in eclipse counts.
Writes tess.csv (light curves), events.csv (where each fading sits, star flux) and prints the checks."""
import csv, glob, os
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from scipy.ndimage import shift
import warnings
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC, GAIA = 231.79488, -47.588349, "5998833190887565952"
P, TA, DB = 33.05277, 3080.8787, 13.8668          # only used to place the windows
HALF = {"A": 0.155, "B": 0.500}                   # half width kept out of the baseline (days)
SPAN = {"A": 0.70, "B": 1.25}
STRAY = 2048                                      # TESS quality bit 12, predicted stray light
N = 15
yy, xx = np.mgrid[:N, :N]
mad = lambda v: 1.4826 * np.nanmedian(np.abs(v - np.nanmedian(v)))


def load(s):
    h = fits.open(glob.glob(os.path.join(HERE, "data", f"s{s}", "*.fits"))[0])
    d = h[1].data
    t, F, q = np.array(d["TIME"], float), np.array(d["FLUX"], float), np.array(d["QUALITY"])
    c = np.array(d["TIMECORR"], float)
    fin = np.isfinite(t)
    # the file corrects light travel time for the middle of the camera chip: redo it for the star itself
    ra, de = np.radians(RA), np.radians(DEC)
    star = np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
    earth = get_body_barycentric("earth", Time(2457000 + t[fin] - c[fin], format="jd", scale="tdb")).xyz.to("au").value
    t[fin] += star @ earth * 499.004784 / 86400 - c[fin]
    ok = np.isfinite(t) & np.isfinite(F).all((1, 2)) & (F.sum((1, 2)) > 0) & ((q == 0) | (q == STRAY))
    w = WCS(h[2].header)
    x, y = w.all_world2pix(RA, DEC, 0)
    t, F, q = t[ok], F[ok], q[ok]
    n = max(1, int(round(10 / 1440 / np.median(np.diff(t)))))      # 10-minute bins (sector 12 stays at 30)
    b = np.floor((t - t[0]) / (n * np.median(np.diff(t))) + 1e-6).astype(int)
    u, i, c = np.unique(b, return_inverse=True, return_counts=True)
    keep = c >= max(1, n - 1)
    T = (np.bincount(i, t) / c)[keep]
    C = np.zeros((len(u), N, N))
    np.add.at(C, i, F)
    return dict(s=s, t=T, F=(C / c[:, None, None])[keep], stray=(np.bincount(i, q == STRAY) / c)[keep],
                x=float(x), y=float(y), w=w, dt=n * np.median(np.diff(t)), n=c[keep])


def fit_plane(img, use, deg=1):
    X = [np.ones_like(xx, float), xx - 7.0, yy - 7.0]
    if deg == 2:
        X += [(xx - 7.0) ** 2, (xx - 7.0) * (yy - 7.0), (yy - 7.0) ** 2]
    X = np.stack(X, -1)
    M, v, w = X[use], img[use], np.ones(use.sum())
    for _ in range(8):
        b = np.linalg.lstsq(M * w[:, None], v * w, rcond=None)[0]
        r = v - M @ b
        w = 1 / np.sqrt(1 + (r / (2.5 * mad(r) + 1e-9)) ** 2)
    return X @ b


def centroid(img, x, y, rad=2.3):
    k = (np.hypot(xx - x, yy - y) < rad) & (img > 0)
    return (img[k] * xx[k]).sum() / img[k].sum() - x, (img[k] * yy[k]).sum() / img[k].sum() - y


def star_flux(z, ref, psf):
    """Flux of the target in the reference image: Gaia neighbours at fixed positions and colours, one scale."""
    rows = list(csv.DictReader(open(os.path.join(HERE, "data", "neighbours.csv"))))
    model, bright = np.zeros((N, N)), []
    f0 = None
    for r in rows:
        try:
            g, c = float(r["phot_g_mean_mag"]), float(r["bp_rp"])
        except ValueError:
            continue
        T = g - 0.00522555 * c ** 3 + 0.0891337 * c ** 2 - 0.633923 * c + 0.0324473     # Stassun et al. 2019
        f = 10 ** (-0.4 * (T - 13))
        px, py = z["w"].all_world2pix(float(r["ra"]), float(r["dec"]), 0)
        if not (-3 < px < N + 2 and -3 < py < N + 2):
            continue
        im = f * shift(psf, (py - z["y"], px - z["x"]), order=3, mode="constant")
        if r["source_id"] == GAIA:
            f0 = f
        if g < 14.5 and r["source_id"] != GAIA:
            bright.append(im)
        else:
            model += im
    use = np.hypot(xx - z["x"], yy - z["y"]) < 4.2
    X = np.stack([model, np.ones((N, N)), xx - 7.0, yy - 7.0] + bright, -1)[use]
    v, w = ref[use], np.ones(use.sum())
    for _ in range(8):
        b = np.linalg.lstsq(X * w[:, None], v * w, rcond=None)[0]
        r = v - X @ b
        w = 1 / np.sqrt(1 + (r / (3 * mad(r) + 1e-9)) ** 2)
    near = np.hypot(xx - round(z["x"]), yy - round(z["y"])) < 1.6
    return b[0] * f0, 1.4826 * np.median(np.abs(r)), float(psf[near].sum())


def shape0(hours, kind):
    """Rough loss profile, used only to start the template (then replaced by the measured curve)."""
    return np.clip(1 - np.abs(hours) / (3.1 if kind == "A" else 10.5), 0, 1)


def event(z, kind, cycle, psf=None, maxbg=None, sky=True):
    tc = TA + cycle * P + (DB if kind == "B" else 0)
    k = np.abs(z["t"] - tc) < SPAN[kind]
    t, F, st = z["t"][k], z["F"][k], z["stray"][k]
    r = np.hypot(xx - z["x"], yy - z["y"])
    bg = np.median(F[:, r > 4], 1)
    if maxbg:
        j = bg < maxbg
        t, F, st, bg = t[j], F[j], st[j], bg[j]
    h, out = (t - tc) * 24, np.abs(t - tc) > HALF[kind]
    far, b = (r > 3.8) & (r < 7.5), (bg - np.median(bg[out])) / 300
    L = shape0(h, kind)
    own = psf
    for step in range(4):
        # every pixel: constant + drift + its own response to the sky level (sky only) - loss(t) * template
        X = np.stack([np.ones(len(t)), h / 24] + ([b] if sky else []) + [-L], -1)
        w = np.ones(len(t))
        C = np.linalg.lstsq(X * w[:, None], F.reshape(len(t), -1) * w[:, None], rcond=None)[0].reshape(X.shape[1], N, N)
        d = C[-1] - fit_plane(C[-1], far, 2)
        tot = d[r < 4.0].sum()
        own = np.where(r < 4.5, d, 0) / tot
        use_psf = own if psf is None else psf
        base = np.tensordot(X[:, :-1], C[:-1], 1)
        ref = C[0]
        gy, gx = np.gradient(ref)
        M = np.stack([-use_psf, np.ones((N, N)), xx - 7.0, yy - 7.0, (xx - 7.0) ** 2, (xx - 7.0) * (yy - 7.0), (yy - 7.0) ** 2, gx, gy], -1)
        use = r < 6.0
        M = M[use]
        loss, err, box = [], [], []
        near = np.hypot(xx - round(z["x"]), yy - round(z["y"])) < 1.6
        ring = (r > 2.8) & (r < 6.0)
        for im in F - base:
            v, w = im[use], np.ones(use.sum())
            for _ in range(8):
                p = np.linalg.lstsq(M * w[:, None], v * w, rcond=None)[0]
                q = v - M @ p
                w = 1 / np.sqrt(1 + (q / (3 * mad(q) + 1e-9)) ** 2)
            loss.append(p[0])
            err.append(mad(q) * np.sqrt(np.linalg.inv(M.T @ M)[0, 0]))
            box.append(-(im - fit_plane(im, ring, 1))[near].sum() / use_psf[near].sum())      # plain 3x3 pixel sum
        loss, err = np.array(loss), np.array(err)
        L = np.where(out, 0, np.clip(loss, 0, None)) / max(np.percentile(loss, 99), 1)
    return dict(kind=kind, cycle=cycle, tc=tc, t=t, loss=loss, box=np.array(box), err=err, stray=st, bg=bg, out=out, diff=d, ref=ref, psf=own,
                off=centroid(np.where(r < 4.5, d, 0), z["x"], z["y"]))


EVENTS = [(12, "B", -44), (38, "B", -23), (38, "A", -22), (65, "A", 0), (65, "B", 0), (102, "A", 32), (103, "B", 32), (103, "A", 33)]
MAXBG = {(12, "B"): 1500, (38, "B"): 1300, (65, "B"): 1450, (102, "A"): 1300, (103, "B"): 1500}

if __name__ == "__main__":
    Z = {s: load(s) for s in (12, 38, 65, 102, 103)}
    E = {}
    for s, k, c in sorted(EVENTS, key=lambda e: e[1]):            # short eclipses first: their PSF is cleanest
        E[s, k] = event(Z[s], k, c, E[s, "A"]["psf"] if (s, "A") in E else None, MAXBG.get((s, k)))
    rows, ev = [], []
    for s, k, c in EVENTS:
        e, z = E[s, k], Z[s]
        psf = E[s, "A"]["psf"] if (s, "A") in E else e["psf"]
        f0, res, frac = star_flux(z, e["ref"], psf)
        sd = max(mad(np.diff(e["loss"][e["out"]])) / np.sqrt(2), 0.5)
        ev.append(dict(sector=s, eclipse=k, cycle=c, frames=len(e["t"]), stray_fraction=round(float(e["stray"].mean()), 3),
                       star_flux=round(float(f0), 1), aperture_3x3=round(frac, 3), noise=round(float(sd), 2), dx=round(float(e["off"][0]), 3), dy=round(float(e["off"][1]), 3)))
        print(ev[-1])
        for i in range(len(e["t"])):
            rows.append([s, k, c, f"{e['t'][i]:.6f}", f"{(e['t'][i]-e['tc'])*24:.4f}", f"{e['loss'][i]:.3f}", f"{max(e['err'][i], sd):.3f}",
                         f"{e['bg'][i]:.1f}", f"{e['stray'][i]:.2f}", f"{z['dt']*1440:.2f}", f"{e['box'][i]:.3f}"])
    with open(os.path.join(HERE, "tess.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("sector,eclipse,cycle,btjd,hours,loss,err,sky,stray,bin_min,loss_3x3".split(","))
        w.writerows(rows)
    with open(os.path.join(HERE, "events.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, ev[0].keys())
        w.writeheader()
        w.writerows(ev)
