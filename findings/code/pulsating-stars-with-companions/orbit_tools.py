"""Orbits from pulse times and from positions on the sky. Needs numpy and scipy."""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 2457936.875          # 2017.5, the reference time of Gaia DR4
LIGHT_S_PER_AU = 499.005


def table(name):
    rows = list(csv.DictReader(open(os.path.join(HERE, name))))
    out = {}
    for k in rows[0]:
        try: out[k] = np.array([float(r[k]) for r in rows])
        except ValueError: out[k] = np.array([r[k] for r in rows])
        if k == 'gaia_dr4': out[k] = np.array([r[k] for r in rows])
    return out


def kepler(t, P, e, Tp):
    """eccentric anomaly at the times t; Tp in days after T0"""
    M = 2 * np.pi * (((t - T0 - Tp) / P) % 1); E = M + e * np.sin(M)
    for _ in range(50): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


def distance_curve(t, P, e, w, Tp):
    """how far behind the centre of mass the star is, in units of a sin i"""
    E = kepler(t, P, e, Tp); f = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return (1 - e * e) * np.sin(f + w) / (1 + e * np.cos(f))


# --- pulse times -----------------------------------------------------------------------------------------------
# extra scatter in seconds added to the errors of each data set (see README), and how freely its zero point may move
EXTRA = {'ASAS-SN V': 100, 'ASAS-SN g': 70, 'Catalina': 150, 'SuperWASP': 80, 'Gaia G': 40, 'Gaia BP': 60, 'Gaia RP': 60, 'TESS': 50}
ZERO = {'Gaia BP': 300, 'Gaia RP': 300, 'ASAS-SN V': 200, 'ASAS-SN g': 200, 'TESS': 200, 'SuperWASP': 200, 'Catalina': 200}


class Pulses:
    """delays = constant + drift (+ slow period change) + zero points of the data sets + K * distance_curve"""
    def __init__(self, sets, period_change=True, name='pulse_times_sb796.csv', extra=EXTRA, zero=ZERO):
        d = table(name); b = np.array(['TESS' if s.startswith('TESS') else s for s in d['data_set']]); k = np.isin(b, sets)
        self.t, self.y, self.b = d['bjd_tdb'][k], d['delay_s'][k], b[k]; self.err = d['error_s'][k]
        self.e = np.hypot(self.err, [extra[s] for s in self.b]); x = (self.t - T0) / 1000
        free = [s for s in sets[1:] if (self.b == s).any()]; self.nl = 3 if period_change else 2
        self.base = np.column_stack([np.ones(len(x)), x] + ([x * x] if period_change else []) + [(self.b == s) * 1. for s in free])
        self.zero = np.array([zero[s] for s in free])

    def linear(self, p=None):
        A = self.base if p is None else np.column_stack([self.base, distance_curve(self.t, *p)])
        Z = np.zeros((len(self.zero), A.shape[1])); Z[:, self.nl:self.nl + len(self.zero)] = np.diag(1 / self.zero)
        A, y = np.vstack([A / self.e[:, None], Z]), np.r_[self.y / self.e, np.zeros(len(self.zero))]
        c = np.linalg.lstsq(A, y, rcond=None)[0]; return c, np.sqrt(np.diag(np.linalg.pinv(A.T @ A))), y - A @ c

    def fit(self, starts, prior=None):
        """prior = (values, errors) of P, e, w, Tp, or None"""
        def res(p):
            if not (300 < p[0] < 8000 and 0 <= p[1] < .93): return np.full(len(self.y) + len(self.zero) + 4, 1e3)
            return np.r_[self.linear(p)[2], (p - prior[0]) / prior[1] if prior else np.zeros(4)]
        s = min((least_squares(res, np.array(q, float), x_scale=(50, .05, .2, 50)) for q in starts), key=lambda z: z.cost)
        return s.x, np.sqrt(np.diag(np.linalg.pinv(s.jac.T @ s.jac))), 2 * s.cost


def v1397_pulses():
    return Pulses(['ASAS-SN V', 'ASAS-SN g'], True, 'pulse_times_v1397cyg.csv', {'ASAS-SN V': 200, 'ASAS-SN g': 200}, {'ASAS-SN g': 1e6})


def gaia(star):
    d = table('gaia_dr4_values.csv'); i = list(d['star']).index(star); return {k: v[i] for k, v in d.items()}


# --- positions on the sky --------------------------------------------------------------------------------------
class Sky:
    """Gaia's positions along the scan = place + parallax + motion + orbit (Thiele-Innes constants)"""
    def __init__(self, name, start):
        d = table(name); self.t, self.w, self.err, self.pf = d['bjd'], d['along_scan_mas'], d['error_mas'], d['parallax_factor']; psi = np.radians(d['scan_angle_deg'])
        self.S, self.C = np.sin(psi), np.cos(psi); x = (self.t - T0) / 365.25; self.B = np.column_stack([self.S, self.C, self.pf, x * self.S, x * self.C])
        self.keep = np.ones(len(self.t), bool); self.extra = 0.
        self._clean(None); self._clean(start)

    def _clean(self, p):
        for _ in range(6):
            r = self.w - self.model(p); z = r / np.hypot(self.err, self.extra); self.keep = abs(z) < 4.5 * 1.4826 * np.median(abs(z))
            for j in np.arange(0, 2, .005):
                if np.sum(r[self.keep] ** 2 / (self.err[self.keep] ** 2 + j * j)) < self.keep.sum() - 12: break
            self.extra = j

    def columns(self, p):
        if p is None: return self.B
        E = kepler(self.t, *p); X, Y = np.cos(E) - p[1], np.sqrt(1 - p[1] ** 2) * np.sin(E)
        return np.column_stack([self.B, X * self.C, X * self.S, Y * self.C, Y * self.S])

    def linear(self, p=None):
        A = self.columns(p); W = self.keep / np.hypot(self.err, self.extra); c = np.linalg.lstsq(A * W[:, None], self.w * W, rcond=None)[0]; return c, (self.w - A @ c) * W

    def model(self, p): return self.columns(p) @ self.linear(p)[0]

    def fit(self, start):
        s = least_squares(lambda p: self.linear(p)[1] if 200 < p[0] < 9000 and 0 <= p[1] < .93 else np.full(len(self.t), 1e2), start, x_scale=(50, .05, 50))
        return s.x, np.sqrt(np.diag(np.linalg.pinv(s.jac.T @ s.jac))), 2 * s.cost

    def points(self, p, step):
        """mean place east and north of the centre of mass (mas) in steps of `step` days, everything but the orbit taken off"""
        r = self.w - self.B @ self.linear(p)[0][:5]; b = np.floor((self.t - self.t.min()) / step); out = []
        for u in np.unique(b):
            k = (b == u) & self.keep
            if k.sum() < 18: continue
            W = 1 / np.hypot(self.err[k], self.extra); A = np.column_stack([self.S[k], self.C[k]]) * W[:, None]; c = np.linalg.lstsq(A, r[k] * W, rcond=None)[0]; V = np.linalg.inv(A.T @ A)
            scale = max(1, np.sqrt(np.sum((r[k] * W - A @ c) ** 2) / (k.sum() - 2))) * 3      # the 9 CCDs of one crossing share their error
            out.append((self.t[k].mean(), *c, *(np.sqrt(np.diag(V)) * scale)))
        return np.array(out).T

    def path(self, p, t):
        A, B, F, G = self.linear(p)[0][5:]; E = kepler(t, *p); X, Y = np.cos(E) - p[1], np.sqrt(1 - p[1] ** 2) * np.sin(E); return X * B + Y * G, X * A + Y * F

    def shape(self, p):
        """size in mas and inclination in degrees from the Thiele-Innes constants"""
        A, B, F, G = self.linear(p)[0][5:]; u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
        a = np.sqrt(u + np.sqrt(max(u * u - v * v, 0))); return a, np.degrees(np.arccos(np.clip(v / a / a, -1, 1)))


def joint(pulses, sky, start):
    """one orbit for both; p = P, e, Tp, w, size on the sky (mas), inclination, node (radians); K stays free"""
    W = sky.keep / np.hypot(sky.err, sky.extra); BW = sky.B * W[:, None]; inv = np.linalg.pinv(BW); c, s = np.cos, np.sin
    def on_sky(p):
        E = kepler(sky.t, p[0], p[1], p[2]); X, Y = np.cos(E) - p[1], np.sqrt(1 - p[1] ** 2) * np.sin(E); w, a, i, O = p[3:]
        A, B = a * (c(w) * c(O) - s(w) * s(O) * c(i)), a * (c(w) * s(O) + s(w) * c(O) * c(i)); F, G = a * (-s(w) * c(O) - c(w) * s(O) * c(i)), a * (-s(w) * s(O) + c(w) * c(O) * c(i))
        y = (sky.w - (X * A + Y * F) * sky.C - (X * B + Y * G) * sky.S) * W; return y - BW @ (inv @ y)
    def res(p):
        if not (300 < p[0] < 8000 and 0 <= p[1] < .93 and p[4] > 0 and 0 < p[5] < np.pi): return np.full(len(sky.t) + len(pulses.y) + len(pulses.zero), 50.)
        return np.r_[on_sky(p), pulses.linear((p[0], p[1], p[3], p[2]))[2]]
    f = least_squares(res, start, x_scale=(50, .05, 50, .2, .05, .1, .2), max_nfev=200); return f.x, np.linalg.pinv(f.jac.T @ f.jac), 2 * f.cost

