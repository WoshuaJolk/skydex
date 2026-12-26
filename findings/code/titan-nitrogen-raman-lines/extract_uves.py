"""Spectra from raw UVES frames of Titan (red arm, 520 nm setting) without ESO's pipeline.

Titan's own light gives the place of each order, a box of 19 pixels is summed with the background taken off, the same box on
the flat-field lamp gives the flat, and the wavelength scale comes from the solar lines (matched to the airless ESPRESSO mean).

usage: python extract_uves.py base REFERENCE.npy OUT frame.fits.Z flat1.fits.Z flat2.fits.Z ...    orders, wavelength scale, flat
       python extract_uves.py run  REFERENCE.npy OUT frame1.fits.Z frame2.fits.Z ...               one .npz per frame, for fit_comb.py
REFERENCE.npy is written by: python fit_comb.py FOLDER reference REFERENCE.npy
"""
import gc, io, os, subprocess, sys
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d as blur, percentile_filter, uniform_filter1d
from fit_comb import C, LAM, NU, flatten

HALF = 9                                         # half width of the box, pixels
Y = (np.arange(4096)+.5)/2048-1                  # position along the order, -1 to 1
ORDER_CONST = 610870.                            # order number x middle wavelength (angstrom)


def chip(fn, k):
    """one of the two chips, overscan taken off"""
    raw = subprocess.run(['gzip', '-dc', fn], stdout=subprocess.PIPE, check=True).stdout
    with fits.open(io.BytesIO(raw)) as h:
        d = (h[0].data[:, k*2148:(k+1)*2148] if len(h) == 1 else h[k+1].data).astype('f4'); H = h[0].header.copy()
    over = np.median(np.c_[d[:, 5:42], d[:, -42:-5]], 1)
    return d-blur(over, 20)[:, None], H


def find_orders(im):
    """a 4th degree polynomial (pixel across the chip against Y) for each order"""
    B = 32; n = 4096//B
    q = np.array([np.median(im[i*B:(i+1)*B], 0) for i in range(n)]); q[:, :52] = 0; q[:, -52:] = 0
    s = blur(q, 1.5); mid = s[n//2]; out = []
    for p in [i for i in range(60, 2088) if mid[i] == mid[max(0, i-14):i+15].max() and mid[i] > 60]:
        xs = {}
        for rows in (range(n//2, n), range(n//2-1, -1, -1)):
            x, slope, hist = p, 0., []
            for r in rows:
                g = x+slope; a = int(round(g))
                if a < 62 or a > 2085: break
                w = s[r, a-6:a+7]
                if w.max() < 25: break
                c = a-6+int(w.argmax()); u = np.arange(c-5, c+6)
                v = np.clip(q[r, c-5:c+6]-min(q[r, c-5], q[r, c+5]), 0, None)
                if v.sum() <= 0: break
                xn = (u*v).sum()/v.sum()
                if abs(xn-g) > 4 and len(hist) > 2: break
                hist.append(xn); slope = np.mean(np.diff(hist[-6:])) if len(hist) > 2 else slope; x = xn; xs[r] = xn
        r = np.array(sorted(xs)); v = np.array([xs[i] for i in r])
        if len(r) < .6*n: continue
        t = (r+.5)*B/2048-1; k = np.ones(len(r), bool)
        for _ in range(4): c = np.polyfit(t[k], v[k], 4); res = v-np.polyval(c, t); k = abs(res) < 4*np.median(abs(res))+.05
        out.append(c)
    return out


def box(im, c, background=True, centre=0.):
    x = np.polyval(c, Y)+centre; i0 = np.floor(x).astype(int); off = np.arange(-21, 22)
    v = im[np.arange(4096)[:, None], np.clip(i0[:, None]+off, 0, 2147)]
    w = np.clip(HALF+.5-abs(off[None]-(x-i0)[:, None]), 0, 1); s = (v*w).sum(1)
    if background: s = s-blur(np.median(v[:, [2, 3, 4, 5, 6, -7, -6, -5, -4, -3]], 1), 40)*w.sum(1)
    return s


def envelope(f, n=256):
    m = len(f)//n; e = np.nanpercentile(f[:m*n].reshape(m, n), 95, axis=1)
    return np.interp(np.arange(len(f)), np.arange(m)*n+n/2, blur(percentile_filter(e, 70, 9), 3))


def level(s, flat):
    y = s/np.maximum(flat, 1)
    return y/np.maximum(envelope(y), 1e-9)


high = lambda a, w=81: a-uniform_filter1d(a, w, axis=-1)


def match(z, L, g, r, most, st=.25):
    """shift (km/s) that best lays the piece z, at approximate ln(wavelength) L, on the reference; and the correlation"""
    sh = np.arange(-most, most+st/2, st)
    m = high(np.interp(L[None]+sh[:, None]/C, g, r)); z = high(z); m = m-m.mean(1)[:, None]; z = z-z.mean()
    c = (m@z)/np.sqrt((m*m).sum(1)*(z@z)); j = int(c.argmax())
    if j in (0, len(sh)-1): return None
    return sh[j]+st/2*(c[j-1]-c[j+1])/(c[j-1]-2*c[j]+c[j+1]), float(c[j])


def refine(y, p, g, r, deg=5, most=(10, 5, 3), n=26):
    """polynomial wavelength scale of one order from 26 pieces; also its scatter (km/s) and the pieces used"""
    for w in most:
        L = np.polyval(p, Y); ed = np.linspace(40, 4056, n+1).astype(int)
        q = [(Y[a:b].mean(), match(y[a:b], L[a:b], g, r, w)) for a, b in zip(ed[:-1], ed[1:])]
        X = np.array([a for a, b in q if b and b[1] > .5]); S = np.array([b[0] for a, b in q if b and b[1] > .5])
        if len(X) < 10: return None
        ok = np.ones(len(X), bool)
        for _ in range(3): c = np.polyfit(X[ok], S[ok], deg if len(X) > 15 else 3); res = S-np.polyval(c, X); ok = abs(res) < 4*np.median(abs(res[ok]))+.05
        m = max(len(p), len(c)); p = np.r_[np.zeros(m-len(p)), p]+np.r_[np.zeros(m-len(c)), c]/C
    return p, float(np.std(res[ok])), int(ok.sum())


def first_scale(y, l0, v0, g, r, H=130, step=100):
    """from the middle of the order outwards, carrying wavelength and dispersion along"""
    b = (0,)
    for v in np.arange(.9, 1.6, .02)*np.sign(v0):
        a = match(y[2048-300:2048+300], l0+v/C*(np.arange(-300, 300)+.5), g, r, 60.)
        if a and a[1] > b[0]: b = (a[1], l0+a[0]/C, v)
    if b[0] < .5: return None
    X, Lc = [2048.], [b[1]]
    for sg in (1, -1):
        x, l, v = 2048., b[1], b[2]; h = [(x, l)]
        while True:
            x2 = x+sg*step
            if x2 < H+30 or x2 > 4066-H: break
            i = int(x2); a = match(y[i-H:i+H], l+v/C*(np.arange(i-H, i+H)+.5-x), g, r, 12.)
            if a is None or a[1] < .45: x, l = x2, l+v/C*sg*step; h.append(None)
            else: l = l+v/C*(x2-x)+a[0]/C; x = x2; h.append((x, l)); X.append(x); Lc.append(l)
            u = [q for q in h[-9:] if q]
            if len(h) > 6 and sum(q is None for q in h[-5:]) > 3: break
            if len(u) > 2: v = np.polyfit([q[0]-x for q in u], [q[1] for q in u], min(2, len(u)-2))[-2]*C
    if len(X) < 15: return None
    return refine(y, np.polyfit(np.array(X)/2048-1, Lc, 4), g, r)


def reference(fn):
    R = np.load(fn); g = np.arange(np.log(4060.), np.log(6400.), .25/C)
    return R, g, np.interp(g, np.log(LAM[::-1]), np.where(np.isfinite(R), R, 1.)[::-1])


def base(ref, out, frame, flats):
    _, g, r = reference(ref); rec = []
    for q in (0, 1):
        im, _ = chip(frame, q); T = find_orders(im); S = [box(im, c) for c in T]; del im; F = np.zeros((len(T), 4096))
        for f in flats:
            a, H = chip(f, q); assert abs(H['ESO INS GRAT2 WLEN']-520) < .1
            F += np.array([box(a, c, background=False) for c in T])/len(flats); del a
        good = 0
        for i, (c, s, f) in enumerate(zip(T, S, F)):
            y = level(s, f); b = None
            cand = (range(97, 119) if q == 0 else range(115, 148)) if not good else [last+i-il+k for k in ((0,) if i-il < 6 else (0, -1, 1))]
            for m in cand:
                p = first_scale(y, np.log(ORDER_CONST/m), -1.2, g, r)
                if p and (b is None or p[1] < b[0][1]) and p[1] < .5: b = (p, m)
            if b is None: print('chip', q, 'pixel %.0f: no wavelength solution' % np.polyval(c, 0), flush=True); continue
            p, m = b; good += 1; last, il = m, i
            print('chip', q, 'order %d, %.1f angstrom, scatter %.3f km/s from %d pieces' % (m, np.exp(np.polyval(p[0], 0)), p[1], p[2]), flush=True)
            rec.append((q, c, np.r_[np.zeros(6-len(p[0])), p[0]], f.astype('f4'), m))
        gc.collect()
    np.savez(os.path.join(out, 'base.npz'), q=[x[0] for x in rec], c=[x[1] for x in rec], p=[x[2] for x in rec], f=[x[3] for x in rec], m=[x[4] for x in rec])


def run(ref, out, fn):
    Z = np.load(os.path.join(out, 'base.npz')); R, g, r = reference(ref); num = np.zeros(len(NU)); den = num.copy(); used = 0; lr = np.log(LAM)
    for q in (0, 1):
        im, H = chip(fn, q); J = np.where(Z['q'] == q)[0]; pr = np.zeros(61); u = np.arange(-15, 15.1, .5)
        for j in J:                               # where Titan sits on the slit in this frame
            x = np.polyval(Z['c'][j], Y)
            for y in range(600, 3500, 150): v = np.median([np.interp(x[yy]+u, np.arange(2148), im[yy]) for yy in range(y, y+9)], 0); pr += v/max(v.max(), 1)
        centre = float(u[blur(pr, 2).argmax()])
        for j in J:
            p = Z['p'][j].copy(); s = box(im, Z['c'][j], centre=centre); y = level(s, Z['f'][j])
            sh = match(y[1500:2600], np.polyval(p, Y)[1500:2600], g, r, 30.)
            if sh is None: continue
            p[-1] += sh[0]/C; b = refine(y, p, g, r, most=(5, 3))
            if b is None: continue
            used += 1; L = np.polyval(b[0], Y); k = np.ones(4096, bool); k[:30] = k[-30:] = False; o = np.argsort(L[k])
            sn2 = blur(np.clip(s, 0, None)*1.5, 100); gl = np.arange(L[k].min(), L[k].max(), .5/C)
            z = blur(np.interp(gl, L[k][o], y[k][o]), 1.8/.5); w = np.interp(gl, L[k][o], sn2[k][o])
            taper = np.clip(np.minimum(np.arange(len(gl)), len(gl)-1-np.arange(len(gl)))/400., 0, 1)
            inside = (lr > gl[20]) & (lr < gl[-20]); yy = np.full(len(NU), np.nan); yy[inside] = np.interp(lr[inside], gl, z)
            yy = flatten(yy, R); ww = np.interp(lr, gl, w*taper**2); ok = inside & np.isfinite(yy); num[ok] += (ww*yy)[ok]; den[ok] += ww[ok]
        del im; gc.collect()
    name = os.path.basename(fn).split('.fits')[0]
    np.savez(os.path.join(out, name+'.npz'), y=np.where(den > 0, num/np.maximum(den, 1e-9), np.nan).astype('f4'), w=den.astype('f4'))
    print(name, 'orders', used, flush=True)


if __name__ == '__main__':
    what, ref, out = sys.argv[1:4]
    if what == 'base': base(ref, out, sys.argv[4], sys.argv[5:])
    else:
        for f in sys.argv[4:]: run(ref, out, f)
