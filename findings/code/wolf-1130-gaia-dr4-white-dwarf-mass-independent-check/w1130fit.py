"""Independent fit of the Wolf 1130 photocentre orbit in Gaia DR4 epoch astrometry.

Differences from Zenodo 25782020: the period, phase and velocity amplitude are taken from
Gaia DR4's own SB1 solution (not the 2018 velocities); the CCD positions of each passage are
averaged first (one point per passage, error from the CCD scatter); parallax is fitted; errors
come from a bootstrap over passages. Two orbit models: (1) a free ellipse (4 linear terms) and
(2) a physical circular orbit, whose sky motion must be a*cos(u) along the line of nodes and
a*cos(i)*sin(u) across it, with u the orbital phase from the velocities (a, i, node free).
Usage: python w1130fit.py <epoch_astrometry.csv> <outdir>
"""
import sys, os, csv, json
import numpy as np
from scipy.optimize import least_squares

EP, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)
# Gaia DR4 nss_two_body_orbit, solution SB1 for 2185710338703934976
P, TP, OMEGA_DEG, K, K_ERR, ECC = 0.49670420137892546, 0.22514512763930872, 319.99625073549146, 122.42937217105647, 0.6724899, 0.0111
T0 = TP + P * ((-OMEGA_DEG / 360.0) % 1.0)      # largest receding velocity (u = 0), days from J2017.5
DAY_NS, YEAR, AU_KM, GM = 86400e9, 365.25, 149597870.7, 1.32712440018e20
num = lambda s: np.array([np.nan if x.strip() in ('', 'NaN', 'null') else float(x) for x in s.strip('()"[] ').split(',')])

rows = list(csv.DictReader(open(EP)))
pts = []
for r in rows:
    w, s, psi, t = (num(r[k]) for k in ('centroid_pos_al', 'centroid_pos_error_al', 'scan_pos_angle', 'obs_time_tcb'))
    ok = np.isfinite(w) & np.isfinite(s) & np.isfinite(t)
    ok[0] = False                                  # first entry is the sky mapper
    if ok.sum() < 4:
        continue
    med = np.median(w[ok]); mad = 1.4826 * np.median(np.abs(w[ok] - med))
    ok &= np.abs(w - med) < max(4 * mad, 0.3)
    n = ok.sum()
    wi = 1 / s[ok] ** 2
    m = np.sum(w[ok] * wi) / wi.sum()
    e_formal = 1 / np.sqrt(wi.sum())
    e_scatter = np.std(w[ok], ddof=1) / np.sqrt(n) if n > 2 else e_formal
    tt = (np.mean(t[ok]) + float(r['obs_time_bary_corr'])) / DAY_NS - 7.5 * YEAR   # days from J2017.5 (TCB, barycentric)
    pts.append(dict(t=tt, w=m, e=max(e_formal, e_scatter), psi=np.radians(np.nanmean(psi[ok])),
                    pf=float(r['parallax_factor_al']), tel=float((int(r['transit_id']) >> 15 & 3) == 0), n=int(n)))
t = np.array([p['t'] for p in pts]); w = np.array([p['w'] for p in pts]); e = np.array([p['e'] for p in pts])
psi = np.array([p['psi'] for p in pts]); pf = np.array([p['pf'] for p in pts]); tel = np.array([p['tel'] for p in pts])
print(len(pts), 'passages,', sum(p['n'] for p in pts), 'CCD positions')
S, C, y = np.sin(psi), np.cos(psi), t / YEAR
base = np.c_[S, C, S * y, C * y, pf, tel]
u = 2 * np.pi * (t - T0) / P


def free(idx, jit):
    X = np.c_[base, np.cos(u) * S, np.cos(u) * C, np.sin(u) * S, np.sin(u) * C][idx]
    sg = np.hypot(e, jit)[idx]
    c, *_ = np.linalg.lstsq(X / sg[:, None], w[idx] / sg, rcond=None)
    r = (w[idx] - X @ c) / sg
    return c, float(r @ r)


def phys_model(q, idx):
    lin, a, ci, node = q[:6], q[6], q[7], q[8]
    # sky offsets (east, north) of the photocentre; along-scan = east*sin(psi) + north*cos(psi)
    xe = a * (np.cos(u) * np.sin(node) + ci * np.sin(u) * np.cos(node))
    xn = a * (np.cos(u) * np.cos(node) - ci * np.sin(u) * np.sin(node))
    return (base @ lin + xe * S + xn * C)[idx]


def phys(idx, jit, a_fix=None, ci_fix=None, start=None, quick=False):
    sg = np.hypot(e, jit)[idx]; best = None
    lin0, _ = np.linalg.lstsq(base[idx] / sg[:, None], w[idx] / sg, rcond=None)[:2]   # star motion without orbit
    starts = [np.r_[lin0, 0.5, ci, node] for node in np.linspace(0, 2 * np.pi, 12, endpoint=False) for ci in (0.3, 0.7, 0.9, -0.7, -0.9)]
    if quick: starts = []
    if start is not None:
        starts.append(np.array(start, float))
    for q0 in starts:
        if True:
            def res(q):
                qq = q.copy()
                if a_fix is not None: qq[6] = a_fix
                if ci_fix is not None: qq[7] = ci_fix
                return (w[idx] - phys_model(qq, idx)) / sg
            uu = least_squares(res, q0, bounds=([-np.inf] * 6 + [0, -1, -10], [np.inf] * 6 + [5, 1, 10]))
            if best is None or uu.cost < best.cost: best = uu
    q = best.x.copy()
    if a_fix is not None: q[6] = a_fix
    if ci_fix is not None: q[7] = ci_fix
    return q, 2 * best.cost


allx = np.arange(len(t))
# jitter so that reduced chi2 = 1 for the free ellipse
jit = 0.0
for _ in range(30):
    c, chi = free(allx, jit)
    dof = len(t) - 10
    if chi / dof <= 1.0: break
    jit = jit + 0.01 if jit < 0.05 else jit * 1.08
c, chi_free = free(allx, jit)
Mx = np.array([[c[6], c[8]], [c[7], c[9]]])
sv = np.linalg.svd(Mx, compute_uv=False)
_, chi_none = (lambda X, sg: (None, float(np.sum(((w - X @ np.linalg.lstsq(X / sg[:, None], w / sg, rcond=None)[0]) / sg) ** 2))))(base, np.hypot(e, jit))
# the cos(u) and sin(u) parts as vectors on the sky
vc, vs = np.array([c[6], c[7]]), np.array([c[8], c[9]])
ang = np.degrees(np.arccos(np.dot(vc, vs) / np.linalg.norm(vc) / np.linalg.norm(vs)))
q, chi_phys = phys(allx, jit)
plx = q[4]
EDGE = K * P * 86400 / (2 * np.pi) / AU_KM * plx * np.sqrt(1 - ECC ** 2)


def m2(m1, sini):
    f = P * 86400 * (K * 1e3) ** 3 / (2 * np.pi * GM)
    lo, hi = 0.01, 20.
    for _ in range(200):
        mid = (lo + hi) / 2
        if (mid * sini) ** 3 / (m1 + mid) ** 2 < f: lo = mid
        else: hi = mid
    return mid


def masses(a, ci, m1=0.29):
    out = {}
    if a > EDGE: out['m2_size'] = m2(m1, EDGE / a)
    out['m2_shape'] = m2(m1, np.sqrt(max(1 - ci ** 2, 1e-6)))
    return out


# the 1.24 Msun case: tilt from the mass function, a dark white dwarf
s124 = np.cbrt(P * 86400 * (K * 1e3) ** 3 / (2 * np.pi * GM) * (0.29 + 1.24) ** 2 / 1.24 ** 3)
a124, ci124 = EDGE / s124, np.sqrt(1 - s124 ** 2)
ci124 = ci124 * np.sign(q[7])     # same sense of motion as the measured orbit
_, chi_124 = phys(allx, jit, a_fix=a124, ci_fix=ci124, start=q)
_, chi_124_other = phys(allx, jit, a_fix=a124, ci_fix=-ci124, start=q)
rng = np.random.default_rng(1130)
B = []
for k in range(300):
    idx = rng.integers(0, len(t), len(t))
    cb, _ = free(idx, jit)
    svb = np.linalg.svd(np.array([[cb[6], cb[8]], [cb[7], cb[9]]]), compute_uv=False)
    qb, _ = phys(idx, jit, start=q, quick=True)
    B.append([svb[0], svb[1] / svb[0], qb[6], abs(qb[7]), qb[4]])
B = np.array(B)
pc = lambda x: [float(np.percentile(x, 2.5)), float(np.percentile(x, 50)), float(np.percentile(x, 97.5))]
res = dict(n_passages=len(t), jitter_mas=jit, parallax=plx, edge_on_mas=EDGE, T0=T0,
           free=dict(a=float(sv[0]), ratio=float(sv[1] / sv[0]), angle_cos_sin_deg=float(ang),
                     len_cos=float(np.linalg.norm(vc)), len_sin=float(np.linalg.norm(vs)),
                     a_95=pc(B[:, 0]), ratio_95=pc(B[:, 1])),
           phys=dict(a=float(q[6]), cos_i=float(abs(q[7])), a_95=pc(B[:, 2]), cos_i_95=pc(B[:, 3]), **masses(q[6], q[7])),
           chi2=dict(no_orbit=chi_none, free=chi_free, phys=chi_phys, phys_1p24=chi_124, phys_1p24_reversed=chi_124_other, dof=len(t)), cos_i_signed=float(q[7]),
           case_1p24=dict(a=float(a124), cos_i=float(abs(ci124))),
           m2_boot=dict(size=pc([masses(b[2], b[3]).get('m2_size', np.nan) for b in B]),
                        shape=pc([masses(b[2], b[3])['m2_shape'] for b in B])),
           m2_size_free_a=pc([m2(0.29, EDGE / x) if x > EDGE else np.nan for x in B[:, 0]]))
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(os.path.join(OUT, 'w1130fit.json'), 'w'), indent=1, default=float)
