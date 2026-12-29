#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC. MIT License (SPDX-License-Identifier: MIT).
"""Measures the faint point beside the trans-Neptunian object (145480) 2005 TB190 in public Webb and Hubble pictures.

Usage:  python measure_moon.py FOLDER [FOLDER ...]

FOLDER holds the public files from the MAST archive (README.md lists them); subfolders are searched too. A part whose files are missing is left out.
Needs Python 3.9 or later with numpy, scipy and astropy. Writes epochs.csv and controls.csv into the current folder.

What it does, the same way for every camera:
 1. finds the world and its center in each picture;
 2. learns from other worlds of the same program what the telescope makes of a single point of light;
 3. takes that image away and looks for the strongest point left over in a ring around the world.
    The program is not told where the point is;
 4. does the same with other worlds, each left out of its own point image (the controls);
 5. removes the point found, adds artificial ones (real light of other worlds, dimmed) and measures them: that gives the errors.
Last, if both clear dates are there (2008 and 2022), it asks how large a round orbit through both places would be. The orbit itself is not known.
"""
import csv, os, sys, time, warnings
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "2")
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
warnings.filterwarnings("ignore")

WORLD = "2005TB190"
DISTANCE = {"2008": 46.92, "2010": 45.50, "2022": 45.94}  # from the Earth in au, from the orbit in the Minor Planet Center's file

# ---------------------------------------------------------------- the cameras
# step: arcsec per unit of place. half, grid, smooth: size, spacing and smoothness of the point image. shapes: number of shape terms
# (1 focus, 2 stretch). fit: radius used, ring: where a second point is looked for (arcsec). wrong: how well the point image is trusted
# (share of the local light; share of all light near the center and its reach). All of this was chosen on the other worlds only.
WEBB = dict(key="Webb", year="2022", program=2418, camera="NIRSpec IFU, prism", step=0.1, half=8.0, grid=0.25, width=0.8, smooth=(0.001, 0.001), shapes=0,
            fit=6.5, norm=5.0, ring=(0.15, 0.40), wrong=(0.02, 0.005, 3.0), groups=3, note="")
WFC3 = dict(key="Hubble 2010", year="2010", program=11644, camera="WFC3/UVIS", step=0.0396, half=11.0, grid=1 / 3, width=0.8, smooth=(0.1, 1.0), shapes=2,
            fit=10.5, norm=8.0, ring=(0.09, 0.32), wrong=(0.006, 0.0015, 1.5), groups=5,
            note="not counted: this close to the world it cannot be told from leftovers of the image")
WFPC2 = dict(key="Hubble 2008", year="2008", program=11113, camera="WFPC2/PC1", step=0.0456, half=9.5, grid=1 / 3, width=0.8, smooth=(0.1, 1.0), shapes=2,
             fit=9.0, norm=7.0, ring=(0.09, 0.32), wrong=(0.006, 0.0015, 1.5), groups=5, note="")
COLORS = [(0.95, 1.15), (1.15, 1.35), (1.35, 1.55), (1.55, 1.85), (1.85, 2.15), (2.15, 2.65)]  # Webb, micron

# Webb: number of the observation in program 2418. The other worlds are a choice: twelve bright ones without a listed or claimed companion that landed
# nearly on the same spot within a detector pixel and slice as ours, so the image of a point is best known just where it is needed.
WEBB_WORLD = "025"
WEBB_OTHERS = "036 012 028 052 020 114 116 153 032 044 029 005".split()
# Hubble: name in the archive and number of the visit. Program 11644 (2010): files ib2k<visit>*_flc.fits. Program 11113 (2007 to 2009): files
# u9yz<visit>0[1-4]m_c0m.fits and _c1m.fits. Our choice: worlds without a listed companion, bright and alone enough to be found and fitted by the program.
# The first list (the brighter ones) serves for the controls too, the second only for the image of a point.
WFC3_WORLD, WFC3_CONTROLS, WFC3_TEACHERS = "2005TB190:23", """2005RN43:63 2004GV9:54 2007JG43:44 2007JK43:45 2002GO9:12 2005CA79:0m 2003WU172:0h 2007RH283:46 2003UZ117:0g 1999KR16:49 2005RS43:0q
2005RO43:39 2006SQ372:43 1999TD10:04 2001SQ73:18 2005VJ119:40 2001YJ140:58 2001CZ31:64 2004XR190:36 2003FF128:97 1999UG5:05 2006QP180:41
1998TF35:06 2005GE187:0u""", """2004TV357:0l 2003GH55:98 2000YH2:75 2005SA278:22 2005EZ296:0n 1999RB216:61 1999RY215:51 2002PV170:94 2000QB243:14 2001BL41:08 1999RJ215:27
1999CL119:67 2000FD8:50 2000YB2:74 2005GF187:0p 1999RZ215:17 2001FQ185:77 2004QQ26:34 2001QR322:85 2004EH96:0i 2004PA112:0k 2003QZ91:25
1999XX143:20 2002GY32:92 2000AF255:68 2000CQ105:28 1993HA2:02 1995DW2:03 2001PK47:81 2001KK76:52 2007TA418:47 2002VR130:19 2001KN76:65
1998WY24:66 2003QF113:0e 2001QS322:86"""
WFPC2_WORLD, WFPC2_CONTROLS, WFPC2_TEACHERS = "145480:30", """145451:99 145453:a0 95626:46 32532:a2 05CB79:07 07UM126:92 07JK43:g8 05CA79:04 26181:31 03WU172:64 05RS43:79 07RH283:87 78799:36 40314:33
127546:ge 120181:27 05RO43:43 03UT292:b4 15875:b7 119878:44 04PT107:20""", """96TS66:57 126155:b1 06RJ103:g0 05GB187:a3 05SD258:52 00YH2:77 15820:b6 01HY65:05 05SD278:d7 145474:d8 59358:78 02GV32:86 04TV357:d0
05UX100:14 03WA191:gh 05EB299:a4 06QQ180:d9 00KK4:02 127871:b3 02CW224:g6 05JA175:22 19299:b8 24952:c0 05GF187:a5 118228:a8 00YB2:62
03UB292:50 183595:gc"""


# ---------------------------------------------------------------- the image of a point
class Surface:
    """A smooth surface: cubic B-splines on a square grid, `grid` apart, out to `half` from the center."""

    def __init__(s, half, grid):
        s.half, s.grid, s.n = half, grid, int(np.ceil(2 * half / grid)) + 6

    def rows(s, dx, dy, slope=""):
        """matrix that turns the grid values into the surface (or its slope in x or y) at the places dx, dy"""
        gx, gy = (dx + s.half) / s.grid + 2, (dy + s.half) / s.grid + 2
        kx, ky = np.floor(gx).astype(int), np.floor(gy).astype(int)

        def weights(t, slope):
            if slope:
                return np.array([-(1 - t) ** 2, 3 * t ** 2 - 4 * t, -3 * t ** 2 + 2 * t + 1, t ** 2]) / 2 / s.grid
            return np.array([(1 - t) ** 3, 3 * t ** 3 - 6 * t ** 2 + 4, -3 * t ** 3 + 3 * t ** 2 + 3 * t + 1, t ** 3]) / 6
        wx, wy = weights(gx - kx, slope == "x"), weights(gy - ky, slope == "y")
        c = np.array([(ky - 1 + a) * s.n + kx - 1 + b for a in range(4) for b in range(4)]).T
        v = np.array([wy[a] * wx[b] for a in range(4) for b in range(4)]).T
        out = (kx < 1) | (ky < 1) | (kx + 2 >= s.n) | (ky + 2 >= s.n)
        v[out], c[out] = 0, 0
        return sp.csr_matrix((v.ravel(), c.ravel(), np.arange(0, 16 * len(dx) + 1, 16)), shape=(len(dx), s.n ** 2))

    def bending(s):
        d = sp.diags([np.ones(s.n), -2 * np.ones(s.n), np.ones(s.n)], [0, 1, 2], shape=(s.n - 2, s.n))
        d, one = d.T @ d, sp.identity(s.n)
        return (sp.kron(one, d) + sp.kron(d, one)).tocsc()

    def grid_places(s):
        g = (np.arange(s.n) - 2) * s.grid - s.half
        return np.meshgrid(g, g)


def variance(cam, p, keep, light, shape, R):
    """noise of each sample: detector and sky, photons, and the point image not being perfect"""
    a, b, c = cam["wrong"]
    a = max(a, p.get("loose", 0))
    return p["var"][keep] + p["photons"] * np.maximum(light * shape, 0) + (a * light * shape) ** 2 + (b * light * np.exp(-R / c)) ** 2


def fit_world(p, cam, image, rounds=6):
    """Fits light, place, level and shape numbers of one picture p with a single point. Weighted least squares, outliers dropped."""
    S, C, prior = image["surface"], image["C"], image["prior"]
    K = len(C) - 1
    A, (x, y), b = p.get("light"), p.get("at", p["start"]), p.get("level", 0.0)
    a = p["shape"] if len(p.get("shape", "")) == K and K else np.zeros(K)
    for r in range(rounds):
        dx, dy = p["x"] - x, p["y"] - y
        R = np.hypot(dx, dy)
        m = R < cam["fit"]
        H = np.r_[1.0, a] @ C
        P = S.rows(dx[m], dy[m]) @ C.T
        one = P @ np.r_[1.0, a]
        v = p["v"][m] - p.get("second", np.zeros(len(m)))[m]  # light of a second point, once it is known
        if A is None:
            q = R[m] < 2.0
            A = max(((v - b) * one)[q].sum() / (one[q] ** 2).sum(), 1e-6)
        res = v - A * one - b
        s2 = variance(cam, p, m, A, one, R[m])
        w = np.where(np.abs(res) < (30 if r == 0 else 5) * np.sqrt(s2) + (0.3 * A * np.abs(one) if r < 2 else 0), 1 / s2, 0)
        B = np.c_[one, -A * (S.rows(dx[m], dy[m], "x") @ H), -A * (S.rows(dx[m], dy[m], "y") @ H), np.ones(len(v)), A * P[:, 1:]]
        N, g = (B * w[:, None]).T @ B, B.T @ (w * res)
        for k in range(K):
            N[4 + k, 4 + k] += 1 / prior[k] ** 2
            g[4 + k] -= a[k] / prior[k] ** 2
        N[3, 3] += 1 / p["level_error"] ** 2
        g[3] -= b / p["level_error"] ** 2
        d = np.linalg.solve(N + 1e-12 * np.trace(N) * np.eye(4 + K), g)
        A, b = A + d[0], b + d[3]
        x, y = x + np.clip(d[1], -0.4, 0.4), y + np.clip(d[2], -0.4, 0.4)
        a = a + np.clip(d[4:], -0.7, 0.7)
    p.update(light=A, at=(x, y), level=b, shape=a, misfit=float((w * res ** 2).sum() / max((w > 0).sum() - 4 - K, 1)))
    return p


def solve_image(pics, cam, image):
    """The grid values of the point image (and of its shape terms) that fit all pictures best."""
    S, C, n = image["surface"], image["C"].copy(), image["surface"].n ** 2
    W, w, v, c = [], [], [], []
    for p in pics:
        dx, dy = p["x"] - p["at"][0], p["y"] - p["at"][1]
        R = np.hypot(dx, dy)
        m = R < S.half - 0.05
        M = S.rows(dx[m], dy[m])
        a = np.r_[1.0, p["shape"]]
        one = (M @ C.T) @ a
        s2 = variance(cam, p, m, p["light"], one, R[m])
        good = np.abs(p["v"][m] - p["level"] - p["light"] * one) < 5 * np.sqrt(s2)
        W.append(M); w.append(np.where(good, p["light"] ** 2 / s2, 0)); v.append((p["v"][m] - p["level"]) / p["light"]); c.append(np.repeat(a[:, None], m.sum(), 1))
    W, w, v, c = sp.vstack(W).tocsr(), np.concatenate(w), np.concatenate(v), np.concatenate(c, axis=1)
    bend, part = S.bending(), []
    for k in range(len(C)):
        N = (W.T @ sp.diags(w * c[k] ** 2) @ W).tocsc()
        d = N.diagonal()
        d = np.median(d[d > 0])
        part.append(splu((N + bend * (cam["smooth"][min(k, 1)] * d) + sp.identity(n) * (1e-6 * d)).tocsc()))
    P = (W @ C.T).T
    for _ in range(3 if len(C) > 1 else 1):
        for k in range(len(C)):
            r = v - sum(c[j] * P[j] for j in range(len(C)) if j != k)
            C[k] = part[k].solve(W.T @ (w * c[k] * r))
            P[k] = W @ C[k]
    return unit(cam, S, C)


def unit(cam, S, C):
    """scales the point image so that its light within the radius `norm` is 1"""
    r = cam["norm"]
    X, Y = [q.ravel() for q in np.meshgrid(np.arange(-int(r) - 1, int(r) + 1.5), np.arange(-int(r) - 1, int(r) + 1.5))]
    t = []
    for a, b in ((0, 0), (0.25, 0.25), (-0.25, 0.4), (0.5, -0.25)):
        m = np.hypot(X + a, Y + b) < r
        t.append((S.rows(X[m] + a, Y[m] + b) @ C[0]).sum())
    return C / np.mean(t)


def learn(pics, cam):
    """Point image from the pictures of other worlds. Starts with a round blob, then fits and solves in turn."""
    S = Surface(cam["half"], cam["grid"])
    X, Y = S.grid_places()
    R = np.hypot(X, Y)
    C = np.exp(-0.5 * (R / cam["width"]) ** 2) + 0.01 / (1 + (R / (2 * cam["width"])) ** 3)
    image = dict(surface=S, C=unit(cam, S, C.ravel()[None, :]), prior=np.zeros(0))
    pics = [{k: v for k, v in p.items() if k not in ("light", "at", "level", "shape")} for p in pics]

    def usable():
        limit = 4 * np.median([p["misfit"] for p in pics])
        return [p for p in pics if p["misfit"] < limit]
    for r, loose in enumerate((0.3, 0.1, 0.05, 0.03, 0.02)):
        for p in pics:
            p["loose"] = loose
            fit_world(p, cam, image, 5 if r == 0 else 3)
        image["C"] = solve_image(usable(), cam, image)
    for p in pics:
        p["loose"] = 0
    K = cam["shapes"]
    if not K:
        return image
    c = image["C"][0].reshape(S.n, S.n)
    cy, cx = np.gradient(c, S.grid)
    T = [X * cx + Y * cy + 2 * c, X * cx - Y * cy][:K]  # a wider or narrower image (focus); an image stretched along the rows
    image["C"] = np.array([c.ravel()] + [0.1 * t.ravel() * np.sqrt((c ** 2).sum() / (t ** 2).sum()) for t in T])
    image["prior"] = np.ones(K)
    for p in pics:
        p["shape"] = np.zeros(K)
    for r in range(4):
        for p in pics:
            fit_world(p, cam, image, 3)
        w = np.array([p["light"] ** 2 / (50 * np.median(p["var"]) + p["light"] * p["photons"]) for p in pics])
        w = np.minimum(w, np.percentile(w, 85))
        mean = np.average([p["shape"] for p in pics], axis=0, weights=w)  # the mean shape belongs to the image itself
        C = image["C"]
        C[0] += mean @ C[1:]
        for p in pics:
            p["shape"] = p["shape"] - mean
        c = C[0].reshape(S.n, S.n)  # and the terms must not hide a change of light or place
        cy, cx = np.gradient(c, S.grid)
        B = np.array([c.ravel(), cx.ravel(), cy.ravel()])
        C[1:] -= np.linalg.solve(B @ B.T, B @ C[1:].T).T @ B
        image["prior"] = np.maximum(1.5 * np.sqrt(np.average(np.array([p["shape"] for p in pics]) ** 2, axis=0, weights=w)), 0.08)
        image["C"] = solve_image(usable(), cam, image)
    return image


# ---------------------------------------------------------------- the leftover light
def leftover(p, cam, image):
    """Leftover light of a fitted picture, weighted, and everything a single point could still change in it (light, place, level, shape)."""
    S, C = image["surface"], image["C"]
    dx, dy = p["x"] - p["at"][0], p["y"] - p["at"][1]
    R = np.hypot(dx, dy)
    m = R < cam["fit"]
    dx, dy, a, K = dx[m], dy[m], p["shape"], len(p["shape"])
    H, P = np.r_[1.0, a] @ C, S.rows(dx, dy) @ C.T
    one = P @ np.r_[1.0, a]
    s = np.sqrt(variance(cam, p, m, p["light"], one, R[m]))
    res = p["v"][m] - p["level"] - p["light"] * one
    w = np.where(np.abs(res - p.get("second", np.zeros(len(m)))[m]) < 6 * s, 1 / s, 0)
    B = np.c_[one, S.rows(dx, dy, "x") @ H, S.rows(dx, dy, "y") @ H, np.ones(len(dx)), P[:, 1:]] * w[:, None]
    B[:, 1:3] *= p["light"]
    B[:, 4:] *= p["light"]
    r = res * w
    if K:
        B, r = np.r_[B, np.c_[np.zeros((K, 4)), np.diag(1 / image["prior"])]], np.r_[r, -a / image["prior"]]
    Q, _ = np.linalg.qr(B / np.linalg.norm(B, axis=0))
    return dict(dx=dx, dy=dy, w=w, r=r - Q @ (Q.T @ r), Q=Q, H=H * p["light"], S=S, K=K)


def at_offset(left, ox, oy):
    """Sums over pictures for a second point at the offset (ox, oy): share of the world's light = first / second, noise = 1 / sqrt(second)."""
    top = bottom = 0.0
    for q in left:
        near = np.hypot(q["dx"] - ox, q["dy"] - oy) < 5.0
        t = np.zeros(len(q["r"]))
        t[:len(near)][near] = (q["S"].rows(q["dx"][near] - ox, q["dy"][near] - oy) @ q["H"]) * q["w"][near]
        t -= q["Q"] @ (q["Q"].T @ t)
        top, bottom = top + t @ q["r"], bottom + t @ t
    return top, bottom


def best_offset(left, start, reach=1.5):
    """Place of the leftover point near `start`: offset, share, raw strength."""
    def cost(z):
        t, b = at_offset(left, *z)
        return -np.sign(t) * t * t / b + 1e3 * max(np.hypot(z[0] - start[0], z[1] - start[1]) - reach, 0)
    z = minimize(cost, start, method="Nelder-Mead", options=dict(xatol=2e-3, fatol=1e-2, initial_simplex=np.array(start) + [[0, 0], [0.3, 0], [0, 0.3]])).x
    t, b = at_offset(left, *z)
    return z, t / b, t / np.sqrt(b)


def scan(left, cam, spacing=0.4):
    """Strongest leftover point in the ring, and the scatter of the raw strength all over the ring."""
    lo, hi = np.array(cam["ring"]) / cam["step"]
    g = np.arange(-np.ceil(hi / spacing), np.ceil(hi / spacing) + 1) * spacing
    P = [(x, y) for x in g for y in g if lo <= np.hypot(x, y) <= hi]
    V = np.array([at_offset(left, *p) for p in P])
    s = V[:, 0] / np.sqrt(V[:, 1])
    order = np.argsort(-s)[:3]
    top = max((best_offset(left, P[i], 0.6) for i in order), key=lambda t: t[2])
    return top, float(np.sqrt(np.mean(s ** 2)))


# ---------------------------------------------------------------- reading the files
def sky_level(d):
    d = d[np.isfinite(d)].ravel()
    for _ in range(8):
        m = np.median(d)
        s = 1.4826 * np.median(np.abs(d - m))
        d = d[np.abs(d - m) < 3 * s]
    return d.mean()


def hubble_picture(path, quality):
    """One Hubble picture in electrons, its good pixels, and the place where the telescope aimed at the world."""
    with fits.open(path, memmap=False) as h:
        h0, h1 = h[0].header, h[1].header
        old = h0["INSTRUME"].strip() == "WFPC2"
        d = h[1].data.astype(float) * (7.12 if old else 1.0)  # WFPC2 counts to electrons; WFC3 is in electrons
        bad = fits.getdata(quality, 1).astype(int) & 639 if old else h[3].data & (4 | 256)
        wcs = WCS(h1) if old else WCS(h1, h)
    cd = 3600 * np.array([[h1["CD1_1"], h1["CD1_2"]], [h1["CD2_1"], h1["CD2_2"]]])
    off = 3600 * np.array([(h1["CRVAL1"] - h0["RA_TARG"]) * np.cos(np.radians(h0["DEC_TARG"])), h1["CRVAL2"] - h0["DEC_TARG"]])
    aim = np.linalg.solve(cd, -off) + [h1["CRPIX1"] - 1, h1["CRPIX2"] - 1]
    return dict(d=d, good=np.isfinite(d) & (bad == 0), wcs=wcs, aim=aim, old=old, header=h0, file=path.name)


def find_world(raw, reach=60):
    """The world is the brightest sharp spot within `reach` pixels of the aim that stays there in all pictures of the visit; stars slide away."""
    gx, gy = np.meshgrid(np.arange(-reach, reach + 1), np.arange(-reach, reach + 1))
    low = np.inf
    for r in raw:
        s = gaussian_filter(np.where(r["good"], r["d"] - np.median(r["d"]), 0), 1.0)
        s /= 1.4826 * np.median(np.abs(s - np.median(s)))
        low = np.minimum(low, map_coordinates(s, [gy + r["aim"][1], gx + r["aim"][0]], order=1, cval=-9))
    i = np.unravel_index(np.argmax(low), low.shape)
    return np.array([gx[i], gy[i]], float)


def hubble_visit(files, entry, old=False):
    """The four pictures of a visit, each as a cut-out around the world."""
    name, visit = entry.split(":")
    names = sorted(n for n in files if (n.startswith("u9yz" + visit + "0") and n.endswith("_c0m.fits") if old else n.startswith("ib2k" + visit) and n.endswith("_flc.fits")))[:4]
    if len(names) < 4 or old and any(n.replace("_c0m", "_c1m") not in files for n in names):
        return name, []
    raw = [hubble_picture(files[n], files.get(n.replace("_c0m", "_c1m"))) for n in names]
    step, out, H = find_world(raw), [], 16
    for r in raw:
        x, y = r["aim"] + step
        sky = r["wcs"].all_pix2world([[x, y], [x + 1, y], [x, y + 1]], 0)
        turn = 3600 * np.array([(sky[1:, 0] - sky[0, 0]) * np.cos(np.radians(sky[0, 1])), sky[1:, 1] - sky[0, 1]])  # one column, one row -> arcsec east, north
        ix, iy, d, h0 = int(round(x)), int(round(y)), r["d"], r["header"]
        level = sky_level(d[max(0, iy - 90):iy + 91, max(0, ix - 90):ix + 91])
        Y, X = np.mgrid[max(0, iy - H):min(d.shape[0], iy + H + 1), max(0, ix - H):min(d.shape[1], ix + H + 1)]
        g = r["good"][Y, X]
        p = dict(color=h0["FILTNAM1" if r["old"] else "FILTER"].strip(), x=X[g].astype(float), y=Y[g].astype(float), v=(d[Y, X] - level)[g], start=(x, y),
                 var=np.full(g.sum(), (31.0 if r["old"] else 12.5) + max(level, 0)), photons=1.0, level_error=0.3)  # 31 and 12.5: read-out and dark current, electrons squared
        out.append(dict(file=r["file"], mjd=(h0["EXPSTART"] + h0["EXPEND"]) / 2, turn=turn, pics=[p], aim=(h0["RA_TARG"], h0["DEC_TARG"])))
    return name, out


def slice_places(k, row, col):
    """Place of a detector pixel of Webb's NIRSpec IFU along and across the image slices, in arcsec, from the slice number k alone.
    Constants measured by us in the coordinate model of such a file (0.108 arcsec per row, 0.1065 per slice); good to 0.01 arcsec."""
    x, y = np.zeros(len(k)), 0.1962 + 0.1065 * np.where(k % 2 == 1, (k + 1) // 2, -(k - 2) // 2)
    for s in range(1, 31):
        m = k == s
        c = np.unique(col[m])
        lo, hi = np.full(2048, 10 ** 6), np.full(2048, -1)
        np.minimum.at(lo, col[m], row[m])
        np.maximum.at(hi, col[m], row[m])
        middle = np.polyfit((c - 700) / 300, (lo[c] + hi[c]) / 2, 3)
        x[m] = 0.108 * (row[m] - np.polyval(middle, (col[m] - 700) / 300)) + 0.022 * y[m]
    return x, y


def clipped_groups(key, v, w):
    """groups of equal key; marks values further than 4 scatters from the median of their group"""
    u, g = np.unique(key, return_inverse=True)
    end = np.cumsum(np.bincount(g))
    middle = (np.r_[0, end[:-1]] + end - 1) // 2
    med = v[np.lexsort((v, g))][middle]
    a = np.abs(v - med[g])
    return u, g, a < 4 * np.maximum(1.4826 * a[np.lexsort((a, g))][middle][g], 0.7 / np.sqrt(w)), med


def webb_exposure(path):
    """One Webb exposure (detector picture, before any cube is built) as a list of pictures, one per color.
    Each sample is one detector row of one slice, averaged along the wavelength, as a share of the world's light."""
    with fits.open(path, memmap=False) as h:
        k = h["REGIONS"].data
        lam = h["WAVELENGTH"].data
        use = (k > 0) & np.isfinite(h["SCI"].data) & (h["ERR"].data > 0) & ((h["DQ"].data & 1) == 0) & (lam > 0.80) & (lam < 2.80)
        row, col = np.nonzero(use)
        k, lam, f, e = k[use].astype(int), lam[use].astype(float), h["SCI"].data[use].astype(float), h["ERR"].data[use].astype(float)
        h0, h1 = h[0].header, h["SCI"].header
    x, y = slice_places(k, row, col)
    tick = ((lam - 0.80) / 0.03).astype(int)
    mid = 0.815 + 0.03 * np.arange(tick.max() + 1)

    def per_wavelength(values, m, how):
        t = np.array([how(values[m & (tick == q)]) if (m & (tick == q)).sum() > 15 else np.nan for q in range(len(mid))])
        g = np.isfinite(t)
        return np.interp(lam, mid[g], t[g])
    clean = f - per_wavelength(f, np.ones(len(f), bool), np.median)
    m = (lam > 1.0) & (lam < 2.4)  # find the world: the brightest place in a picture of all light from 1.0 to 2.4 micron
    u, g, _, val = clipped_groups(k[m] * 3000 + row[m], clean[m], np.ones(m.sum()))
    X, Y = np.bincount(g, x[m]) / np.bincount(g), np.bincount(g, y[m]) / np.bincount(g)
    box = [val[(np.abs(X - a) < 0.16) & (np.abs(Y - b) < 0.16)].sum() if abs(a) < 1.35 and abs(b) < 1.3 else -np.inf for a, b in zip(X, Y)]
    cx, cy = X[np.argmax(box)], Y[np.argmax(box)]
    for _ in range(10):
        r2 = (X - cx) ** 2 + (Y - cy) ** 2
        w = np.where(r2 < 0.16, np.exp(-0.5 * r2 / 0.13 ** 2) * val, 0)
        cx, cy = cx + 1.6 * (w * (X - cx)).sum() / w.sum(), cy + 1.6 * (w * (Y - cy)).sum() / w.sum()
    R = np.hypot(x - cx, y - cy)
    clean = f - per_wavelength(f, R > 0.7, np.median)
    light = per_wavelength(clean, R < 0.30, np.mean)  # the world's spectrum
    light = np.maximum(light, 0.02 * light.max())
    pics = []
    for a, b in COLORS:
        m = (lam >= a) & (lam < b) & (R < 1.3)
        q, w = clean[m] / light[m], (light[m] / e[m]) ** 2
        u, g, ok, _ = clipped_groups(k[m] * 3000 + row[m], q, w)
        w = w * ok
        n, W = np.bincount(g, ok), np.maximum(np.bincount(g, w), 1e-30)
        v = np.bincount(g, w * q) / W
        spread = np.sqrt(np.bincount(g, w * (q - v[g]) ** 2) / np.maximum(n - 1, 1))
        s = n >= 3
        pics.append(dict(color="%.2f-%.2f um" % (a, b), key=u[s], x=(np.bincount(g, w * x[m]) / W)[s] * 10, y=(np.bincount(g, w * y[m]) / W)[s] * 10, v=v[s],
                         var=(np.maximum(spread, 1) ** 2 / W)[s], photons=0.0, level_error=0.02, start=(cx * 10, cy * 10)))
    s, r = np.radians(h1["V3I_YANG"]), np.radians(h1["ROLL_REF"])  # slices against the telescope's axes; telescope against north
    turn = 0.1 * np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) @ np.array([[np.sin(s), np.cos(s)], [np.cos(s), -np.sin(s)]])
    return dict(file=path.name, mjd=h0["EXPMID"], turn=turn, pics=pics, aim=(h0["TARG_RA"], h0["TARG_DEC"]), world=h0["TARGPROP"])


def webb_visit(files, number):
    names = sorted(n for n in files if n.startswith("jw02418" + number + "001_") and n.endswith("_nrs1_cal.fits"))
    out = [webb_exposure(files[n]) for n in names[:4]]
    return (out[0]["world"] if out else number), out


# ---------------------------------------------------------------- measuring a visit
def vote(pics):
    """Cosmic rays: a sample far above what the other pictures of the visit show at the same place beside the world is dropped (Hubble only)."""
    Z = []
    for p in pics:
        dx, dy = p["x"] - p["at"][0], p["y"] - p["at"][1]
        Z.append((np.c_[dx, dy], p["excess"]))
    for i, p in enumerate(pics):
        others = []
        for j, (xy, z) in enumerate(Z):
            if j != i:
                d, k = cKDTree(xy).query(Z[i][0])
                others.append(np.where(d < 1.0, z[k], 0))
        hit = Z[i][1] - np.maximum(np.median(others, axis=0), 0) > 4.5
        near = cKDTree(Z[i][0][hit]).query(Z[i][0])[0] < 1.1 if hit.any() else hit
        p["var"] = np.where(hit | (near & (Z[i][1] > 2.0)), 1e12, p["var"])


def excess(p, cam, image):
    """leftover of every sample in units of its noise"""
    dx, dy = p["x"] - p["at"][0], p["y"] - p["at"][1]
    one = (image["surface"].rows(dx, dy) @ image["C"].T) @ np.r_[1.0, p["shape"]]
    return (p["v"] - p["level"] - p["light"] * one) / np.sqrt(variance(cam, p, slice(None), p["light"], one, np.hypot(dx, dy)))


def fit_visit(exposures, cam, images):
    """Fits the world in every picture of a visit; returns new exposures (the input stays as it is) with their leftover light."""
    out = [dict(e, pics=[dict(p) for p in e["pics"]]) for e in exposures]
    for e in out:
        for p in e["pics"]:
            fit_world(p, cam, images[p["color"]], 8)
    if cam["shapes"] and len(out) > 2:
        for e in out:
            e["pics"][0]["excess"] = excess(e["pics"][0], cam, images[e["pics"][0]["color"]])
        vote([e["pics"][0] for e in out])
        for e in out:
            fit_world(e["pics"][0], cam, images[e["pics"][0]["color"]], 4)
    for e in out:
        e["left"] = [leftover(p, cam, images[p["color"]]) for p in e["pics"]]
    return out


def every(exposures):
    return [q for e in exposures for q in e["left"]]


def teach(worlds, cam):
    pics = [p for w in worlds for e in w for p in e["pics"]]
    return {c: learn([p for p in pics if p["color"] == c], cam) for c in sorted({p["color"] for p in pics})}


def refine(exposures, cam, images, z):
    """Both points together: the world is fitted again with the second point allowed for, then the second point again, in turn."""
    for _ in range(4):
        z, share, _ = best_offset(every(exposures), z)
        for e in exposures:
            for p in e["pics"]:
                im = images[p["color"]]
                p["second"] = share * p["light"] * (im["surface"].rows(p["x"] - p["at"][0] - z[0], p["y"] - p["at"][1] - z[1]) @ (np.r_[1.0, p["shape"]] @ im["C"]))
                fit_world(p, cam, im, 3)
            e["left"] = [leftover(p, cam, images[p["color"]]) for p in e["pics"]]
    return best_offset(every(exposures), z)


def without_second(exposures):
    """the same pictures with the second point taken away"""
    return [dict(e, pics=[{k: (v - p["second"] if k == "v" else v) for k, v in p.items() if k != "second"} for p in e["pics"]]) for e in exposures]


def plant_hubble(exposures, donors, z, share, rng):
    """Adds the real light of another world, dimmed and moved by whole pixels, at about the offset z. Returns the pictures and the true offset."""
    out, true = [dict(e, pics=[dict(p) for p in e["pics"]]) for e in exposures], []
    for e in out:
        p = e["pics"][0]
        best = None
        for d in donors[p["color"]]:
            move = np.array(p["at"]) + z - d["at"]
            miss = move - np.round(move)
            if best is None or np.hypot(*miss) < best[0]:
                best = (np.hypot(*miss), d, np.round(move), z - miss)
        _, d, move, offset = best
        there = {(int(a), int(b)): c for a, b, c in zip(d["x"] + move[0], d["y"] + move[1], (d["v"] - d["level"]) / d["light"])}
        add = share * p["light"] * np.array([there.get((int(a), int(b)), 0.0) for a, b in zip(p["x"], p["y"])])
        p["v"] = p["v"] + add + rng.normal(size=len(add)) * np.sqrt(np.maximum(add, 0) * p["photons"])
        true.append(offset)
    return out, np.mean(true, axis=0)


def plant_webb(exposure, donor, share):
    """Adds another world's real light, dimmed, on the same detector pixels (nothing is moved): the offset is where that world happened to stand."""
    e, offset = dict(exposure, pics=[]), []
    for p, d in zip(exposure["pics"], donor["pics"]):
        _, i, j = np.intersect1d(p["key"], d["key"], return_indices=True)
        n = {k: (v[i] if k in ("x", "y", "v", "var", "key") else v) for k, v in p.items()}
        n["v"] = n["v"] + share * p["light"] * (d["v"][j] - d["level"]) / d["light"]
        n["var"] = n["var"] + (share * p["light"] / d["light"]) ** 2 * d["var"][j]
        e["pics"].append(n)
        offset.append(np.array(d["at"]) - p["at"])
    return e, np.mean(offset, axis=0)


def donors(visits, color):
    """bright pictures of other worlds that can serve as artificial points"""
    return [e["pics"][0] for w in visits for e in w if e["pics"][0]["color"] == color and e["pics"][0]["light"] > 3500 and e["pics"][0]["misfit"] < 2]


def trials(cam, empty, groups, z, share):
    """Artificial points in our own pictures, at the same distance in other directions, each measured with a point image that never saw the world whose
    light is used. Returns the errors for one picture and for all together."""
    rng, one, together = np.random.default_rng(1), [], []
    r = np.hypot(*z)
    if cam["key"] == "Webb":
        for images, visits in groups:
            for e in empty:
                for d in [d for w in visits for d in w]:
                    n, true = plant_webb(e, d, share)
                    if 0.7 * r < np.hypot(*true) < 1.35 * r:
                        zz, s, _ = refine(fit_visit([n], cam, images), cam, images, true)
                        one.append((s / share, *(zz - true)))
    else:
        for i in range(16):
            images, visits = groups[i % len(groups)]
            n, true = plant_hubble(empty, {c: donors(visits, c) for c in images}, r * np.array([np.cos(i * np.pi / 8), np.sin(i * np.pi / 8)]), share, rng)
            n = fit_visit(n, cam, images)
            refine(n, cam, images, true)
            for left, L in [(every(n), together)] + [(e["left"], one) for e in n]:
                zz, s, _ = best_offset(left, true)
                L.append((s / share, *(zz - true)))

    def errors(L):
        L = np.array(L)
        loss = np.median(L[:, 0])
        near = np.hypot(L[:, 1], L[:, 2]) * cam["step"] < 0.10
        rms = lambda q: np.sqrt(np.mean(np.minimum(np.abs(q), 4 * 1.4826 * np.median(np.abs(q))) ** 2))
        return dict(n=len(L), lost=(~near).sum(), loss=loss, share=rms(L[near, 0] - loss) / loss, place=cam["step"] * np.sqrt((rms(L[near, 1]) ** 2 + rms(L[near, 2]) ** 2) / 2))
    e1 = errors(one)
    return e1, errors(together) if together else dict(e1, share=e1["share"] / np.sqrt(len(empty)), place=e1["place"] / np.sqrt(len(empty)))


def untouched(w):
    """the pictures of a visit without earlier fits"""
    return [dict(e, pics=[{k: v for k, v in p.items() if k not in ("light", "at", "level", "shape", "second")} for p in e["pics"]]) for e in w]


def analyse(cam, target, others, n_controls, say):
    """The whole test for one visit of our world. `others`: list of (name, pictures of a visit); the first n_controls of them are the controls."""
    t0, UT = time.time(), lambda mjd, form: Time(mjd, format="mjd").strftime(form)
    mean = np.mean([e["mjd"] for e in target])
    say("\n%s\n%s\n%s, %s, program %d, %s. Other worlds: %d; controls: %d of them." % ("=" * 118, "", cam["key"].split()[0], cam["camera"], cam["program"], UT(mean, "%d %B %Y"), len(others), n_controls))
    images = teach([w for _, w in others], cam)
    seen = fit_visit(target, cam, images)
    turn, left = np.mean([e["turn"] for e in seen], axis=0), every(seen)
    (z, _, strength), _ = scan(left, cam)
    here = (lambda t: t[0] / t[1])(at_offset(left, *z))
    z, share, _ = refine(seen, cam, images, z)
    left = every(seen)

    rows, single, groups = [], [], []  # controls: the point image is learned without the world itself, in groups
    for g in range(cam["groups"]):
        group = [i for i in range(n_controls) if i % cam["groups"] == g]
        im = teach([w for i, (_, w) in enumerate(others) if i not in group], cam)
        groups.append((im, []))
        for i in group:
            w = fit_visit(others[i][1], cam, im)
            groups[-1][1].append(w)
            t, b = at_offset(every(w), *z)
            top, ring = scan(every(w), cam)
            single += [scan(e["left"], cam, 0.8)[1] for e in w]
            rows.append(dict(i=i, name=others[i][0], file=w[0]["file"], light=np.median([p["light"] for e in w for p in e["pics"]]), here=t / b, here_s=t / np.sqrt(b), top=top, ring=ring))
    rows.sort(key=lambda r: r["i"])
    scale, scale1 = max(np.median([r["ring"] for r in rows]), 1.0), max(np.median(single), 1.0)
    tops = np.array([r["top"][2] / scale for r in rows])
    as_strong = "%d of %d" % ((tops >= strength / scale).sum(), len(rows))

    e1, e4 = trials(cam, without_second(seen), groups, z, share)
    out = []

    def line(name, L, mjd, err, noise, color, note):
        zz, s, st = best_offset(L, z)
        (E, N), s, st = turn @ zz, s / e4["loss"], st / noise
        ds = err["share"] * share / e4["loss"]
        m, dm = -2.5 * np.log10(max(s, 1e-4)), 1.0857 * ds / max(s, 1e-4)
        angle = np.degrees(np.arctan2(E, N)) % 360
        say("  %-28s %s  %+.3f %+.3f +-%.3f   %.3f  %3.0f   %4.2f +-%.2f   %4.2f +-%.2f   %5.1f" % (name.split("_nrs1")[0].split("_flc")[0].split("_c0m")[0], UT(mjd, "%H:%M:%S"), E, N, err["place"], np.hypot(E, N), angle, 100 * s, 100 * ds, m, dm, st))
        out.append(dict(telescope=cam["key"].split()[0], camera=cam["camera"], program=cam["program"], file=name, mid_time_utc=UT(mjd, "%Y-%m-%d %H:%M:%S"), mjd="%.5f" % mjd, color=color, east_arcsec="%.3f" % E,
                        north_arcsec="%.3f" % N, place_error_arcsec="%.3f" % err["place"], distance_arcsec="%.3f" % np.hypot(E, N), angle_deg="%.0f" % angle, share_percent="%.2f" % (100 * s),
                        share_error_percent="%.2f" % (100 * ds), magnitudes_fainter="%.2f" % m, magnitude_error="%.2f" % dm, signal_to_noise="%.1f" % st, other_worlds_with_a_point_as_strong=as_strong if name.startswith("all") else "", note=note))
    say("Strongest point left over between %.2f and %.2f arcsec from our world%s:" % (*cam["ring"], " (%s)" % cam["note"] if cam["note"] else ""))
    say("  %-28s %-8s  %-21s   %-6s  %-4s  %-13s  %-14s  %s" % ("picture", "UTC", "arcsec east, north", "arcsec", "angle", "% of light", "mag fainter", "signal/noise"))
    for e in seen:
        line(e["file"], e["left"], e["mjd"], e1, scale1, e["pics"][0]["color"] if len(e["pics"]) == 1 else "%.2f-%.2f um" % (COLORS[0][0], COLORS[-1][1]), cam["note"])
    line("all together", left, mean, e4, scale, "all", cam["note"])
    say("  In each color, all pictures together%s:" % (" (a moon keeps its place; an effect of the optics moves outward with the wavelength)" if cam["key"] == "Webb" else ""))
    for c in sorted(images):
        zz, s, st = best_offset([q for e in seen for p, q in zip(e["pics"], e["left"]) if p["color"] == c], z)
        say("    %-14s %+.3f %+.3f   distance %.3f arcsec, %.2f %% of the light, %.2f magnitudes fainter" % (c, *(turn @ zz), np.hypot(*(turn @ zz)), 100 * s / e4["loss"], -2.5 * np.log10(max(s / e4["loss"], 1e-4))))
    places = np.array([[float(r["east_arcsec"]), float(r["north_arcsec"])] for r in out[:-1]])
    a, b = np.array(seen[0]["aim"]), np.array(seen[-1]["aim"])
    slide = 3600 * np.hypot((a[0] - b[0]) * np.cos(np.radians(a[1])), a[1] - b[1])
    against = (" A star would have slid by %.2f arcsec from the first to the last picture." if cam["key"] == "Webb" else
               " Against the stars the world moved by %.2f arcsec from the first to the last picture, as seen from the center of the Earth (Hubble's own orbit changes this by some tenths).")
    say("  From picture to picture the place changes by %.3f arcsec (scatter per axis).%s" % (np.sqrt(places.var(axis=0, ddof=1).mean()), against % slide if slide > 0.02 else ""))
    say("  Errors come from %d artificial points at about the same distance, one picture each: %d lost, the others found with %.0f %% of their light (this loss is corrected above)." % (e1["n"], e1["lost"], 100 * e4["loss"]))
    say("Controls, treated in the same way:")
    say("  Same offset in the camera: the other worlds show %+.2f %% of their light on average, scatter %.2f %%, highest %.2f %% (%s); ours, measured the same way, %.2f %%." % (
        100 * np.mean([r["here"] for r in rows]), 100 * np.std([r["here"] for r in rows]), 100 * max(r["here"] for r in rows), max(rows, key=lambda r: r["here"])["name"], 100 * here))
    say("  Strongest false point anywhere in the ring: signal/noise %.1f in the middle world, highest %s; ours %.1f." % (np.median(tops), ", ".join("%.1f (%s)" % (tops[i], rows[i]["name"]) for i in np.argsort(-tops)[:4]), strength / scale))
    say("  Other worlds with a false point as strong as ours: %s. (All strengths are divided by %.2f, the usual scatter in the rings of the other worlds.)" % (as_strong, scale))
    ours = dict(name="(145480) 2005 TB190, our world", file=seen[0]["file"], light=np.median([p["light"] for e in seen for p in e["pics"]]), here=here, here_s=strength, top=(z, here, strength))
    controls = [dict(telescope=cam["key"].split()[0], camera=cam["camera"], program=cam["program"], world=r["name"], first_file=r["file"], electrons_per_picture="" if cam["key"] == "Webb" else "%.0f" % r["light"],
                     same_place_share_percent="%.2f" % (100 * r["here"]), same_place_signal_to_noise="%.1f" % (r["here_s"] / scale), strongest_point_share_percent="%.2f" % (100 * r["top"][1]),
                     strongest_point_signal_to_noise="%.1f" % (r["top"][2] / scale), strongest_point_distance_arcsec="%.2f" % (cam["step"] * np.hypot(*r["top"][0]))) for r in [ours] + rows]
    return dict(rows=out, controls=controls, place=turn @ best_offset(left, z)[0], error=e4["place"], images=images, seen=seen, z=z, share=share, groups=groups, scale=scale, seconds=time.time() - t0)


def what_hubble_would_show(cam, r, say):
    """Artificial points of 2 % at several distances: how many come back near their place, and what our pictures show at those distances."""
    empty, rng, left = without_second(r["seen"]), np.random.default_rng(2), every(fit_visit(untouched(r["seen"]), cam, r["images"]))
    say("What these pictures would show: 8 artificial points with 2 % of the light at each distance. Seen = signal/noise of 5 or more within 0.03 arcsec of the place.")
    for d in (0.10, 0.13, 0.16, 0.20, 0.25, 0.30):
        seen, sn = 0, []
        for i in range(8):
            images, visits = r["groups"][i % len(r["groups"])]
            a = i * np.pi / 4 + 0.2
            n, true = plant_hubble(empty, {c: donors(visits, c) for c in images}, d / cam["step"] * np.array([np.cos(a), np.sin(a)]), 0.02, rng)
            z, _, s = best_offset(every(fit_visit(n, cam, images)), true)
            sn.append(s / r["scale"])
            seen += sn[-1] >= 5 and np.hypot(*(z - true)) * cam["step"] < 0.03
        real = [at_offset(left, d / cam["step"] * np.cos(a), d / cam["step"] * np.sin(a)) for a in np.arange(60) * np.pi / 30]
        say("  %.2f arcsec: %d of 8 seen, signal/noise %4.1f (%.1f to %.1f). Strongest light that our pictures really show at this distance: %.1f" % (d, seen, np.median(sn), min(sn), max(sn), max(t / np.sqrt(b) for t, b in real) / r["scale"]))


# ---------------------------------------------------------------- simple orbits
def sky_axes(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    return np.array([[-np.sin(a), np.cos(a), 0], [-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)]])


def circular_orbits(dates, say, missed=None):
    """Circular orbits of any size (2,000 to 60,000 km, the same chance for every doubling) and any tilt. The time of one turn is not known, so the moon may
    stand anywhere on its circle at each date; an orbit counts by the chance that it shows the moon at every place in `dates`."""
    rng, W, A, near = np.random.default_rng(3), [], [], []
    phase = (np.arange(180) + 0.5) / 180 * 2 * np.pi
    for _ in range(80):
        a = np.exp(rng.uniform(np.log(2000), np.log(60000), 10000))
        u, v = rng.normal(size=(2, 10000, 3))
        u /= np.linalg.norm(u, axis=1)[:, None]
        v = np.cross(u, v)
        v /= np.linalg.norm(v, axis=1)[:, None]

        def track(d):  # arcsec east and north, for every orbit and phase
            X = sky_axes(*d["aim"]).T
            return (np.cos(phase)[None, :, None] * (u @ X)[:, None, :] + np.sin(phase)[None, :, None] * (v @ X)[:, None, :]) * (a / (725.27 * d["au"]))[:, None, None]
        w = np.ones(10000)
        for d in dates:
            w = w * np.exp(-0.5 * ((track(d) - d["place"]) ** 2).sum(-1) / max(d["error"], 0.01) ** 2).mean(1)
        W.append(w)
        A.append(a)
        if missed:
            r = np.linalg.norm(track(missed), axis=-1)
            near.append([(r < 0.16).mean(1), (r < 0.20).mean(1)])
    w, a = np.concatenate(W), np.concatenate(A)
    w /= w.sum()
    o = np.argsort(a)
    q = np.interp((0.05, 0.16, 0.5, 0.84, 0.95), np.cumsum(w[o]), a[o])
    say("    distance from the world %d km; two thirds of these orbits: %d to %d km; nine tenths: %d to %d km" % tuple(int(round(q[k], -2)) for k in (2, 1, 3, 0, 4)))
    if missed:
        n = np.concatenate(near, axis=1) @ w
        say("    chance that such a moon stood within 0.16 arcsec of the world on %s: %.0f %%; within 0.20 arcsec: %.0f %%" % (missed["name"], 100 * n[0], 100 * n[1]))
    return w, a


# ---------------------------------------------------------------- main
def main(folders):
    files, lines, epochs, controls, dates, missed = {}, [], [], [], [], None
    for f in folders:
        for p in sorted(Path(f).rglob("*.fits")):
            files.setdefault(p.name.lower(), p)

    def say(s=""):
        print(s, flush=True)
    say("measure_moon.py: the faint point beside (145480) 2005 TB190 in public Webb and Hubble pictures")
    parts = [(WEBB, webb_visit(files, WEBB_WORLD), [webb_visit(files, n) for n in WEBB_OTHERS], [])]
    for cam, world, first, more, old in ((WFPC2, WFPC2_WORLD, WFPC2_CONTROLS, WFPC2_TEACHERS, True), (WFC3, WFC3_WORLD, WFC3_CONTROLS, WFC3_TEACHERS, False)):
        parts.append((cam, hubble_visit(files, world, old), *([hubble_visit(files, e, old) for e in L.split()] for L in (first, more))))
    for cam, (_, target), first, more in parts:
        first, more = [w for w in first if len(w[1]) == 4], [w for w in more if len(w[1]) == 4]
        if len(target) < 4 or len(first) < 4:
            say("\n%s, %s, %s: left out. It needs the four pictures of our world and those of at least four other worlds (see README.md)." % (cam["key"].split()[0], cam["camera"], cam["year"]))
            continue
        r = analyse(cam, target, first + more, len(first), say)
        epochs += r["rows"]
        controls += r["controls"]
        d = dict(name=Time(target[0]["mjd"], format="mjd").strftime("%d %B %Y"), au=DISTANCE[cam["year"]], aim=target[0]["aim"], place=r["place"], error=r["error"])
        if cam["year"] == "2010":
            what_hubble_would_show(cam, r, say)
            missed = d
        else:
            dates.append(d)
    if len(dates) == 2:
        say("\n%s\n\nRound orbits of any tilt through the places of %s, the moon anywhere on its circle at each date. Many orbits fit, and none of this is a measured orbit." % ("=" * 118, " and ".join(d["name"] for d in dates)))
        circular_orbits(dates, say, missed)
    for name, rows in (("epochs.csv", epochs), ("controls.csv", controls)):
        if rows:
            with open(name, "w", newline="", encoding="utf-8") as f:
                f.write("# Copyright (c) 2026 Mars Projects LLC. CC BY 4.0. Made by measure_moon.py.\n")
                w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    main(sys.argv[1:])
