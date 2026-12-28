"""Light redder than the red limit (7449.46 angstrom, vacuum) of the strongest H-alpha component in nine emission-line white dwarfs. Prints every number of the entry (half a minute)."""
import csv, os; os.environ.setdefault('OMP_NUM_THREADS', '2'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')         # small matrices: more threads only slow it down
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'; C = 299792.458; EDGE = 7449.46; SIX = ['0732', '0413', '0633', '0731', '1651', '1320']; WIN = (7456., 7500.)

def excess(w, f, v, win=WIN, side=((7340., 7385.), (7510., 7585.))):
    """mean of flux/level - 1 inside win, its error, S/N of the level per point; level = straight line through both sides, 3-sigma clipped, its error included"""
    g = np.isfinite(f) & np.isfinite(v) & (v > 0); c = np.zeros(len(w), bool); dl = np.median(np.diff(w[(w > 7300) & (w < 7600)]))
    for a, b in side: c |= (w >= a) & (w <= b)
    c &= g; m = (w >= win[0]) & (w <= win[1]) & g
    if c.sum() < .7*sum(b - a for a, b in side)/dl or m.sum() < .7*(win[1] - win[0])/dl: return None
    X = np.array([np.ones_like(w), (w - .5*sum(win))/100])
    for _ in range(5):
        A = (X[:, c]*v[c])@X[:, c].T; L = np.linalg.solve(A, (X[:, c]*v[c])@f[c])@X; n = c & (abs(f - L)*np.sqrt(np.where(g, v, 0)) < 3)
        if (n == c).all(): break
        c = n
    if np.median(L[m]) <= 0: return None
    W = v[m]*L[m]**2; q = (W*X[:, m]/L[m]).sum(1)/W.sum(); return (W*(f[m]/L[m] - 1)).sum()/W.sum(), np.sqrt(1/W.sum() + q@np.linalg.solve(A, q)), np.median(L[m]*np.sqrt(v[m]))

def read(file='spectra.csv'):
    S = {}
    for r in csv.DictReader(open(H + file)): S.setdefault((r['star'][3:7], r['source']), []).append((float(r['wave_vac']), float(r['flux']), float(r['error'])))
    return {k: (a[:, 0], a[:, 1], a[:, 2]**-2.) for k, a in ((k, np.array(x)) for k, x in S.items())}
def table():
    T = {}
    for r in csv.DictReader(open(H + 'hydrogen_lines.csv')): T.setdefault((r['low'], int(r['q']), int(r['up'])), []).append((float(r['field_MG']), float(r['wave_vac']), float(r['strength'])))
    return {k: np.array(v) for k, v in T.items()}
mean = lambda x, e: (np.sum(np.array(x)/np.array(e)**2)/np.sum(np.array(e)**-2.), np.sum(np.array(e)**-2.)**-.5)

if __name__ == '__main__':
    S = read(); T = table(); kms = lambda a: (a/EDGE - 1)*C
    print('window %g-%g angstrom = %.0f to %.0f km/s redder than the limit' % (*WIN, kms(WIN[0]), kms(WIN[1])))
    print('\n1. Excess, per cent of the level (sigma); second value: 7470-7500 angstrom, from %.0f km/s' % kms(7470)); D = {}
    for k in SIX + ['0220', '1738', '1704']:
        x = excess(*S[k, 'DESI']); y = excess(*S[k, 'DESI'], win=(7470., 7500.)); D[k] = x; print('WDJ%s DESI  %5.1f +- %.1f (%.1f)   far %4.1f +- %.1f (%.1f)  S/N %.0f' % (k, 100*x[0], 100*x[1], x[0]/x[1], 100*y[0], 100*y[1], y[0]/y[1], x[2]))
    f = [excess(*S[k, 'DESI'], win=(7470., 7500.)) for k in SIX]; m = mean([a[0] for a in f], [a[1] for a in f]); print('six stars together, 7470-7500: %.1f +- %.1f per cent (%.1f sigma)' % (100*m[0], 100*m[1], m[0]/m[1]))
    print('two more listed DAHe stars'); M = read('spectra_two_more.csv')
    for k, x in ((k, excess(*M[k])) for k in M): print('WDJ%s %-19s %4.1f +- %.1f (%.1f)  S/N %.0f' % (*k, 100*x[0], 100*x[1], x[0]/x[1], x[2]))
    print("level from DESI's red camera alone (7340-7385 and 7502-7520 angstrom; the red and infrared cameras are joined at 7520-7620)"); RED = ((7340., 7385.), (7502., 7520.)); f = []
    for k in SIX: x = excess(*S[k, 'DESI'], side=RED); f.append(excess(*S[k, 'DESI'], win=(7470., 7500.), side=RED)); print('WDJ%s DESI                %4.1f +- %.1f (%.1f)' % (k, 100*x[0], 100*x[1], x[0]/x[1]))
    m = mean([a[0] for a in f], [a[1] for a in f]); print('six stars together, 7470-7500: %.1f +- %.1f per cent (%.1f sigma)' % (100*m[0], 100*m[1], m[0]/m[1]))
    for k in ('0220', '1738', '1704'): x = excess(*S[k, 'DESI'], side=RED); print('WDJ%s DESI                %4.1f +- %.1f (%.1f)' % (k, 100*x[0], 100*x[1], x[0]/x[1]))
    for k, x in ((k, excess(*M[k], side=RED)) for k in M): print('WDJ%s %-19s %4.1f +- %.1f (%.1f)' % (*k, 100*x[0], 100*x[1], x[0]/x[1]))
    print('\n2. Other telescope (SDSS)'); R = []
    for k in ('0731', '1320', '1651', '0413'):
        q = [(s, excess(*S[k, s])) for a, s in S if a == k and s != 'DESI']; m = mean([x[0] for _, x in q], [x[1] for _, x in q]); R.append((D[k][0], *m)); print('WDJ' + k, ' '.join('%s %.1f+-%.1f;' % (s, 100*x[0], 100*x[1]) for s, x in q), 'mean %.1f +- %.1f (%.1f sigma), DESI %.1f +- %.1f' % (100*m[0], 100*m[1], m[0]/m[1], 100*D[k][0], 100*D[k][1]))
    d, x, e = np.array(R).T; r = (x*d/e**2).sum()/(d**2/e**2).sum(); s = (d**2/e**2).sum()**-.5; print('SDSS excess / DESI excess, four stars together: %.2f +- %.2f (SDSS errors only)' % (r, s))
    g = np.linspace(.1, 3, 2901)[:, None]; de = np.array([D[k][1] for k in ('0731', '1320', '1651', '0413')]); t = (d/de**2 + g*x/e**2)/(de**-2. + g*g/e**2); q = (((d - t)/de)**2 + ((x - g*t)/e)**2).sum(1); i = g[q < q.min() + 1, 0]; print('the same with the errors of both: %.2f, range %.2f to %.2f' % (g[q.argmin(), 0], i[0], i[-1]))
    print('sigma if the errors of the older SDSS spectra are 1.32 times larger (see 3.):', ', '.join('WDJ%s %.1f' % (k, (lambda m: m[0]/m[1])(mean(*zip(*((y[0], y[1]*(1.32 if s[:4] == 'SDSS' else 1)) for s, y in ((s, excess(*S[k, s])) for a, s in S if a == k and s != 'DESI')))))) for k in ('0731', '1320')))
    print('\n3. Ordinary white dwarfs, same measurement'); c = list(csv.DictReader(open(H + 'controls.csv')))
    for l, sv in (('DESI', ('DESI',)), ('SDSS and BOSS', ('SDSS', 'BOSS')), ('SDSS alone', ('SDSS',))):
        n = np.array([float(r['excess_pct'])/float(r['error_pct']) for r in c if r['survey'] in sv]); print('%-14s %d spectra, median %.2f, spread %.2f, largest %.2f sigma, above 3 sigma: %d, smallest %.2f, below -3 sigma: %d' % (l, len(n), np.median(n), 1.4826*np.median(abs(n - np.median(n))), n.max(), (n > 3).sum(), n.min(), (n < -3).sum()))
    print('\n4. Could it be another H-alpha component? Lines from level 2 (strength > 0.01) that cross %g-%g angstrom:' % WIN)
    for k, t in sorted(T.items()):
        b = np.linspace(20, 400, 38001); l = np.interp(b, t[:, 0], t[:, 1]); g = np.interp(b, t[:, 0], t[:, 2]); i = np.where((l > WIN[0]) & (l < WIN[1]) & (g > .01))[0]
        for s in (np.split(i, np.where(np.diff(i) > 1)[0] + 1) if len(i) else []): print('  %s, change of m %+d, upper %d: %.1f-%.1f MG, strength %.2f, moves %.0f angstrom per MG' % (*k, b[s[0]], b[s[-1]], g[s].mean(), abs(l[s[-1]] - l[s[0]])/(b[s[-1]] - b[s[0]])))
    f0, f1, f2 = (np.interp(59.3, T[k][:, 0], T[k][:, 2]) for k in (('2p0', -1, 0), ('2p-1', -1, 0), ('2s0', -1, 1)))
    for lab, win, side, f in (('7290-7320', (7290., 7320.), ((7255., 7285.), (7325., 7355.)), f1), ('7085-7092', (7085., 7092.), ((7050., 7080.), (7097., 7130.)), f2)):
        a = np.array([(D[k][0]*44*f/f0, *(np.array(excess(*S[k, 'DESI'], win=win, side=side)[:2])*(win[1] - win[0]))) for k in SIX]); s = (a[:, 0]**2/a[:, 2]**2).sum()**-.5; print('  if patches of 57-61 MG made the light, %s would hold %.1f times as much; measured / expected in six stars: %.2f +- %.2f' % (lab, f/f0, (a[:, 0]*a[:, 1]/a[:, 2]**2).sum()*s*s, s))
    print('\n5. Shape of the strongest component, 7300-7585 angstrom, DESI: chi-square for no blur, blur to both sides, tail to the red, tail to the blue'); t = T['2p-1', -1, 0]; DX = .4; G = np.arange(6600, 7800, DX); u = np.arange(-500, 501)*DX
    def model(p, mode, x):
        B0, sB, v, wid = p; b = np.linspace(-3, 3, 201)*sB + B0; l = np.interp(b, t[:, 0], t[:, 1])*(1 + v/C); g = np.interp(b, t[:, 0], t[:, 2])*np.exp(-.5*((b - B0)/sB)**2); i = (l - G[0])/DX; j = np.floor(i).astype(int); h = np.bincount(j, g*(1 - i + j), len(G)) + np.bincount(j + 1, g*(i - j), len(G)); a = wid*EDGE/C
        K = np.exp(-.5*(u/(np.hypot(.75, a) if mode == 'both' else .75))**2)
        if mode in ('red', 'blue'): e = np.exp(-abs(u)/a)*((u >= 0) if mode == 'red' else (u <= 0)); K = np.convolve(K, e, 'same')
        y = np.interp(x, G, np.convolve(h, K, 'same')); return y/max(y.max(), 1e-9)
    def res(p, mode, x, y, w):
        A = np.array([np.ones_like(x), (x - 7450)/100, model(p, mode, x)])*w; c = np.linalg.lstsq(A.T, y*w, rcond=None)[0]
        if c[2] < 0: c = np.r_[np.linalg.lstsq(A[:2].T, y*w, rcond=None)[0], 0]
        return np.r_[c@A - y*w, (p[2] - 45)/40]                                              # velocity: gravity of the star plus its motion, 45 +- 40 km/s
    for k in SIX + ['0220', '1738']:
        x, y, v = S[k, 'DESI']; q = (x > 7300) & (x < 7585); x, y, w = x[q], y[q], np.sqrt(v[q]); o = []
        for mode in ('none', 'both', 'red', 'blue'): o.append(min((least_squares(res, [B0, sB, 45, wd], args=(mode, x, y, w), bounds=([75, .5, -150, 20], [190, 60, 250, 4000]), x_scale=[5, 3, 30, 200], diff_step=1e-3, max_nfev=30) for B0 in (100, 117, 145) for sB in (3, 12) for wd in ((800,) if mode == 'none' else (300, 900))), key=lambda z: z.cost))
        print('WDJ%s %d points:' % (k, len(x)), ' '.join('%.0f' % (2*z.cost) for z in o), '| both sides minus red tail %.0f' % (2*o[1].cost - 2*o[2].cost), flush=True)
