"""Link moving detections across epochs. Used by run_search.py for real, planted and scrambled data alike.
Model at time t: theta(t)*(1 - g*oz(t)) = theta0 + thetadot*(t-tref) - g*(O(t)-O(tref)), g = 1/distance, oz = Roman's motion along
the line of sight (added 31 Dec 2026: over 4.8 days its neglect costs near objects); bound orbits only.
O is Roman's heliocentric position from JPL Horizons (getobs.py), projected on (east, north) at the field centre."""
import os

import numpy as np
from numba import njit
from scipy.spatial import cKDTree

ARC = 206264.80624709636
GM = 0.01720209895 ** 2
RA0, DE0, MJD0 = 35.65, -4.85, 61397.0
UTC2TDB = 69.184 / 86400.0
OBS = os.environ.get("ROMAN_XYZ", "")
TREF = 2.4  # days after MJD0: middle of the 4.8 days
DIST = 1.0 / np.linspace(1 / 300, 1 / 8, 720)  # distances from Roman, au


def observer(tdays):
    d = np.loadtxt(OBS, delimiter=",", skiprows=1); q = np.atleast_1d(tdays) + UTC2TDB
    assert q.min() > d[0, 0] - 2400000.5 - MJD0 and q.max() < d[-1, 0] - 2400000.5 - MJD0, "outside the table of Roman's positions"
    from scipy.interpolate import CubicSpline
    e = CubicSpline(d[:, 0] - 2400000.5 - MJD0, d[:, 1:4])(np.atleast_1d(tdays) + UTC2TDB)
    a, b = np.radians(RA0), np.radians(DE0)
    ea = np.array([-np.sin(a), np.cos(a), 0]); ed = np.array([-np.sin(b) * np.cos(a), -np.sin(b) * np.sin(a), np.cos(b)])
    los = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
    return np.c_[e @ ea, e @ ed], e @ los, np.linalg.norm(e, axis=1)


@njit(cache=True)
def fit(ids, n, t, x, y, s, ox, oy, oz, dist, vlim, out, K):
    """Weighted straight-line fit after removing parallax, for each distance; best bound one. out = chi2,k,x0,vx,y0,vy;
    K holds the same for every distance (the path is searched along all distances the data still allow)"""
    S = St = Stt = 0.0
    for q in range(n):
        i = ids[q]; w = 1 / s[i] ** 2
        S += w; St += w * t[i]; Stt += w * t[i] * t[i]
    D = S * Stt - St * St
    out[0] = 1e30
    if D <= 1e-9 * S * S:
        return
    for k in range(len(dist)):
        g = 206264.80624709636 / dist[k]
        Sx = Sxt = Sy = Syt = 0.0
        for q in range(n):
            i = ids[q]; w = 1 / s[i] ** 2; h = 1 - oz[i] / dist[k]; X = x[i] * h + g * ox[i]; Y = y[i] * h + g * oy[i]
            Sx += w * X; Sxt += w * X * t[i]; Sy += w * Y; Syt += w * Y * t[i]
        vx = (S * Sxt - St * Sx) / D; vy = (S * Syt - St * Sy) / D
        v = np.sqrt(vx * vx + vy * vy)
        if v > vlim[k]:
            f = vlim[k] / v; vx *= f; vy *= f
        x0 = (Sx - vx * St) / S; y0 = (Sy - vy * St) / S
        c = 0.0
        for q in range(n):
            i = ids[q]
            h = 1 - oz[i] / dist[k]
            c += ((x[i] * h + g * ox[i] - x0 - vx * t[i]) ** 2 + (y[i] * h + g * oy[i] - y0 - vy * t[i]) ** 2) / s[i] ** 2
        K[k, 0] = c; K[k, 1] = x0; K[k, 2] = vx; K[k, 3] = y0; K[k, 4] = vy
        if c < out[0]:
            out[0] = c; out[1] = k; out[2] = x0; out[3] = vx; out[4] = y0; out[5] = vy


@njit(cache=True)
def grow(a, b, t, x, y, s, ox, oy, oz, img, ep, ept, eps_w, dist, vlim, eox, cell, x00, y00, nx, ny, start, order, gate, chi_add, maxn, ids, f):
    """Extend the pair (a, b) epoch by epoch, nearest in time first; within an epoch the detection that raises chi2 least."""
    ids[0] = a; ids[1] = b; n = 2
    K = np.zeros((len(dist), 5)); K2 = np.zeros((len(dist), 5))
    fit(ids, n, t, x, y, s, ox, oy, oz, dist, vlim, f, K)
    if f[0] > 1e29:
        return 0
    ne = len(ept); done = np.zeros(ne, np.bool_); tr = np.zeros(maxn + 1, np.int64); h = np.zeros(6)
    t0 = 0.5 * (t[a] + t[b])
    for _ in range(ne):
        e = -1
        for j in range(ne):
            if not done[j] and (e < 0 or abs(ept[j] - t0) < abs(ept[e] - t0)):
                e = j
        done[e] = True
        while n < maxn:
            tm = 0.0; s2 = 0.0
            for q in range(n):
                tm += t[ids[q]] / n; s2 += s[ids[q]] ** 2 / n
            stt = 0.0
            for q in range(n):
                stt += (t[ids[q]] - tm) ** 2
            sv = np.sqrt(s2 / max(stt, 1e-12))
            # box holding the path during the epoch
            lim = gate * sv * (abs(ept[e] - tm) + eps_w[e]) + 0.5
            if lim > 8:
                lim = 8.0
            bestc = 1e30; bi = -1
            xa = ya = 1e30; xb = yb = -1e30
            for k in range(len(dist)):
                if K[k, 0] > f[0] + 9:
                    continue
                g = 206264.80624709636 / dist[k]
                he = 1 - eox[2, e] / dist[k]; cx = (K[k, 1] + K[k, 2] * ept[e] - g * eox[0, e]) / he; cy = (K[k, 3] + K[k, 4] * ept[e] - g * eox[1, e]) / he
                rx = (abs(K[k, 2]) + g * 0.0176 + abs(cx) * 0.0176 / dist[k]) * eps_w[e] + lim + 1; ry = (abs(K[k, 4]) + g * 0.0176 + abs(cy) * 0.0176 / dist[k]) * eps_w[e] + lim + 1
                xa = min(xa, cx - rx); xb = max(xb, cx + rx); ya = min(ya, cy - ry); yb = max(yb, cy + ry)
            i0 = max(int((xa - x00) / cell), 0); i1 = min(int((xb - x00) / cell), nx - 1)
            j0 = max(int((ya - y00) / cell), 0); j1 = min(int((yb - y00) / cell), ny - 1)
            for ii in range(i0, i1 + 1):
                for jj in range(j0, j1 + 1):
                    c = e * nx * ny + ii * ny + jj
                    for z in range(start[c], start[c + 1]):
                        q = order[z]
                        l = gate * np.sqrt(s[q] ** 2 + (sv * (t[q] - tm)) ** 2) + 0.02
                        if l > 8:
                            l = 8.0
                        near = False
                        for k in range(len(dist)):
                            if K[k, 0] <= f[0] + 9:
                                g = 206264.80624709636 / dist[k]
                                hq = 1 - oz[q] / dist[k]; dx = x[q] - (K[k, 1] + K[k, 2] * t[q] - g * ox[q]) / hq; dy = y[q] - (K[k, 3] + K[k, 4] * t[q] - g * oy[q]) / hq
                                if dx * dx + dy * dy <= l * l:
                                    near = True; break
                        if not near:
                            continue
                        dup = False
                        for w in range(n):
                            if img[ids[w]] == img[q] or abs(t[ids[w]] - t[q]) < 1e-4:
                                dup = True
                        if dup:
                            continue
                        for w in range(n):
                            tr[w] = ids[w]
                        tr[n] = q
                        fit(tr, n + 1, t, x, y, s, ox, oy, oz, dist, vlim, h, K2)
                        if h[0] - f[0] < chi_add and h[0] < bestc:
                            bestc = h[0]; bi = q
            if bi < 0:
                break
            ids[n] = bi; n += 1
            fit(ids, n, t, x, y, s, ox, oy, oz, dist, vlim, f, K)
    return n


class Linker:
    def __init__(self, t, x, y, s, flux, ferr, img, ep, imgt, floor=0.009):
        self.tref = TREF; self.t = t - self.tref; self.x, self.y, self.img, self.ep, self.flux, self.ferr = x, y, img, ep.astype(np.int64), flux.astype(float), ferr.astype(float)
        self.s = np.hypot(s, floor).astype(float)
        o0, l0, r0 = observer([self.tref]); oi, li, _ = observer(imgt); oi = oi - o0; self.oz = (li - l0)[img]
        self.ox, self.oy = oi[img, 0], oi[img, 1]
        rh = np.sqrt(DIST ** 2 + 2 * DIST * l0[0] + r0[0] ** 2)
        self.vlim = np.sqrt(2 * GM / rh) / DIST * ARC
        a, _, _ = observer([self.tref + 0.5]); b, _, _ = observer([self.tref - 0.5]); self.vobs = (a - b)[0]
        ne = int(self.ep.max()) + 1; self.ept = np.array([(self.t[self.ep == e].min() + self.t[self.ep == e].max()) / 2 if (self.ep == e).any() else 1e3 for e in range(ne)])
        self.epw = np.array([np.ptp(self.t[self.ep == e]) / 2 if (self.ep == e).any() else 0 for e in range(ne)])
        oe, le, _ = observer(np.where(self.ept < 100, self.ept, 0) + self.tref); self.eox = np.vstack([(oe - o0).T, le - l0])
        self.cell = 20.0; self.x00, self.y00 = x.min() - 1, y.min() - 1
        self.nx, self.ny = int((x.max() - self.x00) / self.cell) + 1, int((y.max() - self.y00) / self.cell) + 1
        c = self.ep * self.nx * self.ny + ((x - self.x00) / self.cell).astype(np.int64) * self.ny + ((y - self.y00) / self.cell).astype(np.int64)
        self.order = np.argsort(c, kind="stable"); self.start = np.searchsorted(c[self.order], np.arange(ne * self.nx * self.ny + 1))

    def dofit(self, ids):
        f = np.zeros(6); ids = np.asarray(ids, np.int64)
        fit(ids, len(ids), self.t, self.x, self.y, self.s, self.ox, self.oy, self.oz, DIST, self.vlim, f, np.zeros((len(DIST), 5)))
        return f

    def tracklets(self, rmin=0.2, rmax=6.0, dtmax=1.0, nsig=3.5, fluxsig=5.0):
        A, B = [], []
        for e in np.unique(self.ep):
            i = np.where(self.ep == e)[0]
            p = cKDTree(np.c_[self.x[i], self.y[i]]).query_pairs(rmax * dtmax, output_type="ndarray")
            a, b = i[p[:, 0]], i[p[:, 1]]
            dt = 24 * abs(self.t[b] - self.t[a]); d = np.hypot(self.x[a] - self.x[b], self.y[a] - self.y[b])
            k = (dt > 0.03) & (dt < dtmax) & (d < rmax * dt + nsig * np.hypot(self.s[a], self.s[b])) & (d > rmin * dt)
            fr = 0.15 * (self.flux[a] + self.flux[b]) / 2
            k &= abs(self.flux[a] - self.flux[b]) < fluxsig * np.sqrt(self.ferr[a] ** 2 + self.ferr[b] ** 2 + fr ** 2)
            A.append(a[k]); B.append(b[k])
        A, B = np.concatenate(A), np.concatenate(B)
        c = np.array([self.dofit([u, v])[0] for u, v in zip(A, B)]) if len(A) else np.zeros(0)
        k = c < 2 * nsig ** 2
        return np.c_[A[k], B[k]]

    def run(self, min_ep=2, min_det=4, gate=4.0, chi_add=16.0, maxn=40, **kw):
        tr = self.tracklets(**kw); ids = np.zeros(maxn, np.int64); f = np.zeros(6); res = {}
        for a, b in tr:
            n = grow(a, b, self.t, self.x, self.y, self.s, self.ox, self.oy, self.oz, self.img, self.ep, self.ept, self.epw, DIST, self.vlim, self.eox,
                     self.cell, self.x00, self.y00, self.nx, self.ny, self.start, self.order, gate, chi_add, maxn, ids, f)
            if n >= min_det and len(np.unique(self.ep[ids[:n]])) >= min_ep:
                res[tuple(sorted(ids[:n].tolist()))] = f.copy()
        out, taken = [], set()
        for i, g in sorted(res.items(), key=lambda z: (-len(z[0]), z[1][0])):
            if not any(q in taken for q in i):
                out.append((i, g)); taken.update(i)
        return tr, out
