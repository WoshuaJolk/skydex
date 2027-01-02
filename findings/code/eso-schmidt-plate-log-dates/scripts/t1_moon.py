"""T1: for which shift of the calendar day is the Moon least often up during deep exposures?"""
import sys
from common import *
from scipy.stats import binomtest


def moon_up(P, k, s):
    mid = P["mjd"][k] + P["day"][k] / 2 + s; _, _, ra, de, lit, dist = sun_moon(mid); return (altitude(ra, de, mid, P["inst"], dist) > 0) & (lit >= .10)


def table(U, shifts):
    c = U.sum(1); b = int(np.argmin(c)); p = {}
    for j, s in enumerate(shifts):
        if j != b: x = int((U[j] & ~U[b]).sum()); y = int((U[b] & ~U[j]).sum()); p[int(s)] = float(binomtest(y, x + y, .5, alternative="less").pvalue) if x + y else 1.
    return dict(n=int(U.shape[1]), moonlit={int(s): int(v) for s, v in zip(shifts, c)}, best=int(shifts[b]), p_against=p, passed=bool(p and max(p.values()) < 1e-3))


R = {}; rng = np.random.default_rng(20270102)
for inst in ("ESO100", "SID124"):
    P = plates(inst); ok = np.isfinite(P["mjd"]) & (P["exp"] >= 3000) & (P["method"] == "direct photograph") & ~np.isin(P["waveband"], ["I", "H"])
    groups = {"ESO listed 0-12h": ok & (P["hour"] < 12), "ESO listed 12-24h": ok & (P["hour"] >= 12)} if inst == "ESO100" else {"UK Schmidt": ok}
    for g, m in groups.items():
        k = np.where(m)[0]; U = np.array([moon_up(P, k, s) for s in SHIFTS]); R[g] = table(U, SHIFTS); yr = P["epoch"][k].astype(int)
        R[g]["by_year"] = {int(y): dict(n=int((yr == y).sum()), moonlit=[int(v) for v in U[:, yr == y].sum(1)]) for y in np.unique(yr)}
        if g != "ESO listed 12-24h":
            R[g]["scrambled"] = []
            for _ in range(15):
                o = rng.integers(4, 12, len(k)) * rng.choice([-1, 1], len(k)); V = np.array([moon_up(P, k, o + s) for s in SHIFTS]); q = table(V, SHIFTS); R[g]["scrambled"].append(dict(moonlit=list(q["moonlit"].values()), best=q["best"], passed=q["passed"]))
        print(g, R[g]["n"], R[g]["moonlit"], "best", R[g]["best"], "max p %.1e" % max(R[g]["p_against"].values()), "PASS" if R[g]["passed"] else "no", flush=True)
        if "scrambled" in R[g]: print("   scrambled: passes", sum(x["passed"] for x in R[g]["scrambled"]), "of 15; lowest count", min(min(x["moonlit"]) for x in R[g]["scrambled"]))
        print("   best shift by year (ties shown):", {y: [int(s) for s, v in zip(SHIFTS, d["moonlit"]) if v == min(d["moonlit"])] for y, d in R[g]["by_year"].items() if d["n"] >= 30})
save("t1_moon.json", R)
