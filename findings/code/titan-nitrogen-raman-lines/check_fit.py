"""Fit D: a second code for the same question, written afresh for the last check of the entry. It shares no code with fit_comb.py.

usage: python check_fit.py FOLDER                 the ESPRESSO files of spectra.csv (all 15 airless spectra are used here)
       python check_fit.py FOLDER frame1.npz ...  also the UVES frames made by extract_uves.py
Prints one line per spectrum or mean. About 10 minutes, 0.4 GB. It writes no file.

Different from fit_comb.py: 0.08 cm-1 steps; pieces of 200 cm-1 with free curves of degree 9 that multiply and that are added,
instead of a running mean; exact shifts in Fourier space; the noise is whitened with a 12-step autoregression.
"""
import csv, os, sys
import numpy as np
from astropy.io import fits
from numpy.polynomial import legendre

C, H = 299792.458, 0.08
G = np.arange(17500., 25000., H); L = 1e8/G; LN = np.log(L)          # vacuum wavenumber (cm-1), wavelength (angstrom)
CONST = dict(N2=(1.98957, 5.76e-6, 2., 1.), O2=(1.43768, 4.85e-6, 0., 1.), CO=(1.92253, 6.12e-6, 1., 1.))
QS, FINE, TS = np.arange(.70, 1.3001, .004), np.arange(.985, 1.0151, .001), np.arange(40., 241., 10.)


def smooth(y, s):
    p = int(6*s)+4; z = np.pad(y, p, 'edge'); f = np.fft.rfftfreq(len(z))
    return np.fft.irfft(np.fft.rfft(z)*np.exp(-2*(np.pi*f*s)**2), len(z))[p:p+len(y)]


# ---------- reading and lining up ----------
def read(folder, i):
    fn = next(p for p in (os.path.join(folder, n+'.fits') for n in (i, i.replace(':', '_'))) if os.path.exists(p))
    with fits.open(fn) as h:
        t = h[1]; n = [c.name.upper() for c in t.columns]; k = n.index('WAVE')
        w = np.array(t.data.field(k)[0], float)*(10 if 'nm' in str(t.columns[k].unit).lower() else 1)
        return w, np.array(t.data.field(n.index('FLUX_REDUCED' if 'FLUX_REDUCED' in n else 'FLUX'))[0], float), float(h[0].header.get('SNR') or 1)


def grid(w, f, v=0.):
    ok = np.isfinite(f) & (w > 3950) & (w < 5760); x = np.arange(np.log(3960.), np.log(5750.), .4/C)
    y = np.interp(LN+np.log(1+v/C), x, smooth(np.interp(x, np.log(w[ok]), f[ok]), 5.))
    n = int(150/H); m = len(y)//n; top = np.percentile(np.nan_to_num(y[:m*n]).reshape(m, n), 93, axis=1)
    return y/np.interp(np.arange(len(y)), (np.arange(m)+.5)*n, top)


def align(w, f, r):
    k = (L > 5250) & (L < 5600); y = grid(w, f)[k]; y = y-y.mean(); best = (-1, 0)
    for s in np.arange(-80, 80.1, 1.):
        b = np.interp(LN[k]-s/C, LN[::-1], r[::-1]); b = b-b.mean(); best = max(best, ((y*b).sum()/np.sqrt((b*b).sum()), s))
    v, dr = best[1], np.gradient(r, LN)
    for _ in range(4): p = np.linalg.lstsq(np.stack([r[k], dr[k], np.ones(k.sum())], 1), grid(w, f, v)[k], rcond=None)[0]; v -= p[1]/p[0]*C
    return grid(w, f, v)


def flat(y, r):
    k = r > .75; return y/(smooth(np.where(k, y, 0.), 60/H)/smooth(np.where(k, r, 0.), 60/H))


# ---------- the lines ----------
def lines(gas='N2', T=90., even=None, odd=None):
    B, D, a, b = CONST[gas]; J = np.arange(45.); E = B*J*(J+1)-D*(J*(J+1))**2
    n = np.where(J % 2 == 0, a if even is None else even, b if odd is None else odd)*(2*J+1)*np.exp(-E/(.6950348*T)); n /= n.sum(); j = J[:-2]; d = E[2:]-E[:-2]
    w = np.r_[n[:-2]*1.5*(j+1)*(j+2)/((2*j+1)*(2*j+3)), n[2:]*1.5*(j+1)*(j+2)/((2*j+5)*(2*j+3))]
    return np.r_[-d, d], w/w.sum(), np.r_[j, j] % 2


class Fit:
    def __init__(s, r, lo=400., hi=570., mask=None, piece=200.):
        s.p = 4096; s.f = np.fft.rfftfreq(len(r)+2*s.p, H); s.F = np.fft.rfft(np.pad(r, s.p, 'edge')); s.k, s.Q = [], []
        d, w, _ = lines(); r1 = np.gradient(r); r2 = np.gradient(r1); wide = [s.copy(d[z], w[z]/w[z].sum(), 9.) for z in (d < 0, d > 0)]
        for i in range(int((1e7/lo-1e7/hi)//piece)):
            a = 1e7/hi+i*piece; k = np.where((G >= a) & (G < a+piece) & (True if mask is None else mask))[0]
            if len(k) < .6*piece/H: continue
            x = (G[k]-a)/piece*2-1; P = legendre.legvander(x, 9)
            A = np.column_stack([r[k, None]*P, P, r1[k], r1[k]*x, r2[k], r2[k]*x, wide[0][k], wide[1][k]]); U, S, _ = np.linalg.svd(A/np.sqrt((A*A).sum(0)), full_matrices=False)
            s.k.append(k); s.Q.append(U[:, S > 1e-7*S[0]])

    def copy(s, d, w, blur=0.):
        """sum of w x reference moved by d; a photon that lost energy has d < 0"""
        K = sum(b*np.exp(-2j*np.pi*s.f*a) for a, b in zip(d, w))
        return np.fft.irfft(s.F*K*np.exp(-2*(np.pi*s.f*blur)**2), len(G)+2*s.p)[s.p:s.p+len(G)]

    def comb(s, gas='N2', q=1., T=90., **k): d, w, _ = lines(gas, T/q, **k); return s.copy(d*q, w)
    def cut(s, v): return [v[k]-Q@(Q.T@v[k]) for k, Q in zip(s.k, s.Q)]
    def white(s, v, a): return v-sum(x*np.r_[np.zeros(l), v[:-l]] for l, x in enumerate(a, 1))

    def set(s, y, p=12):
        Y, K = s.cut(y), s.cut(s.comb()); amp = sum(a@b/a.var() for a, b in zip(Y, K))/sum(b@b/a.var() for a, b in zip(Y, K)); s.w = []; s.Y = []
        for y, k in zip(Y, K):
            e = y-amp*k; g = abs(e) < 5*1.4826*np.median(abs(e)); e = np.where(g, e, 0.); c = np.array([(e[:len(e)-l]*e[l:]).mean() for l in range(p+1)]); c[0] *= 1.0005
            a = np.linalg.solve(c[abs(np.subtract.outer(np.arange(p), np.arange(p)))], c[1:]); g = np.convolve(~g, np.ones(p+1))[:len(g)] < .5; g[:p] = False
            s.w.append((a, g, s.white(e, a)[g].std())); s.Y.append(s.white(y, a)[g]/s.w[-1][2])

    def normal(s, *t):
        K = [np.stack(c, 1) for c in zip(*[[s.white(v, a)[g]/q for v, (a, g, q) in zip(s.cut(x), s.w)] for x in t])]
        return np.array([k.T@k for k in K]), np.array([k.T@y for k, y in zip(K, s.Y)])


def solve(N, c=None):
    c = np.ones(len(N[0])) if c is None else c; A, b = np.einsum('i,ijk->jk', c, N[0]), c@N[1]; p = np.linalg.solve(A, b)
    return p, np.sqrt(np.diag(np.linalg.inv(A))), b@p


def top(x, g):
    j = int(np.argmax(g)); return x[j] if j in (0, len(x)-1) else x[j]+.5*(x[1]-x[0])*(g[j-1]-g[j+1])/(g[j-1]-2*g[j]+g[j+1])


def report(name, F, y, shape=False):
    F.set(y); N = F.normal(F.comb()); a, e, g = solve(N); s = '%-38s copies %6.3f +- %.3f %%  gain %5.1f' % (name, 100*a[0], 100*e[0], g)
    if shape:
        o, _, _ = solve(F.normal(F.comb('O2', T=270.), F.comb())); c, ce, _ = solve(F.normal(F.comb('CO')))
        far = max((solve(F.normal(F.comb(q=q)))[2], q) for q in QS if abs(q-1) > .035); d, w, odd = lines()
        s += ' (highest at a wrong spacing %.1f)  O2 %.3f %%  CO %.3f +- %.3f %%' % (far[0], 100*o[0], 100*c[0], 100*ce[0])
        Nq, Nt = [F.normal(F.comb(q=q)) for q in FINE], [F.normal(F.comb(T=t)) for t in TS]; Np = F.normal(*[F.copy(d[odd == i], w[odd == i]) for i in (0, 1)])
        def one(c=None): p = solve(Np, c)[0]; return [100*solve(N, c)[0][0], top(FINE, [solve(n, c)[2] for n in Nq]), top(TS, [solve(n, c)[2] for n in Nt]), 2*p[0]/p[1]]
        r = np.random.default_rng(5); n = len(F.k); b = one(); D = np.array([one(np.bincount(r.integers(0, n, n), minlength=n).astype(float)) for _ in range(400)])
        for i, (u, z) in enumerate((('copies, %', '%.3f'), ('spacing / laboratory', '%.4f'), ('temperature, K', '%.0f'), ('even / odd', '%.2f'))):
            s += '\n    %-22s' % u+('  '+z+'  68 %%: '+z+' to '+z+'  95 %%: '+z+' to '+z) % (b[i], *np.percentile(D[:, i], [16, 84, 2.5, 97.5]))
    print(s, flush=True)


def main(folder, frames):
    here = os.path.dirname(os.path.abspath(__file__)); rows = [r for r in csv.DictReader(l for l in open(here+'/spectra.csv') if l[0] != '#') if r['instrument'] == 'ESPRESSO' and r['target'] != 'Saturn']
    w, f, _ = read(folder, rows[0]['eso_id']); r0 = grid(w, f); S = {}
    for r in rows: w, f, sn = read(folder, r['eso_id']); S[r['eso_id']] = align(w, f, r0), sn
    mean = lambda ids, ref: np.average([flat(S[i][0], ref) for i in ids], axis=0, weights=[S[i][1]**2 for i in ids]); body = {}
    for r in rows:
        if r['used_for'] == 'airless': body.setdefault((r['target'], r['resolution'], r['date'][:4]), []).append(r['eso_id'])
    M = {k: mean(v, r0) for k, v in body.items()}
    def reference(without=None): k = [k for k in M if k[0] != without]; return np.average([M[i] for i in k], axis=0, weights=[min(3, len(body[i])) for i in k])
    R = reference(); ids = lambda y: [r['eso_id'] for r in rows if r['target'] == 'Titan' and r['date'].startswith(y)]; F = Fit(R)
    for n, y in (('Titan 2021 + 2024', '20'), ('Titan 2021', '2021'), ('Titan 2024', '2024')): report(n, F, mean(ids(y), R), True)
    for a, b in ((400, 416), (416, 432), (432, 450), (450, 470), (470, 490), (490, 512), (512, 537), (537, 570)): report('Titan 2021 + 2024, %d-%d nm' % (a, b), Fit(R, a, b, piece=150.), mean(ids('20'), R))
    for t in ('Juno', 'Vesta', 'Ceres', 'Ganymede'):                   # each body against the others
        r = reference(t); Q = Fit(r)
        for k in [k for k in M if k[0] == t]: report(' '.join(k), Q, flat(M[k], r))
    if frames:
        nu = np.arange(1e8/7000, 1e8/3900, .125); a = b = 0
        for fn in frames: z = np.load(fn); a = a+np.nan_to_num(z['y'].astype(float))*z['w']; b = b+z['w']
        ok = np.interp(G, nu, (b > 0).astype(float)) > .999; y = np.where(ok, np.interp(G, nu, np.where(b > 0, a/np.maximum(b, 1e-9), 1.)), 1.)
        report('Titan UVES, %d frames' % len(frames), Fit(R, 420, 570, ok & ~((L > 5160) & (L < 5235))), flat(y, R), True)


if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
