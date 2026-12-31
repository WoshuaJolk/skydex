#!/usr/bin/env python3
"""Measurements for the lens candidate EUCL J094009.25+683858.3, from the CSV extracts in this folder.

Needs numpy and scipy only. Writes results.json and image_model.csv next to this file.
Image frame: x increases west, y increases north, arcsec from the fitted galaxy centre."""
import json, os
import numpy as np
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
from scipy.special import erf

HERE = os.path.dirname(os.path.abspath(__file__))
PIX, C = 0.1, 299792.458
ZL, ZS = 0.6212, 1.4426
rng = np.random.default_rng(20261231)
path = lambda n: os.path.join(HERE, n)

# ---------------------------------------------------------------- imaging
T = np.genfromtxt(path("stamps.csv"), delimiter=",", skip_header=2)
IM = {b: T[:, i].reshape(91, 91) for b, i in dict(VIS=2, RMS=3, Y=4, J=5, H=6).items()}
PSF = np.loadtxt(path("vis_psf.csv"), delimiter=",")
yy, xx = np.mgrid[:91, :91].astype(float)
R0 = np.hypot(xx - 47, yy - 45)
COMPANION = np.hypot(xx - 58, yy - 86) < 13            # unrelated galaxy 4 arcsec north
FIT = (R0 < 34) & ~COMPANION


def sersic(x0, y0, lr, n, q, t):
    """Unit-amplitude Sersic profile; central pixels averaged on a 5 x 5 grid."""
    b, r, c, s = 1.9992 * n - 0.3271, np.exp(lr), np.cos(t), np.sin(t)
    def f(X, Y):
        u, v = (X - x0) * c + (Y - y0) * s, -(X - x0) * s + (Y - y0) * c
        return np.exp(-b * ((np.sqrt(q * u * u + v * v / q) / r + 1e-9) ** (1 / n) - 1))
    m = f(xx, yy); i, j = slice(42, 49), slice(44, 51); o = (np.arange(5) - 2) / 5
    m[i, j] = np.mean([f(xx[i, j] + a, yy[i, j] + d) for a in o for d in o], 0)
    return m


def spot(x, y, sx, sy):
    """Unit-flux Gaussian integrated over each pixel (the widths are below one pixel)."""
    g = lambda u, c, s: 0.5 * (erf((u + 0.5 - c) / s / 2**0.5) - erf((u - 0.5 - c) / s / 2**0.5))
    return g(xx, x, sx) * g(yy, y, sy)


def moffat(r2, a, b):
    return (b - 1) / (np.pi * a * a) * (1 + r2 / a / a) ** -b


def linear(cols, im, w):
    A = np.stack([(c * w)[FIT] for c in cols], 1); k = np.linalg.lstsq(A, (im * w)[FIT], rcond=None)[0]
    return k, sum(a * c for a, c in zip(k, cols))


def vis_components(p):
    x0, y0, l1, n1, q1, t1, l2, n2, q2, t2, ax, ay, bx, by, asx, asy, bsx, bsy = p
    g = [sersic(x0, y0, l1, n1, q1, t1), sersic(x0, y0, l2, n2, q2, t2)]
    s = [spot(ax, ay, asx, asy), spot(bx, by, bsx, bsy)]
    return [fftconvolve(c, PSF, "same") for c in g + s] + [np.ones_like(xx)]


w = 1 / np.hypot(IM["RMS"], 0.02 * np.clip(IM["VIS"], 0, None))
p0 = [47, 45, np.log(3), 2.0, .5, 1.5, np.log(15), 1.5, .6, 1.5, 39.4, 45.5, 62.9, 43.5, .5, .5, .5, .5]
lo = [45, 43, 0, .4, .15, -1, 1.5, .4, .15, -1, 37, 43, 60, 41, .2, .2, .2, .2]
hi = [49, 47, 3, 6, 1, 4, 4.2, 6, 1, 4, 42, 48, 66, 46, 2, 2, 2, 2]
f = lambda p: ((linear(vis_components(p), IM["VIS"], w)[1] - IM["VIS"]) * w)[FIT]
s = least_squares(f, p0, bounds=(lo, hi), loss="soft_l1", f_scale=2.0, x_scale=np.maximum(np.abs(p0), 1) * .05, max_nfev=60)
p = s.x; comp = vis_components(p); k, model = linear(comp, IM["VIS"], w)
galaxy = k[0] * comp[0] + k[1] * comp[1] + k[4]
G, A, B = p[0:2], p[10:12], p[12:14]
a_pos, b_pos = (A - G) * PIX, (B - G) * PIX
rA, rB = np.hypot(*a_pos), np.hypot(*b_pos)
angle = np.degrees(np.arccos(a_pos @ b_pos / rA / rB))
u = np.where(galaxy - k[4] > 0, galaxy - k[4], 0) * (np.hypot(xx - G[0], yy - G[1]) < 20)
dx, dy = xx - G[0], yy - G[1]
light_t = 0.5 * np.arctan2(2 * (u * dx * dy).sum(), (u * (dx**2 - dy**2)).sum())
pa = lambda t: (np.degrees(t) - 90) % 180              # x axis is west, so PA east of north
out = dict(object="EUCL J094009.25+683858.3", z_lens=ZL, z_source=ZS,
           imaging=dict(galaxy_centre_pixel=G.round(3).tolist(), image_A_xy_arcsec=a_pos.round(3).tolist(), image_B_xy_arcsec=b_pos.round(3).tolist(),
                        r_A_arcsec=round(rA, 3), r_B_arcsec=round(rB, 3), angle_AGB_deg=round(angle, 1),
                        separation_arcsec=round(float(np.hypot(*(a_pos - b_pos))), 3), light_PA_deg=round(float(pa(light_t)), 1),
                        vis_reduced_chi2=round(float((((model - IM["VIS"]) * w)[FIT] ** 2).mean()), 2)))
np.savetxt(path("image_model.csv"), np.c_[xx.ravel(), yy.ravel(), IM["VIS"].ravel(), galaxy.ravel(), (IM["VIS"] - galaxy).ravel(), (IM["VIS"] - model).ravel()],
           delimiter=",", fmt=["%d", "%d"] + ["%.4g"] * 4, comments="", header="x,y,vis,galaxy_model,vis_minus_galaxy,vis_minus_full_model")

# ---------------------------------------------------------------- flux ratio A/B by band, with clones of B as the error estimate
ratio = {}


def nisp(im, start=None, extra=None, freeze=None):
    """Two Sersics and two identical Moffat images. extra adds a clone position; freeze keeps the shape parameters."""
    sky = 1.4826 * np.median(np.abs(im[R0 > 36] - np.median(im[R0 > 36]))); ww = 1 / np.hypot(sky, 0.02 * np.clip(im, 0, None))
    def cols(p):
        sx, sy, a, b, l1, n1, q1, t1, l2, n2, q2, t2 = p; P = moffat((np.arange(-15, 16)[:, None] ** 2 + np.arange(-15, 16)[None] ** 2.), a, b)
        g = [fftconvolve(sersic(G[0] + sx, G[1] + sy, *v), P, "same") for v in ((l1, n1, q1, t1), (l2, n2, q2, t2))]
        pts = [A, B] + ([extra] if extra is not None else [])
        return g + [moffat((xx - x - sx) ** 2 + (yy - y - sy) ** 2, a, b) for x, y in pts] + [np.ones_like(xx)]
    q = np.array([0, 0, 2.2, 2.6] + list(p[2:10])) if start is None else start
    q = np.clip(q, np.array([-1.5, -1.5, 1, 1.5, 0, .4, .15, -1, 1.5, .4, .15, -1]) + 1e-3, np.array([1.5, 1.5, 5, 8, 3, 6, 1, 4, 4.2, 6, 1, 4]) - 1e-3)
    if freeze is None:
        z = least_squares(lambda v: ((linear(cols(v), im, ww)[1] - im) * ww)[FIT], q, loss="soft_l1", f_scale=2.0, max_nfev=30, x_scale=np.maximum(np.abs(q), 1) * .05,
                          bounds=([-1.5, -1.5, 1, 1.5, 0, .4, .15, -1, 1.5, .4, .15, -1], [1.5, 1.5, 5, 8, 3, 6, 1, 4, 4.2, 6, 1, 4])); q = z.x
    c = cols(q); kk, m = linear(c, im, ww); return q, kk, m, c


for band in ("Y", "J", "H"):
    q, kk, m, c = nisp(IM[band]); r = kk[2] / kk[3]; cl = []
    for d in (45, 90, 135, 225, 270, 315):               # add a copy of B at A's radius, at other angles, and refit
        t = np.arctan2(*(A - G)[::-1]) + np.radians(d); e = G + np.hypot(*(A - G)) * np.array([np.cos(t), np.sin(t)])
        im = IM[band] + kk[3] * moffat((xx - e[0] - q[0]) ** 2 + (yy - e[1] - q[1]) ** 2, q[2], q[3])
        k2 = nisp(im, q, e, True)[1]; cl.append(k2[4] / k2[3])
    ratio[band] = dict(A_over_B=round(float(r), 2), clone_mean=round(float(np.mean(cl)), 2), clone_scatter=round(float(np.std(cl, ddof=1)), 2))
ratio["VIS"] = dict(A_over_B=round(float(k[2] / k[3]), 2))
out["flux_ratio_A_over_B"] = ratio

# ---------------------------------------------------------------- singular isothermal ellipsoid


def deflect(x, b, q, t):
    q = min(q, 0.9999); c, s = np.cos(t), np.sin(t); u, v = x[..., 0] * c + x[..., 1] * s, -x[..., 0] * s + x[..., 1] * c
    e = np.sqrt(1 - q * q); r = np.sqrt(q * q * u * u + v * v) + 1e-12
    au, av = b * np.sqrt(q) / e * np.arctan(e * u / r), b * np.sqrt(q) / e * np.arctanh(e * v / r)
    return np.stack([au * c - av * s, au * s + av * c], -1)


def mag(x, b, q, t):
    c, s = np.cos(t), np.sin(t); u, v = x[0] * c + x[1] * s, -x[0] * s + x[1] * c
    return 1 / (1 - b * np.sqrt(q) / np.sqrt(q * q * u * u + v * v))


def sie(a, b_, fr):
    g = lambda v: np.r_[((a - deflect(a, *v)) - (b_ - deflect(b_, *v))) / 0.01, np.log(abs(mag(a, *v) / mag(b_, *v)) / fr) / 0.05]
    return min((least_squares(g, [1.15, 0.8, t0], bounds=([.6, .3, 0], [1.8, .999, np.pi])) for t0 in (1.2, 1.5, 1.8)), key=lambda z: z.cost).x


ref = ratio["VIS"]["A_over_B"]; allr = [ratio[b]["A_over_B"] for b in ("VIS", "Y", "J", "H")]; mid = float(np.mean(allr))
v = sie(a_pos, b_pos, mid); mc = []
for _ in range(300):
    mc.append(sie(a_pos + rng.normal(0, .01, 2), b_pos + rng.normal(0, .01, 2), mid * np.exp(rng.normal(0, .1))))
mc = np.array(mc)
z = np.linspace(0, ZS, 20001); chi = np.r_[0, np.cumsum((1 / np.sqrt(.3 * (1 + z[1:]) ** 3 + .7) + 1 / np.sqrt(.3 * (1 + z[:-1]) ** 3 + .7)) / 2 * np.diff(z))]
dd = 1 - np.interp(ZL, z, chi) / chi[-1]; half = np.hypot(*(a_pos - b_pos)) / 2
src = (a_pos - deflect(a_pos, *v) + b_pos - deflect(b_pos, *v)) / 2
out["lens_model"] = dict(note="Exact solution, not a test: as many parameters as measurements.", b_arcsec=round(float(v[0]), 3), b_err=round(float(mc[:, 0].std()), 3),
                         axis_ratio=round(float(v[1]), 2), axis_ratio_err=round(float(mc[:, 1].std()), 2), mass_PA_deg=round(float(pa(v[2])), 1), mass_PA_err=round(float(np.std(np.degrees(mc[:, 2]))), 1),
                         angle_from_west_rad=round(float(v[2]), 4), flux_ratio_used=round(mid, 2), magnification_A=round(float(abs(mag(a_pos, *v))), 1), magnification_B=round(float(abs(mag(b_pos, *v))), 1),
                         source_xy_arcsec=src.round(3).tolist(), half_separation_arcsec=round(float(half), 3), Dls_over_Ds=round(float(dd), 3),
                         sigma_SIS_from_half_separation_kms=round(float(C * np.sqrt(half / 206264.8 / (4 * np.pi * dd)))),
                         round_lens_flux_ratio=round(float(rA / rB), 2),
                         sigma_below_which_B_has_no_counter_image_kms=round(float(C * np.sqrt(rB / 2 / 206264.8 / (4 * np.pi * dd)))))

# ---------------------------------------------------------------- the emission line
S = np.genfromtxt(path("euclid_spectra.csv"), delimiter=",", skip_header=2); D = np.genfromtxt(path("euclid_b_by_direction.csv"), delimiter=",", skip_header=2)


def line(wl, fl, er, ok, half=600):
    """Gaussian on a quadratic local continuum; errors raised to the measured scatter."""
    m = ok & (abs(wl - 16040) < half); x, y, e = wl[m], fl[m], er[m]
    def mod(c, sg):
        t = (x - 16040) / half; M = np.stack([np.exp(-.5 * ((x - c) / sg) ** 2) / sg / np.sqrt(2 * np.pi), np.ones_like(x), t, t * t], 1) / e[:, None]
        co = np.linalg.lstsq(M, y / e, rcond=None)[0]; return M, co, y / e - M @ co
    z = min((least_squares(lambda q: mod(*q)[2], [c, sg], bounds=([15950, 10], [16130, 90])) for c in (16020, 16045) for sg in (20, 45)), key=lambda q: q.cost)
    M, co, res = mod(*z.x); scale = max(1, np.sqrt((res**2).sum() / (len(x) - 6))); err = np.sqrt(np.linalg.inv(M.T @ M)[0, 0]) * scale
    cerr = np.sqrt(np.linalg.inv(z.jac.T @ z.jac)[0, 0]) * scale; cont = co[1] + co[2] * (z.x[0] - 16040) / half
    return dict(centre_A=round(float(z.x[0]), 1), centre_err_A=round(float(cerr), 1), sigma_A=round(float(z.x[1]), 1), SN=round(float(co[0] / err), 1), error_scale=round(float(scale), 2), EW_obs_A=round(float(co[0] / cont)))


wl = S[:, 0]; good = lambda e, m: (e > 0) & ((m.astype(int) & 5) == 0)
out["emission_line"] = dict(
    outer_image_B_combined=line(wl, S[:, 4], S[:, 5], good(S[:, 5], S[:, 6])),
    outer_image_B_direction_000=line(wl, D[:, 1], D[:, 2], D[:, 2] > 0), outer_image_B_direction_180=line(wl, D[:, 3], D[:, 4], D[:, 4] > 0),
    lens_galaxy_extraction=line(wl, S[:, 1], S[:, 2], good(S[:, 2], S[:, 3])))
cen = out["emission_line"]["outer_image_B_combined"]["centre_A"]
out["emission_line"]["redshift_if_Halpha_NII_centroid"] = round(cen / 6564.6 - 1, 3)
out["emission_line"]["rest_wavelength_at_lens_redshift_A"] = round(cen / (1 + ZL))
json.dump(out, open(path("results.json"), "w"), indent=1); print(json.dumps(out, indent=1))
