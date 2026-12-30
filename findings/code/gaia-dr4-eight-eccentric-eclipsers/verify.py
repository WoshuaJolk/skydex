"""Recomputes, from the attached files alone, what they can support for the eight stars. Needs Python 3 and numpy.
    python3 findings/code/gaia-dr4-eight-eccentric-eclipsers/verify.py          (about 15 seconds)

1  the visits inside each predicted eclipse, and how often a random shift of the ephemeris does as well (ASAS-SN)
2  the same visits in ATLAS
3  depth and spacing of the TESS eclipses
4  eccentricity from Gaia's velocities and the eclipse times alone, without Gaia's positions
5  the next eclipses
Not recomputed here: the eccentricities in catalog.csv, which also use Gaia DR4's epoch positions (ESA archive, product
EPOCH_ASTROMETRY) and, for three stars and BD-21 1389, the per-transit spectra; and the controls in controls.csv."""
import csv, datetime, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(HERE, name + ".csv"), newline="") as f: return list(csv.DictReader(f))
def col(rows, name): return np.array([float(r[name]) for r in rows])
def utc(bjd): return (datetime.datetime(2000, 1, 1, 12) + datetime.timedelta(days=bjd - 2451545.0, seconds=-69.184)).strftime("%Y-%m-%d %H:%M")
CAT = read("catalog"); rng = np.random.default_rng(1)

print("Catalogue:", len(CAT), "stars; e from", min(col(CAT, "eccentricity")), "to", max(col(CAT, "eccentricity")), "; 10 % points above 0.80:", int((col(CAT, "e_10_percent") > 0.80).sum()),
      "; periods", min(col(CAT, "period_d")), "to", max(col(CAT, "period_d")), "d")

print("\n1  ASAS-SN visits inside the eclipses (fading in mag; sigma from the star's own scatter)")
V = read("asassn_visits")
for c in CAT:
    r = [v for v in V if v["star"] == c["star"]]
    if not r: continue
    P, T, h = (float(c[k]) for k in ("period_d", "mid_eclipse_bjd_tdb", "half_eclipse_d")); t, m, e = (col(r, k) for k in ("bjd_tdb", "fading_mag", "error_mag")); b = np.array([v["band"] for v in r])
    off = lambda s: (t - T - s * P + P / 2) % P - P / 2
    z = np.empty(len(t))
    for x in set(b): q = b == x; z[q] = m[q] / np.hypot(1.4826 * np.median(abs(m[q] - np.median(m[q]))), e[q])
    inside = abs(off(0)) <= h; S = z[inside].sum() / inside.sum() ** 0.5
    print(f"  {c['star']}: {len(t)} visits, {inside.sum()} inside")
    for i in np.where(inside)[0]: print(f"      BJD {t[i]:.3f}  {utc(t[i])} UTC  {b[i]}  {m[i]:+.3f}  {z[i]:+.1f} sigma  {off(0)[i]:+.2f} d from the centre")
    n = k = 0
    for s in rng.uniform(1.5 * h / P, 1 - 1.5 * h / P, 20000):
        w = abs(off(s)) <= h
        if w.any(): n += 1; k += z[w].sum() / w.sum() ** 0.5 >= S
    out = ~inside & (abs(off(0)) > 3 * h)
    print(f"      joint {S:.1f} sigma; {k} of {n} random shifts do as well; {(z[out] >= 4).sum()} of {out.sum()} visits far from the eclipse are fainter by 4 sigma")

print("\n2  ATLAS visits inside the eclipses")
for c in CAT:
    r = [v for v in read("atlas_visits") if v["star"] == c["star"] and v["role"] == "in"]
    for v in r: print(f"  {c['star']}: {utc(float(v['bjd_tdb']))} UTC  {v['telescope']} {v['band']}  {float(v['fading_mag']):+.3f} +- {float(v['error_mag']):.3f}")

print("\n3  TESS eclipses")
Q = read("tess_eclipses")
for c in CAT:
    for kind in ("primary", "secondary"):
        r = [v for v in Q if v["star"] == c["star"] and v["eclipse"] == kind]
        if not r: continue
        sec = np.array([int(v["sector"]) for v in r]); t, d, m = (col(r, k) for k in ("bjd_tdb", "days_from_mid_eclipse", "tess_mag")); w = 0.03 if kind == "primary" else 0.12; T = {}
        for s in sorted(set(sec)):
            q = sec == s
            if (q & (abs(d) < w)).sum() < 3: continue                             # this sector misses the middle of the eclipse
            base = np.median(m[q & (abs(d) > (0.15 if kind == "primary" else 0.5))]); f = np.where(abs(d) < (0.12 if kind == "primary" else 0.5), m - base, 0); T[s] = (f[q] * t[q]).sum() / f[q].sum()
            print(f"  {c['star']} {kind}, sector {s}: depth {np.median(m[q & (abs(d) < w)]) - base:.3f} mag, centre BJD {T[s]:.3f} ({utc(T[s])} UTC)")
        if kind == "primary": k = np.array(list(T.values())); n = np.round((k - k[0]) / float(c["period_d"])); print(f"      period from these centres {np.polyfit(n, k, 1)[0]:.4f} d")

print("\n3b SuperWASP and NEOWISE (frame_quality 0 marks a frame that NEOWISE itself rejects)")
B = read("superwasp_neowise"); half = {c["star"]: float(c["half_eclipse_d"]) for c in CAT}
for star in sorted({v["star"] for v in B}):
    r = [v for v in B if v["star"] == star]; t, d, m = (col(r, k) for k in ("bjd_tdb", "days_from_mid_eclipse", "fading_mag")); good = np.array([v["frame_quality"] != "0" for v in r]); inside = abs(d) < half[star]
    for mid in sorted({round(x, 2) for x in (t - d)[inside]}):
        q = inside & good & (abs(t - d - mid) < 1); print(f"  {star}, {r[0]['survey']}, eclipse of {utc(mid)} UTC: {q.sum()} points inside, median fading {np.median(m[q]):+.3f} mag, largest {m[q].max():+.3f}")
    far = ~inside & good; print(f"      outside the eclipse: {far.sum()} points, median {np.median(m[far]):+.3f}, scatter {1.4826 * np.median(abs(m[far] - np.median(m[far]))):.3f}, largest {m[far].max():+.3f}")
    if (~good & ~inside).any(): i = np.argmax(np.where(~good & ~inside, m, -9)); print(f"      faintest frame rejected by the survey, outside the eclipse: {m[i]:+.3f} mag at {d[i]:+.2f} d ({utc(t[i])} UTC)")

print("\n4  Eccentricity from Gaia's velocities and the eclipse times alone (90 % range; the errors are enlarged where the fit asks for it)")
G = read("gaia_velocities"); EE = np.r_[np.arange(0, 0.6, 0.05), np.arange(0.6, 0.9851, 0.005)]; W0 = np.radians(np.arange(0, 360, 2.0))
def kepler(M, e):
    x = M + e * np.sin(M)
    for _ in range(80): x = x - 0.9 * (x - e * np.sin(x) - M) / (1 - e * np.cos(x))
    return x
for c in CAT:
    r = [v for v in G if v["star"] == c["star"] and v["valid"] == "True"]; P, T = float(c["period_d"]), float(c["mid_eclipse_bjd_tdb"]); t, v, s = (col(r, k) for k in ("jd_tcb", "rv_kms", "rv_error_kms")); w = s ** -2; w /= w.sum(); chi = []
    for e in EE:
        best = np.inf
        for u in (np.pi / 2, 3 * np.pi / 2):                                     # the companion in front, or the star in front, at the eclipse
            f0 = u - W0; E0 = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(f0 / 2), np.sqrt(1 + e) * np.cos(f0 / 2)); X = kepler((2 * np.pi * (t[:, None] - T) / P + E0 - e * np.sin(E0)) % (2 * np.pi), e)
            y = np.cos(2 * np.arctan2(np.sqrt(1 + e) * np.sin(X / 2), np.sqrt(1 - e) * np.cos(X / 2)) + W0) + e * np.cos(W0); y0 = y - (w[:, None] * y).sum(0); v0 = v - (w * v).sum()
            K = np.maximum((w[:, None] * y0 * v0[:, None]).sum(0) / (w[:, None] * y0 ** 2).sum(0), 0); best = min(best, (((v0[:, None] - K * y0) / s[:, None]) ** 2).sum(0).min())
        chi.append(best)
    chi = np.array(chi); g = max(1.0, chi.min() / (len(t) - 4)); ok = EE[(chi - chi.min()) / g <= 2.71]; low = (chi[EE <= 0.8001].min() - chi.min()) / g
    print(f"  {c['star']}: {len(t)} velocities, e {EE[chi.argmin()]:.3f} ({ok.min():.3f} to {ok.max():.3f}); the best orbit with e of 0.80 or less is worse by {low:.1f} in chi-square, a circular one by {(chi[0] - chi.min()) / g:.0f}")

print("\n5  Next eclipses after 2026-12-31 (UTC, at the Solar System barycentre)")
for c in CAT:
    P, T = float(c["period_d"]), float(c["mid_eclipse_bjd_tdb"]); n = int(np.ceil((2461406.5 - T) / P)); print(f"  {c['star']}: {utc(T + n * P)}   (catalogue: {c['next_eclipse_utc']}, +- {c['next_eclipse_error_d']} d)")
