"""Gaia DR4 epoch-astrometry fitter (along-scan, transit level) with optional RV constraints.

Column meanings follow the DR4 data model page ssec_dm_epoch_astrometry (centroid_pos_al in mas per CCD,
obs_time_tcb in ns since 2010-01-01, obs_time_bary_corr in ns, scan_pos_angle in deg, parallax_factor_al).
Model: w = da* sin(psi) + dd cos(psi) + t(pma sin + pmd cos) + plx*PF [+ accel/jerk] + orbit
Orbit: dRA* = B X + G Y, dDec = A X + F Y; X = cosE - e, Y = sqrt(1-e^2) sinE.
omega is the STAR's argument of periastron (RV convention, ascending node = receding).
"""
import csv, json, os, time, urllib.request, urllib.parse
import numpy as np

EP = os.environ.get('GAIA_EPOCH_DIR', 'epoch')
MJ = 9.5458e-4  # Msun
YR = 365.25
TREF = 2457936.875  # J2017.5


def fetch(sid, tries=4):
    fn = f'{EP}/{sid}.csv'
    if os.path.exists(fn) and os.path.getsize(fn) > 2000:
        return fn
    os.makedirs(EP, exist_ok=True)
    q = urllib.parse.urlencode(dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY', DATA_STRUCTURE='DATAMODEL_GAIA',
                                    RELEASE='Gaia DR4', FORMAT='csv', ID=f'Gaia DR4 {sid}'))
    err = None
    for k in range(tries):
        try:
            b = urllib.request.urlopen('https://gea.esac.esa.int/data-server/data?' + q, timeout=40).read()
            if not b.startswith(b'solution_id'):
                raise IOError('not epoch csv: ' + repr(b[:80]))
            open(fn, 'wb').write(b)
            return fn
        except Exception as e:
            err = e
            time.sleep(3)
    raise IOError(f'{sid}: {err}')


def _arr(s):
    s = s.strip().strip('[](){}"')
    out = []
    for x in s.replace('"', '').split(','):
        x = x.strip().lower()
        out.append(1.0 if x == 'true' else 0.0 if x == 'false' else np.nan if x in ('', 'null', 'nan', 'none') else float(x))
    return np.array(out)


def load(sid):
    csv.field_size_limit(10**8)
    out = []
    for r in csv.DictReader(open(fetch(sid))):
        x, ex, tt = _arr(r['centroid_pos_al']), _arr(r['centroid_pos_error_al']), _arr(r['obs_time_tcb'])
        us, th = _arr(r['used_by_agis_al']), _arr(r['scan_pos_angle'])
        n = min(map(len, (x, ex, tt)))
        ok = np.isfinite(x[:n]) & np.isfinite(ex[:n]) & (ex[:n] > 0) & np.isfinite(tt[:n])
        if len(us) >= n:
            ok &= us[:n] > 0
        ok[0] = False  # SM CCD
        if ok.sum() < 3:
            continue
        x, ex, tt = x[:n][ok], ex[:n][ok], tt[:n][ok]
        th = th[:n][ok] if len(th) >= n else np.repeat(th[0], ok.sum())
        md = np.median(x)
        s = 1.4826 * np.median(abs(x - md)) + 1e-3
        k = abs(x - md) < 4 * np.maximum(s, ex)
        if k.sum() < 3:
            continue
        x, ex, tt, th = x[k], ex[k], tt[k], np.radians(th[k])
        w = 1 / ex**2
        m = (w * x).sum() / w.sum()
        c2 = max(1.0, (w * (x - m)**2).sum() / (k.sum() - 1))
        jd = 2455197.5 + (tt.mean() + float(r['obs_time_bary_corr'])) / 86400e9
        out.append((jd, m, np.sqrt(c2 / w.sum()), np.arctan2(np.sin(th).mean(), np.cos(th).mean()),
                    float(r['parallax_factor_al']), int(r['transit_id']) >> 15 & 3))
    d = np.array(out).T
    o = np.argsort(d[0])
    return dict(zip(('jd', 'w', 's', 'th', 'pf', 'fov'), d[:, o]))


def base(D, nacc=0):
    t = (D['jd'] - TREF) / YR
    s, c = np.sin(D['th']), np.cos(D['th'])
    M = [s, c, t * s, t * c, D['pf']]
    if nacc >= 1:
        M += [t * t / 2 * s, t * t / 2 * c]
    if nacc >= 2:
        M += [t**3 / 6 * s, t**3 / 6 * c]
    return np.column_stack(M)


def kepler(jd, P, e, Tp):
    M = np.mod(2 * np.pi * (jd - Tp) / P + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(40):
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E = E - dE
        if np.max(abs(dE)) < 1e-10:
            break
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def orbcols(D, P, e, Tp):
    X, Y = kepler(D['jd'], P, e, Tp)
    s, c = np.sin(D['th']), np.cos(D['th'])
    return np.column_stack([c * X, s * X, c * Y, s * Y])  # A B F G


def ti(a0, w, Om, ci):
    cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(Om), np.sin(Om)
    return a0 * np.array([cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci])


def lnl(M, y, s, jit):
    """Linear parameters profiled; returns lnL, params, cov."""
    v = s * s + jit * jit
    A = M / np.sqrt(v)[:, None]
    b = y / np.sqrt(v)
    sc = np.sqrt((A * A).sum(0))
    p, *_ = np.linalg.lstsq(A / sc, b, rcond=1e-10)
    r = b - (A / sc) @ p
    return -0.5 * (r @ r) - 0.5 * np.log(2 * np.pi * v).sum(), p / sc


def bestjit(M, y, s):
    g = np.concatenate([[0], np.geomspace(0.005, 5, 40)])
    L = [lnl(M, y, s, j)[0] for j in g]
    k = int(np.argmax(L))
    lo, hi = g[max(k - 1, 0)], g[min(k + 1, len(g) - 1)]
    g2 = np.linspace(lo, hi, 15)
    L2 = [lnl(M, y, s, j)[0] for j in g2]
    k = int(np.argmax(L2))
    return g2[k], L2[k]


def clip(D, M, n=4.5):
    """Iteratively drop outlying transits relative to model M; returns new D and count dropped."""
    keep = np.ones(len(D['w']), bool)
    for _ in range(4):
        j, _L = bestjit(M[keep], D['w'][keep], D['s'][keep])
        p = lnl(M[keep], D['w'][keep], D['s'][keep], j)[1]
        z = abs(D['w'] - M @ p) / np.hypot(D['s'], j)
        k2 = z < n
        if (k2 == keep).all():
            break
        keep = k2
    return {k: v[keep] for k, v in D.items()}, int((~keep).sum())


def campbell(A, B, F, G):
    u = (A * A + B * B + F * F + G * G) / 2
    v = A * G - B * F
    a0 = np.sqrt(u + np.sqrt(max(u * u - v * v, 0)))
    ci = np.clip(v / a0**2, -1, 1)
    wpO, wmO = np.arctan2(B - F, A + G), np.arctan2(-B - F, A - G)
    w, Om = (wpO + wmO) / 2, (wpO - wmO) / 2
    return a0, np.degrees(np.arccos(ci)), np.degrees(w) % 360, np.degrees(Om) % 360


def bic(L, k, n):
    return -2 * L + k * np.log(n)


def models(D, P, e, Tp):
    """BIC comparison: single star (5p), accel (7p), jerk (9p), orbit at the RV ephemeris (5+4 TI)."""
    n = len(D['w'])
    out = {}
    for nm, M in (('5p', base(D)), ('7p', base(D, 1)), ('9p', base(D, 2)),
                  ('orb', np.column_stack([base(D), orbcols(D, P, e, Tp)]))):
        j, L = bestjit(M, D['w'], D['s'])
        out[nm] = dict(lnL=L, jit=j, bic=bic(L, M.shape[1] + 1, n), p=lnl(M, D['w'], D['s'], j)[1])
    out['n'] = n
    return out


def a1sini(K, P, e):
    """AU, K in m/s, P in d."""
    return K * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi) / 1.495978707e11


def mass(a1_au, P, Ms):
    """Companion mass (Msun) from the star's true semi-major axis (AU)."""
    f = a1_au**3 / (P / YR)**2
    m = (f * Ms**2)**(1 / 3)
    for _ in range(100):
        m = (f * (Ms + m)**2)**(1 / 3)
    return m


def rvfit(D, rv, nstep=6000, nwalk=40, seed=1, nacc=0, dark=True):
    """Affine-invariant MCMC. rv: dict P,e,Tp,w(deg),K,Ms each (value, sigma).
    Sampled: P e Tp w K Ms cosi Omega jitter; 5 astrometric parameters profiled; parallax ties a0 to K.
    Isotropic prior (flat in cos i). Returns dict of samples."""
    rng = np.random.default_rng(seed)
    y, s, B = D['w'], D['s'], base(D, nacc)
    keys = ('P', 'e', 'Tp', 'w', 'K', 'Ms')
    mu = np.array([rv[k][0] for k in keys], float)
    sg = np.array([max(rv[k][1], 1e-9) for k in keys], float)
    j0, _ = bestjit(np.column_stack([base(D), orbcols(D, mu[0], mu[1], mu[2])]), y, s)
    plx = lnl(B, y, s, j0)[1][4]

    def lp(q):
        P, e, Tp, w, K, Ms, ci, Om, lj = q
        if not (0 <= e < 0.99 and P > 0 and K > 0 and Ms > 0 and -1 < ci < 1 and -7 < lj < 2):
            return -np.inf
        jit = np.exp(lj)
        a0 = a1sini(K, P, e) / np.sqrt(1 - ci * ci) * plx
        o = orbcols(D, P, e, Tp) @ ti(a0, np.radians(w), Om, ci)
        return lnl(B, y - o, s, jit)[0] - 0.5 * (((q[:6] - mu) / sg)**2).sum()
    # start: best of a (cosi, Omega) grid
    g = [(lp(np.r_[mu, ci, Om, np.log(max(j0, 1e-2))]), ci, Om)
         for ci in np.r_[np.linspace(-.98, .98, 41), -.995, .995, -.999, .999] for Om in np.linspace(0, 2 * np.pi, 37)[:-1]]
    g.sort(reverse=True)
    top = g[:nwalk]
    W = np.array([np.r_[mu + sg * rng.normal(size=6) * .3, np.clip(c + rng.normal() * .003, -.9995, .9995), O + rng.normal() * .05,
                        np.log(max(j0, 1e-2)) + rng.normal() * .1] for _, c, O in top])
    W[:, 1] = np.clip(abs(W[:, 1]), 0, .98)
    L = np.array([lp(q) for q in W])
    ch, h = [], nwalk // 2
    for it in range(nstep):
        for a, b in ((slice(0, h), slice(h, None)), (slice(h, None), slice(0, h))):
            A_, C = W[a], W[b]
            z = (rng.random(h) + 1)**2 / 2
            pr = C[rng.integers(0, h, h)]
            Y = pr + z[:, None] * (A_ - pr)
            Ly = np.array([lp(q) for q in Y])
            acc = np.log(rng.random(h)) < 8 * np.log(z) + Ly - L[a]
            W[a] = np.where(acc[:, None], Y, A_)
            L[a] = np.where(acc, Ly, L[a])
        if it > nstep * .4 and it % 5 == 0:
            ch.append(W.copy())
    S = np.concatenate(ch)
    P, e, Tp, w, K, Ms, ci, Om, lj = S.T
    si = np.sqrt(1 - ci**2)
    m = np.array([mass(x, p, q) for x, p, q in zip(a1sini(K, P, e) / si, P, Ms)]) / MJ
    return dict(m=m, inc=np.degrees(np.arccos(ci)), Om=np.degrees(Om) % 360, a0=a1sini(K, P, e) / si * plx, jit=np.exp(lj),
                plx=plx, maxlnL=L.max(), chain=S)


def q(x):
    a, b, c = np.percentile(x, [16, 50, 84])
    return float(b), float(b - a), float(c - b)


def rvload(fn):
    r = list(csv.DictReader(open(fn)))
    ins = sorted({x['inst'] for x in r})
    return dict(t=np.array([float(x['bjd']) for x in r]), v=np.array([float(x['rv_ms']) for x in r]),
                s=np.array([float(x['err_ms']) for x in r]), i=np.array([ins.index(x['inst']) for x in r]), names=ins)


def joint_lnpost(D, R, Ms, nacc=0, use_ast=True):
    """Parameters: lnP, sqrt(e)cos w, sqrt(e)sin w, mean longitude at TREF, lnK, Ms, cos i, Omega, ln jit_ast, ln jit_rv per instrument."""
    y, s, B, ni = D['w'], D['s'], base(D, nacc), len(R['names'])
    plx = lnl(B, y, s, 0.02)[1][4]

    def unpack(q):
        P, e = np.exp(q[0]), q[1]**2 + q[2]**2
        w = np.arctan2(q[2], q[1])
        return P, e, w, TREF - (q[3] - w) / (2 * np.pi) * P, np.exp(q[4])

    def lp(q):
        if not (q[1]**2 + q[2]**2 < .97 and abs(q[6]) < .99999 and -7 < q[8] < 2 and (q[9:] > -4).all() and (q[9:] < 5).all() and q[5] > 0):
            return -np.inf
        P, e, w, Tp, K = unpack(q)
        X, Y = kepler(R['t'], P, e, Tp)
        rr = np.hypot(X, Y)
        mod = K * ((np.cos(w) * X - np.sin(w) * Y) / rr + e * np.cos(w))
        L = -0.5 * ((q[5] - Ms[0]) / Ms[1])**2
        for k in range(ni):
            m = R['i'] == k
            v = R['s'][m]**2 + np.exp(2 * q[9 + k])
            d = R['v'][m] - mod[m]
            d = d - (d / v).sum() / (1 / v).sum()
            L += -0.5 * (d * d / v).sum() - 0.5 * np.log(2 * np.pi * v).sum() - 0.5 * np.log((1 / v).sum())
        if use_ast:
            o = orbcols(D, P, e, Tp) @ ti(a1sini(K, P, e) / np.sqrt(1 - q[6]**2) * plx, w, q[7], q[6])
            L += lnl(B, y - o, s, np.exp(q[8]))[0]
        return L
    lp.plx, lp.unpack = plx, unpack
    return lp


def joint(D, R, Ms, start, nacc=0, nstep=3000, nwalk=48, seed=1, use_ast=True):
    """start: P,e,Tp,w(deg),K. Finds an RV-only optimum, scans (cos i, Omega), then runs affine-invariant MCMC."""
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed)
    lp = joint_lnpost(D, R, Ms, nacc, use_ast)
    lr = joint_lnpost(D, R, Ms, nacc, False)
    P, e, Tp, w, K = start
    w = np.radians(w)
    e = max(e, .01)
    ni = len(R['names'])
    q0 = np.r_[np.log(P), np.sqrt(e) * np.cos(w), np.sqrt(e) * np.sin(w), w + 2 * np.pi * (TREF - Tp) / P, np.log(K), Ms[0], 0, 0, np.log(.03), np.full(ni, 1.)]
    fr = np.r_[0:5, 9:9 + ni]

    def neg(x):
        q = q0.copy()
        q[fr] = x
        v = lr(q)
        return -v if np.isfinite(v) else 1e10
    for _ in range(2):
        q0[fr] = minimize(neg, q0[fr], method='Nelder-Mead', options=dict(maxiter=6000, maxfev=6000, xatol=1e-5, fatol=1e-4, adaptive=True)).x
    nd = len(q0)
    if use_ast:
        g = []
        for ci in np.r_[np.linspace(-.97, .97, 33), -.99, .99, -.999, .999]:
            for O in np.linspace(0, 2 * np.pi, 25)[:-1]:
                q = q0.copy()
                q[6], q[7] = ci, O
                g.append((lp(q), ci, O))
        g.sort(reverse=True)
        st = [g[k % 12] for k in range(nwalk)]
    else:
        st = [(0, rng.uniform(-.9, .9), rng.uniform(0, 6.28)) for _ in range(nwalk)]
    W = np.array([q0 + rng.normal(size=nd) * np.r_[.01, .03, .03, .03, .02, .02, 0, 0, .3, np.full(ni, .2)] for _ in st])
    W[:, 6] = [np.clip(c + .02 * rng.normal(), -.9995, .9995) for _, c, _o in st]
    W[:, 7] = [o + .08 * rng.normal() for _, _c, o in st]
    L = np.array([lp(q) for q in W])
    ch, cl, h, na = [], [], nwalk // 2, 0
    for it in range(nstep):
        for a, b in ((slice(0, h), slice(h, None)), (slice(h, None), slice(0, h))):
            z = (rng.random(h) + 1)**2 / 2
            pr = W[b][rng.integers(0, h, h)]
            Y = pr + z[:, None] * (W[a] - pr)
            Ly = np.array([lp(q) for q in Y])
            acc = np.log(rng.random(h)) < (nd - 1) * np.log(z) + Ly - L[a]
            na += acc.sum()
            W[a] = np.where(acc[:, None], Y, W[a])
            L[a] = np.where(acc, Ly, L[a])
        if it >= nstep * .5 and it % 5 == 0:
            ch.append(W.copy())
            cl.append(L.copy())
    C = np.concatenate(ch)
    U = np.array([lp.unpack(q) for q in C])
    si = np.sqrt(1 - C[:, 6]**2)
    a1 = a1sini(U[:, 4], U[:, 0], U[:, 1])
    m = np.array([mass(x, p, M) for x, p, M in zip(a1 / si, U[:, 0], C[:, 5])]) / MJ
    msi = np.array([mass(x, p, M) for x, p, M in zip(a1, U[:, 0], C[:, 5])]) / MJ
    cl = np.concatenate(cl)
    return dict(P=U[:, 0], e=U[:, 1], w=np.degrees(U[:, 2]) % 360, Tp=U[:, 3], K=U[:, 4], inc=np.degrees(np.arccos(C[:, 6])), Om=np.degrees(C[:, 7]) % 360,
                m=m, msini=msi, a0=a1 / si * lp.plx, jit=np.exp(C[:, 8]), jrv=np.exp(C[:, 9:]), best=C[cl.argmax()], maxlp=cl.max(), plx=lp.plx,
                acc=na / nstep / nwalk, halves=(np.median(m[:len(m) // 2]), np.median(m[len(m) // 2:])))
