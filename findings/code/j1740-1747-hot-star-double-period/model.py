"""Model part for J1740-1747: radius from infrared light and the Gaia distance, then a tidally stretched star fitted to the
four wave amplitudes that measure.py wrote to numbers.json. Everything printed here depends on models; there is no velocity curve.
Needs numpy; about three minutes. First the same code is tried on CD-30 11223, a binary with published masses."""
import csv, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; N = json.load(open(H+'numbers.json')); rng = np.random.default_rng(4123); OUT = {}

# ---------------- radius: J 14.294, Ks 14.292 (VISTA VHS, Vega), J 14.305, Ks 14.342 (2MASS); TLUSTY model fluxes for each temperature
M = np.array([[float(v) for v in r] for r in list(csv.reader(open(H+'model_ir_flux.csv')))[1:]]); M = M[M[:, 1] == 4.75]; n = 40000
T = rng.uniform(17000, 21000, n); E = rng.normal(.32, .04, n); plx = rng.normal(.767, .018, n)+rng.uniform(.035, .056, n)    # mas; the added part is the allowed range for Gaia's zero point
J = np.average([14.294, 14.305])+.916+rng.normal(0, .045, n); K = np.average([14.292, 14.342])+1.827+rng.normal(0, .045, n)   # AB; 0.045 mag: unknown phase of the 0.13-mag wave
r = lambda m, a, c: 10**(-.2*(m-a*E-np.interp(T, M[:, 0], M[:, c])))*1000/plx*3.0857e13/6.957e5
R = (r(J, .794, 2)+r(K, .351, 3))/2; pc = lambda v, q=(2.5, 16, 50, 84, 97.5): np.percentile(v, q)
print('distance %.0f +- %.0f pc, radius %.2f (68%%: %.2f-%.2f; 95%%: %.2f-%.2f) Rsun'%(np.mean(1000/plx), np.std(1000/plx), *pc(R, (50, 16, 84, 2.5, 97.5)))); OUT['radius'] = pc(R).tolist(); OUT['distance_pc'] = [float(np.mean(1000/plx)), float(np.std(1000/plx))]

# ---------------- Roche star: spherical mesh with the axis towards the partner, surface by bisection, light ~ gravity**beta
nt, nf = 48, 96; th = (np.arange(nt)+.5)*np.pi/nt; ph = (np.arange(nf)+.5)*2*np.pi/nf; TH, PH = np.meshgrid(th, ph, indexing='ij')
ux, uy, uz = np.cos(TH), np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH); dO = np.sin(TH)*(np.pi/nt)*(2*np.pi/nf)
def pot(x, y, z, q): return -1/np.sqrt(x*x+y*y+z*z)-q/np.sqrt((x-1)**2+y*y+z*z)-.5*(1+q)*((x-q/(1+q))**2+y*y)
def grad(x, y, z, q): a, b = np.sqrt(x*x+y*y+z*z)**3, np.sqrt((x-1)**2+y*y+z*z)**3; return np.array([x/a+q*(x-1)/b-(1+q)*x+q, y/a+q*y/b-(1+q)*y, z/a+q*z/b])
def star(q, f):
    """q = partner/star; f = reach towards the partner in units of the distance to the balance point"""
    lo, hi = 1e-3, 1-1e-3
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if grad(m, 0., 0., q)[0] > 0 else (lo, m)
    x1 = m; p0 = pot(f*x1, 0., 0., q); a, b = np.full(TH.shape, 1e-3), np.full(TH.shape, x1*.999999)
    for _ in range(45): m = (a+b)/2; s = pot(m*ux, m*uy, m*uz, q) < p0; a, b = np.where(s, m, a), np.where(s, b, m)
    d = (a+b)/2; g = grad(d*ux, d*uy, d*uz, q); G = np.sqrt((g**2).sum(0)); v = g/G; c = v[0]*ux+v[1]*uy+v[2]*uz; return v, G, d*d*dO/c, ((d**3*dO).sum()/(4*np.pi))**(1/3)
PHI = 2*np.pi*np.arange(32)/32; CK = np.array([np.cos(k*PHI) for k in (1, 2, 3, 4)])
def wave(S, i, beta, s, u):
    v, G, dA, _ = S; I = (G**beta)**s; si, ci = np.sin(np.radians(i)), np.cos(np.radians(i)); L = []
    for p in PHI: mu = v[0]*si*np.cos(p)+v[1]*si*np.sin(p)+v[2]*ci; k = mu > 0; L.append((I*(1-u*(1-mu))*mu*dA)[k].sum())
    m = -1085.736*np.log(np.array(L)/np.mean(L)); return 2*(CK*m).mean(1)          # cos1..cos4 in mmag, phase 0 = partner in front
egg = lambda k: .49*k**(2/3)/(.6*k**(2/3)+np.log(1+k**(1/3)))
SHAPES = {(q, f): star(q, f) for q in np.geomspace(.4, 4, 32) for f in (.45, .5, .55, .6, .65, .68, .71, .74, .77, .8, .83, .86, .89, .92, .95, .98, .9999)}
def solve(data, err, forms, seed=0):
    X = np.array([(q, f, i, S[3], *wave(S, i, *fm)) for (q, f), S in SHAPES.items() for i in np.arange(40, 90.1, 2.5) for fm in forms]); c = (((X[:, 4:]-data)/err)**2).sum(1)
    w = np.exp(-(c-c.min())/2)*np.sin(np.radians(X[:, 2])); w /= w.sum(); j = np.random.default_rng(seed).choice(len(X), 40000, p=w); g = np.random.default_rng(seed+1)
    q, f, i, r = X[j, :4].T; print('   best chi2 %.1f of %d models; effective number %.0f'%(c.min(), len(X), 1/(w**2).sum())); return q*np.exp(g.normal(0, .035, len(j))), f, i, r*np.exp(g.normal(0, .015, len(j))), X, w
show = lambda nm, v: print('   %-34s %.2f (68%%: %.2f-%.2f; 95%%: %.2f-%.2f)'%(nm, *pc(v, (50, 16, 84, 2.5, 97.5))))
print('control, CD-30 11223 in TESS light (published: mass ratio 1.49, star radius / separation 0.281)')
q, f, i, r, _, _ = solve(np.array([1.97, 40.26, 1.09, -.82]), np.array([.3, .6, .3, .3]), [(.25, 1.35, .20), (.20, 1.35, .20)]); show('partner / star', q); show('star radius / separation', r); OUT['control_q'] = pc(q).tolist(); OUT['control_r'] = pc(r).tolist()

print('J1740-1747'); h = N['harmonics_mmag']; D = np.array([h[k][0] for k in ('cos1', 'cos2', 'cos3', 'cos4')]); ER = np.array([np.hypot(h[k][1], .3) for k in ('cos1', 'cos2', 'cos3', 'cos4')]); FM = [(.25, 1.6, .28), (.20, 1.6, .28), (.25, 1.45, .28)]
q, f, i, r, X, w = solve(D, ER, FM); P = N['cycle_d']; Rs = rng.choice(R, len(q)); a = Rs/r; Mt = a**3/(74.45*P**2); M1 = Mt/(1+q); M2 = Mt-M1; K1 = 2*np.pi*a*695700/(P*86400)*q/(1+q)*np.sin(np.radians(i)); fill = np.minimum(r/egg(1/q), 1)
c3 = (((X[:, 5:]-D[1:])/ER[1:])**2).sum(1); w3 = np.exp(-c3/2)*np.sin(np.radians(X[:, 2])); w3 /= w3.sum(); m = (w3*X[:, 4]).sum(); print('   once-per-orbit term expected from the other three %.1f +- %.1f mmag, measured %.1f'%(m, ((w3*(X[:, 4]-m)**2).sum())**.5, D[0])); OUT['cos1_predicted'] = [float(m), float(((w3*(X[:, 4]-m)**2).sum())**.5)]
# Doppler beaming: a sine term of about -1.85 K/c, not used in the shape fit
b = -1.85*K1/299792*1085.7; wb = np.exp(-.5*((h['sin1'][0]-b)/h['sin1'][1])**2); print('   beaming expected %.1f mmag for the median, measured %.1f +- %.1f'%(np.median(b), *h['sin1'][:2])); j = rng.choice(len(q), len(q), p=wb/wb.sum()); OUT['beaming_expected'] = float(np.median(b))
for tag, k in (('shape alone', slice(None)), ('shape and beaming', j)):
    print('  '+tag); OUT[tag] = {}
    for nm, v in (('partner / star', q), ('radius / Roche lobe radius', fill), ('inclination', i), ('star, Msun', M1), ('partner, Msun', M2), ('velocity half-amplitude, km/s', K1)): show(nm, v[k]); OUT[tag][nm] = pc(v[k]).tolist()

# ---------------- light that an ordinary star as partner would add: its side facing the hot star is heated (all light absorbed, nothing carried round)
print('heating wave of an ordinary star as partner, half range in Gaia G:'); bb = lambda T, l: 1/(np.exp(14388/(l*T))-1); OUT['heating_mmag'] = {}; a0 = np.median(a)
z = (np.arange(80)+.5)*np.pi/160; p = (np.arange(144)+.5)*2*np.pi/144; Z, Pp = np.meshgrid(z, p, indexing='ij')
for ms, rs, te in ((.18, .217, 3200), (.27, .297, 3300), (.40, .40, 3480)):
    lo = []
    for T1 in (17000, 21000): Th = (te**4+(np.median(R)/(a0-rs))**2*T1**4*np.cos(Z))**.25; mu = np.clip(np.cos(Z)*np.sin(np.radians(60))+np.sin(Z)*np.cos(Pp)*np.cos(np.radians(60)), 0, None); ex = ((bb(Th, .62)-bb(te, .62))*mu*np.sin(Z)).sum()*(np.pi/160)*(2*np.pi/144)/np.pi*rs**2; lo.append(1085.7*ex/(bb(T1, .62)*np.median(R)**2)/2)
    print('   %.2f Msun: %.0f-%.0f mmag (the whole once-per-orbit term is %.1f)'%(ms, min(lo), max(lo), D[0])); OUT['heating_mmag'][str(ms)] = [float(min(lo)), float(max(lo))]
json.dump(OUT, open(H+'model.json', 'w'), indent=1); print('wrote model.json')
