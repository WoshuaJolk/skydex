"""Prints the numbers of the page from the tables in this folder (one to two minutes): python check.py"""
from lensfit import *
import datetime as dt
day = lambda d: (dt.date(2010, 1, 1) + dt.timedelta(days=float(d))).isoformat()

def chain(model, p, kind, n, use, steps=24000, seed=3):
    """plain Metropolis walk around a best fit; the step sizes come from the slope of the fit"""
    lo, hi, _ = (np.array(b[:n], float) for b in BOX[kind]); rg = np.random.default_rng(seed); f = lambda x: resid(model(x), use)
    J = np.array([(f(p + d) - f(p - d)) / 2e-4 for d in np.eye(n) * 1e-4]).T; L = np.linalg.cholesky(np.linalg.inv(J.T @ J + 1e-9 * np.eye(n))) * 2.2 / np.sqrt(n)
    c = (f(p) ** 2).sum(); out = []
    for i in range(steps):
        q = p + L @ rg.standard_normal(n)
        if (q > lo).all() and (q < hi).all():
            d = (f(q) ** 2).sum()
            if np.log(rg.random()) < (c - d) / 2: p, c = q, d
        if i > steps // 5 and i % 20 == 0: out.append(p)
    return np.array(out)

def main():
    print(f"Gaia: {N} passages, {day(T[0])} to {day(T[-1])}")
    a, ca = fit(lens, "lens", 5, use=False); b, cb = fit(lens, "lens", 3, use=False); S = lens(a); q0, h = fluxes(S[:N]); share = h / q0
    print(f"Gaia alone, one lens with the Earth's motion: chi2 {ca:.1f} ({N} passages, 7 free numbers); without it {cb:.1f} (5 numbers)")
    g = np.arange(2200., 3000., .5); C = lens(a, *sun(g), g); mag = lambda s: QUIET - 2.5 * np.log10(q0 + h * s); k = C.argmax(); j = [i for i in range(1, len(C) - 1) if C[i - 1] < C[i] >= C[i + 1] and i != k][0]
    print(f"quiet G {mag(0):.3f}, peak G {mag(C[k]):.3f} on {day(g[k])}: {mag(0) - mag(C[k]):.2f} mag; low first maximum G {mag(C[j]):.2f} on {day(g[j])}")
    P = chain(lens, a, "lens", 5, False); O = []
    for p in P:
        s = lens(p); x, y = fluxes(s[:N]); O.append(decam(s[N:], y / x, R0 + RS * np.random.default_rng(len(O)).standard_normal(3)))
    O = np.array(O); print("DECam changes predicted from Gaia alone (z 15 Aug 2016; r, g 22 Sep 2017):", " ".join(f"{m:+.3f}+-{s:.3f}" for m, s in zip(np.median(O, 0), O.std(0))), "| measured", DV, "+-", DE)
    n1, n2 = (T > 2360) & (T < 2376), (T > 2460) & (T < 2485); m = lambda n: (np.average(F[n], weights=E[n] ** -2) / q0 - 1, (E[n] ** -2).sum() ** -.5, np.average(T[n], weights=E[n] ** -2))
    (y1, e1, t1), (y2, e2, t2) = m(n1), m(n2); w = (TD[0] - t1) / (t2 - t1); y = y1 * (1 - w) + y2 * w; e = np.hypot(e1 * (1 - w), e2 * w)
    for r, s in ((RATIO["z"]), (.70, .02)):
        z, ez = -2.5 * np.log10(1 + r * y), 1.0857 * np.hypot(r * e, s * y); print(f"straight line between Gaia's visits of {day(t1)} and {day(t2)}, colour factor {r}: z {z:+.3f} +- {ez:.3f}; DECam is brighter by {(z - DV[0]) / np.hypot(ez, DE[0]):.1f} sigma")
    print("chi2 for Gaia and DECam together, in brackets for Gaia alone; free numbers:")
    for lab, mod, kind, n in (("one lens, Earth's motion", lens, "lens", 5), ("one lens, no Earth", lens, "lens", 3), ("two lensed stars, one lens", two, "two", 6), ("two lensed stars, separate lenses", two, "two", 7), ("two-body lens", pair, "pair", 6)):
        kw = dict(tries=3000 if kind == "pair" else 12000, top=25 if kind == "pair" else 60); p, c = fit(mod, kind, n, True, **kw); alone = fit(mod, kind, n, False, **kw)[1]; x, y = fluxes(mod(p)[:N])
        print(f"   {lab:34s} {c:6.1f} ({alone:.1f})  {n + 2} numbers, tE {np.exp(p[2]):.0f} d, share of G light {y / x:.2f}" + (f", size of the Earth's motion {np.hypot(p[3], p[4]):.2f}" if n == 5 else ""))
    col = []
    for band, k in (("bp", 2.3), ("rp", 2.1)):     # light in BP and RP against light in G; errors widened to the scatter
        v, s = num(G, band), num(G, "e" + band); ok = np.isfinite(v); q = np.median(v[ok & (abs(T - 2641) > 500)]); v = 10 ** (-.4 * (v[ok] - q)); s = k * v * s[ok] / 1.0857; X = np.c_[np.ones(ok.sum()), F[ok] - 1]; u = np.ones(len(v), bool)
        for _ in range(6): c = np.linalg.lstsq(X[u] / s[u][:, None], v[u] / s[u], rcond=None)[0]; r = (v - X @ c) / s; u = abs(r) < 4
        err = np.linalg.inv((X[u] / s[u][:, None]).T @ (X[u] / s[u][:, None]))[1, 1] ** .5; col.append(q - 2.5 * np.log10([c[1], c[0]])); t = T[ok]; off = []
        for m in ((t > 2300) & (t < 2600) & u, (t > 2660) & (t < 2800) & u): off.append(f"{np.average((v - X @ c)[m], weights=s[m] ** -2):+.3f}+-{(s[m] ** -2).sum() ** -.5:.3f}")
        print(f"{band}: rises {c[1] / c[0]:.2f} +- {err:.2f} times as much as G; off that line before / after the peak {off[0]} / {off[1]}; {(~u).sum()} of {len(u)} left out")
    print("colour BP-RP of the light that changed %.2f, of the quiet light %.2f" % tuple(col[0] - col[1]))
    Z = rows("ztf.csv")
    for bn in ("zg", "zr"):
        R = [r for r in Z if r["band"] == bn and r["field"] == "595"]; t, m = num(R, "mjd"), num(R, "mag"); i = ((t - 58200) // 60).astype(int); M = np.array([np.median(m[i == j]) for j in np.unique(i) if (i == j).sum() >= 8]); w = [(i == j).sum() for j in np.unique(i) if (i == j).sum() >= 8]; c = np.average(M, weights=w)
        print(f"ZTF {bn[1]}: {len(t)} measurements, MJD {t.min():.0f} to {t.max():.0f}, {len(M)} sixty-day medians within {(M - c).min():+.3f} and {(M - c).max():+.3f} mag of their mean")
if __name__ == "__main__": main()
