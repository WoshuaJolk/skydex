"""Prints every number of the follow-up from the tables in this folder and writes results.json. Needs numpy and scipy; three to six minutes on one processor.
Clock: brightness = own mean of each data set + size * cos(2 pi phase); phase = f*x + fd*x*x/2, x in days from BJD 2459500 (October 2021)."""
import csv, json, os, sys, numpy as np
from scipy.optimize import minimize
os.chdir(os.path.dirname(os.path.abspath(__file__))); rng = np.random.default_rng(20261227); show = lambda *q: print(*[json.dumps(v, default=float) if isinstance(v, (dict, list)) else v for v in q], flush=True); X0 = 2500.; F0 = 59.138; R = {}
def table(n): return list(csv.DictReader(open(n)))
year = lambda x: 2020 + (x + X0 + 2457000 - 2458849.5)/365.25
d = table("gaia_ztf.csv"); S = np.array([r["set"] for r in d]); x = np.array([float(r["bjd"]) for r in d]) - X0; y = -np.array([float(r["mag"]) for r in d]); e = np.array([float(r["err"]) for r in d])
BAND = np.array([s.split("_")[1] for s in S]); sets = sorted(set(S)); keep = np.zeros(len(x), bool)
for s in sets: w = S == s; v = y[w] - np.median(y[w]); keep[w] = np.abs(v) < 4.5*1.4826*np.median(np.abs(v)); y[w] -= y[w][keep[w]].mean()
S, BAND, x, y, e = (v[keep] for v in (S, BAND, x, y, e)); e = np.hypot(e, .004); G = BAND == "G"; ones = np.ones(len(x))
class Data:
    "weighted sums with the mean of every data set taken out"
    def __init__(s, x, y, e, a, g):
        s.x, s.a, s.e = x, a, e; u = np.unique(g); B = np.column_stack([(g == k)*1. for k in u])/e[:, None]; s.Q = np.linalg.qr(B)[0]; s.Y = s.out(y/e); s.n = len(x) - len(u)
    def out(s, v): return v - s.Q @ (s.Q.T @ v)
    def waves(s, p): p = 2*np.pi*(p % 1); return s.out(np.column_stack([s.a*np.cos(p), s.a*np.sin(p)])/s.e[:, None])
    def gain(s, *ph): W = np.column_stack([s.waves(p) for p in ph]); q = np.linalg.qr(W)[0]; return ((q.T @ s.Y)**2).sum()
    def coef(s, p):
        W = s.waves(p); C = np.linalg.inv(W.T @ W); c = C @ (W.T @ s.Y); r = s.Y - W @ c; return c, C*(r @ r)/(s.n - 2)
def best(D, fd=True, f=None, step=2e-6, ng=2):
    "highest gain over frequency (and drift): grid, then finer grids around the best"
    fs = np.arange(-7e-4, 7.1e-4, 2e-5) if f is None else f - F0 + np.arange(-1.6e-4, 1.61e-4, 2e-5); ds = np.arange(-6e-7, 6.1e-7, 3e-8) if fd else [0.]
    v, a, b = max((D.gain((F0 + i)*D.x + .5*j*D.x**2), i, j) for i in fs for j in ds); h, k = 1e-5, 1.5e-8
    for _ in range(ng + 3):
        v, a, b = max((D.gain((F0 + a + i*h)*D.x + .5*(b + j*k)*D.x**2), a + i*h, b + j*k) for i in (-1, -.5, 0, .5, 1) for j in ((-1, -.5, 0, .5, 1) if fd else (0,))); h /= 2; k /= 2
    return v, F0 + a, b
# sizes by band and noise by data set, from a first fit
v, f1, d1 = best(Data(x, y, e, ones, S)); SIZE = {}
for b in "gGri": w = BAND == b; c, C = Data(x[w], y[w], e[w], ones[w], S[w]).coef(f1*x[w] + .5*d1*x[w]**2); SIZE[b] = 1000*np.hypot(*c), 1000*np.sqrt(np.trace(C)/2)
a = np.array([SIZE[b][0]/SIZE["g"][0] for b in BAND])
for s in sets: w = S == s; D = Data(x[w], y[w], e[w], a[w], S[w]); c, C = D.coef(f1*x[w] + .5*d1*x[w]**2); W = D.waves(f1*x[w] + .5*d1*x[w]**2); r = D.Y - W @ c; k = np.sqrt(r @ r/(w.sum() - 3)); e[w] *= k; print(f"{s:24s} {w.sum():3d} points, scatter around the wave {1000*np.std(r*e[w]/k):.1f} mmag")
R["size_mmag"] = {b: [round(float(q), 1) for q in SIZE[b]] for b in SIZE}; show("half-size of the wave (mmag):", R["size_mmag"])
# 1. each block alone
night = np.floor(x).astype(int)
def resample(w):
    u, i = np.unique(night[w], return_inverse=True); c = np.bincount(rng.integers(len(u), size=len(u)), minlength=len(u))[i]; k = c > 0; I = np.where(w)[0][k]; return I, np.sqrt(c[k])
CUT = 2459274.5 - 2457000 - X0; BL = {"Gaia": G, "ZTF to Feb 2021": ~G & (x < CUT), "ZTF from March 2021": ~G & (x >= CUT)}; R["blocks"] = {}
for n, w in BL.items():
    v, f, _ = best(Data(x[w], y[w], e[w], a[w], S[w]), False); o = []
    for _ in range(200): I, c = resample(w); o.append(best(Data(x[I], y[I], e[I]/c, a[I], S[I]), False, f, ng=0)[1])
    s = np.std(o); R["blocks"][n] = dict(year=round(year(x[w].mean()), 1), f=round(f, 6), f_err=round(s, 6), P=round(86400/f, 4), P_err=round(86400/f**2*s, 4)); print(f"{n:20s} mean {year(x[w].mean()):.1f}  f = {f:.6f} +- {s:.6f} a day   P = {86400/f:.4f} +- {86400/f**2*s:.4f} s")
b1, b2 = R["blocks"]["Gaia"], R["blocks"]["ZTF from March 2021"]; df = b2["f"] - b1["f"]; s = np.hypot(b1["f_err"], b2["f_err"]); R["late_minus_gaia_ms"] = [round(1000*(b2["P"] - b1["P"]), 1), round(1000*np.hypot(b1["P_err"], b2["P_err"]), 1)]; R["last_ztf_year"] = round(year(x[~G].max()), 2); print("last ZTF point %.2f; late ZTF minus Gaia: %.1f +- %.1f ms, %.1f sigma" % (R["last_ztf_year"], *R["late_minus_gaia_ms"], df/s)); print("as a change of speed: %.1f km/s; mean rate %.2f ms a year" % (-R["late_minus_gaia_ms"][0]/1000/b1["P"]*299792.458, R["late_minus_gaia_ms"][0]/(b2["year"] - b1["year"])))
# 2. one clock for Gaia and ZTF
A = Data(x, y, e, a, S); vc, fc, _ = best(A, False); v, f, fd = best(A); pd = lambda f, fd: -fd/f**2
print(f"Gaia + ZTF: steady clock gains {vc:.1f}, changing clock {v:.1f}: better by {v - vc:.1f}"); BO, BC = [], []
for _ in range(120): I, c = resample(ones > 0); q = Data(x[I], y[I], e[I]/c, a[I], S[I]); z = best(q, True, f, ng=0); BO.append((z[1], z[2], np.arctan2(*q.coef(z[1]*q.x + .5*z[2]*q.x**2)[0][::-1]))); z = best(q, False, fc, ng=0); BC.append((z[1], 0., np.arctan2(*q.coef(z[1]*q.x)[0][::-1])))
BO, BC = np.array(BO), np.array(BC); se = pd(f, BO[:, 1]).std(); ms = 1000*365.25*86400
R["gaia_ztf"] = dict(steady=round(vc, 1), changing=round(v, 1), better=round(v - vc, 1), Pdot=float("%.3g" % pd(f, fd)), Pdot_err=float("%.2g" % se), ms_per_year=round(pd(f, fd)*ms, 2), ms_err=round(se*ms, 2)); show(R["gaia_ztf"])
# own starting phase for each survey, so that an error of one survey's clock cannot matter
H = [Data(x[w], y[w], e[w], a[w], S[w]) for w in (G, ~G)]; g2 = lambda f, fd: sum(q.gain(f*q.x + .5*fd*q.x**2) for q in H)
u0 = max(g2(z, 0) for z in np.arange(59.1376, 59.13861, 1e-5)); u1 = max(g2(z, q) for z in np.arange(59.1376, 59.13871, 2e-5) for q in np.arange(-4e-7, 4.1e-7, 2e-8)); R["free_offset_between_surveys_better"] = round(u1 - u0, 1); print("each survey its own clock offset: changing better by %.1f" % (u1 - u0))
# made-up steady clocks on the same dates, with the star's own residuals dealt out again
def model(f, fd): p = 2*np.pi*((f*x + .5*fd*x*x) % 1); c, _ = A.coef(f*x + .5*fd*x*x); return a*(c[0]*np.cos(p) + c[1]*np.sin(p))
r0 = (y - model(f, fd))/e; mc = model(fc, 0); N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; t = []
for _ in range(N):
    n = np.empty(len(x))
    for s in sets: w = np.where(S == s)[0]; n[w] = r0[rng.permutation(w)]
    D = Data(x, mc + n*e, e, a, S); z0 = best(D, False, fc, ng=0)[0]; t.append(max(best(D, True, fc, ng=0)[0], z0) - z0)
R["made_up_steady_clocks"] = dict(n=N, median=round(float(np.median(t)), 1), largest=round(max(t), 1)); show("made-up steady clocks:", R["made_up_steady_clocks"], "star", round(v - vc, 1))
# 3. TESS against clocks made from Gaia and ZTF only
R["tess"] = {}; T = {}; ref = lambda f, fd: np.arctan2(*A.coef(f*x + .5*fd*x*x)[0][::-1]); wrap = lambda v: (v + np.pi) % (2*np.pi) - np.pi; k = 86400/f/2/np.pi; tot = {"changing": 0, "steady": 0}
for s in (34, 61, 88, 99):
    q = table(f"tess_s{s}.csv"); tx = np.array([float(r["bjd"]) for r in q]) - X0; ty = np.array([float(r["flux"]) for r in q]); T[s] = tx, ty; D = Data(tx, ty, np.ones(len(tx)), np.ones(len(tx)), np.zeros(len(tx))); m = tx.mean(); out = {}
    for n, (a_, b_), B in (("changing", (f, fd), BO), ("steady", (fc, 0.), BC)):
        c, C = D.coef(a_*tx + .5*b_*tx*tx); J = np.array([-c[1], c[0]])/(c @ c); own = np.sqrt(J @ C @ J); o = wrap(np.arctan2(c[1], c[0]) - ref(a_, b_)); mod = np.std(wrap(-2*np.pi*((B[:, 0] - a_)*m + .5*(B[:, 1] - b_)*m*m) + B[:, 2] - ref(a_, b_)))
        er = np.hypot(own, mod); tot[n] += (o/er)**2; out[n] = [round(o*k), round(er*k)]; out["signal_to_noise"] = round(np.sqrt(c @ c)/np.sqrt(np.trace(C)/2), 1)
    out["year"] = round(year(m), 2); R["tess"][s] = out; show("TESS sector", s, out)
R["tess_chi2_4_points"] = {n: round(q, 1) for n, q in tot.items()}; show("chi-square, 4 sectors:", R["tess_chi2_4_points"])
# 4. all three together; two close steady waves; orbits
AT = Data(np.concatenate([x] + [T[s][0] for s in T]), np.concatenate([y] + [T[s][1] for s in T]), np.concatenate([e] + [np.ones(len(T[s][0])) for s in T]), np.concatenate([a] + [np.full(len(T[s][0]), 4.5) for s in T]), np.concatenate([S] + [np.full(len(T[s][0]), f"T{s}") for s in T]))
v3c = best(AT, False)[0]; v3, f3, fd3 = best(AT); R["with_tess"] = dict(better=round(v3 - v3c, 1), Pdot=float("%.3g" % pd(f3, fd3)), ms_per_year=round(pd(f3, fd3)*ms, 2)); show("Gaia + ZTF + TESS:", R["with_tess"])
two = max((A.gain((F0 + i)*x, (F0 + j)*x), i, j) for i in np.arange(-6e-4, 6.1e-4, 2e-5) for j in np.arange(i + 2e-5, 6.1e-4, 2e-5)); i0, j0 = two[1:]; two = max((A.gain((F0 + i)*x, (F0 + j)*x), i, j) for i in i0 + np.arange(-2e-5, 2.1e-5, 4e-6) for j in j0 + np.arange(-2e-5, 2.1e-5, 4e-6) if j - i > 1e-5); R["two_steady_waves"] = dict(gain=round(two[0], 1), f=[round(F0 + two[1], 6), round(F0 + two[2], 6)], beat_years=round(1/(two[2] - two[1])/365.25, 1)); show("two close steady waves, Gaia + ZTF (two more free numbers than a changing clock):", R["two_steady_waves"], "changing clock", round(v, 1))
# orbit instead of a smooth change: circular, fixed length, delay = k1 cos + k2 sin
R["orbit_worse_than_change_by"] = {}
for yr in (6, 8, 10, 12, 14, 20, 30):
    w = 2*np.pi/(yr*365.25); q = min((minimize(lambda p: -AT.gain((F0 + p[0]*1e-3)*AT.x + (p[1]*np.cos(w*AT.x) + p[2]*np.sin(w*AT.x))), [(fc - F0)*1e3, h*np.cos(j), h*np.sin(j)], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-2, maxiter=3000)) for h in (.15, .5) for j in np.arange(0, 6.2, 1.05)), key=lambda z: z.fun)
    R["orbit_worse_than_change_by"][yr] = [round(v3 + q.fun, 1), round(np.hypot(*q.x[1:])*86400/f)]; print(f"circular orbit of {yr} years: worse than a smooth change by {v3 + q.fun:.1f}, delay up to {np.hypot(*q.x[1:])*86400/f:.0f} s", flush=True)
# 5. Pan-STARRS (g, r, i, z), carried back in time
q = [r for r in table("ps1.csv") if r["band"] in "griz"]; pb = np.array([r["band"] for r in q]); px = np.array([float(r["bjd"]) for r in q]) - X0; py = -np.array([float(r["mag"]) for r in q]); pe = np.hypot([float(r["err"]) for r in q], .011); k_ = np.ones(len(q), bool)
for b in "griz": w = pb == b; k_[w] = np.abs(py[w] - np.median(py[w])) < .12
pb, px, py, pe = pb[k_], px[k_], py[k_], pe[k_]; pa = np.array([dict(g=1, r=SIZE["r"][0]/SIZE["g"][0], i=SIZE["i"][0]/SIZE["g"][0], z=.5)[b] for b in pb]); PS = Data(px, py, pe, pa, pb)
curves = [(f, fd)] + [(z[0], z[1]) for z in BO]; seen = max(PS.gain(z*px + .5*w*px**2) for z, w in curves); PL = []
for _ in range(1000):
    z, w = curves[rng.integers(len(curves))]; D = Data(px, SIZE["g"][0]/1000*pa*np.cos(2*np.pi*(z*px + .5*w*px**2 + rng.uniform())) + rng.normal(size=len(px))*pe, pe, pa, pb); PL.append(max(D.gain(i*px + .5*j*px**2) for i, j in curves[::4]))
R["pan_starrs"] = dict(points=len(px), years=[round(year(px.min()), 1), round(year(px.max()), 1)], gain_on_curve=round(seen, 1), planted_median=round(float(np.median(PL)), 1), planted_1_percent=round(float(np.percentile(PL, 1)), 1), planted_as_low=int(np.sum(np.array(PL) <= seen)), planted=len(PL), steady_clock_gain=round(PS.gain(fc*px), 1)); show("Pan-STARRS:", R["pan_starrs"])
# 6. arrival times by season against the steady clock (for the figure), and their scatter about the curve
R["seasons"] = []; c2 = 0
def arrival(D, m, a_, b_, r_): c, C = D.coef(a_*D.x + .5*b_*D.x**2); J = np.array([-c[1], c[0]])/(c @ c); return wrap(np.arctan2(c[1], c[0]) - r_)*k, np.sqrt(J @ C @ J)*k
for n, w0 in (("Gaia", G), ("ZTF", ~G)):
    b = np.floor(np.vectorize(year)(x) - .6); b = np.minimum(b, 2017) if n == "Gaia" else np.maximum(b, 2018)
    for j in np.unique(b[w0]):
        w = w0 & (b == j)
        if w.sum() < 10: continue
        D = Data(x[w], y[w], e[w], a[w], S[w]); o, s = arrival(D, 0, f, fd, ref(f, fd)); m = np.average(x[w], weights=1/e[w]**2); cur = -((f - fc)*m + .5*fd*m*m)*86400/f + wrap(ref(f, fd) - ref(fc, 0))*k; c2 += (o/s)**2; R["seasons"].append([n, round(year(m), 2), round(o + cur), round(s), int(w.sum()), round(o)])
for s in T: m = T[s][0].mean(); cur = -((f - fc)*m + .5*fd*m*m)*86400/f + wrap(ref(f, fd) - ref(fc, 0))*k; o, s_ = arrival(Data(*T[s], np.ones(len(T[s][0])), np.ones(len(T[s][0])), np.zeros(len(T[s][0]))), 0, f, fd, ref(f, fd)); R["seasons"].append(["TESS", R["tess"][s]["year"], round(o + cur), round(s_), len(T[s][0]), round(o)])
g_ = np.linspace(year(x.min()) - .1, 2026.15, 200); X_ = (g_ - 2020)*365.25 + 2458849.5 - 2457000 - X0; cv = lambda a_, b_, r_: -((a_ - fc)*X_ + .5*b_*X_**2)*86400/f + wrap(r_ - ref(fc, 0))*k; B_ = np.array([cv(*z) for z in BO]); B_ = B_ - 1460.989*np.round((B_ - cv(f, fd, ref(f, fd)))/1460.989)
R["curve"] = dict(year=[round(q, 3) for q in g_], late_s=[round(q, 1) for q in cv(f, fd, ref(f, fd))], sd=[round(q, 1) for q in B_.std(0)]); n = sum(q[0] != "TESS" for q in R["seasons"]); R["season_scatter"] = dict(chi2=round(c2, 1), points=n); print("seasons (survey, year, seconds late against the steady clock, error, points, seconds late against the curve):"); [show("  ", q) for q in R["seasons"]]; show("Gaia and ZTF seasons about the curve: chi-square", R["season_scatter"])
json.dump(R, open("results.json", "w"), indent=1, default=float); print("saved results.json")
