"""check2_speckle.py REDUCED_DIR [search stability zenith blue]: the later check of both companions, written from scratch on 2026-12-26 with its own reduction (check2_reduce.py).
A real star must keep its place and brightness when the seeing changes, when the comparison stars change and at another wavelength; a leftover of the star's own speckles need not.
All comparison stars are mixed freely; ring means and slow 2- and 4-fold terms are free; then every place on a half-pixel grid is tried. x, y in camera pixels; each map shows a point and its mirror image.
Results of our run: check2_results.txt"""
import numpy as np, sys
from scipy.optimize import least_squares
DIR = sys.argv[1] if len(sys.argv) > 1 else '.'
n = 256; f = np.fft.fftfreq(n); KX, KY = np.meshgrid(f, f); K = np.hypot(KX, KY)
SCALE = {'N': 10.45, 'S': 9.82}
def noise_cut(name): return .505 if name.endswith('r') else .69
def logps(P, name):
    Q = P - np.median(P[K > noise_cut(name)]); return Q
HALF = (KY > 0) | ((KY == 0) & (KX > 0))
def setup(kmin, kmax):
    m = HALF & (K > kmin) & (K < kmax); kx, ky, k = KX[m], KY[m], K[m]; ring = np.round(k*n/2).astype(int); ring -= ring.min(); return m, kx, ky, k, ring
def dering(v, ring):   # subtract ring means, columns
    v = v.reshape(len(v), -1); c = np.bincount(ring); return v - np.stack([np.bincount(ring, v[:, j])/c for j in range(v.shape[1])], 1)[ring]
class Fit:
    def __init__(s, Pt, name, Prefs, kmin=.05, kmax=.40, nofree=False):
        s.m, s.kx, s.ky, s.k, s.ring = setup(kmin, kmax); th = np.arctan2(s.ky, s.kx); x = s.k/kmax
        good = np.ones(s.m.sum(), bool); L = []
        for P, nm in [(Pt, name)]+Prefs: Q = logps(P, nm)[s.m]; good &= Q > 0; L.append(np.log(np.where(Q > 0, Q, 1)))
        s.kx, s.ky, s.k, th, x = s.kx[good], s.ky[good], s.k[good], th[good], x[good]; s.ring = np.unique(s.ring[good], return_inverse=True)[1]; L = [l[good] for l in L]
        # weights: the scatter of the log power grows where the signal is weak; measured from the target's own small-scale scatter in rings
        D = dering(np.stack(L, 1), s.ring); B = [D[:, 1:]] if len(L) > 1 else []
        slow = np.stack([g(q*th)*x**p for q in (2, 4) for g in (np.cos, np.sin) for p in (0, 1, 2, 3)], 1); B.append(dering(slow, s.ring)); A = np.concatenate(B, 1); y = D[:, 0]
        c = np.linalg.lstsq(A, y, rcond=None)[0]; r = y - A@c; sg = np.sqrt(np.bincount(s.ring, r**2)/np.bincount(s.ring)); s.w = 1/sg[s.ring]; s.w /= np.sqrt((s.w**2).mean())
        s.Q, _ = np.linalg.qr(A*s.w[:, None]); yw = y*s.w; s.res = yw - s.Q@(s.Q.T@yw); s.rms = s.res.std(); s.nref = len(Prefs); s.coef = c
    def tmpl(s, X, r=None):
        ph = 2*np.pi*(np.outer(s.kx, X[:, 0])+np.outer(s.ky, X[:, 1])); T = 2*np.cos(ph) if r is None else np.log(1+r*r+2*r*np.cos(ph))
        T = dering(T, s.ring)*s.w[:, None]; return T - s.Q@(s.Q.T@T)
    def grid(s, X):
        amp = np.zeros(len(X)); gain = np.zeros(len(X))
        for i in range(0, len(X), 200):
            T = s.tmpl(X[i:i+200]); d = (T*T).sum(0); b = T.T@s.res; amp[i:i+200] = b/d; gain[i:i+200] = np.sign(b)*np.sqrt(b*b/d)/s.rms
        return amp, gain
    def refine(s, x0, r0):
        g = lambda q: s.res - s.tmpl(np.array([[q[0], q[1]]]), q[2])[:, 0]
        o = least_squares(g, [x0[0], x0[1], r0], x_scale=[.1, .1, .01]); return o.x, 2*o.cost
def halfgrid(rmin, rmax, step=.5):
    a = np.arange(-rmax, rmax+.01, step); X, Y = np.meshgrid(a, a); R = np.hypot(X, Y); m = (R >= rmin) & (R <= rmax) & ((Y > 0) | ((Y == 0) & (X > 0))); return np.stack([X[m], Y[m]], 1)
REF = {'N': ['N20251212A0008r', 'N20251212A0016r', 'N20251212A0020r', 'N20251212A0049r', 'N20251212A0078r', 'N20251212A0086r', 'N20251212A0135r'], 'S': ['S20210921Z0451r', 'S20210921Z0458r', 'S20210921Z0501r', 'S20210921Z0511r', 'S20210921Z0517r']}
TG = {'N': ['N20251212A0034r', 'N20251212A0035r'], 'S': ['S20210921Z0470r', 'S20210921Z0471r']}
def load(nm): return np.load(f'{DIR}/{nm}.npz', allow_pickle=True)
def sky(cam, x, y):   # detector pixels -> separation, position angle (mod 180), scale and north from pairs of stars in Gaia
    M = {'S': np.array([[-9.815, .252], [-.252, -9.815]]), 'N': -np.array([[-10.445, .28], [-.28, -10.445]])}[cam]; v = M@np.array([x, y]); return np.hypot(*v), np.degrees(np.arctan2(v[1], v[0])) % 180
def search():
    for cam in ('N', 'S'):
        lo = {'N': 7., 'S': 7.}[cam]; G = halfgrid(4.5, 21)
        R = np.hypot(G[:, 0], G[:, 1]); P = {k: load(k)['PT'].mean(0) for k in REF[cam]+TG[cam]}
        for nm in TG[cam]+REF[cam]:
            refs = [(P[k], k) for k in REF[cam] if k != nm]
            for kmax in ((.40,) if nm in REF[cam] else (.34, .40, .44)):
                F = Fit(P[nm], nm, refs, kmax=kmax); amp, g = F.grid(G); far = R > lo; i = np.where(far, g, -1).argmax(); d = np.minimum(np.hypot(*(G-G[i]).T), np.hypot(*(G+G[i]).T)); j = np.where(far & (d > 2.5), g, -1).argmax(); ii = np.where(~far, g, -1).argmax()
                q, _ = F.refine(G[i], max(amp[i], .003)); s, pa = sky(cam, q[0], q[1])
                print(f'{nm} {str(load(nm)["obj"]):8s} kmax {kmax}: strongest beyond {lo:.0f} px: ({q[0]:+.2f},{q[1]:+.2f}) px = {s:.1f} mas, angle {pa:.1f} or +180, ratio {q[2]:.4f} ({-2.5*np.log10(abs(q[2])):.2f} mag), strength {g[i]:.1f}; next {amp[j]:.4f} strength {g[j]:.1f}; inside: {amp[ii]:.4f} strength {g[ii]:.1f} at {R[ii]:.1f} px', flush=True)
def stability():
    for cam, r0 in (('N', 86.), ('S', 121.)):
        Z = {k: load(k) for k in REF[cam]+TG[cam]}; allP = {k: Z[k]['PT'].mean(0) for k in Z}; refs = [(allP[k], k) for k in REF[cam]]
        first = {}
        for nm in TG[cam]:
            x0 = {'N': (-4.95, 6.6), 'S': (-3.4, 11.9)}[cam]; q, _ = Fit(allP[nm], nm, refs).refine(x0, .03); first[nm] = q
            out = [f'{nm} {str(Z[nm]["obj"])} all frames ({q[0]:+.2f},{q[1]:+.2f}) {np.hypot(q[0],q[1]):.2f} px {-2.5*np.log10(q[2]):.2f} mag']
            T = [Fit(Z[nm]['PT'][2*i:2*i+2].mean(0), nm, refs).refine(q[:2], q[2])[0] for i in range(5)]; print(out[0])
            print('   5 time blocks: length', [round(float(np.hypot(a[0], a[1])), 2) for a in T], 'angle', [round(float(np.degrees(np.arctan2(a[1], a[0]))), 1) for a in T], 'mag', [round(float(-2.5*np.log10(abs(a[2]))), 2) for a in T])
            for lab, rf in (('same class of the comparison stars', True), ('all frames of the comparison stars', False)):
                T = [Fit(Z[nm]['PQ'][i], nm, [(Z[k]['PQ'][i] if rf else allP[k], k) for k in REF[cam]]).refine(q[:2], q[2])[0] for i in range(4)]
                print(f'   4 sharpness classes (blurred to sharp), {lab}: length', [round(float(np.hypot(a[0], a[1])), 2) for a in T], 'angle', [round(float(np.degrees(np.arctan2(a[1], a[0]))), 1) for a in T], 'mag', [round(float(-2.5*np.log10(abs(a[2]))), 2) for a in T])
            # one comparison star at a time, and leave one out
            T = [Fit(allP[nm], nm, [(allP[k], k)]).refine(q[:2], q[2])[0] for k in REF[cam]]; print('   one comparison star at a time: length', [round(float(np.hypot(a[0], a[1])), 2) for a in T], 'mag', [round(float(-2.5*np.log10(abs(a[2]))), 2) for a in T])
            T = [Fit(allP[nm], nm, [(allP[k], k) for k in REF[cam] if k != o]).refine(q[:2], q[2])[0] for o in REF[cam]]; print('   leave one comparison star out: length', [round(float(np.hypot(a[0], a[1])), 2) for a in T], 'mag', [round(float(-2.5*np.log10(abs(a[2]))), 2) for a in T])
            a = [Fit(allP[nm], nm, refs, kmin=k0, kmax=k1).refine(q[:2], q[2])[0] for k0 in (.03, .06, .1, .14) for k1 in (.34, .40, .45)]; print('   12 other frequency ranges: length %.2f to %.2f px, mag %.2f to %.2f' % (min(np.hypot(b[0], b[1]) for b in a), max(np.hypot(b[0], b[1]) for b in a), min(-2.5*np.log10(abs(b[2])) for b in a), max(-2.5*np.log10(abs(b[2])) for b in a)))
        # ratio at the measured place and at 35 turned places, target and comparison stars
        q = np.mean(list(first.values()), 0); L = np.hypot(q[0], q[1]); th0 = np.arctan2(q[1], q[0]); TH = th0+np.radians(np.arange(0, 180, 5)); X = np.stack([L*np.cos(TH), L*np.sin(TH)], 1)
        for nm in TG[cam]+REF[cam]:
            a, g = Fit(allP[nm], nm, [r for r in refs if r[1] != nm]).grid(X); print(f'   {nm} {str(Z[nm]["obj"]):8s} ratio at the place {a[0]:+.4f}; other angles at least 15 deg away {a[3:-2].mean():+.4f} +- {a[3:-2].std():.4f}, largest {a[3:-2].max():.4f}')
        # plant: fringe factor on each comparison star, 12 angles
        rec = []
        for k in REF[cam]:
            for t in np.arange(0, 180, 15)+7:
                x, y = L*np.cos(np.radians(t)), L*np.sin(np.radians(t)); Fq = 1+q[2]**2+2*q[2]*np.cos(2*np.pi*(KX*x+KY*y)); med = np.median(allP[k][K > .505]); PP = (allP[k]-med)*Fq+med
                F = Fit(PP, k, [r for r in refs if r[1] != k]); G = halfgrid(7, 19, .5); a, g = F.grid(G); i = g.argmax(); d = min(np.hypot(*(G[i]-[x, y])), np.hypot(*(G[i]+[x, y]))); p = F.refine((x, y), q[2])[0]; rec.append((d < 1.2, np.hypot(p[0], p[1])-L, np.degrees(np.arctan2(p[1], p[0]))-((t+180) % 360-180), p[2]/q[2]))
        rec = np.array(rec, float); print(f'   PLANTED {len(rec)}: strongest point in the right place {int(rec[:, 0].sum())}; length error {rec[:, 1].mean():+.3f} +- {rec[:, 1].std():.3f} px, angle error {((rec[:, 2]+90)%180-90).mean():+.2f} +- {((rec[:, 2]+90)%180-90).std():.2f} deg, brightness back/in {rec[:, 3].mean():.3f} +- {rec[:, 3].std():.3f}', flush=True)
def h(s): s = str(s).strip(); sg = -1 if s[0] == '-' else 1; a, b, c = [abs(float(v)) for v in s.replace('+', '').replace('-', '').split(':')]; return sg*(a+b/60+c/3600)
LAT = {'N': 19.8238, 'S': -30.2407}; M = {'S': np.array([[-9.815, .252], [-.252, -9.815]]), 'N': -np.array([[-10.445, .28], [-.28, -10.445]])}
def zenith(nm):
    z = load(nm); H = np.radians((h(z['last'])-h(z['ra']))*15); d, p = np.radians(h(z['dec'])), np.radians(LAT[nm[0]]); q = np.arctan2(np.sin(H), np.tan(p)*np.cos(d)-np.sin(d)*np.cos(H)); alt = np.arcsin(np.sin(p)*np.sin(d)+np.cos(p)*np.cos(d)*np.cos(H)); v = np.linalg.inv(M[nm[0]])@np.array([np.cos(q), np.sin(q)]); v /= np.hypot(*v); return np.degrees(q) % 180, 1/np.tan(alt), v
def refr(lam): s = 1/lam**2; return 1e-8*(8342.13+2406030/(130-s)+15997/(38.9-s))
def zenith_test():
    print('spread inside the 812-852 nm band at 4200 m (0.61 of sea-level air) for tan z = 0.44: %.0f mas; at 2700 m (0.73), tan z 0.82: %.0f mas' % tuple(206264806*(refr(.812)-refr(.852))*a*b for a, b in ((.61, .44), (.73, .82))))
    print('wavelength that would be shifted 86 mas from 832 nm at tan z 0.44: extremes reached: 400 nm %.0f mas (toward the zenith), 1100 nm %.0f mas (away)' % tuple(206264806*(refr(l)-refr(.832))*.61*.44 for l in (.4, 1.1)))
    for cam, q0 in (('N', (-4.95, 6.6)), ('S', (-3.36, 11.91))):
        P = {k: load(k)['PT'].mean(0) for k in REF[cam]+TG[cam]}; L = np.hypot(*q0); Z = {k: zenith(k) for k in P}; zt = np.degrees(np.arctan2(Z[TG[cam][0]][2][1], Z[TG[cam][0]][2][0])); off = np.degrees(np.arctan2(q0[1], q0[0]))-zt
        print(f'camera {cam}: companion {((off+90)%180)-90:+.1f} deg from the zenith line (detector); zenith lines and tan z:', {k[-5:]: (round(float(v[0])), round(float(v[1]), 2)) for k, v in Z.items()})
        for nm in TG[cam]+REF[cam]:
            F = Fit(P[nm], nm, [(P[k], k) for k in REF[cam] if k != nm]); z = np.degrees(np.arctan2(Z[nm][2][1], Z[nm][2][0])); t = np.radians(z+off+np.arange(-15, 16, 5)); a, g = F.grid(np.stack([L*np.cos(t), L*np.sin(t)], 1)); print(f'   {nm} {str(load(nm)["obj"]):8s} ratio at the same place relative to its own zenith line {a[3]:+.4f}, largest within 15 deg {a.max():+.4f}')
        # free spread terms: |k.z|^2, ^4, ^6 for every star (target and references)
        for nm in TG[cam]:
            F = Fit(P[nm], nm, [(P[k], k) for k in REF[cam]]); T = []
            for k in P: u = 2*np.pi*(F.kx*Z[k][2][0]+F.ky*Z[k][2][1]); T += [u**2, u**4/10, u**6/100, u**8/1000]
            A = dering(np.stack(T, 1), F.ring)*F.w[:, None]; A -= F.Q@(F.Q.T@A); Q2, _ = np.linalg.qr(A); F.Q = np.concatenate([F.Q, Q2], 1); F.res = F.res-Q2@(Q2.T@F.res); F.rms = F.res.std(); q, _ = F.refine(q0, .03); G = halfgrid(4, 20); a, g = F.grid(G); i = g.argmax(); s, pa = sky(cam, q[0], q[1])
            print(f'   {nm} with free atmospheric spread terms for all stars: ({q[0]:+.2f},{q[1]:+.2f}) px {s:.1f} mas, angle {pa:.1f}, {-2.5*np.log10(q[2]):.2f} mag; strongest point of the whole map from 4 px: ({G[i][0]:+.1f},{G[i][1]:+.1f}) {a[i]:.4f}', flush=True)
def blue():
    MB = 9.84     # mas per pixel of the blue camera, which is a mirror image (x changes sign)
    for tg, rf, exp in ((['N20251212A0034b', 'N20251212A0035b'], ['N20251212A0016b', 'N20251212A0020b', 'N20251212A0090b'], None), (['S20210921Z0470b', 'S20210921Z0471b'], ['S20210921Z0458b', 'S20210921Z0517b'], None)):
        P = {k: load(k)['PT'].mean(0) for k in tg+rf}; P['both'] = P[tg[0]]/P[tg[0]].sum()+P[tg[1]]/P[tg[1]].sum(); G = halfgrid(4.5, 21); R = np.hypot(G[:, 0], G[:, 1])
        for nm in tg+['both']+rf:
            for kmin, kmax in ((.08, .42), (.12, .48), (.08, .5)):
                F = Fit(P[nm], 'xb', [(P[k], k) for k in rf if k != nm], kmin=kmin, kmax=kmax); a, g = F.grid(G); o = []
                for lo in (7., 4.5):
                    s = np.where(R > lo, g, -1); i = s.argmax(); o.append(f'>{lo:.1f} px: ({G[i][0]:+.1f},{G[i][1]:+.1f}) {R[i]*MB:.0f} mas ratio {a[i]:.4f} strength {g[i]:.1f}')
                # held places: red place on the sky mirrored; and diffraction-scaled place
                L = 86.4/MB; hold = {}
                if tg[0][0] == 'N':
                    t0 = np.degrees(np.arctan2(6.6, 4.95)); an = np.radians(t0+np.arange(0, 180, 6)); aa, gg = F.grid(np.stack([L*np.cos(an), L*np.sin(an)], 1)); hold = f'held at the red place {aa[0]:.4f} (other angles {aa[3:-2].mean():+.4f} +- {aa[3:-2].std():.4f}, largest {aa[3:-2].max():.4f})'
                    q = F.refine((L*np.cos(an[0]), L*np.sin(an[0])), .012)[0]; hold += f'; free from there ({q[0]:+.2f},{q[1]:+.2f}) {np.hypot(q[0], q[1])*MB:.1f} mas {-2.5*np.log10(abs(q[2])):.2f} mag'; Ls = .675*L; aa, _ = F.grid(np.stack([Ls*np.cos(an), Ls*np.sin(an)], 1)); hold += f'; at 0.675 of the distance {aa[0]:+.4f} (others +- {aa[3:-2].std():.4f})'
                print(nm, f'k {kmin}-{kmax}', '; '.join(o), '|', hold, flush=True)
if __name__ == '__main__':
    todo = sys.argv[2:] or ['search', 'stability', 'zenith', 'blue']
    for k, f in (('search', search), ('stability', stability), ('zenith', zenith_test), ('blue', blue)):
        if k in todo: print('=====', k, flush=True); f()
