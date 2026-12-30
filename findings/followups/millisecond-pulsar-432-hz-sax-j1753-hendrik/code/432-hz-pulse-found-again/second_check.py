"""Second check of both pulses, by another Claude session, with its own code (nothing imported from rx.py).
Usage: second_check.py RAWDIR OUT.json   (RAWDIR as filled by 00_fetch.py). Needs numpy, scipy, astropy. About 15 minutes on one core.
The spin window (431.55-431.85 and 328.91-329.21 Hz) is taken from the blind search; no orbit value is given to the search."""
import sys, re, json, pathlib, warnings, numpy as np, astropy.units as u
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import minimize, differential_evolution
from scipy.stats import chi2
warnings.filterwarnings("ignore"); D = pathlib.Path(sys.argv[1]); C = 299792.458; rng = np.random.default_rng(3)
OBS = {"432": ["95085-03-01-00", "95085-03-01-02", "95085-03-01-01", "95085-03-02-00", "95085-03-02-01"], "329": [f"93064-01-01-0{i}" for i in range(7)], "329 later": ["93064-01-01-07", "93064-01-01-08", "93064-01-01-10"]}
POS = {"432": (268.3829, -23.820794), "329": (266.760833, -28.883028), "329 later": (266.760833, -28.883028)}; FC = {"432": 431.70, "329": 329.06, "329 later": 329.06}


def unit(ra, de): a, d = np.radians([ra, de]); return np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)])


def orbit_file():
    T, X = [], []
    for p in sorted((D/"orbit").glob("FPorbit*")):
        with fits.open(p) as h: d = h[1].data; T.append(np.array(d["Time"], float)); X.append(np.array([d[k] for k in ("X", "Y", "Z", "Vx", "Vy", "Vz")], float).T/1e3)
    T = np.concatenate(T); X = np.concatenate(X); T, i = np.unique(T, return_index=True); return T, X[i]


OT, OX = orbit_file()


def load(name, ch=(5, 37)):
    out = []
    for o in OBS[name]:
        for p in sorted((D/o).glob("SE*")):
            with fits.open(p) as h:
                H = h[1].header; d = h[1].data; F, b = {}, 0
                if len(d) < 100: continue
                for m in re.finditer(r"([A-Z]+)\[([^\]]*)\]\{(\d+)\}", H["TEVTB2"].split("^")[0]): F.setdefault(m[1], (b, int(m[3]), m[2])); b += int(m[3])
                w = np.asarray(d["Event"]).astype(int); t = np.asarray(d["Time"], float); tz = float(H["TIMEZERO"]); ref = H["MJDREFI"]+H["MJDREFF"]
            val = lambda k: (w[:, F[k][0]:F[k][0]+F[k][1]]*(2**np.arange(F[k][1])[::-1])).sum(1)
            rg = np.array([[int(x) for x in (s.split("~") if "~" in s else (s, s))] for s in F["C"][2].split(",")]); lo, hi = rg[val("C")].T
            ok = (w[:, 0] == 1) & (lo >= ch[0]) & (hi <= ch[1]); out.append((t[ok], val("D")[ok]))
    t, pcu = map(np.concatenate, zip(*out)); o = np.argsort(t, kind="stable"); t, pcu = t[o], pcu[o]; n = unit(*POS[name]); g = np.arange(t[0]-30, t[-1]+31, 30.)
    T = Time(ref, (g+tz)/86400, format="mjd", scale="tt"); E = get_body_barycentric("earth", T).xyz.to(u.km).value; s = get_body_barycentric("sun", T).xyz.to(u.km).value-E
    a = n@E/C+((T.tdb.jd1-T.tt.jd1)+(T.tdb.jd2-T.tt.jd2))*86400+2*4.925490947e-6*np.log(1-n@s/np.linalg.norm(s, axis=0))
    return dict(t=t, b=t+tz+np.interp(t, g, a), sc=CubicHermiteSpline(OT, OX[:, :3]@n, OX[:, 3:]@n)(t)/C, pcu=pcu, ref=ref)


def burst_times(e):
    s = np.floor(e["t"]).astype(int); s0 = s[0]; c = np.bincount(s-s0); c5 = np.convolve(c, np.ones(5)/5, "same"); B = []
    for i in np.where(c > 0)[0]:
        w = c[max(0, i-100):i+101]; m = np.median(w[w > 0])
        if c5[i] > 1.5*m and c5[i] > m+8*np.sqrt(m/5) and (not B or i > B[-1]+200): B.append(i)
    return [s0+i for i in B]


def quiet(e, B):
    k = np.ones(len(e["t"]), bool)
    for b in B: k &= ~((e["t"] > b-5) & (e["t"] < b+200))
    return k


class Signal:
    """1-s sums of exp(-2 pi i fc t); one free pulse phase per stretch without a gap above 100 s."""
    def __init__(s, e, fc, keep, T0=None):
        t = e["t"][keep]; s.T0 = np.floor(e["b"][keep][0]) if T0 is None else T0; x = e["b"][keep]-s.T0+e["sc"][keep]; d = np.cumsum(np.r_[0, np.diff(t) > 100]); q, i = np.unique(np.floor(t), return_inverse=True)
        ph = 2*np.pi*np.mod(fc*x, 1); n = np.bincount(i).astype(float); z = np.bincount(i, np.cos(ph))-1j*np.bincount(i, np.sin(ph)); dd = np.zeros(len(q), int); dd[i] = d; good = np.bincount(dd) > 250; m = good[dd]
        s.fc, s.z, s.n, s.x, s.sc = fc, z[m], n[m], (np.bincount(i, x)/n)[m], (np.bincount(i, e["sc"][keep])/n)[m]; s.d = np.searchsorted(np.where(good)[0], dd[m]); s.nd = s.d.max()+1; s.N = np.bincount(s.d, s.n)
    def power(s, p, k=1.):
        f, a, P, T = p; y = s.z*np.exp(-2j*np.pi*((f-s.fc)*s.x-f*a*np.sin(2*np.pi*(s.x-T)/P)+(k-1)*f*s.sc)); return 2*(np.bincount(s.d, y.real, s.nd)**2+np.bincount(s.d, y.imag, s.nd)**2)/s.N
    def climb(s, p, k=1., scale=(1e-5, 2e-4, .03, 1.5), use=None, tries=1):
        best = (0, None); c = np.array(scale); use = np.ones(s.nd, bool) if use is None else use
        for j in range(tries):
            q = np.array(p, float)+(rng.normal(size=4)*c if j else 0); w = c.copy()
            for _ in range(3): r = minimize(lambda v: -s.power(q+v*w, k)[use].sum(), np.zeros(4), method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=1500)); q = q+r.x*w; w = w/2
            if -r.fun > best[0]: best = (-r.fun, q)
        return best


def free_search(s):
    """Frequency of each 512-s piece, a sine through the strong ones at every period 2,000-40,000 s, then a search for the coherent orbit near the best sine."""
    key = s.d*10**6+((s.x-s.x[0])//512).astype(int); F = np.arange(-.15, .15, 5e-4); R = []
    for v in np.unique(key):
        m = key == v
        if m.sum() < 300: continue
        y = s.x[m]-s.x[m].mean(); best = (0, 0)
        for q in np.arange(-6e-5, 6.1e-5, 1e-5): P = 2*abs(np.exp(-2j*np.pi*np.outer(F, y))@(s.z[m]*np.exp(-1j*np.pi*q*y*y)))**2/s.n[m].sum(); best = max(best, (P.max(), s.fc+F[P.argmax()]))
        R.append((s.x[m].mean(), best[1], best[0]))
    R = np.array(R); x, f = R[R[:, 2] > 18, :2].T; out = []
    for W in np.arange(2*np.pi/40000, 2*np.pi/2000, 2*np.pi/np.ptp(s.x)/25):
        A = np.c_[np.ones(len(x)), np.cos(W*x), np.sin(W*x)]; w = np.ones(len(x))
        for _ in range(12): c = np.linalg.lstsq(A*w[:, None], f*w, rcond=None)[0]; r = f-A@c; w = 1/np.sqrt(1+(r/.0025)**2)
        out.append((np.log1p((r/.0025)**2).sum(), W, c, int((abs(r) < .004).sum())))
    cand = []
    for o in sorted(out, key=lambda o: o[0]):
        if all(abs(o[1]/k[1]-1) > .003 for k in cand): cand.append(o)
        if len(cand) == 10: break
    g = s.d*10**6+((s.x-s.x[0])//256).astype(int); _, i = np.unique(g, return_inverse=True); N = np.bincount(i, s.n); tried = []
    for _, W, c, inl in cand:                                          # the coherent power decides between the ten best sines
        P = 2*np.pi/W; a = np.hypot(c[1], c[2])*P/2/np.pi/c[0]; T = (np.arctan2(c[2], c[1])+np.pi)/W; T += round((s.x.mean()-T)/P)*P
        def semi(p): y = s.z*np.exp(-2j*np.pi*((p[0]-s.fc)*s.x-p[0]*p[1]*np.sin(2*np.pi*(s.x-T-p[3])/p[2]))); return -(2*(np.bincount(i, y.real)**2+np.bincount(i, y.imag)**2)/N).sum()
        best = (0, None)
        for sd in range(2):
            r = differential_evolution(semi, [(c[0]-.004, c[0]+.004), (.7*a, 1.3*a), (P*.992, P*1.008), (-.08*P, .08*P)], popsize=25, maxiter=300, seed=sd, tol=1e-7, polish=False).x
            S, p = s.climb((r[0], r[1], r[2], T+r[3]), scale=(3e-5, 5e-4, .5, 5.), tries=3); best = max(best, (S, tuple(p)))
        tried.append((best[0], best[1], P, inl)); print("   sine", round(P, 1), "pieces on it", inl, "-> power %.1f, period %.2f, size %.5f" % (best[0], best[1][2], best[1][1]), flush=True)
    tried.sort(reverse=True); return dict(pieces=len(R), strong=len(x), tried=[dict(sine_period_s=q[2], pieces_on_it=q[3], power=q[0], period_s=q[1][2], size_lts=q[1][1]) for q in tried]), np.array(tried[0][1])


def errors(s, p, step=(3e-6, 1e-5, .004, .3)):
    f = lambda q: s.power(q).sum()/2; I = np.eye(4); H = [[(f(p+I[i]*step[i]+I[j]*step[j])-f(p+I[i]*step[i]-I[j]*step[j])-f(p-I[i]*step[i]+I[j]*step[j])+f(p-I[i]*step[i]-I[j]*step[j]))/4/step[i]/step[j] for j in range(4)] for i in range(4)]
    return np.sqrt(np.diag(np.linalg.inv(-np.array(H))))


def line(P, name, s): return dict(power=round(float(P.sum()), 1), stretches=len(P), log10_chance=round(float(chi2.logsf(P.sum(), 2*len(P))/np.log(10)), 1), events=int(s.N.sum()))


OUT = {}
for nm in ("432", "329"):
    e = load(nm); B = burst_times(e); s = Signal(e, FC[nm], quiet(e, B)); r, p = free_search(s); S, p = s.climb(p, scale=(5e-6, 2e-5, .02, .5), tries=4); er = errors(s, p); R = OUT[nm] = dict(bursts=len(B), search=r)
    R["fit"] = dict(spin_hz=p[0], spin_err=er[0], period_s=p[2], period_err=er[2], size_lts=p[1], size_err=er[1], node_mjd_tdb=e["ref"]+(s.T0+p[3])/86400, power=S, per_stretch=np.round(s.power(p), 1).tolist()); print(nm, json.dumps(R, default=float), flush=True)
    R["highest at 4000 other spins, same orbit"] = max(s.power((p[0]+d, *p[1:])).sum() for d in rng.uniform(.02, .2, 4000)*rng.choice([-1, 1], 4000))
    R["at twice the spin"] = line(Signal(e, 2*FC[nm], quiet(e, B)).power((2*p[0], *p[1:])), "", s)
    for d in np.unique(e["pcu"]):
        m = quiet(e, B) & (e["pcu"] == d)
        if m.sum() > 2e4: x = Signal(e, FC[nm], m, s.T0); R[f"detector {d}"] = line(x.power(p), "", x)
    for lo, hi, lab in ((5, 14, "2-6 keV"), (15, 37, "6-16 keV"), (72, 249, "above 30 keV")): y = load(nm, (lo, hi)); x = Signal(y, FC[nm], quiet(y, B), s.T0); R[lab] = line(x.power(p), "", x)
    K = {1.: (S, p)}
    for d in (-.05, .05):
        q, k, last = p, 1., p
        while -.04 < k+d < 1.31: k = round(k+d, 2); S1, new = s.climb(2*q-last if k != round(1+d, 2) else q, k, tries=8); last, q = q, new; K[k] = (S1, q)
    ks = np.array(sorted(K)); v = np.array([K[k][0] for k in ks]); i = v.argmax(); i = min(max(i, 2), len(ks)-3); c = np.polyfit(ks[i-2:i+3], v[i-2:i+3], 2)
    R["share of RXTE's motion removed"] = dict(best=-c[1]/2/c[0], err=1/np.sqrt(-c[0]), power_none=K[0.][0], size_none=K[0.][1][1], power_all=S, curve={str(k): round(float(x), 1) for k, x in zip(ks, v)})
    t, X = OT[(OT > e["t"][0]-3e4) & (OT < e["t"][-1]+3e4)], OX[(OT > e["t"][0]-3e4) & (OT < e["t"][-1]+3e4)]; w = X[:, :3]@unit(*POS[nm])/C; Ps = np.arange(5630, 5670, .1); R["RXTE"] = dict(half_range_lts=np.ptp(w)/2, period_toward_source_s=Ps[int(np.argmax([abs(np.exp(-2j*np.pi*t/P)@w) for P in Ps]))])
    if nm == "432":
        w = np.isin(np.arange(s.nd), (1, 3)); _, q = s.climb(p, use=~w); S2, q2 = s.climb(p, use=w); R["halves"] = dict(strong_three_predict_weak_two=s.power(q)[w].sum(), weak_two_near_full_orbit=dict(power=S2, period_s=q2[2], predicts_strong_three=s.power(q2)[~w].sum()))
    else:
        n = load("329 later"); x = Signal(n, FC[nm], quiet(n, burst_times(n)), s.T0+(e["ref"]-n["ref"])*86400); P = x.power(p); R["later observations, orbit unchanged"] = dict(line(P, "", x), per_stretch=np.round(P, 1).tolist(), starts_mjd=[round(n["ref"]+(x.T0+x.x[x.d == j][0])/86400, 3) for j in range(x.nd)], highest_other_spin=max(x.power((p[0]+d, *p[1:])).sum() for d in rng.uniform(.02, .2, 4000)*rng.choice([-1, 1], 4000)))
    json.dump(OUT, open(sys.argv[2], "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float), flush=True)
