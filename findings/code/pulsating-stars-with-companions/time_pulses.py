"""From the public light curves to the pulse times of both stars. Needs numpy, pandas, astropy.
Usage: python3 time_pulses.py FOLDER_WITH_LIGHT_CURVES OUTPUT_FOLDER   (the light curves are public but not in this folder, see README)"""
import glob, os, sys, warnings
import numpy as np, pandas as pd, astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.table import Table
from astropy.time import Time
warnings.filterwarnings('ignore')
T0 = 2457936.875


def waves(phase, n): return np.column_stack([f(2 * np.pi * k * phase) for k in range(1, n + 1) for f in (np.cos, np.sin)])


def clipped_fit(A, y, w):
    k = np.ones(len(y), bool)
    for _ in range(5):
        c = np.linalg.lstsq(A[k] * w[k, None], y[k] * w[k], rcond=None)[0]; r = y - A @ c; s = 1.4826 * np.median(abs(r[k] - np.median(r[k]))); k = abs(r) < 4 * max(s, 1e-4)
    return c, r, k


def asassn(path, max_err):
    d = pd.read_csv(path, comment='#'); d = d[((d.quality & 0x617) == 0) & np.isfinite(d.mag) & (d.mag_err < max_err)]
    return {b: (q.bjd.values, q.mag.values, q.mag_err.values, q.camera.astype(str).values) for b, q in d.groupby('band')}


def load_sb796(F):
    star = SkyCoord(30.621219 * u.deg, -40.373932 * u.deg); D = {}
    for b, q in asassn(f'{F}/asassn_sb796.csv', .08).items(): D['ASAS-SN ' + b] = q
    q = pd.read_csv(f'{F}/catalina_sb796.csv'); t = Time(q.MJD.values + 2400000.5 + 15 / 86400, format='jd', scale='utc', location=EarthLocation.from_geodetic(149.07 * u.deg, -31.27 * u.deg, 1150 * u.m))
    D['Catalina'] = ((t.tdb + t.light_travel_time(star)).jd, q.Mag.values, np.full(len(q), .04), np.full(len(q), 'c'))
    q = pd.read_csv(f'{F}/superwasp_sb796.csv'); q.columns = ['t', 'cam', 'm', 'e']; q = q[q.e < .1]; D['SuperWASP'] = (q.t.values + 65 / 86400, q.m.values, np.hypot(q.e.values, .02), q.cam.astype(str).values)
    g = Table.read(f'{F}/gaia_sb796.vot'); a = lambda n: np.ma.filled(np.ma.asarray(g[n], float), np.nan)
    for b, n in (('g', 'G'), ('bp', 'BP'), ('rp', 'RP')):
        t, m = a(b + '_obs_time'), a(b + '_mag'); k = np.isfinite(t + m); D['Gaia ' + n] = (t[k] + 2455197.5 - 18 / 86400, m[k], np.full(k.sum(), .01), np.full(k.sum(), 'x'))
    for f in sorted(glob.glob(f'{F}/tess_sb796_s*.fits')):
        x = fits.open(f)[1].data; y = x['SAP_FLUX'].astype(float); k = (x['QUALITY'] == 0) & np.isfinite(y) & np.isfinite(x['TIME']); t = x['TIME'][k].astype(float) + 2457000; y = y[k]; m = -2.5 * np.log10(y / np.median(y))
        for lo in np.arange(t.min(), t.max(), 3.):
            i = (t >= lo) & (t < lo + 3); m[i] -= np.median(m[i]) if i.sum() else 0
        s = 'TESS sector %d' % int(f[-9:-5]); D[s] = (t, m, np.full(len(t), .005), np.full(len(t), s))
    return D


def shape(d, P, n=3):
    t, m, e, c = d; G = np.unique(c); A = np.column_stack([(c == x) * 1. for x in G] + [waves((t - T0) / P, n)]); return clipped_fit(A, m, 1 / e)[0][len(G):]


def delays(d, edges, ref, few, P, n=3):
    """shift of the pulse against a steady clock in each stretch of time: camera zero points, height and shift are fitted, the shape is fixed"""
    t, m, e, c = d; a = ref.reshape(-1, 2); z = a[:, 0] - 1j * a[:, 1]; h = np.arange(1, n + 1); z = z * np.exp(-1j * h * np.angle(z[0])); out = []
    f = lambda p: np.real(z[None, :] * np.exp(2j * np.pi * p[:, None] * h)).sum(1); df = lambda p: np.real(2j * np.pi * h * z[None, :] * np.exp(2j * np.pi * p[:, None] * h)).sum(1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        i = (t >= lo) & (t < hi)
        if i.sum() < few: continue
        p = (t[i] - T0) / P; G = np.unique(c[i]); O = np.column_stack([(c[i] == x) * 1. for x in G]); best = None
        for s0 in np.arange(0, 1, .1):
            sh, am = s0, 1.
            for _ in range(20):
                A = np.column_stack([O, f(p - sh), -am * df(p - sh)]); q, r, k = clipped_fit(A, m[i], 1 / e[i]); am = max(q[len(G)], .2); st = np.clip(q[-1], -.05, .05); sh += st
                if abs(st) < 1e-6: break
            s = 1.4826 * np.median(abs(r[k] - np.median(r[k]))); x = np.sum(np.clip(r / s, -4, 4) ** 2) * s * s
            if best is None or x < best[0]: best = (x, sh, np.sqrt((np.linalg.pinv(A[k].T @ A[k]) * r[k].var())[-1, -1]), k.sum())
        out.append((t[i].mean(), ((best[1] + .5) % 1 - .5) * P * 86400, best[2] * P * 86400, best[3]))
    return out


def sb796(F):
    D = load_sb796(F); P = .26585; rows = []
    for s, d in D.items():
        t = d[0]; E = [t.min(), t.max() + 1] if s[0] == 'T' else [2453890, 2453990, 2454100, 2454350, 2454400, 2454520] if s == 'SuperWASP' else [2453600, 2453900, 2454200, 2454560, 2454920, 2455300, 2455700] if s == 'Catalina' else np.arange(t.min() - 1, t.max() + 230, 230.) if s[0] == 'G' else np.arange(t.min() - 1, t.max() + 100, 100.)
        rows += [(s,) + r for r in delays(d, E, shape(D['Gaia G'] if s == 'Catalina' else d, P), 12 if s[0] in 'GC' else 25, P)]
    return pd.DataFrame(rows, columns=['data_set', 'bjd_tdb', 'delay_s', 'error_s', 'n_measurements']).sort_values('bjd_tdb')


def v1397(F):
    P, n, rows = 4.6386, 5, []
    for b, (t, m, e, cam) in asassn(f'{F}/asassn_v1397cyg.csv', .1).items():
        G = np.unique(cam); A = np.column_stack([(cam == x) * 1. for x in G] + [waves((t - T0) / P, n)]); k = np.ones(len(t), bool)
        for _ in range(5): c = np.linalg.lstsq(A[k], m[k], rcond=None)[0]; r = m - A @ c; k = abs(r) < 4 * 1.4826 * np.median(abs(r[k]))
        C = c[len(G):]; zero = A[:, :len(G)] @ c[:len(G)]; h = np.arange(1, n + 1); D = np.empty(2 * n); D[0::2] = C[1::2] * h * 2 * np.pi; D[1::2] = -C[0::2] * h * 2 * np.pi; E = np.arange(t.min() - 1, t.max() + 120, 120.)
        for lo, hi in zip(E[:-1], E[1:]):
            i = (t >= lo) & (t < hi) & k
            if i.sum() < 25: continue
            sh = 0.
            for _ in range(10): W = waves((t[i] - T0) / P - sh, n); M = np.column_stack([np.ones(i.sum()), W @ C, -W @ D]); z = np.linalg.lstsq(M, (m - zero)[i], rcond=None)[0]; sh += np.clip(z[2] / max(z[1], .3), -.05, .05)
            r = (m - zero)[i] - M @ z; err = np.sqrt(np.linalg.pinv(M.T @ M)[2, 2] * r.var() * i.sum() / (i.sum() - 3)) * P * 86400
            if err < 1500: rows.append(('ASAS-SN ' + b, t[i].mean(), sh * P * 86400, err))
    return pd.DataFrame(rows, columns=['data_set', 'bjd_tdb', 'delay_s', 'error_s']).sort_values('bjd_tdb')


if __name__ == '__main__':
    F, O = sys.argv[1:3]
    for f, d in (('pulse_times_sb796.csv', sb796(F)), ('pulse_times_v1397cyg.csv', v1397(F))): d.round({'bjd_tdb': 4, 'delay_s': 1, 'error_s': 1}).to_csv(os.path.join(O, f), index=False)
