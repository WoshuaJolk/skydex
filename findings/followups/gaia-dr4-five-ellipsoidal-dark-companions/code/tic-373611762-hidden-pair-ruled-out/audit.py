"""Audit of TIC 373611762 = Gaia DR4 975044751144356224, one of the five stars in gaia-dr4-five-ellipsoidal-dark-companions (Joshua Wolk).

Runs offline on the small tables beside it (numpy and scipy, about a minute):   python3 -I audit.py
Prints every number quoted in the follow-up and writes results.json.

velocities.csv    Gaia DR4 epoch velocities of the visible star
tess_star.csv     TESS sectors 20, 47, 60: light of the star alone, 30-minute steps, in parts per thousand (ppt). A point-source fit on the pixels separates it from its neighbours
gaia_light.csv    Gaia DR4 G-band epoch photometry, one value per transit
gaia_scans.csv    Gaia DR4 epoch astrometry: position along the scan (mas), scan angle, parallax factor
light.csv         flux of the star from 0.5 to 5 microns (Gaia, 2MASS, SPHEREx) with two fitted models: one star, and one star plus two 0.6-Sun dwarfs
neighbour.csv     light of the red star 5.6 arcsec away as a share of TIC 373611762
hidden_pairs.csv  1,200 random pairs of small stars put in the companion's place and integrated for nine years
rvs_stack.csv     the 19 Gaia RVS spectra averaged in the star's own frame, with the best models at [M/H] = -0.65 and 0.0
second_light.csv  light of a second star moving the other way, as a share of the total in 19 Gaia RVS spectra, for each ratio of its velocity to the visible star's
similar_stars.csv  Gaia DR4 model masses of stars with the same warmth, size and low metal content
pixels.csv        where on the TESS pixels the heartbeat sits, relative to the star, and where the red star 5.6 arcsec away is
metals_control.csv  the same metal measurement on 282 F stars whose metal content Gaia measured well, each left out of its own training set
"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
C, AU, DAY = 299792.458, 1.495978707e8, 86400.0
read = lambda f: np.genfromtxt(HERE / f, delimiter=",", names=True, dtype=None, encoding="utf-8")
pct = lambda a, q=(50, 16, 84): [float(x) for x in np.percentile(a, q)]
OUT = {}

# ---- the star (see the follow-up for where these come from)
M1, EM1 = 1.10, 0.08          # Suns: warmth, size and metal content
R1, ER1 = 1.470, 0.040        # Suns: light and parallax
DIST = 664.4                  # pc: parallax 1.4474 mas less the bias of -0.0577 mas that Gaia lists for this star
ALPHA_T, ALPHA_G = 1.11, 1.24 # tide coefficients at 6400 K, TESS and Gaia G (Morris & Naftilan 1993 with Claret's limb and gravity darkening)

# ---- orbit and tide
def kepler(M, e):
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(9): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
def geo(t, P, T0, e, w):
    """phi = true anomaly + w (90 deg: companion in front); x = a / r"""
    E = kepler(2 * np.pi * (t - T0) / P, e); nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); return nu + w, 1 / (1 - e * np.cos(E))
def f_mass(P, K, e): return 1.0361e-7 * (1 - e**2)**1.5 * K**3 * P
def m2_of(f, m1, si):
    A = f / si**3; m = A + 2 * m1 + 1
    for _ in range(60): g = m**3 - A * (m1 + m)**2; m = np.maximum(m - g / (3 * m**2 - 2 * A * (m1 + m)), .05)
    return m
def sma(P, mt): return 4.2083 * mt**(1 / 3) * P**(2 / 3)          # solar radii

# ---- 0. metal content
def metals():
    S = read("rvs_stack.csv"); k = (S["wavelength_nm"] > 847) & (S["wavelength_nm"] < 869); c = {m: float((((S["flux"] - S[m]) / S["err"])[k]**2).sum()) for m in ("model_mh_m0p65", "model_mh_0")}; M = read("metals_control.csv"); d = M["mh_recovered"] - M["mh_gaia"]; s = float(1.4826 * np.median(abs(d - np.median(d))))
    OUT["metals"] = dict(chi2_mh_m0p65=c["model_mh_m0p65"], chi2_mh_0=c["model_mh_0"], n=int(k.sum()), control_n=len(d), control_bias=float(np.median(d)), control_scatter=s); print("0. METALS   chi2 of %d pixels: %.0f at [M/H] = -0.65, %.0f at the Sun's value. Control on %d stars: offset %+.2f, scatter %.2f" % (k.sum(), c["model_mh_m0p65"], c["model_mh_0"], len(d), np.median(d), s))

def star_mass():
    S = read("similar_stars.csv"); m = pct(S["mass"]); OUT["star_mass"] = dict(median=m[0], low=m[1], high=m[2], n=len(S)); print("   STAR   %d similar stars in Gaia DR4 weigh %.2f (%.2f to %.2f) Suns; adopted %.2f+-%.2f" % (len(S), *m, M1, EM1))

# ---- 1. velocities
V = read("velocities.csv"); tv, v, ev = V["btjd"], V["rv_km_s"], V["err_km_s"]
def rv(p, t=tv): f, x = geo(t, *p[:4]); return p[5] + p[4] * (np.cos(f) + p[2] * np.cos(p[3]))
def orbit():
    r = least_squares(lambda p: (v - rv(p)) / ev, [5.25629, 938.60, .198, 2.01, 87.1, -30.3], x_scale=[1e-4, .1, .05, .1, 2, 2]); chi = 2 * r.cost; s = np.sqrt(np.diag(np.linalg.inv(r.jac.T @ r.jac)) * max(1, chi / (len(tv) - 6))); p = r.x
    circ = min(2 * least_squares(lambda q: (v - q[2] - q[1] * np.cos(2 * np.pi * (tv - q[0]) / q[3])) / ev, [t0, 87, -30, 5.2563], x_scale=[.1, 2, 2, 1e-4]).cost for t0 in p[1] + np.arange(0, 5.2, 1.3))
    OUT["orbit"] = dict(P=p[0], T0_btjd=p[1], e=p[2], omega_deg=math.degrees(p[3]), K=p[4], gamma=p[5], errors=s.tolist(), chi2=chi, dof=len(tv) - 6, chi2_circular=circ, f_M=float(f_mass(p[0], p[4], p[2])))
    print("1. ORBIT   P %.5f+-%.5f d, e %.3f+-%.3f, omega %.0f+-%.0f deg, K %.1f+-%.1f km/s, chi2 %.1f for %d; circular %.1f; f(M) %.3f Suns" % (p[0], s[0], p[2], s[2], math.degrees(p[3]), math.degrees(s[3]), p[4], s[4], chi, len(tv) - 6, circ, OUT["orbit"]["f_M"])); n = math.ceil((4406.5 - p[1]) / p[0]); cov = np.linalg.inv(r.jac.T @ r.jac) * max(1, chi / (len(tv) - 6)); t = p[1] + n * p[0]; et = math.sqrt(cov[1, 1] + n**2 * cov[0, 0] + 2 * n * cov[0, 1]); ph = np.linspace(0, 1, 20001); vv = rv(p, p[1] + ph * p[0]); OUT["ephemeris"] = dict(closest_bjd=2457000 + t, err_days=et, v_max=float(vv.max()), phase_max=float(ph[vv.argmax()]), v_min=float(vv.min()), phase_min=float(ph[vv.argmin()]))
    print("   DATES   closest approach BJD %.2f+-%.2f + n x P; velocities from %.0f km/s at phase %.2f to %+.0f km/s at phase %.2f" % (2457000 + t, et, vv.min(), ph[vv.argmin()], vv.max(), ph[vv.argmax()])); return p, max(1, math.sqrt(chi / (len(tv) - 6)))

# ---- 2. the heartbeat in the star's own TESS light
T = read("tess_star.csv"); G = read("gaia_light.csv"); tg, fg, eg = G["btjd"], G["ppt"], G["err_ppt"]
def baseline(t, ex, npoly=3, gap=.6):
    """slow trends: a polynomial per stretch of data, with sky level and pointing"""
    seg = np.cumsum(np.r_[0, np.diff(t) > gap]); X = []
    for g in np.unique(seg):
        k = seg == g
        if k.sum() < 40: X.append(k.astype(float)); continue
        u = np.where(k, 2 * (t - t[k].min()) / np.ptp(t[k]) - 1, 0); X += [np.where(k, u**p, 0) for p in range(npoly + 1)] + [np.where(k, (ex[:, j] - ex[k, j].mean()) / (ex[k, j].std() + 1e-12), 0) for j in range(ex.shape[1])]
    return np.stack(X, 1)
def shapes(t, q, width=1 / 48):
    """x^3, x^3 sin^2 phi, cos phi averaged over the exposure; q = P, T0, e cos w, e sin w"""
    e, w = math.hypot(q[2], q[3]), math.atan2(q[3], q[2]); o = 0
    for d in (-width / 3, 0, width / 3): f, x = geo(t + d, q[0], q[1], e, w); o = o + np.stack([x**3, x**3 * np.sin(f)**2, np.cos(f)], 1) / 3
    return o
def sectors(npoly=3):
    for s in np.unique(T["sector"]): k = T["sector"] == s; yield int(s), T["btjd"][k], T["ppt"][k], T["err"][k][0], np.stack([T[n][k] for n in ("sky", "dx", "dy")], 1)
def s_m2(p): return float(m2_of(f_mass(p[0], p[4], p[2]), M1, math.sin(math.radians(80))))
def heartbeat(p):
    """strength of the tide, alpha q (R1/a)^3 in ppt, for a tilt of 80 deg, by sector; errors by flipping the sign of 1.3-day blocks of the residuals"""
    q = [p[0], p[1], p[2] * math.cos(p[3]), p[2] * math.sin(p[3])]; s2 = math.sin(math.radians(80))**2; rng = np.random.default_rng(3); R = {}; parts = []
    for s, t, y, e, ex in sectors():
        S = shapes(t, q); B = np.stack([2 / 3 * (S[:, 0] - 3 * s2 * S[:, 1]), -S[:, 2]], 1); Q = np.linalg.qr(baseline(t, ex))[0]; B = B - Q @ (Q.T @ B); y = y - Q @ (Q.T @ y); parts.append((s, t, B, y, 1 / e**2))
    def solve(P):
        A = sum(w * B.T @ B for _, _, B, _, w in P); Ai = np.linalg.inv(A); c = Ai @ sum(w * B.T @ y for _, _, B, y, w in P); b = [c + Ai @ sum(w * B.T @ ((y - B @ c) * rng.choice((-1., 1.), int(np.ptp(t) / 1.3) + 2)[np.floor((t - t[0]) / 1.3).astype(int)]) for _, t, B, y, w in P) for _ in range(400)]; return c, np.std(b, 0)
    for s, P in [("all", parts)] + [(str(x[0]), [x]) for x in parts]: c, e = solve(P); R[s] = dict(tide_ppt=float(c[0]), err=float(e[0]), beaming_ppt=float(c[1]), beaming_err=float(e[1]))
    f, x = geo(tg, *p[:4]); X = np.stack([np.ones(len(tg)), 2 / 3 * x**3 * (1 - 3 * s2 * np.sin(f)**2)], 1); y = fg + 3.6 * p[4] / C * 1e3 * np.cos(f); 
    for jit in np.arange(0, 6, .01):          # extra scatter that brings chi2 to one per point
        W = 1 / (eg**2 + jit**2); Ci = np.linalg.inv((X * W[:, None]).T @ X); c = Ci @ (X.T @ (W * y))
        if (W * (y - X @ c)**2).sum() <= len(y) - 2: break
    R["gaia_G"] = dict(tide_ppt=float(c[1]), err=float(math.sqrt(Ci[1, 1])), extra_scatter_ppt=float(jit), n=len(y)); s = m2_of(f_mass(p[0], p[4], p[2]), M1, math.sqrt(s2)); s = 1e3 * s / M1 * (R1 / sma(p[0], M1 + s))**3; R["predicted"] = dict(tess=ALPHA_T * s, gaia_G=ALPHA_G * s)
    OUT["heartbeat"] = R; print("2. HEARTBEAT   tide of the star alone, alpha q (R1/a)^3 in ppt: " + "; ".join("%s %.2f+-%.2f" % (k, r["tide_ppt"], r["err"]) for k, r in R.items() if "err" in r) + "; expected for %.2f and %.2f Suns: TESS %.2f, Gaia %.2f" % (M1, s_m2(p), R["predicted"]["tess"], R["predicted"]["gaia_G"])); return jit

def position(p):
    """the scatter from sector to sector is used as the error: it is larger than the noise of each sector"""
    X = read("pixels.csv"); d = np.array([X["heartbeat_dx_px"], X["heartbeat_dy_px"]]); n = np.array([X["neighbour_dx_px"].mean(), X["neighbour_dy_px"].mean()]); m, e = d.mean(1), d.std(1, ddof=1) / math.sqrt(d.shape[1]); OUT["position"] = dict(offset_px=m.tolist(), err_px=e.tolist(), each_px=np.hypot(*d).round(3).tolist(), neighbour_px=n.tolist()); h = OUT["heartbeat"]["all"]; f, x = geo(p[1] + np.linspace(0, p[0], 2000), *p[:4]); pp = float(np.ptp(h["tide_ppt"] * 2 / 3 * x**3 * (1 - 3 * math.sin(math.radians(80))**2 * np.sin(f)**2) - h["beaming_ppt"] * np.cos(f))); OUT["position"].update(peak_to_peak_ppt=pp, neighbour_tess_share=.0196, neighbour_must_vary=pp / 19.6)          # its share in TESS follows from its Gaia colours
    print("   POSITION   the heartbeat sits %.2f, %.2f and %.2f px from the star in sectors 20, 47 and 60; mean offset (%+.2f+-%.2f, %+.2f+-%.2f) px, the red neighbour is at (%+.2f, %+.2f) and would have to vary by %.0f%%" % (*np.hypot(*d), m[0], e[0], m[1], e[1], *n, 100 * pp / 19.6))
def second_light():
    S = read("second_light.csv"); r = lambda k: (float(np.interp(k, S["velocity_ratio"], S["share"])), float(np.interp(k, S["velocity_ratio"], S["err"]))); a, e = r(.85); OUT["second_light"] = dict(share=a, err=e); b = lambda T: 1 / math.expm1(14387.77 / (.858 * T)); f = (1.24 / 1.49)**2 * b(6215) / b(6440); OUT["second_light"]["ordinary_star"] = f / (1 + f)          # a main-sequence star of 1.2 Suns is 1.24 Suns wide and 6215 K warm (Pecaut & Mamajek 2013)
    print("   SECOND LIGHT   a star moving the other way 0.85 times as fast gives %.1f+-%.1f%% of the light at 0.86 microns; an ordinary star of 1.2 Suns would give %.0f%%" % (100 * a, 100 * e, 100 * f / (1 + f)))
# ---- 3. tilt and companion mass: velocities, both light curves and Gaia's scans together
def scans(p):
    """does the star move across the sky every 5.256 days? Period, phase and shape from the velocities; four free numbers give size and direction. Other periods are the control"""
    S = read("gaia_scans.csv"); w, e, th, pf, tr = S["w_mas"], S["err_mas"], S["scan_angle_rad"], S["parallax_factor"], np.unique(S["transit"], return_inverse=True)[1]; yr = (S["jd_tcb"] - 2457936.875) / 365.25; s, c = np.sin(th), np.cos(th); B = np.stack([s, c, s * yr, c * yr, pf], 1); W = 1 / e**2
    def cols(P): E = kepler(2 * np.pi * (S["bjd_tdb"] - 2457000 - p[1]) / P, p[2]); X, Y = np.cos(E) - p[2], math.sqrt(1 - p[2]**2) * np.sin(E); return np.stack([s * X, s * Y, c * X, c * Y], 1)
    def fit(P): X = np.c_[B, cols(P)]; Ci = np.linalg.inv((X * W[:, None]).T @ X); q = Ci @ (X.T @ (W * w)); return q[5:], Ci[5:, 5:], float(q[5:] @ np.linalg.solve(Ci[5:, 5:], q[5:]))
    q, Cq, c4 = fit(p[0]); rng = np.random.default_rng(1); trial = np.exp(rng.uniform(np.log(4), np.log(7), 800)); trial = trial[abs(trial / p[0] - 1) > .006]; ctl = np.array([fit(P)[2] for P in trial]); infl = max(1, math.sqrt(np.median(ctl) / 3.357))
    OUT["scans"] = dict(n_ccd=len(w), n_transits=int(tr.max() + 1), chi2_at_P=c4, control_median=float(np.median(ctl)), control_max=float(ctl.max()), n_control=len(ctl), error_factor=infl, expected_mas=float(p[4] * DAY * p[0] * math.sqrt(1 - p[2]**2) / (2 * math.pi) / AU / DIST * 1e3))
    CI = np.linalg.inv(Cq * infl**2); ci, Om = np.meshgrid(np.linspace(-.97, .97, 195), np.radians(np.arange(0, 360, 2.)), indexing="ij"); D = q - (OUT["scans"]["expected_mas"] / np.sqrt(1 - ci**2))[..., None] * turned(ci, Om, p[3]); fixed = float(np.einsum("...i,ij,...j->...", D, CI, D).min()); still = float(q @ CI @ q); OUT["scans"].update(chi2_expected_size=fixed, chi2_no_motion=still)
    print("   SCANS   signal at the velocity period: chi2 %.0f for 4 numbers; %d other periods: median %.0f, strongest %.0f. With the size that the velocities give (%.3f mas / sin i) chi2 %.1f, with no motion %.1f" % (c4, len(ctl), np.median(ctl), ctl.max(), OUT["scans"]["expected_mas"], fixed, still)); return q, Cq * infl**2
def turned(ci, Om, w):
    """Thiele-Innes B, G, A, F for an orbit of size one"""
    cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(Om), np.sin(Om); return np.stack([cw * sO + sw * cO * ci, -sw * sO + cw * cO * ci, cw * cO - sw * sO * ci, -sw * cO - cw * sO * ci], -1)
def joint(p, frv, jit, qs, Cs, nw=60, steps=14000, burn=4000, seed=5, m1=None, use=(1, 1, 1), noise=2.8):
    """The light curve is linear in its shapes, so shapes and their slopes with P, T0, e cos w, e sin w are projected once. noise: TESS errors are scaled by the scatter of 4 to 8 h bins"""
    m1 = m1 or (M1, EM1); q0 = np.array([p[0], p[1], p[2] * math.cos(p[3]), p[2] * math.sin(p[3])]); h = np.array([2e-4, .05, .02, .02]); N, b = np.zeros((15, 15)), np.zeros(15)
    for s, t, y, e, ex in sectors():
        L = [shapes(t, q0)] + [(shapes(t, q0 + h * (np.arange(4) == k)) - shapes(t, q0 - h * (np.arange(4) == k))) / 2 / h[k] for k in range(4)]; X = np.concatenate(L, 1); Q = np.linalg.qr(baseline(t, ex))[0]; X = X - Q @ (Q.T @ X); y = y - Q @ (Q.T @ y); N += X.T @ X / (e * noise)**2; b += X.T @ y / (e * noise)**2
    CI = np.linalg.inv(Cs); Om = np.radians(np.arange(0, 360, 4.))
    def like(X):
        P, T0, a, c, K, g, M, R, ci, lT, lG, bm, g0 = X.T; e, w = np.hypot(a, c), np.arctan2(c, a); ok = (e > .001) & (e < .6) & (M > .5) & (M < 2) & (R > .8) & (abs(ci) < .97); e, M, R, ci = np.where(ok, e, .2), np.where(ok, M, 1), np.where(ok, R, 1.4), np.where(ok, ci, 0); s2 = 1 - ci**2; m2 = m2_of(f_mass(P, K, e), M, np.sqrt(s2)); s = m2 / M * (R / sma(P, M + m2))**3 * 1e3
        f, x = geo(tv[None], P[:, None], T0[:, None], e[:, None], w[:, None]); l = (((v - g[:, None] - K[:, None] * (np.cos(f) + (e * np.cos(w))[:, None])) / (ev * frv))**2).sum(1)
        A = np.exp(lT) * s * 2 / 3; k3 = np.stack([A, -3 * s2 * A, -bm * K / C * 1e3], 1); d = X[:, :4] - q0; c15 = (np.concatenate([np.ones((len(X), 1)), d], 1)[:, :, None] * k3[:, None]).reshape(len(X), 15); l = l + use[0] * (np.einsum("ni,ij,nj->n", c15, N, c15) - 2 * c15 @ b)
        f, x = geo(tg[None], P[:, None], T0[:, None], e[:, None], w[:, None]); mod = g0[:, None] + (np.exp(lG) * s)[:, None] * 2 / 3 * x**3 * (1 - 3 * s2[:, None] * np.sin(f)**2) - (3.6 * K / C * 1e3)[:, None] * np.cos(f); l = l + use[1] * (((fg - mod) / np.hypot(eg, jit))**2).sum(1)
        size = K * DAY * P * np.sqrt(1 - e**2) / (2 * math.pi) / AU / DIST * 1e3 / np.sqrt(s2); D = qs - size[:, None, None] * turned(ci[:, None], Om[None], w[:, None]); z = np.einsum("noi,ij,noj->no", D, CI, D); l = l - use[2] * 2 * np.log(np.exp(-.5 * (z - z.min(1, keepdims=True))).mean(1)) + use[2] * z.min(1)
        l = l + ((M - m1[0]) / m1[1])**2 + ((R - R1) / ER1)**2 + ((lT - math.log(ALPHA_T)) / .10)**2 + ((lG - math.log(ALPHA_G)) / .10)**2 + ((bm - 2.9) / .6)**2; return np.where(ok, -.5 * l, -np.inf), m2, s
    rng = np.random.default_rng(seed); X = np.r_[q0, p[4], p[5], m1[0], R1, .2, math.log(ALPHA_T), math.log(ALPHA_G), 2.9, 0.] + rng.normal(size=(nw, 13)) * np.array([1e-4, .04, .01, .01, .8, .8, .03, .01, .05, .03, .03, .2, .1]); L = like(X); keep = []
    for n in range(steps):          # stretch moves of Goodman & Weare (2010), half of the walkers at a time
        for half in (0, 1):
            i = np.arange(half, nw, 2); j = rng.choice(np.arange(1 - half, nw, 2), len(i)); z = (rng.random(len(i)) + 1)**2 / 2; Y = X[j] + z[:, None] * (X[i] - X[j]); l = like(Y); go = np.log(rng.random(len(i))) < 12 * np.log(z) + l[0] - L[0][i]; k = i[go]; X[k] = Y[go]
            for a, c in zip(L, l): a[k] = c[go]
        if n >= burn and n % 10 == 0: keep.append(np.c_[X, L[1], L[2]].copy())
    Z = np.concatenate(keep); tilt = np.degrees(np.arccos(abs(Z[:, 8]))); m = Z[:, 13]; e = np.hypot(Z[:, 2], Z[:, 3]); least = m2_of(f_mass(Z[:, 0], Z[:, 4], e), Z[:, 6], 1.); half = len(keep) // 2 * nw
    return dict(M2=pct(m, (50, 16, 84, 2.5, 97.5)), M2_least=pct(least), tilt=pct(tilt, (50, 16, 84, 2.5, 97.5)), M1=pct(Z[:, 6]), R1=pct(Z[:, 7]), e=pct(e), tide_ppt=pct(np.exp(Z[:, 9]) * Z[:, 14]), share_above_1p38=float(np.mean(m > 1.38)), halves=[float(np.median(m[:half])), float(np.median(m[half:]))], hist=np.histogram(m, np.arange(.9, 1.9001, .02), density=True)[0].round(3).tolist()), m, tilt

# ---- 4. does it flicker? 5. could it be two small stars?
def flicker(p, tide, beam):
    q = [p[0], p[1], p[2] * math.cos(p[3]), p[2] * math.sin(p[3])]; D = []
    for s, t, y, e, ex in sectors(): S = shapes(t, q); X = np.concatenate([baseline(t, ex, 5), S], 1); r = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]; k = abs(r) < 4.5 * 1.4826 * np.median(abs(r)); D.append((t[k], r[k], 1.4826 * np.median(abs(r))))
    def height(D, fq):
        o, n = 0, 0
        for t, r, s in D: ph = 2 * np.pi * np.outer(fq, t - t.mean()); o = o + ((2 * (np.cos(ph) * r).mean(1))**2 + (2 * (np.sin(ph) * r).mean(1))**2) * len(t) / s**2; n += len(t) / s**2
        return np.sqrt(o / n)
    fq = np.arange(3., 10., .004); A = height(D, fq); top = float(A.max()); rng = np.random.default_rng(1); found = {}
    for a in (.10, .15, .20, .30):
        n = 0
        for _ in range(200): f0 = rng.uniform(3.1, 9.9); n += height([(t, r + a * np.sin(2 * np.pi * f0 * t + rng.uniform(0, 6.283)), s) for t, r, s in D], np.arange(f0 - .012, f0 + .0121, .004)).max() > top
        found[f"{a:.2f}"] = n / 200
    OUT["flicker"] = dict(strongest_ppt=top, at_days=float(1 / fq[A.argmax()]), recovered=found); print("4. FLICKER   strongest wave between 2.4 and 8 h: %.2f ppt; planted waves found again: %s" % (top, ", ".join("%s ppt %.0f%%" % (k, 100 * x) for k, x in found.items())))
def axis(p, frv, jit, noise=2.8):
    """does the long axis of the orbit turn? One orbit whose axis turns at a steady rate is fitted to the velocities (2014-2020), TESS (2020-2023) and Gaia's photometry"""
    tr = tv.mean(); s2 = math.sin(math.radians(80))**2; S = [(t, np.linalg.qr(baseline(t, ex))[0], y, e) for _, t, y, e, ex in sectors()]; S = [(t, Q, (y - Q @ (Q.T @ y)) / e / noise, e) for t, Q, y, e in S]; eg2 = np.hypot(eg, jit)
    def orb(t, q, rate): w = q[3] + rate * (t - tr); E = kepler(2 * np.pi * (t - tr) / q[0] + q[1] - w, q[2]); return 2 * np.arctan2(np.sqrt(1 + q[2]) * np.sin(E / 2), np.sqrt(1 - q[2]) * np.cos(E / 2)) + w, 1 / (1 - q[2] * np.cos(E)), w
    def light(t, q, rate, a): f, x, w = orb(t, q, rate); return a * 2 / 3 * x**3 * (1 - 3 * s2 * np.sin(f)**2)
    def res(q, rate):
        f, x, w = orb(tv, q, rate); o = [(v - q[5] - q[4] * (np.cos(f) + q[2] * np.cos(w))) / ev / frv]
        for t, Q, y, e in S: f, x, w = orb(t, q, rate); m = q[6] * 2 / 3 * x**3 * (1 - 3 * s2 * np.sin(f)**2) - 2.9 * q[4] / C * 1e3 * np.cos(f); o.append(y - (m - Q @ (Q.T @ m)) / e / noise)
        f, x, w = orb(tg, q, rate); o.append((fg - q[8] - q[7] * 2 / 3 * x**3 * (1 - 3 * s2 * np.sin(f)**2) + 3.6 * q[4] / C * 1e3 * np.cos(f)) / eg2); return np.concatenate(o)
    L0 = 2 * np.pi * (tr - p[1]) / p[0] + p[3]; q = np.array([p[0], L0, p[2], p[3], p[4], p[5], .97, 1.4, 0.]); sc = [1e-4, .03, .03, .1, 2, 2, .1, .2, .2]; grid = np.arange(-40, 41, 2.); chi = {}
    for way in (grid[grid >= 0], grid[grid < 0][::-1]):
        x0 = q
        for g in way: r = least_squares(res, x0, args=(math.radians(g) / 365.25,), x_scale=sc, max_nfev=40); chi[g] = 2 * r.cost; x0 = r.x
    c = np.array([chi[g] for g in grid]); fine = np.linspace(-40, 40, 8001); z = np.interp(fine, grid, c) - c.min(); lo, hi = fine[z < 9].min(), fine[z < 9].max(); s0 = math.sqrt(np.interp(0, grid, c) - c.min()); OUT["axis"] = dict(best=float(grid[c.argmin()]), sigma_from_zero=s0, low_3sigma=float(lo), high_3sigma=float(hi), rate=grid.tolist(), chi2=(c - c.min()).round(2).tolist()); print("4b. AXIS   the orbit's long axis turns by %+.0f deg a year, %.1f sigma from none, 3-sigma range %+.1f to %+.1f" % (grid[c.argmin()], s0, lo, hi)); return max(abs(lo), abs(hi))
def pairs(turn_limit, flicker_limit=.20):
    H = read("hidden_pairs.csv"); hit = H["collide"] == 1; turn = H["axis_turn_deg_yr"] > turn_limit; fl = H["flicker_ppt"] > flicker_limit; left = ~hit & ~turn & ~fl
    OUT["pairs"] = dict(n=len(H), collide=int(hit.sum()), turn=int(turn.sum()), flicker=int(fl.sum()), left=int(left.sum()), pass_flicker=int((~fl).sum()), apart=int((~hit).sum()), apart_least_flicker=float(H["flicker_ppt"][~hit].min()), apart_and_turn=int((~hit & turn).sum()), only_collision=int((hit & ~turn & ~fl).sum()), pass_collide_and_turn=int((~hit & ~turn).sum()), least_share_2p2um=float(H["share_2p2um"].min()), least_share_tess=float(H["share_tess"].min()), inner_days=[float(H["inner_days"].min()), float(H["inner_days"].max())])
    print("5. HIDDEN PAIR   %d pairs with inner periods of %.2f to %.2f d: %d collide within 9 years, %d turn the orbit faster than %.0f deg a year, %d flicker by more than %.2f ppt; %d pass all three. Of the %d that stay apart the quietest flickers by %.2f ppt and %d turn too fast; %d are excluded by a collision alone. The faintest pair gives %.0f%% of the visible star's light at 2.2 microns" % (len(H), H["inner_days"].min(), H["inner_days"].max(), hit.sum(), turn.sum(), turn_limit, fl.sum(), flicker_limit, left.sum(), (~hit).sum(), H["flicker_ppt"][~hit].min(), (~hit & turn).sum(), (hit & ~turn & ~fl).sum(), 100 * H["share_2p2um"].min()))
# ---- 6. light from 0.5 to 5 microns
def light():
    L = read("light.csv"); r = lambda m: (L["flux_mJy"] - L[m]) / L["err_mJy"]; c = {m: float((r(m)**2).sum()) for m in ("one_star_mJy", "star_and_pair_mJy")}; N = read("neighbour.csv"); W = {}
    for b, zp, mag, e, lo, hi in (("W1", 309.54, 11.343, .022, 2.8, 3.9), ("W2", 171.787, 11.361, .020, 4.0, 5.2)): o = 1e3 * zp * 10**(-.4 * mag); m = WISE_ONE[b]; k = (N["wavelength_um"] > lo) & (N["wavelength_um"] < hi); s = float(np.average(N["share"][k], weights=1 / N["err"][k]**2)); W[b] = dict(excess=o / m - 1, err=.921 * e * o / m, neighbour=s)
    OUT["light"] = dict(chi2_one_star=c["one_star_mJy"], chi2_star_and_pair=c["star_and_pair_mJy"], n=len(L), wise=W); print("6. LIGHT   chi2 of %d points: one star %.0f, one star with two 0.6-Sun dwarfs %.0f. WISE over the one-star model: " % (len(L), c["one_star_mJy"], c["star_and_pair_mJy"]) + "; ".join("%s +%.1f+-%.1f%%, neighbour %.1f%%" % (b, 100 * w["excess"], 100 * w["err"], 100 * w["neighbour"]) for b, w in W.items()))
WISE_ONE = dict(W1=8.109, W2=4.515)          # mJy expected from the one-star model

if __name__ == "__main__":
    metals(); star_mass(); p, frv = orbit(); jit = heartbeat(p); position(p); second_light(); qs, Cs = scans(p)
    for k, a in (("all", {}), ("velocities_and_scans_only", dict(use=(0, 0, 1))), ("without_scans", dict(use=(1, 1, 0))), ("star_1.20_as_published", dict(m1=(1.20, .06))), ("star_free_0.8_to_1.4", dict(m1=(1.10, .30)))):
        r, m, tilt = joint(p, frv, jit, qs, Cs, **a); OUT.setdefault("companion", {})[k] = r; print("3. COMPANION (%s)   %.2f (%.2f to %.2f) Suns, 95%% %.2f to %.2f; least %.2f (%.2f to %.2f); tilt %.0f (%.0f to %.0f) deg; star %.2f (%.2f to %.2f); above 1.38: %.1f%%" % (k, *r["M2"], *r["M2_least"], *r["tilt"][:3], *r["M1"], 100 * r["share_above_1p38"]))
    flicker(p, 1., .9); pairs(axis(p, frv, jit)); light(); json.dump(OUT, open(HERE / "results.json", "w"), indent=1)
