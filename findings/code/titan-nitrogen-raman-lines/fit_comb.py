"""Rotational Raman lines of N2 in sunlight reflected by Titan: the fit behind the numbers of the entry.

usage: python fit_comb.py FOLDER                 the ESPRESSO files of spectra.csv, as downloaded from the ESO archive (<id>.fits)
       python fit_comb.py FOLDER frame1.npz ...  also fit UVES frames made by extract_uves.py
       python fit_comb.py FOLDER reference R.npy only write the airless mean that extract_uves.py needs
writes spacing_scan.csv, single_lines.csv and by_wavelength.csv next to this script and prints the rest. About 10 minutes, 0.6 GB.

Model, in pieces of 300 cm-1:
  Titan = airless reference x polynomial (degree 4) + small terms for velocity, resolution
          + smooth blurred copies (free) + a x sum over lines of  weight x reference shifted by the line
A running mean (2 cm-1) is taken off data and model alike. "Gain" is the drop in chi-square when the sharp copies are added;
the noise comes from the residuals and includes their correlation between neighbouring pixels.
"""
import csv, os, sys, warnings
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d as blur, percentile_filter

HERE = os.path.dirname(os.path.abspath(__file__))
C = 299792.458                                   # km/s
KB = 0.6950348                                   # Boltzmann constant, cm-1 per K
STEP = 0.125                                     # grid step, cm-1
NU = np.arange(1e8/7000, 1e8/3900, STEP)         # vacuum wavenumber, cm-1
LAM = 1e8/NU                                     # vacuum wavelength, angstrom
# rotation constant B, stretching constant D (cm-1), weights of even and odd J from the nuclear spins
GAS = dict(N2=(1.98957, 5.76e-6, 6., 3.), O2=(1.43768, 4.85e-6, 0., 1.), CO=(1.92253, 6.12e-6, 1., 1.))
RANGE = (4000., 5700.)


# ---------- the lines ----------
def lines(gas='N2', T=90., q=1., even=1., odd=1., equal=False):
    """rows (shift in cm-1, weight). Negative shift: the photon lost energy. q stretches the spacing."""
    B, D, ge, go = GAS[gas]
    if equal: ge = go = 1.
    F = lambda j: B*j*(j+1)-D*(j*(j+1))**2
    J = np.arange(60)
    p = np.where(J % 2 == 0, ge, go)*(2*J+1)*np.exp(-F(J)/KB/T)
    p /= p.sum()
    out = []
    for j in J[:-2]:
        if p[j] < 1e-6: continue
        out.append((-(F(j+2)-F(j))*q, p[j]*3*(j+1)*(j+2)/(2*(2*j+1)*(2*j+3)), j % 2))
        if j > 1: out.append(((F(j)-F(j-2))*q, p[j]*3*j*(j-1)/(2*(2*j+1)*(2*j-1)), j % 2))
    out = np.array(out)
    out[:, 1] *= np.where(out[:, 2] == 0, even, odd)/out[:, 1].sum()
    return out[out[:, 1] != 0][:, :2]


def shifted(R, d):
    """light seen at nu that left the Sun at nu - d"""
    x = np.arange(len(R))-d/STEP
    return np.interp(x, np.arange(len(R)), R)


def template(R, L, width=0.):
    o = np.zeros(len(R))
    for d, w in L: o += w*shifted(R, d)
    return blur(o, width/STEP) if width else o


# ---------- reading and lining up the spectra ----------
def air_to_vacuum(w):
    s2 = (1e4/w)**2
    return w*(1+0.0000834254+0.02406147/(130-s2)+0.00015998/(38.9-s2))


def read(fn):
    """ESO phase 3 spectrum -> vacuum wavelength (angstrom), flux, header"""
    with fits.open(fn, memmap=False) as h:
        H, t = h[0].header, h[1]
        name = {c.upper(): c for c in t.columns.names}
        w = np.asarray(t.data[0][name['WAVE']], float)
        f = np.asarray(t.data[0][name.get('FLUX_REDUCED', name.get('FLUX'))], float)
        k = [c.upper() for c in t.columns.names].index('WAVE')
        if 'nm' in str(t.columns[k].unit).lower(): w = w*10
        if 'atmos' in str(t.header.get('TUCD%d' % (k+1), '')): w = air_to_vacuum(w)
        return w, f, H


def to_grid(w, f, v=0., res=1.8):
    """onto NU, blurred to a common 1.8 km/s (sigma), moved by v km/s"""
    ok = np.isfinite(f) & np.isfinite(w)
    G = np.arange(np.log(3895.), np.log(7010.), .5/C)
    g = blur(np.interp(G+v/C, np.log(w[ok]), f[ok], left=np.nan, right=np.nan), res/.5)
    return np.interp(np.log(LAM[::-1]), G, g)[::-1]


def normalise(f, n=1600):
    """divide by an upper envelope on blocks of 200 cm-1"""
    i = np.where(np.isfinite(f))[0]; a, b = i[0], i[-1]+1
    q = np.where(np.isfinite(f[a:b]), f[a:b], 0.)
    m = len(q)//n
    e = blur(percentile_filter(np.percentile(q[:m*n].reshape(m, n), 95, axis=1), 70, 9), 3)
    o = np.full(len(f), np.nan)
    o[a:b] = q/np.maximum(np.interp(np.arange(len(q)), np.arange(m)*n+n/2, e), 1e-30)
    return o


def velocity(y, r, rng=(5000, 5700)):
    """km/s by which y lies redder than r"""
    k = (LAM > rng[0]) & (LAM < rng[1]) & np.isfinite(y) & np.isfinite(r)
    lo, hi = np.where(k)[0][[0, -1]]
    lx = np.linspace(np.log(NU[lo]), np.log(NU[hi]), (hi-lo)*2)
    a, b = (np.interp(lx, np.log(NU), s) for s in (y, r))
    a, b, N = a-a.mean(), b-b.mean(), len(lx)
    cc = np.fft.irfft(np.fft.rfft(a, 2*N)*np.conj(np.fft.rfft(b, 2*N)))
    j = int(cc.argmax()); z = cc[[(j-1) % (2*N), j, (j+1) % (2*N)]]
    s = (j if j < N else j-2*N)+.5*(z[0]-z[2])/(z[0]-2*z[1]+z[2])
    return -s*(lx[1]-lx[0])*C


def flatten(y, R, width=40.):
    """divide out the slow ratio y/R (blocks of 8 cm-1, blur 40 cm-1)"""
    n = int(8/STEP); m = len(y)//n
    q = np.where((R > .8) & np.isfinite(y) & np.isfinite(R) & (y > .02), y/np.where(R > .1, R, 1.), np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); b = np.nanmedian(q[:m*n].reshape(m, n), 1)
    ok = np.isfinite(b); x = np.arange(m)*n+n/2
    return y/np.interp(np.arange(len(y)), x, blur(np.interp(x, x[ok], b[ok]), width/8.))


# ---------- the fit ----------
class Fit:
    def __init__(self, R, rng=RANGE, mask=None, length=300., hp=2.):
        self.hp, self.R = hp, np.where(np.isfinite(R), R, 1.)
        good = np.isfinite(R) & (np.ones(len(R), bool) if mask is None else mask)
        R1 = np.gradient(self.R); R2 = np.gradient(R1)
        self.k, self.Q = [], []
        for a in np.arange(1e8/rng[1], 1e8/rng[0]-length+1, length):
            k = np.where((NU >= a) & (NU < a+length) & good)[0]
            if len(k) < .5*length/STEP: continue
            pad = int(20/STEP); z = np.arange(max(k[0]-pad, 0), min(k[-1]+pad, len(R)))
            x = (NU[z]-a-length/2)/(length/2)
            A = np.stack([self.R[z]*x**j for j in range(5)]+[R1[z], R1[z]*x, R2[z]], 1)
            A = self.high(A)[k-z[0]]
            self.k.append(k); self.Q.append(np.linalg.qr(A/np.sqrt((A**2).sum(0)))[0])

    def high(self, v): return v-blur(v, self.hp/STEP, axis=0, truncate=3.)

    def project(self, v):
        """take off the running mean and everything the smooth terms can make"""
        v = self.high(np.where(np.isfinite(v), v, 1.))
        return [v[k]-Q@(Q.T@v[k]) for k, Q in zip(self.k, self.Q)]

    def columns(self, *t): return [np.stack(c, 1) for c in zip(*[self.project(x) for x in t])]

    def noise(self, Y, K):
        p, good = None, [np.ones(len(y), bool) for y in Y]
        for _ in range(5):
            A = b = 0
            for i, (y, k) in enumerate(zip(Y, K)):
                r = y-(k@p if p is not None else 0)
                s = 1.4826*np.median(np.abs(r))+1e-9; g = good[i] = np.abs(r) < 4*s
                A = A+k[g].T@k[g]/s**2; b = b+k[g].T@y[g]/s**2
            p = np.linalg.solve(A, b)
        S = []
        for y, k, g in zip(Y, K, good):
            r = np.where(g, y-k@p, 0.); c = 1.
            for l in range(1, 40):
                a = (r[:-l]*r[l:]).sum()/(r*r).sum()
                if a < .02: break
                c += 2*a
            S.append(r[g].std()*np.sqrt(c))
        return S, good

    def normal(self, Y, K, S, good):
        """normal equations of each piece"""
        q = [(k[g].T@k[g]/s**2, k[g].T@y[g]/s**2) for y, k, s, g in zip(Y, K, S, good)]
        return np.array([a for a, _ in q]), np.array([b for _, b in q])


def solve(N, c=None):
    A, b = N if c is None else (np.einsum('i,ijk->jk', c, N[0]), c@N[1])
    if c is None: A, b = A.sum(0), b.sum(0)
    p = np.linalg.solve(A, b)
    return p, np.sqrt(np.diag(np.linalg.inv(A))), b@p


def top(x, g):
    """position of the highest point, by a parabola"""
    j = int(np.argmax(g))
    return x[j] if j in (0, len(x)-1) else x[j]+.5*(x[1]-x[0])*(g[j-1]-g[j+1])/(g[j-1]-2*g[j]+g[j+1])


class Comb:
    """everything asked of one reference and one wavelength range"""
    SPACING = np.round(np.arange(.70, 1.3001, .005), 4)
    FINE = np.round(np.arange(.98, 1.0201, .002), 4)
    TEMP = np.arange(30., 331., 10.)

    def __init__(self, R, rng=RANGE, mask=None, full=True):
        self.F = F = Fit(R, rng, mask); t = lambda **k: template(F.R, lines(**k)); L = lines()
        sm = [template(F.R, L[L[:, 0] < 0], 8.), template(F.R, L[L[:, 0] > 0], 8.)]
        self.K = dict(smooth=F.columns(*sm), comb=F.columns(t(), *sm), equal=F.columns(t(equal=True), *sm), parity=F.columns(t(odd=0.), t(even=0.), *sm))
        self.K['O2'] = F.columns(t(gas='O2', T=270.), t(), *sm); self.K['CO'] = F.columns(t(gas='CO'), *sm)
        self.scan = self.SPACING if full else np.array([.9, .95, 1., 1.05, 1.1])
        for q in np.r_[self.scan, self.FINE]: self.K['q%.4f' % q] = F.columns(t(q=q, T=90/q), *sm)
        for T in self.TEMP: self.K['T%d' % T] = F.columns(t(T=T), *sm)
        self.sm = sm

    def __call__(self, y, draws=0):
        F = self.F; Y = F.project(y); S, g = F.noise(Y, self.K['comb'])
        N = {n: F.normal(Y, k, S, g) for n, k in self.K.items()}; g0 = solve(N['smooth'])[2]
        p, e, c = solve(N['comb']); o = dict(comb=p[0]*100, err=e[0]*100, gain=c-g0)
        o['curve'] = np.array([solve(N['q%.4f' % q])[2]-g0 for q in self.scan]); far = abs(self.scan-1) > .035
        o['next'] = o['curve'][far].max()
        for n in ('O2', 'CO'): p, e, _ = solve(N[n]); o[n] = (p[0]*100, e[0]*100)
        def shape(c=None):
            p = solve(N['parity'], c)[0]
            return (solve(N['comb'], c)[0][0]*100, 2*p[0]/p[1], top(self.FINE, [solve(N['q%.4f' % q], c)[2] for q in self.FINE]),
                    top(self.TEMP, [solve(N['T%d' % T], c)[2] for T in self.TEMP]), solve(N['comb'], c)[2]-solve(N['equal'], c)[2])
        o['shape'] = shape()
        if draws:                                 # redraw the wavelength pieces at random
            r = np.random.default_rng(3); n = len(S)
            o['draws'] = np.array([shape(np.bincount(r.integers(0, n, n), minlength=n).astype(float)) for _ in range(draws)])
        return o

    def single(self, y, nmax=11):
        """the line positions and the places midway between them (half=0.5, a control), all free in one fit"""
        F = self.F; B, D = GAS['N2'][:2]; E = lambda j: B*j*(j+1)-D*(j*(j+1))**2
        pos = [s*(E(n+2)-E(n)+half*4*B) for half in (0., .5) for n in range(nmax) for s in (-1, 1)]
        K = F.columns(*[shifted(F.R, d) for d in pos], *self.sm); Y = F.project(y); S, g = F.noise(Y, K)
        p, e, _ = solve(F.normal(Y, K, S, g))
        return [('line' if n < 2*nmax else 'between', n % (2*nmax)//2, d, a*100, b*100) for n, (d, a, b) in enumerate(zip(pos, p, e))]


def show(n, o):
    q = o['shape']
    print('%-30s copies %6.3f +- %.3f %%  gain %6.1f (next best spacing %5.1f)  spacing/lab %.4f  even/odd %6.2f  T %3.0f K  2:1 over 1:1 %5.1f  O2 %.3f +- %.3f  CO %.3f +- %.3f'
          % (n, o['comb'], o['err'], o['gain'], o['next'], q[2], q[1], q[3], q[4], *o['O2'], *o['CO']), flush=True)
    if 'draws' in o:
        a = lambda j, l: tuple(np.percentile(o['draws'][:, j], l))
        print('%-30s 68 %%: copies %.3f to %.3f, spacing %.4f to %.4f, T %.0f to %.0f K' % ('', *a(0, [16, 84]), *a(2, [16, 84]), *a(3, [16, 84])))
        w = [2.5, 97.5]; print('%-30s 95 %%: copies %.3f to %.3f, spacing %.4f to %.4f, T %.0f to %.0f K, even/odd %.2f to %.2f, 2:1 over 1:1 %.1f to %.1f'
                               % ('', *a(0, w), *a(2, w), *a(3, w), *a(1, w), *a(4, w)), flush=True)


def main(folder, frames):
    rows = [r for r in csv.DictReader(l for l in open(HERE+'/spectra.csv') if l[0] != '#') if r['instrument'] == 'ESPRESSO' and 'A' in r['used_by'].split()]
    first = next(r for r in rows if r['used_for'] == 'airless')
    path = lambda r: next(p for p in (os.path.join(folder, r['eso_id']+'.fits'), os.path.join(folder, r['eso_id'].replace(':', '_')+'.fits')) if os.path.exists(p))
    w, f, _ = read(path(first)); r0 = normalise(to_grid(w, f)); spec = {}
    for r in rows:
        w, f, H = read(path(r)); v = 0.; rng = (5000, min(5700, w.max()-30))
        for _ in range(2): v += velocity(normalise(to_grid(w, f, v)), r0, rng)
        spec[r['eso_id']] = (normalise(to_grid(w, f, v)), float(H.get('SNR', 1) or 1))
    def mean(ids, R): return np.average([flatten(spec[i][0], R) for i in ids], axis=0, weights=[max(spec[i][1], 1.)**2 for i in ids])
    groups = {}
    for r in rows: groups.setdefault(r['group'], []).append(r['eso_id'])
    vesta, juno, other = groups['Vesta UHR'], groups['Juno'], groups['other']; R0 = spec[first['eso_id']][0]
    R = np.average([mean(vesta, R0), mean(juno, R0), mean(other, R0)], axis=0, weights=[1, 1.5, 1.5])
    R8 = np.average([mean(vesta, R0), mean(other, R0)], axis=0, weights=[1, 1.5])      # without Juno, to test Juno
    if frames[:1] == ['reference']: np.save(frames[1], R); return
    t21, t24 = groups['Titan 2021'], groups['Titan 2024']; titan = mean(t21+t24, R)

    comb = Comb(R); out = {}
    print('--- ESPRESSO, 400 to 570 nm, reference: all 12 airless spectra')
    for n, y, d in (('Titan 2021 + 2024', titan, 400), ('Titan 2021-07-21', mean(t21, R), 400), ('Titan 2024-12-04', mean(t24, R), 400)):
        out[n] = o = comb(y, d); show(n, o)
    cj = Comb(R8); yj = mean(juno, R8); out['juno'] = cj(yj); show('Juno, against the other eight', out['juno'])
    with open(HERE+'/single_lines.csv', 'w') as h:
        h.write('# strength of the solar copy at each shift, percent of all light; all 44 shifts free in one fit; n is the lower J of the step; formal errors\n# juno: the four spectra of Juno against the other eight airless spectra, so Juno is not part of its own reference\nplace,n,shift_cm-1,percent,error,juno_percent,juno_error\n')
        q = comb.single(titan), cj.single(yj)
        for a, b in zip(*q): h.write('%s,%d,%.3f,%.4f,%.4f,%.4f,%.4f\n' % (*a, *b[3:]))
    for n, z in zip(('Titan', 'Juno'), q):
        for k in ('line', 'between'): v = np.array([a[3:] for a in z if a[0] == k]); print('%-6s %-8s sum %.3f %%, chi-square about zero %.1f for %d' % (n, k, v[:, 0].sum(), ((v[:, 0]/v[:, 1])**2).sum(), len(v)), flush=True)

    print('--- each airless spectrum against the other eleven')
    air = vesta+juno+other
    for i in air:
        rest = [j for j in air if j != i]; Rr = mean(rest, R0); n = next(r for r in rows if r['eso_id'] == i)
        o = Comb(Rr)(flatten(spec[i][0], Rr))
        print('%-22s copies %6.3f +- %.3f %%  gain at the nitrogen spacing %.1f, highest at any other %.1f' % (n['target']+' '+n['date'], o['comb'], o['err'], o['gain'], o['next']), flush=True)

    mask = ~((LAM > 5160) & (LAM < 5235)); uves = None                   # gap between the two UVES chips
    if frames:
        a = b = 0
        for fn in frames: z = np.load(fn); a = a+np.nan_to_num(z['y'].astype(float))*z['w']; b = b+z['w']
        uves = flatten(np.where(b > 0, a/np.maximum(b, 1e-9), 1.), R)
        print('--- UVES, 420 to 570 nm without the gap between the chips'); c = Comb(R, (4200., 5700.), mask)
        out['uves'] = c(uves, 400); show('Titan UVES, %d frames' % len(frames), out['uves']); show('Titan ESPRESSO, same pixels', c(titan))

    print('--- by wavelength')
    with open(HERE+'/by_wavelength.csv', 'w') as h:
        h.write('# light in the copies, percent of all light, with formal errors\ninstrument,from_nm,to_nm,percent,error\n')
        for inst, y, m, B in (('ESPRESSO', titan, None, (4000, 4400, 4700, 5000, 5350, 5700)), ('UVES January 2005', uves, mask, ((4200, 4500), (4500, 4800), (4800, 5150), (5260, 5700)))):
            if y is None: continue
            for a, b in (zip(B[:-1], B[1:]) if inst == 'ESPRESSO' else B):
                o = Comb(R, (a, b), m if inst == 'ESPRESSO' else None, full=False)(y); print('%-18s %d-%d nm  %.2f +- %.2f %%' % (inst, a/10, b/10, o['comb'], o['err']), flush=True)
                h.write('%s,%d,%d,%.3f,%.3f\n' % (inst, a/10, b/10, o['comb'], o['err']))
    with open(HERE+'/spacing_scan.csv', 'w') as h:
        h.write('# drop in chi-square against the assumed spacing of the lines (4B, laboratory N2: 7.958 cm-1)\n# juno: against the other eight airless spectra\nspacing_cm-1,titan_espresso,titan_uves_2005,juno\n')
        for i, q in enumerate(Comb.SPACING): h.write('%.4f,%.2f,%s,%.2f\n' % (q*4*GAS['N2'][0], out['Titan 2021 + 2024']['curve'][i], '%.2f' % out['uves']['curve'][i] if frames else '', out['juno']['curve'][i]))


if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
