"""Independent astrometric orbit test from Gaia DR4 epoch astrometry.

Conventions follow the DR4 NSS tools (Arenou et al. 2026,
https://gitlab.obspm.fr/gaia/nsstools-dr4). This is a separate, smaller
implementation: linear in everything except (P, e, Tp), so the global period
search is a grid plus linear least squares.
"""
import numpy as np
from scipy.optimize import least_squares

T_REF = 2017.5
OBMT_MIN = 34312712497959428           # start of good data
TOO_CLOSE = 3.6e12 * 5.9 * 106.5 / 360  # ns; double detections


def _arr(s, kind=float):
    out = []
    for x in s.strip("() ").split(","):
        x = x.strip()
        if kind is bool:
            out.append(x.lower() == "true")
        else:
            out.append(float(x) if x and x.lower() not in ("null", "nan", "none") else np.nan)
    return np.array(out)


def reduce_epochs(rows):
    """Filter CCD data and bin per transit. Returns dict of arrays, or None."""
    obmt_all = np.sort([(int(r["transit_id"]) >> 17) * 204800 for r in rows])
    keep = []
    for r in rows:
        obmt = (int(r["transit_id"]) >> 17) * 204800
        if obmt < OBMT_MIN or r["blended"].strip().lower() == "true":
            continue
        if np.sum(np.abs(obmt_all - obmt) < TOO_CLOSE) > 1:
            continue
        g = float(r["g_mag"]) if r["g_mag"].strip() else np.nan
        if g > 13.3 and r["g_class"].strip() == "0":
            continue
        y, s = _arr(r["centroid_pos_al"])[1:10], _arr(r["centroid_pos_error_al"])[1:10]
        t, psi = _arr(r["obs_time_tcb"])[1:10], _arr(r["scan_pos_angle"])[1:10]
        fl = np.nan_to_num(_arr(r["ccd_proc_flags"])[1:10], nan=-1).astype(int)
        gate = np.nan_to_num(_arr(r["gates"])[1:10], nan=0).astype(int) & 0x0F
        ok = np.isin(fl, [0, 8192])
        g4 = gate == 4
        ok |= g4 & (fl == 832)
        ok[0] |= g4[0] and fl[0] in (9024, 9040)
        ok &= np.isfinite(y) & np.isfinite(s) & (s > 0)
        if ok.sum() >= 5:
            keep.append((r, y[ok], s[ok], t[ok], psi[ok]))
    if len(keep) < 12:
        return None
    med = [np.median(y) for _, y, *_ in keep]
    z = np.concatenate([(y - m) / s for (_, y, s, *_), m in zip(keep, med)])
    disp = 1.4826 * np.median(np.abs(z))
    out = []
    for (r, y, s, t, psi), m in zip(keep, med):
        ok = np.abs((y - m) / s) <= 3 * disp
        if ok.sum() < 5:
            continue
        w = 1 / s[ok] ** 2
        mean = np.sum(w * y[ok]) / w.sum()
        # floor: within-transit scatter can exceed the formal errors
        infl = max(1.0, np.sqrt(np.sum(w * (y[ok] - mean) ** 2) / (ok.sum() - 1)))
        p = np.radians(psi[ok])
        out.append((2010 + (np.sum(w * t[ok]) / w.sum() + float(r["obs_time_bary_corr"])) / 86400e9 / 365.25,
                    mean, infl / np.sqrt(w.sum()),
                    np.arctan2(np.sum(w * np.sin(p)), np.sum(w * np.cos(p))),
                    float(r["parallax_factor_al"])))
    if len(out) < 12:
        return None
    t, y, s, psi, f = np.array(sorted(out)).T
    return dict(t=t - T_REF, y=y, s=s, psi=psi, f=f)


def base(d, order=1):
    """Single star (5 params); order 2 adds acceleration (7), 3 adds jerk (9)."""
    S, C, t = np.sin(d["psi"]), np.cos(d["psi"]), d["t"]
    cols = [S, C, d["f"]]
    for k in range(1, order + 1):
        cols += [S * t**k, C * t**k]
    return np.array(cols).T


def kepler(M, e):
    E = M + e * np.sin(M) * (1 + e * np.cos(M))
    for _ in range(30):
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E -= np.clip(dE, -1, 1)
        if np.max(np.abs(dE)) < 1e-11:
            break
    return E


def orbit_cols(d, P, e, Tp):
    """Columns for Thiele-Innes B, G, A, F. P and Tp in years."""
    E = kepler(2 * np.pi * (((d["t"] - Tp) / P) % 1), e)
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    S, C = np.sin(d["psi"]), np.cos(d["psi"])
    return np.array([S * X, S * Y, C * X, C * Y]).T


def lsq(A, y, w):
    p, *_ = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)
    return p, float(np.sum(((y - A @ p) * w) ** 2))


def campbell(B, G, A, F):
    u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
    a = np.sqrt(u + np.sqrt(max((u + v) * (u - v), 0)))
    return a, np.degrees(np.arccos(np.clip(v / a**2, -1, 1)))


def period_scan(d, w, pmin=0.03, pmax=9.0, over=4):
    """Chi2 of a circular orbit on a uniform frequency grid."""
    f = np.arange(1 / pmax, 1 / pmin, 1 / (over * np.ptp(d["t"])))
    B0 = base(d) * w[:, None]
    Q, _ = np.linalg.qr(B0)
    r0 = d["y"] * w
    r0 = r0 - Q @ (Q.T @ r0)
    S, C = np.sin(d["psi"]) * w, np.cos(d["psi"]) * w
    chi = np.empty(len(f))
    for k in range(0, len(f), 512):
        ph = 2 * np.pi * f[k:k + 512, None] * d["t"]
        c, s = np.cos(ph), np.sin(ph)
        M = np.stack([S * c, S * s, C * c, C * s], axis=2)
        M = M - np.einsum("ij,kjl->kil", Q @ Q.T, M)
        g = np.einsum("kil,i->kl", M, r0)
        H = np.einsum("kil,kim->klm", M, M) + 1e-9 * np.eye(4)
        chi[k:k + 512] = r0 @ r0 - np.einsum("kl,kl->k", g, np.linalg.solve(H, g[..., None])[..., 0])
    return 1 / f, chi


def fit(d, w=None, starts=None, npeak=6):
    """Best Keplerian orbit. `starts`: optional [(P, e, Tp)] to skip the global search."""
    w = 1 / d["s"] if w is None else w
    y, B0 = d["y"], base(d)

    def res(q):
        A = np.hstack([B0, orbit_cols(d, np.exp(q[0]), q[1], q[2] * np.exp(q[0]))])
        return (y - A @ lsq(A, y, w)[0]) * w

    if starts is None:
        P, chi = period_scan(d, w)
        idx, starts = np.argsort(chi), []
        chosen = []
        for i in idx:
            if all(abs(i - j) > 4 for j in chosen):
                chosen.append(i)
            if len(chosen) == npeak:
                break
        for i in chosen:
            trial = [(np.sum(res([np.log(P[i]), e, ph]) ** 2), P[i], e, ph)
                     for e in (0.05, 0.4, 0.75) for ph in np.arange(0, 1, 0.125)]
            trial.sort()
            starts += [x[1:] for x in trial[:2]]
    else:
        starts = [(p, e, tp / p) for p, e, tp in starts]
    best = None
    for P0, e0, ph in starts:
        try:
            r = least_squares(res, [np.log(P0), min(e0, 0.97), ph], x_scale=[0.02, 0.1, 0.1],
                              bounds=([np.log(0.02), 0, -np.inf], [np.log(15), 0.985, np.inf]), max_nfev=80)
        except (ValueError, np.linalg.LinAlgError):
            continue
        if best is None or r.cost < best.cost:
            best = r
    if best is None:
        return None
    P, e, Tp = np.exp(best.x[0]), best.x[1], best.x[2] * np.exp(best.x[0])
    A = np.hstack([B0, orbit_cols(d, P, e, Tp)])
    p, chi2 = lsq(A, y, w)
    a0, inc = campbell(*p[5:9])
    return dict(P=P, e=e, Tp=Tp, a0=a0, inc=inc, plx=p[2], chi2=chi2, n=len(y), lin=p,
                fm=(a0 / p[2]) ** 3 / P**2 if p[2] > 0 else np.nan)


def vet(d, P_cat=None, nboot=60, seed=1):
    """Test an orbit. Everything is refitted from the epoch data; nothing is
    seeded with the catalogue orbit, so agreement with P_cat is independent evidence."""
    w = 1 / d["s"]
    n = len(d["y"])
    best = fit(d)
    if best is None:
        return None
    # common error inflation so the orbit has reduced chi2 = 1 (conservative for the null models)
    k = max(1.0, best["chi2"] / (n - 12))
    chi = {o: lsq(base(d, o), d["y"], w)[1] for o in (1, 2, 3)}
    out = dict(best)
    out["red_chi2"] = best["chi2"] / (n - 12)
    for o, name in ((1, "single"), (2, "accel"), (3, "jerk")):
        out["dbic_" + name] = (chi[o] - best["chi2"]) / k - (12 - (3 + 2 * o)) * np.log(n)
    # bootstrap: resample transits, redo the GLOBAL period search each time
    rng, Ps, As, Fs = np.random.default_rng(seed), [], [], []
    for _ in range(nboot):
        c = np.bincount(rng.integers(0, n, n), minlength=n)
        m = c > 0
        b = fit({q: v[m] for q, v in d.items()}, w[m] * np.sqrt(c[m]), npeak=3)
        if b:
            Ps.append(b["P"]); As.append(b["a0"]); Fs.append(b["fm"])
    Ps, As, Fs = map(np.array, (Ps, As, Fs))
    out["boot_P"] = float(np.mean(np.abs(np.log(Ps / best["P"])) < 0.1))
    q = np.nanpercentile(As, [16, 84])
    out["boot_a_relerr"] = float((q[1] - q[0]) / 2 / best["a0"])
    out["fm16"], out["fm84"] = map(float, np.nanpercentile(Fs, [16, 84]))
    out["cycles"] = float(np.ptp(d["t"]) / best["P"])
    ph = np.sort(((d["t"] - best["Tp"]) / best["P"]) % 1)
    out["max_gap"] = float(np.max(np.diff(np.append(ph, ph[0] + 1))))
    if P_cat:
        out["P_ratio"] = best["P"] * 365.25 / P_cat
    return out
