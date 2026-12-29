"""Independent audit of 2003-qd112-not-uranus-quasi-satellite.
pip install numpy scipy rebound jplephem skyfield-data ; python3 audit.py OUTDIR
DE421 (parent: DE440s), start at JPL covariance epoch, IAS15 + BS (parent: TRACE + IAS15), own clone draw,
work done by each planet along the unmodified trajectory, Uranus displaced along its orbit, mass scaling."""
import os, sys
import numpy as np, rebound, skyfield_data
from scipy.ndimage import uniform_filter1d
from jplephem.spk import SPK
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
spk = SPK.open(os.path.join(skyfield_data.get_skyfield_data_path(), 'de421.bsp'))
AU, YR, GMS = 149597870.7, 365.25, 0.00029591220828559115
INV = dict(J=1047.348625, S=3497.9018, U=22902.98, N=19412.26)        # Sun/system mass ratios
M0 = 1 + 1/6023682. + 1/408523.72 + 1/328900.56 + 1/3098703.6         # Sun + inner planets
ob = np.deg2rad(84381.448/3600)
RE = np.array([[1, 0, 0], [0, np.cos(ob), np.sin(ob)], [0, -np.sin(ob), np.cos(ob)]])
JC, J2, WIN = 2453010.5, 2461200.5, 1430                               # covariance epoch, parent epoch, yr

def planet(n, jd):
    p, v = spk[0, n].compute_and_differentiate(jd); return RE @ p/AU, RE @ v/AU

def rz(t): return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
def rx(t): return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])

def state(e, q, tp, node, peri, inc, jd):
    a = q/(1-e); n = np.sqrt(GMS/a**3); M = n*(jd-tp); E = M
    for _ in range(60): E -= (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    r = a*(1-e*np.cos(E)); b = np.sqrt(1-e*e)
    x = np.array([a*(np.cos(E)-e), a*b*np.sin(E), 0]); v = np.array([-np.sin(E), b*np.cos(E), 0])*a*a*n/r
    Q = rz(np.deg2rad(node)) @ rx(np.deg2rad(inc)) @ rz(np.deg2rad(peri)); return Q @ x, Q @ v

def sim(jd, parts, scale={}, rot=0., integ='ias15'):
    s = rebound.Simulation(); s.G = GMS; x0, v0 = planet(10, jd)
    s.add(m=M0, x=x0[0], y=x0[1], z=x0[2], vx=v0[0], vy=v0[1], vz=v0[2])
    for k, n in zip('JSUN', (5, 6, 7, 8)):
        x, v = planet(n, jd)
        if k == 'U' and rot: x, v = x0 + rz(rot) @ (x-x0), v0 + rz(rot) @ (v-v0)
        s.add(m=scale.get(k, 1)/INV[k], x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])
    s.N_active = 5
    for x, v in parts:
        x, v = x+x0, v+v0; s.add(x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])
    s.integrator = integ; s.move_to_com(); return s

def get(s):
    X, V = np.zeros((s.N, 3)), np.zeros((s.N, 3)); s.serialize_particle_data(xyz=X, vxvyvz=V); return X, V

def lon(X, V, mu):
    r = np.linalg.norm(X, axis=-1); a = 1/(2/r - (V**2).sum(-1)/mu); h = np.cross(X, V)
    ev = np.cross(V, h)/mu - X/r[..., None]; e = np.linalg.norm(ev, axis=-1)
    E = np.arctan2((X*V).sum(-1)/np.sqrt(mu*a), 1-r/a); nd = np.arctan2(h[..., 0], -h[..., 1])
    hn = h/np.linalg.norm(h, axis=-1)[..., None]; n = np.stack([np.cos(nd), np.sin(nd), 0*nd], -1)
    return nd + np.arctan2((np.cross(n, ev)*hn).sum(-1), (n*ev).sum(-1)) + E - e*np.sin(E)

def angle(s, years, pl, dt=5):
    """barycentric mean longitude minus that of planet pl, deg, 165-yr running mean and raw"""
    t0 = s.t; T = np.sign(years)*np.arange(abs(years)//dt+1)*dt; L = []
    mu = GMS*(M0 + sum(1/v for v in INV.values()))
    for t in T:
        s.integrate(t0 + t*YR); X, V = get(s); L.append(lon(X[1:], V[1:], mu))
    L = np.array(L); D = np.rad2deg(np.unwrap(L[:, 4:] - L[:, [pl]], axis=0)); D -= 360*np.round(D[0]/360)
    return T, uniform_filter1d(D, int(165/dt) | 1, axis=0, mode='nearest'), D

def turn(T, S):
    """interior extremum of the smoothed angle with >= 3 deg on both sides, 0..-1430 yr"""
    S = S[np.abs(T) <= WIN]; out = None
    for g in (1, -1):
        k = int(np.argmin(g*S))
        if 0 < k < len(S)-1 and g*(S[0]-S[k]) >= 3 and g*(S[-1]-S[k]) >= 3: out = (T[k], S[k])
    return out

def report(name, s):
    T, S, D = angle(s, -1500, 1 + 1); r = [turn(T, S[:, j]) for j in range(S.shape[1])]; g = [x for x in r if x]
    m = np.median(np.array(g, float), 0) if g else (np.nan, np.nan)
    ins = sum(bool(x) and bool((abs(D[abs(T) <= 1400, j]) < 90).all()) for j, x in enumerate(r))
    print(f'{name:38s} turn {len(g):3d}/{len(r)}  and |angle|<90: {ins:3d}  median t={m[0]:6.0f} yr angle={m[1]:6.1f}', flush=True)

nom = np.array([.5809208722319811, 7.941137611757868, 2450960.912279755979, .6130112504599922, 273.8936353706497, 14.51776010826451])
C = np.array([[1.453532725371287E-9, 1.521594102226038E-8, 2.378472494991852E-6, -8.034662790797139E-10, 2.123049974822901E-7, 1.500021715712386E-9],
 [1.521594102226038E-8, 3.017271282830641E-7, 2.513285946000611E-5, -1.155225782326115E-8, 3.5732252498498E-6, 2.575093837987788E-8],
 [2.378472494991852E-6, 2.513285946000611E-5, .003987071584087798, -1.298390964372532E-6, .0003520718537102186, 2.430444933448812E-6],
 [-8.034662790797139E-10, -1.155225782326115E-8, -1.298390964372532E-6, 4.543911737831332E-8, -1.900690386869724E-7, -1.700931741071257E-8],
 [2.123049974822901E-7, 3.5732252498498E-6, .0003520718537102186, -1.900690386869724E-7, 4.392637334027482E-5, 3.287722569589094E-7],
 [1.500021715712386E-9, 2.575093837987788E-8, 2.430444933448812E-6, -1.700931741071257E-8, 3.287722569589094E-7, 6.573758407769169E-8]])
draw = np.vstack([nom, np.random.default_rng(20261229).multivariate_normal(nom, C, 200)])
cl = [state(*p, JC) for p in draw]

s = sim(JC, cl[:1]); s.integrate(J2-JC); X, V = get(s); d, w = X[5]-X[0], V[5]-V[0]
print('propagated to JD 2461200.5: a = %.6f au (JPL 19.056587)' % (1/(2/np.linalg.norm(d) - w@w/(GMS))))
print('\nA. nominal + 200 clones, start 2004-01-06, heliocentric state kept')
for k, sc in [('all planets', {})] + [(f'{p} mass x{f}', {p: f}) for p, f in
              [('U', 0), ('U', 3), ('U', 10), ('S', 0), ('S', .25), ('S', .5), ('S', .75), ('S', 1.25), ('J', 0), ('N', 0)]]:
    report(k, sim(JC, cl, sc))
report('all planets, nominal, BS integrator', sim(JC, cl[:1], integ='bs'))
print('\nB. planet removed at the parent epoch JD 2461200.5 (clones first carried there with all planets)')
def removed(k, frame):
    s = sim(JC, cl); s.integrate(J2-JC); i = 1+'JSUN'.index(k)
    if frame == 'bary':                       # keep barycentric states of all bodies; Sun re-placed
        X, V = get(s); s.particles[i].m = 0; m = np.array([s.particles[j].m for j in range(5)]); p = s.particles[0]
        p.x, p.y, p.z = -(m[1:, None]*X[1:5]).sum(0)/m[0]; p.vx, p.vy, p.vz = -(m[1:, None]*V[1:5]).sum(0)/m[0]
    s.particles[i].m = 0; s.move_to_com(); return s
for k in 'JSU':
    for f in ('helio', 'bary'): report(f'{k} massless, {f} state kept', removed(k, f))
print('\nC. Uranus displaced along its orbit in 10-deg steps, nominal orbit: full mass vs massless')
nt = nz = 0; diff = []
for g in range(0, 360, 10):
    s = sim(JC, cl[:1], {}, np.deg2rad(g)); T, F, _ = angle(s, -1500, 2); _, Z, _ = angle(sim(JC, cl[:1], {'U': 0}, np.deg2rad(g)), -1500, 2)
    m = abs(T) <= WIN; tf, tz = turn(T, F[:, 0]), turn(T, Z[:, 0]); nt += tf is not None; nz += tz is not None
    s = sim(JC, cl[:1], {}, np.deg2rad(g)); near = (99, 0)
    for i in range(1, int(WIN*YR/20)+1):
        s.integrate(-20.*i); X, _ = get(s); near = min(near, (np.linalg.norm(X[5]-X[3]), s.t/YR))
    diff.append(np.abs((F-F[0])-(Z-Z[0]))[m].max())
    print(f'{g:4d} deg  full {"%5d yr %7.1f" % tf if tf else "no turn":>16s}  massless {"%5d yr %7.1f" % tz if tz else "no turn":>16s}  max diff {diff[-1]:5.1f} deg  closest to Uranus {near[0]:.2f} au at {near[1]:.0f} yr')
diff = np.array(diff); print(f'turn: full mass {nt}/36, massless {nz}/36; max diff median {np.median(diff):.1f} deg, >5 deg at {(diff>5).sum()} positions')
print('\nD. change of heliocentric a, by planet (work of direct + indirect acceleration, 2-d trapezoid)')
s = sim(JC, cl[:1]); mu = GMS*M0; near = {}
def rate():
    X, V = get(s); d, w = X[5]-X[0], V[5]-V[0]; a = 1/(2/np.linalg.norm(d) - w@w/mu); o = []
    for k in range(1, 5):
        r, D = X[k]-X[0], X[k]-X[5]; n = np.linalg.norm(D)
        o.append(2*a*a/mu*(w @ (GMS*s.particles[k].m*(D/n**3 - r/np.linalg.norm(r)**3))))
        if n < near.get(k, (99,))[0]: near[k] = (n, s.t/YR)
    return np.array(o), a
f0, a0 = rate(); acc = np.zeros(4); rec = [(0, a0, *acc)]
for i in range(1, int(WIN*YR/2)+1):
    s.integrate(-2.*i); f1, a = rate(); acc += -(f0+f1); f0 = f1; rec.append((-2*i/YR, a, *acc))
rec = np.array(rec)
for lo, hi in ((0, WIN), (250, 450)):
    i, j = np.argmin(abs(rec[:, 0]+lo)), np.argmin(abs(rec[:, 0]+hi)); z = rec[j]-rec[i]
    print(f'-{lo} to -{hi} yr: da={z[1]:+.4f} sum={z[2:].sum():+.4f}  ' + ' '.join(f'{k}={v:+.4f} ({100*v/z[1]:.0f}%)' for k, v in zip('JSUN', z[2:])))
print('closest approaches (au, yr from 2004.0):', {k: (round(float(near[i+1][0]), 2), round(float(near[i+1][1]))) for i, k in enumerate('JSUN')})
print('\nE. positive control: 2007 RW10 vs Neptune, 8 kyr back, nominal')
rw = state(.2978934305650209, 21.27799171245218, 2446157.860060129646, 187.0533537067844, 96.51349218865934, 36.10415891914705, J2)
for k, sc in (('all', {}), ('N massless', {'N': 0}), ('S massless', {'S': 0})):
    T, F, _ = angle(sim(J2, [rw], sc), -8000, 3, 10); print(f'{k:11s} angle {F.min():.1f} to {F.max():.1f} deg')
cols = [angle(sim(JC, cl[:1], sc), -1500, 2)[1][:, 0] for sc in ({}, {'U': 0}, {'S': 0}, {'J': 0})]
T = -np.arange(301)*5
np.savetxt(os.path.join(OUT, 'angle.csv'), np.c_[T, np.round(np.array(cols).T, 2)][::4], delimiter=',', fmt='%g', comments='',
           header='years_from_2004,all_planets,uranus_massless,saturn_massless,jupiter_massless')
