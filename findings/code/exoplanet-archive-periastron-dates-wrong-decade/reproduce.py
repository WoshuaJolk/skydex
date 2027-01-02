"""Which common shift of the listed periastron dates fits the published velocities? Needs numpy. About 2 minutes.
Periods, eccentricities and omegas stay as listed; only amplitudes (must be positive), a zero point and a linear trend are fitted."""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); read = lambda f: list(csv.DictReader(open(os.path.join(here, f), encoding="utf8")))
D = {r["planet"]: r for r in read("dates.csv")}
def curve(t, P, T0, e, w):
    """velocity shape for each start date in T0 (rows) at the times t (columns)"""
    M = (2 * np.pi * (t[None] - T0[:, None]) / P + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(25): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    c = np.cos(E); d = 1 - e * c; return (c - e) / d * np.cos(w) - np.sqrt(1 - e * e) * np.sin(E) / d * np.sin(w) + e * np.cos(w)
def unexplained(t, v, s, planets, shifts, base):
    """weighted share of the velocity scatter left after the fit, one value per shift"""
    q = np.linalg.qr(base / s[:, None])[0]; y = v / s; y = y - q @ (q.T @ y); C = []
    for p in planets:
        c = curve(t, float(p["period_days"]), float(p["listed_jd"]) + shifts, float(p["eccentricity"] or 0), np.radians(float(p["omega_deg"] or 90))) / s; C.append(c - (c @ q) @ q.T)
    C = np.stack(C, 2); b = np.einsum("mni,n->mi", C, y); x = np.linalg.solve(np.einsum("mni,mnj->mij", C, C), b[..., None])[..., 0]
    return np.where((x > 0).all(1), 1 - np.einsum("mi,mi->m", b, x) / (y @ y), 1.0)
S = np.arange(-20000, 10001.0); R = read("velocities_ment2018.csv"); hosts = sorted({r["host"] for r in R}); U = {}
for h in hosts:
    t, v, s = np.array([[float(r[k]) for k in ("jd", "rv_m_s", "error_m_s")] for r in R if r["host"] == h]).T
    planets = [p for n, p in D.items() if n.rsplit(" ", 1)[0] == h and p["source"].startswith("Ment")]; U[h] = unexplained(t, v, np.hypot(s, 3), planets, S, np.stack([np.ones_like(t), t - t.mean()], 1))
typ = np.exp(np.mean([np.log(u) for u in U.values()], 0)); at = lambda x: int(np.where(S == x)[0][0]); far = abs(S + 10000) > 50
print(f"Ment et al. 2018: {len(hosts)} stars, {sum(p['source'].startswith('Ment') for p in D.values())} planets, {len(R)} velocities, {len(S)} shifts tried")
print(f"best common shift {S[typ.argmin()]:.0f} d; typical share of scatter unexplained: {typ.min():.3f} there, {typ[at(0)]:.3f} as listed, {typ[far].min():.3f} at the best shift more than 50 d away")
print("stars better at -10000 than as listed:", sum(u[at(-10000)] < u[at(0)] for u in U.values()), "| not better:", [h for h, u in U.items() if u[at(-10000)] >= u[at(0)]])
drop = [S[np.exp(np.mean([np.log(u) for k, u in U.items() if k != h], 0)).argmin()] for h in hosts]; print("best shift leaving out any one star:", sorted(set(drop)))
rng = np.random.default_rng(1); half = []
for _ in range(200):
    k = rng.permutation(hosts)[: len(hosts) // 2]; half.append(S[np.mean([np.log(U[h]) for h in k], 0).argmin()])
print("best shift from 200 random halves of the stars: -10000 in", sum(x == -10000 for x in half), "cases; range", min(half), max(half))
w = csv.writer(open(os.path.join(here, "chart.csv"), "w", newline=""), lineterminator="\n"); w.writerow(["shift", "unexplained"])
for a in np.arange(-20000, 10000, 100): i = (S > a - 50) & (S <= a + 50); w.writerow([int(a), round(100 * float(typ[i].min()), 1)])
J = read("velocities_jones2016.csv")
for n in ("HIP 8541 b", "HD 181342 b", "HIP 74890 b"):
    r = [x for x in J if x["planet"] == n]; t, v, s = np.array([[float(x[k]) for k in ("jd", "rv_m_s", "error_m_s")] for x in r]).T; ins = sorted({x["instrument"] for x in r})
    base = np.array([[x["instrument"] == i for i in ins] for x in r], float); base = np.column_stack([base, t - t.mean()]) if n == "HIP 74890 b" else base
    u = unexplained(t, v, np.hypot(s, 5), [D[n]], np.array([-5000.0, 0.0]), base); print(f"Jones et al. 2016, {n}: {len(t)} velocities, unexplained {u[0]:.2f} at -5000 d, {u[1]:.2f} as listed")
r = read("velocities_gj649.csv"); t, v, s = np.array([[float(x[k]) for k in ("jd", "rv_m_s", "error_m_s")] for x in r]).T
u = unexplained(t, v, np.hypot(s, 3), [D["GJ 649 b"]], np.array([40000.0, 0.0]), np.ones((len(t), 1))); print(f"Johnson et al. 2010, GJ 649 b: {len(t)} velocities, unexplained {u[0]:.2f} at +40000 d, {u[1]:.2f} as listed")
c = [p for p in D.values() if p["used_in_composite_table"] == "1"]; e = [p for p in c if float(p["eccentricity"] or 0) >= .1 and p["status"] == "confirmed"]; o = [float(p["orbit_fraction_off"]) for p in e]
print(f"composite table: {sum(p['status']=='confirmed' for p in c)} confirmed + {sum(p['status']!='confirmed' for p in c)} likely; of the {len(e)} confirmed with e >= 0.1 in the source paper, {sum(x > .1 for x in o)} are off by more than 0.1 orbit, {sum(x > .25 for x in o)} by more than 0.25")
