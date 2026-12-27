"""Brightness of one star in crowded infrared pictures: fits the picture's own star shape, then every Gaia star near the target at the same time. Scale from a published catalogue.
REF.tsv can be the word gaia: then only changes from picture to picture mean anything.
usage: python -I irpsf.py PICTURES_DIR GAIA.tsv REF.tsv RA DEC [filters=J,Ks] [extra=ra,dec;ra,dec] [ring=ra,dec]
ring= measures empty spots placed around a bright neighbour at the target's own distance from it, to show how much false light that neighbour leaves behind."""
import sys, glob, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from scipy.optimize import least_squares
D, G, RF, RA, DE = (sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]))
o = dict((a.split('=', 1) for a in sys.argv[6:]))

def tsv(f):
    L = [l.rstrip('\n').split('\t') for l in open(f) if l.strip() and (not l.startswith('#'))]
    d = pd.DataFrame(L[3:], columns=[c.strip() for c in L[0]])
    return d.apply(lambda c: pd.to_numeric(c.str.strip(), errors='coerce') if c.name not in ('Qflg', 'Source') else c.str.strip())
g = tsv(G)
r = g.rename(columns={'RA_ICRS': 'RAJ2000', 'DE_ICRS': 'DEJ2000'}).assign(Gm=g.Gmag, e_Gm=0.01) if RF == 'gaia' else tsv(RF)
cd = np.cos(np.radians(DE))
H = 9
OS = 5
sub = (np.arange(OS) - (OS - 1) / 2) / OS

def psf(p, X, Y):
    a, b, th, be = p
    c, s = (np.cos(th), np.sin(th))
    z = 0
    for u in sub:
        for v in sub:
            x, y = (X + u, Y + v)
            z = z + (1 + ((x * c + y * s) / a) ** 2 + ((-x * s + y * c) / b) ** 2) ** (-be)
    return z / OS ** 2 * (be - 1) / (np.pi * a * b)
out = []
for f in sorted(glob.glob(D + '/*.fits')):
    fl = os.path.basename(f).split('_')[0]
    if 'filters' in o and fl not in o['filters'].split(','):
        continue
    hd = fits.open(f)
    best = None
    for h in hd:
        if h.data is None or h.data.ndim != 2:
            continue
        w = WCS(h.header)
        x, y = w.all_world2pix(RA, DE, 0)
        if 12 < x < h.data.shape[1] - 12 and 12 < y < h.data.shape[0] - 12:
            best = (h, w, float(x), float(y))
    if best is None:
        print(os.path.basename(f), 'star not inside')
        continue
    h, w, x0, y0 = best
    I = h.data.astype(float)
    T = h.header.get('MJD-OBS') or hd[0].header.get('MJD-OBS')
    yr = (T - 57388.5) / 365.25
    px = np.hypot(w.wcs.cd[0, 0], w.wcs.cd[1, 0]) * 3600 if w.wcs.has_cd() else 0.34
    gx, gy = w.all_world2pix(g.RA_ICRS + g.pmRA.fillna(0) * yr / 3600000.0 / cd, g.DE_ICRS + g.pmDE.fillna(0) * yr / 3600000.0, 0)
    gx, gy = (np.asarray(gx), np.asarray(gy))
    ok = (gx > H + 1) & (gx < I.shape[1] - H - 2) & (gy > H + 1) & (gy < I.shape[0] - H - 2)
    S = g[ok].reset_index(drop=True)
    sx, sy = (gx[ok], gy[ok])
    near = np.array([np.sort(np.hypot(gx - a, gy - b))[1] * px for a, b in zip(sx, sy)])
    pk = np.array([np.nanmax(I[int(b) - 2:int(b) + 4, int(a) - 2:int(a) + 4]) for a, b in zip(sx, sy)])
    sky = np.nanmedian(I)
    ns = 1.4826 * np.nanmedian(abs(I - sky))
    br = np.array([10 ** (-0.4 * (m - 15)) for m in S.Gmag])
    alone = np.array([all((np.hypot(gx - a, gy - b) * px > 3.2) | (np.hypot(gx - a, gy - b) < 0.01) | (g.Gmag.to_numpy() > S.Gmag[k] + 4)) for k, (a, b) in enumerate(zip(sx, sy))])
    c = np.where(alone & (pk - sky > 25 * ns) & (pk < min(28000, 0.6 * np.nanmax(I) + 1000000000.0)))[0]
    c = c[np.argsort(-pk[c])][:14]
    if len(c) < 4:
        print(os.path.basename(f), 'too few shape stars', len(c))
        continue
    yy, xx = np.mgrid[-H:H + 1, -H:H + 1]
    st = []
    for k in c:
        a, b = (int(round(sx[k])), int(round(sy[k])))
        st.append((I[b - H:b + H + 1, a - H:a + H + 1], xx - (sx[k] - a), yy - (sy[k] - b)))

    def model(p, full=False):
        R = []
        for z, X, Y in st:
            P = psf((p[0], p[1], p[2], p[3]), X - p[4], Y - p[5])
            A = np.stack([P.ravel(), np.ones(P.size)], 1)
            m = np.isfinite(z.ravel()) & (np.hypot(X, Y).ravel() < H)
            s = np.linalg.lstsq(A[m], z.ravel()[m], rcond=None)[0]
            R.append(np.where(m, (z.ravel() - A @ s) / max(s[0], 1), 0) * 100)
        return np.concatenate(R)
    q = least_squares(model, [1.6, 1.5, 0.3, 2.8, 0, 0], bounds=([0.4, 0.4, -2, 1.4, -1.5, -1.5], [6, 6, 2, 8, 1.5, 1.5]), loss='soft_l1', f_scale=0.3)
    p = q.x
    fw = 2 * np.sqrt(2 ** (1 / p[3]) - 1) * np.sqrt(p[0] * p[1]) * px
    RS = []
    for z, X, Y in st:
        P = psf(p[:4], X - p[4], Y - p[5])
        A = np.stack([P.ravel(), np.ones(P.size)], 1)
        m = np.isfinite(z.ravel())
        s = np.linalg.lstsq(A[m], z.ravel()[m], rcond=None)[0]
        RS.append(((z.ravel() - A @ s) / s[0]).reshape(z.shape))
    left = np.nanmedian(np.abs(RS), 0).max()

    def fitgroup(X0, Y0, rad, extra=()):
        a0, a1, b0, b1 = (int(max(X0 - rad - H, 0)), int(min(X0 + rad + H + 1, I.shape[1])), int(max(Y0 - rad - H, 0)), int(min(Y0 + rad + H + 1, I.shape[0])))
        yy, xx = np.mgrid[b0:b1, a0:a1]
        J = I[b0:b1, a0:a1]
        m = np.isfinite(J) & (np.hypot(xx - X0, yy - Y0) < rad + 3)
        idx = [i for i in range(len(gx)) if np.hypot(gx[i] - X0, gy[i] - Y0) < rad + 8]
        pos = [(gx[i] + p[4], gy[i] + p[5]) for i in idx] + [(a + p[4], b + p[5]) for a, b in extra]
        C = [psf(p[:4], xx - a, yy - b)[m] for a, b in pos] + [np.ones(m.sum()), (xx - X0)[m] / 10.0, (yy - Y0)[m] / 10.0]
        A = np.stack(C, 1)
        W = 1 / np.sqrt(np.maximum(J[m], sky) / 4.2 + ns ** 2 * 0.5 + (0.02 * np.maximum(J[m] - sky, 0)) ** 2)
        z = J[m]
        for it in range(3):
            s, *_ = np.linalg.lstsq(A * W[:, None], z * W, rcond=None)
            rs = (z - A @ s) * W
            W = np.where(abs(rs) > 5 * max(1, 1.4826 * np.median(abs(rs))), W * 0.2, W)
        cov = np.linalg.pinv((A * W[:, None]).T @ (A * W[:, None]))
        chi = 1.4826 * np.median(abs(rs))
        return (idx, s[:len(pos)], np.sqrt(np.diag(cov))[:len(pos)] * max(1, chi))
    ex = []
    if o.get('extra'):
        e = np.array([[float(v) for v in t.split(',')] for t in o['extra'].split(';')])
        a, b = w.all_world2pix(e[:, 0], e[:, 1], 0)
        ex = list(zip(a, b))
    ti = int(np.argmin(np.hypot(gx - x0, gy - y0)))
    idx, F, E = fitgroup(gx[ti], gy[ti], 16, ex)
    k = idx.index(ti)
    ft, et = (F[k], E[k])
    if o.get('ring'):
        q0, q1 = map(float, o['ring'].split(','))
        bx, by = w.all_world2pix(q0, q1, 0)
        bi = int(np.argmin(np.hypot(gx - bx, gy - by)))
        bx, by = (gx[bi], gy[bi])
        sep = np.hypot(gx[ti] - bx, gy[ti] - by)
        a0 = np.arctan2(gy[ti] - by, gx[ti] - bx)
        R = []
        for q in np.radians(np.arange(40, 321, 20)):
            u = (bx + sep * np.cos(a0 + q), by + sep * np.sin(a0 + q))
            if np.hypot(gx - u[0], gy - u[1]).min() * px < 1.3:
                continue
            v = fitgroup(gx[ti], gy[ti], 16, ex + [u])
            R.append((np.degrees(q), v[1][-1] / ft))
        R = np.array(R)
        RG = globals().setdefault('RG', [])
        RG.append((fl, R))
        print("   empty spots %.2f arcsec from the neighbour (light as a share of the target's): " % (sep * px) + ' '.join(('%.0fdeg:%+.2f' % (a, b) for a, b in R)) + '  | mean %+.3f scatter %.3f' % (R[:, 1].mean(), R[:, 1].std()))
    col = {'J': ('Jap3', 'Jmag3', 'Jmag'), 'Ks': ('Ksap3', 'Ksmag3', 'Kmag'), 'H': ('Hmag3', 'Hmag'), 'Y': ('Ymag3',), 'Z': ('Zmag3',)}.get(fl, ())
    col = ([x for x in col if x in r.columns] + ['Gm'])[0]
    ecol = 'e_' + col
    rx, ry = w.all_world2pix(r.RAJ2000, r.DEJ2000, 0)
    Zp = []
    for i in np.where(np.isfinite(r[col]) & (r[ecol] < 0.05) & (r[col] > (12.8 if fl != 'Ks' else 12.2)))[0]:
        j = np.hypot(sx - rx[i], sy - ry[i]) * px
        if len(j) == 0 or j.min() > 0.4:
            continue
        j = int(j.argmin())
        m = np.hypot(gx - sx[j], gy - sy[j]) * px
        if ((m > 0.01) & (m < 2.2) & (g.Gmag.to_numpy() < S.Gmag[j] + 3)).any() or np.hypot(sx[j] - gx[ti], sy[j] - gy[ti]) < 3:
            continue
        if len(Zp) >= 60:
            break
        a, b, cc = fitgroup(sx[j], sy[j], 7)
        n = a.index([t for t in a if np.hypot(gx[t] - sx[j], gy[t] - sy[j]) < 0.01][0])
        if b[n] > 20 * cc[n]:
            Zp.append(r[col][i] + 2.5 * np.log10(b[n]))
    Zp = np.array(Zp)
    zp = np.median(Zp) if len(Zp) else np.nan
    sz = 1.4826 * np.median(abs(Zp - zp)) if len(Zp) else np.nan
    out.append((fl, T, 10 ** (-0.4 * (18 - zp)) and ft / 10 ** (-0.4 * (18 - zp)), et / 10 ** (-0.4 * (18 - zp)), fw, len(Zp), sz))
    print('%s %s MJD %.4f star width %.2f arcsec, shape misfit %.1f%%, %d scale stars (scatter %.3f): target %.2f +- %.2f mag  (%.1f sigma)' % (os.path.basename(f)[:30], fl, T, fw, 100 * left, len(Zp), sz, zp - 2.5 * np.log10(max(ft, 1e-09)), 1.0857 * et / max(ft, 1e-09), ft / et))
d = pd.DataFrame(out, columns=['f', 't', 'F', 'E', 'fw', 'n', 'sz'])
for f, k in d.groupby('f'):
    W = 1 / k.E ** 2
    m = (k.F * W).sum() / W.sum()
    e = max(W.sum() ** (-0.5), k.F.std() / np.sqrt(len(k)) if len(k) > 2 else 0)
    print('== %s: %.3f +- %.3f mag from %d pictures (they differ by %.0f%% from each other)' % (f, 18 - 2.5 * np.log10(m), 1.0857 * e / m, len(k), 100 * k.F.std() / m))
