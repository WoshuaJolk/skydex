"""Recompute the numbers added on 2026-12-28 from the attached tables (standard Python only).

Run from the repository root:  python3 findings/code/yz-cep-2015-infrared-brightening/recompute_update.py
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
med = st.median
def date(mjd):
    j = int(mjd) + 2400001; a = j + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4
    d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return f"{100 * b + d - 4800 + m // 10}-{m + 3 - 12 * (m // 10):02d}-{e - (153 * m + 2) // 5 + 1:02d}"
def yr(mjd): return 2000 + (mjd - 51544.5) / 365.25

# --- ASAS-SN Sky Patrol V3: YZ Cep minus six comparison stars on the same images ---
A = [(int(r["mjd_night"]), r["camera"], float(r["mag_relative_to_comparisons"])) for r in rd("asassn_nights.csv")]
V = [(n, m) for n, c, m in A if c == "bb"]                      # the only V-band camera
ON = 57289                                                      # 2015-09-24
base = med(m for n, m in V if n < ON)
sc = 1.4826 * med(abs(m - base) for n, m in V if n < ON)
print(f"ASAS-SN V before {date(ON)}: {sum(n < ON for n, m in V)} nights from {date(V[0][0])}, night-to-night scatter {sc:.3f} mag")
for n, m in V:
    if n in (57288, 57297, 57298, 57300, 57327, 57330, 57333): print(f"  {date(n)}: {m - base:+.3f} mag")
for y in (2016, 2017, 2018):
    x = [m - base for n, m in V if y <= yr(n) < y + 1]
    print(f"  {y}: median {med(x):+.3f} mag over {len(x)} nights, scatter {1.4826 * med(abs(v - med(x)) for v in x):.3f}")
G = [(n, m) for n, c, m in A if c == "br"]                      # one g-band camera covers 2018-2026
g18 = med(m for n, m in G if yr(n) < 2019)
for y in (2018, 2020, 2022, 2024, 2025, 2026):
    x = [m for n, m in G if y <= yr(n) < y + 1]
    print(f"  g (camera br) {y}: {med(x) - g18:+.3f} mag relative to 2018, scatter {1.4826 * med(abs(v - med(x)) for v in x):.3f}, {len(x)} nights")

# --- INTEGRAL OMC V band, one instrument 2003-2024 ---
O = [(int(r["mjd_night"]), float(r["v_mag"])) for r in rd("omc_nights.csv")]
ob = med(m for n, m in O if n < ON)
print(f"OMC before {date(ON)}: {sum(n < ON for n, m in O)} nights from {date(O[0][0])}")
ys = sorted(set(int(yr(n)) for n, m in O))
pre = [med(m for n, m in O if int(yr(n)) == y) - ob for y in ys if y < 2015 and sum(int(yr(n)) == y for n, m in O) >= 2]
print(f"  yearly medians 2003-2014: {min(pre):+.3f} to {max(pre):+.3f} mag; faintest single night before the onset {max(m for n, m in O if n < ON) - ob:+.3f}")
for n, m in O:
    if 57320 < n < 57340: print(f"  {date(n)}: {m - ob:+.3f} mag")
for y in (2021, 2022, 2023, 2024):
    x = [m - ob for n, m in O if int(yr(n)) == y]
    print(f"  {y}: {med(x):+.3f} mag ({len(x)} nights)")

# --- Spitzer before the event, and the two-star NEOWISE fit ---
S = {(r["source"], r["band"]): r for r in rd("spitzer.csv")}
K, K0 = 9.747, 0.02 + 0.021                                     # 2MASS Ks; bare G0 V colour Ks-[4.5] plus reddening for A_V = 0.32
m45 = float(S[("YZ Cep", "IRAC 4.5")]["mag"]); e45 = float(S[("YZ Cep", "IRAC 4.5")]["mag_err"])
ex = 10 ** (0.4 * (K - m45 - K0)) - 1
print(f"Spitzer [4.5] {m45:.3f}: excess over the photosphere {100 * ex:.0f} % (+-{100 * 0.921 * (1 + ex) * math.hypot(math.hypot(e45, 0.023), 0.03):.0f})")
print(f"  neighbour / YZ Cep flux: 3.6 um {float(S[('neighbour 9.3 arcsec', 'IRAC 3.6')]['flux_mjy']) / float(S[('YZ Cep', 'IRAC 3.6')]['flux_mjy']):.2f}, 4.5 um {float(S[('neighbour 9.3 arcsec', 'IRAC 4.5')]['flux_mjy']) / float(S[('YZ Cep', 'IRAC 4.5')]['flux_mjy']):.2f}")
T = rd("neowise_two_star.csv")
f = lambda r, k: float(r[k])
first = [r for r in T if 57300 < f(r, "mjd") < 57800]
print(f"two-star fit, first year after the jump: W1 {100 * (med(f(r, 'w1_over_pre2015') for r in first) - 1):+.0f} %, W2 {100 * (med(f(r, 'w2_over_pre2015') for r in first) - 1):+.0f} %")
q = [r for r in T if f(r, "mjd") < 57300]; nb = lambda R, k: med(f(r, k) for r in R)
print(f"  neighbour, first year over before: W1 {100 * (nb(first, 'neighbour_w1_over_median') / nb(q, 'neighbour_w1_over_median') - 1):+.1f} %, W2 {100 * (nb(first, 'neighbour_w2_over_median') / nb(q, 'neighbour_w2_over_median') - 1):+.1f} %")
print(f"  last visit ({date(f(T[-1], 'mjd'))}): W1 {100 * (f(T[-1], 'w1_over_pre2015') - 1):+.0f} %, W2 {100 * (f(T[-1], 'w2_over_pre2015') - 1):+.0f} %")

# --- The two Gaia DR4 sources ---
P = {r["source_id"]: r for r in rd("gaia_dr4_pair.csv")}
a, b = P["2198490988845341184"], P["2198490993152995456"]
dx = (f(b, "ra_deg") - f(a, "ra_deg")) * 3600 * math.cos(math.radians(f(a, "dec_deg"))); dy = (f(b, "dec_deg") - f(a, "dec_deg")) * 3600
print(f"second Gaia DR4 source: {math.hypot(dx, dy):.3f} arcsec at position angle {math.degrees(math.atan2(dx, dy)) % 360:.0f} deg, G {f(b, 'g_mag'):.2f} against {f(a, 'g_mag'):.2f}")
ep = math.hypot(f(a, "parallax_error_mas"), f(b, "parallax_error_mas") * f(b, "ruwe"))
print(f"  parallax {f(b, 'parallax_mas'):.3f} +- {f(b, 'parallax_error_mas'):.3f} (RUWE {f(b, 'ruwe'):.2f}) against {f(a, 'parallax_mas'):.3f} +- {f(a, 'parallax_error_mas'):.3f}: difference {f(a, 'parallax_mas') - f(b, 'parallax_mas'):.3f} +- {ep:.3f} with the fainter source's error scaled by its RUWE")
dpm = math.hypot(f(a, "pmra_masyr") - f(b, "pmra_masyr"), f(a, "pmdec_masyr") - f(b, "pmdec_masyr"))
print(f"  proper-motion difference {dpm:.2f} mas/yr = {dpm * 4.74 / f(a, 'parallax_mas'):.2f} km/s; projected separation {math.hypot(dx, dy) * 1000 / f(a, 'parallax_mas'):.0f} au")
for sid, lab in (("2198490988845341184", "YZ Cep"), ("2198490993152995456", "second source")):
    R = [(f(r, "mjd"), f(r, "radial_velocity_kms"), f(r, "error_kms")) for r in rd("gaia_dr4_rv.csv") if r["source_id"] == sid and r["valid"] == "1"]
    R = sorted(set(R))
    w = [1 / e**2 for _, _, e in R]; m = sum(v * x for (_, v, _), x in zip(R, w)) / sum(w)
    print(f"  {lab}: {len(R)} valid epoch velocities {date(R[0][0])} to {date(R[-1][0])}, weighted mean {m:+.1f} +- {sum(w) ** -0.5:.1f} km/s" + (f", rms {st.pstdev(v for _, v, _ in R):.1f}, chi2 {sum(((v - m) / e) ** 2 for _, v, e in R):.1f} for {len(R) - 1} dof" if len(R) > 2 else ""))

# --- Photocentre shift from centroid.csv, split along the direction to the 9.3 arcsec neighbour ---
C = rd("centroid.csv")
nx = (334.506751 - f(a, "ra_deg")) * 3600 * math.cos(math.radians(f(a, "dec_deg"))); ny = (57.285788 - f(a, "dec_deg")) * 3600
d = math.hypot(nx, ny); ux, uy = nx / d, ny / d
print(f"neighbour (Spitzer position): {d:.2f} arcsec at position angle {math.degrees(math.atan2(nx, ny)) % 360:.0f} deg")
for name, R in (("2015.99-2017.96", [r for r in C if 57300 < f(r, "mjd") < 58200]), ("2018.5-2024.5", [r for r in C if f(r, "mjd") >= 58200])):
    q0 = [r for r in C if f(r, "mjd") < 57300]
    sx = st.mean(f(r, "target_dra_arcsec") for r in R) - st.mean(f(r, "target_dra_arcsec") for r in q0)
    sy = st.mean(f(r, "target_ddec_arcsec") for r in R) - st.mean(f(r, "target_ddec_arcsec") for r in q0)
    east_across = sx * -uy + sy * ux                               # component at right angles to that line, positive toward the east side
    print(f"  shift {name}: {sx:+.3f} E, {sy:+.3f} N = {-(sx * ux + sy * uy):.3f} arcsec away from the neighbour and {-east_across:.3f} arcsec toward the west across that line")
