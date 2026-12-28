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

# ===================== added with the second correction of 2026-12-28 =====================
print("\n--- second correction ---")
pre_n = [(n, m - base) for n, m in V if n < ON]
print(f"ASAS-SN V pre-onset nights: all but the last between {min(d for n, d in pre_n[:-1]):+.3f} and {max(d for n, d in pre_n[:-1]):+.3f}; last three: " + ", ".join(f"{date(n)} {d:+.3f}" for n, d in pre_n[-3:]))
GA = [(float(g["mjd"]), float(g["g_mag"])) for g in rd("gaia_dr4_epochs.csv")]
gb = med(m for t, m in GA if t < 57295)
print("Gaia G around the onset: " + ", ".join(f"{date(t)} {m - gb:+.3f}" for t, m in GA if 57280 < t < 57320))
nights = [n for n, m in O]
gaps = sorted(((b - a, a, b) for a, b in zip(nights, nights[1:])), reverse=True)[:2]
print("OMC longest gaps: " + "; ".join(f"{date(a)} to {date(b)}" for _, a, b in gaps))
osc = 1.4826 * med(abs(m - ob) for n, m in O if n < ON)
print(f"OMC pre-onset night scatter {osc:.3f}; nights more than 3 sigma faint before the onset: " + ", ".join(f"{date(n)} {m - ob:+.3f}" for n, m in O if n < ON and m - ob > 3 * osc))
for y in (2021, 2022, 2023, 2024):
    x = [(n, m - ob) for n, m in O if int(yr(n)) == y]
    print(f"  OMC {y}: {len(x)} nights {date(x[0][0])} to {date(x[-1][0])}, faintest {max(d for _, d in x):+.3f}")
v18 = med(m - base for n, m in V if yr(n) >= 2018)
for y in (2023, 2024, 2025, 2026):
    x = [m - g18 + v18 for n, m in G if y <= yr(n) < y + 1]
    print(f"  ASAS-SN g tied to V, {y}: median {med(x):+.3f} mag against the pre-onset level; nights more than 0.1 mag below the yearly median: {sum(v - med(x) > 0.1 for v in x)}")
print(f"  V and g nights in common between the two cameras: {len(set(n for n, m in V) & set(n for n, m in G))}")

# dip depth: constant extra light that reconciles the two reductions
for c in (0.07, 0.09, 0.11):
    dil = lambda d: -2.5 * math.log10((10 ** (-0.4 * d) + c) / (1 + c))
    print(f"extra constant light {c:.2f}: 4 Nov 1.713 -> {dil(1.713):.2f}, 7 Nov 0.757 -> {dil(0.757):.2f}  (Liu 2026: 1.42 and 0.71 against all earlier points)")
AP = rd("asassn_apass_check.csv")
dv = [f(r, "asassn_v3_v_median") - f(r, "apass_v") for r in AP if not r["note"]]
print(f"ASAS-SN V3 minus APASS V for {len(dv)} field stars of V {min(f(r, 'apass_v') for r in AP if not r['note']):.1f}-{max(f(r, 'apass_v') for r in AP if not r['note']):.1f}: {min(dv):+.3f} to {max(dv):+.3f}")
NV = rd("asassn_nov2015_all_rows.csv")
nb_ = med(f(r, "v_mag") for r in NV if f(r, "mjd") < ON)
byn = {}
for r in NV:
    if 57326 < f(r, "mjd") < 57346: byn.setdefault(int(f(r, "mjd")), []).append(r)
print("ASAS-SN V, every row including flagged, 1-18 Nov 2015: " + ", ".join(f"{date(n)} {med(f(r, 'v_mag') for r in R) - nb_:+.2f}{'' if all(r['passes_default_mask'] == '1' for r in R) else ' (flagged)'}" for n, R in sorted(byn.items())))

# infrared: catalogue numbers, luminosity, how many times the earlier excess
VV = rd("visits.csv")
pv = [v for v in VV if f(v, "mjd") < 57300]
q1, q2 = med(f(v, "w1_mag") for v in pv), med(f(v, "w2_mag") for v in pv)
F1 = lambda m: 309.54 * 10 ** (-.4 * m) * 1e3; F2 = lambda m: 171.787 * 10 ** (-.4 * m) * 1e3
fy = [v for v in VV if 57300 < f(v, "mjd") < 57800]
a1 = med(F1(f(v, "w1_mag")) for v in fy[:1]) - F1(q1); a2 = F2(f(fy[0], "w2_mag")) - F2(q2)
hh, kk, cc = 6.626e-34, 1.381e-23, 2.998e8
Bn = lambda l, T: 2 * hh * (cc / l) ** 3 / cc ** 2 / math.expm1(hh * cc / (l * kk * T))
lo, hi = 150., 4000.
for _ in range(60):
    mid = (lo + hi) / 2
    if Bn(4.6028e-6, mid) / Bn(3.3526e-6, mid) > a2 / a1: lo = mid
    else: hi = mid
T = lo
for dpc, Ls in ((254.7, 1.48),):
    L = 4 * math.pi * (dpc * 3.0857e16) ** 2 * (5.670e-8 * T ** 4 / math.pi) * (a2 * 1e-29 / Bn(4.6028e-6, T)) / 3.828e26
    print(f"first bright visit: added {a1:.1f} and {a2:.1f} mJy, colour temperature {T:.0f} K, one blackbody = {100 * L / Ls:.1f} % of L* ({Ls} Lsun, {dpc} pc), blackbody equilibrium distance {(278.3 / T) ** 2 * math.sqrt(Ls):.2f} au")
print(f"  rise over the earlier excess: nominal {0.562 * (1 + ex) / ex:.1f}; for an earlier excess of {100 * (ex - 0.06):.0f} to {100 * (ex + 0.06):.0f} %: {0.562 * (1 + ex + 0.06) / (ex + 0.06):.1f} to {0.562 * (1 + ex - 0.06) / (ex - 0.06):.1f}")
print(f"  NEOWISE visits: exposures per visit {min(int(v['n_w2']) for v in VV[:-1])}-{max(int(v['n_w2']) for v in VV[:-1])}, last visit {VV[-1]['n_w2']}")
for v in VV[-3:]:
    print(f"  {date(f(v, 'mjd'))}: W2 {100 * (10 ** (.4 * (q2 - f(v, 'w2_mag'))) - 1):+.0f} % = {100 * (F2(f(v, 'w2_mag')) - F2(q2)) / a2:.0f} % of the first added flux")
SP = rd("spherex.csv")
for a, b in ((60800, 60940), (60940, 61120), (61120, 61300)):
    x = [f(s, "flux_mjy") * (f(s, "wavelength_um") / 4.6) ** 2 for s in SP if 4.15 < f(s, "wavelength_um") < 5.0 and a <= f(s, "mjd") < b]
    print(f"  SPHEREx MJD {a}-{b}: {med(x):.1f} mJy = {med(x) / F2(q2):.2f} x the pre-jump level = {100 * (med(x) - F2(q2)) / a2:.0f} % of the first added flux (n={len(x)})")
ks = [f(s, "flux_mjy") for s in SP if 2.0 < f(s, "wavelength_um") < 2.35]
print(f"  SPHEREx 2.0-2.35 um median {med(ks):.1f} mJy against {666.7e3 * 10 ** (-0.4 * 9.747):.1f} mJy for 2MASS Ks 9.747: ratio {med(ks) / (666.7e3 * 10 ** (-0.4 * 9.747)):.2f}")
EX = rd("exposures.csv")
print(f"  NEOWISE profile-fit reduced chi-square: W1 {min(f(e, 'w1rchi2') for e in EX):.0f}-{max(f(e, 'w1rchi2') for e in EX):.0f} (median {med(f(e, 'w1rchi2') for e in EX):.0f}), W2 {min(f(e, 'w2rchi2') for e in EX):.0f}-{max(f(e, 'w2rchi2') for e in EX):.0f} (median {med(f(e, 'w2rchi2') for e in EX):.0f})")

# photocentre: direction, errors, persistence
q0 = [r for r in C if f(r, "mjd") < 57300]; ev = [r for r in C if 57300 < f(r, "mjd") < 58200]
bx, by = st.mean(f(r, "target_dra_arcsec") for r in q0), st.mean(f(r, "target_ddec_arcsec") for r in q0)
sx, sy = st.mean(f(r, "target_dra_arcsec") for r in ev) - bx, st.mean(f(r, "target_ddec_arcsec") for r in ev) - by
print(f"photocentre shift: position angle {math.degrees(math.atan2(sx, sy)) % 360:.0f} deg; directly away from the neighbour would be {(math.degrees(math.atan2(nx, ny)) + 180) % 360:.0f} deg")
print(f"  pre-jump visit positions scatter {st.pstdev(f(r, 'target_dra_arcsec') for r in q0):.3f} E, {st.pstdev(f(r, 'target_ddec_arcsec') for r in q0):.3f} N arcsec over {len(q0)} visits -> baseline error about {st.pstdev([f(r, 'target_dra_arcsec') for r in q0] + [f(r, 'target_ddec_arcsec') for r in q0]) / math.sqrt(len(q0)):.3f} per axis; combined with 0.015: {math.hypot(0.015, st.pstdev([f(r, 'target_dra_arcsec') for r in q0] + [f(r, 'target_ddec_arcsec') for r in q0]) / math.sqrt(len(q0))):.3f}")
post = [r for r in C if f(r, "mjd") > 57300]
aw = [-((f(r, "target_dra_arcsec") - bx) * ux + (f(r, "target_ddec_arcsec") - by) * uy) for r in post]
print(f"  shift away from the neighbour in each of {len(aw)} later visits: {min(aw):.3f} to {max(aw):.3f} arcsec ({sum(a > 0 for a in aw)} positive)")
print(f"  comparison stars per visit: {min(int(r['n_comparison']) for r in C)}-{max(int(r['n_comparison']) for r in C)}; their median shift at the jump {st.mean(f(r, 'comparison_median_dra') for r in ev):+.3f} E, {st.mean(f(r, 'comparison_median_ddec') for r in ev):+.3f} N")
gflux = 10 ** (-0.4 * (f(P["2198490993152995456"], "g_mag") - f(P["2198490988845341184"], "g_mag")))
print(f"  second Gaia source: {gflux:.2f} of YZ Cep's G flux; years between the 1924.55 and 2015.75 onsets: {2015.75 - 1924.55:.0f}")

# ===================== added after the second audit pass =====================
print("\n--- after the second audit ---")
def ctemp(ratio):
    lo, hi = 150., 4000.
    for _ in range(60):
        mid = (lo + hi) / 2
        if Bn(4.6028e-6, mid) / Bn(3.3526e-6, mid) > ratio: lo = mid
        else: hi = mid
    return lo
t1 = f(first[0], "w1_over_pre2015") - 1; t2 = f(first[0], "w2_over_pre2015") - 1
s36, s45 = float(S[("YZ Cep", "IRAC 3.6")]["flux_mjy"]), float(S[("YZ Cep", "IRAC 4.5")]["flux_mjy"])
print(f"colour temperature at the first bright visit: catalogue rises {ctemp(a2 / a1):.0f} K; two-star rises (+{100*t1:.1f} %, +{100*t2:.1f} %) on the catalogue baseline {ctemp(t2 * F2(q2) / (t1 * F1(q1))):.0f} K, on the Spitzer baseline {ctemp(t2 * s45 / (t1 * s36)):.0f} K")
print(f"catalogue rise at the first bright visit: W1 {100 * (10 ** (.4 * (q1 - f(fy[0], 'w1_mag'))) - 1):+.1f} % (+-{92.1 * f(fy[0], 'w1_err'):.1f}), W2 {100 * (10 ** (.4 * (q2 - f(fy[0], 'w2_mag'))) - 1):+.1f} %")
seas = []
for a_, b_ in ((60800, 60940), (60940, 61120), (61120, 61300)):
    seas.append(med(f(s, "flux_mjy") * (f(s, "wavelength_um") / 4.6) ** 2 for s in SP if 4.15 < f(s, "wavelength_um") < 5.0 and a_ <= f(s, "mjd") < b_))
for sc in (1.00, 1.04, 1.07):
    print(f"SPHEREx share of the first added flux if SPHEREx reads {sc:.2f} x NEOWISE: " + ", ".join(f"{100 * (x / sc - F2(q2)) / a2:.0f} %" for x in seas))
kw = [(f(s, "wavelength_um"), f(s, "flux_mjy")) for s in SP if 2.0 < f(s, "wavelength_um") < 2.35]
print(f"SPHEREx at Ks: median wavelength {med(w for w, _ in kw):.3f} um; ratio to 2MASS {med(x for _, x in kw) / (666.7e3 * 10 ** (-0.4 * 9.747)):.2f} as measured, {med(x * (w / 2.159) ** 2 for w, x in kw) / (666.7e3 * 10 ** (-0.4 * 9.747)):.2f} scaled to 2.159 um as wavelength^-2")
s34 = [f(s, "flux_mjy") * (f(s, "wavelength_um") / 3.35) ** 2 for s in SP if 2.95 < f(s, "wavelength_um") < 3.75]
print(f"SPHEREx at 3.4 um over the pre-jump level: {med(s34) / F1(q1):.2f}; 700 K dust with the 4.6 um excess of the last season would add {100 * (seas[-1] - F2(q2)) / F1(q1) * Bn(3.3526e-6, 700) / Bn(4.6028e-6, 700):.0f} % at 3.4 um")
late = [m - gb for t, m in GA if t >= 57480 and not 57148 < t < 57158]
print(f"Gaia transits after 2016.25: {len(late)}; fainter than the earlier median by more than 0.03 / 0.05 / 0.06 mag: {sum(d > .03 for d in late)} / {sum(d > .05 for d in late)} / {sum(d > .06 for d in late)}")
print("Gaia transits on 2015-05-10 left out of the plot: " + ", ".join(f"{m - gb:+.3f}" for t, m in GA if 57148 < t < 57158))
print("Gaia G at the first bright infrared visit (2015.94-2016.04): " + ", ".join(f"{m - gb:+.3f}" for t, m in GA if 57360 < t < 57410))
s23 = [f(r, "v_mag") for r in NV if int(f(r, "mjd")) == 57288]
print(f"ASAS-SN 23 Sep 2015 exposures: " + ", ".join(f"{x:.3f}" for x in s23) + f" (spread {max(s23) - min(s23):.3f}; pre-onset median {nb_:.3f})")
print(f"photocentre before the jump, alternate visits: {abs((f(q0[0], 'target_dra_arcsec') + f(q0[2], 'target_dra_arcsec')) / 2 - (f(q0[1], 'target_dra_arcsec') + f(q0[3], 'target_dra_arcsec')) / 2):.3f} E, {abs((f(q0[0], 'target_ddec_arcsec') + f(q0[2], 'target_ddec_arcsec')) / 2 - (f(q0[1], 'target_ddec_arcsec') + f(q0[3], 'target_ddec_arcsec')) / 2):.3f} N arcsec apart")
print(f"NEOWISE dates of the two visits bracketing the jump: {date(f(pv[-1], 'mjd'))} and {date(f(fy[0], 'mjd'))}; days between {f(fy[0], 'mjd') - f(pv[-1], 'mjd'):.0f}")
