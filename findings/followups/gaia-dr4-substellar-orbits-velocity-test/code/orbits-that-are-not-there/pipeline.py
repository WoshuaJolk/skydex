"""Velocity test of all Gaia DR4 astrometric orbits, and the search for warning signs that need no velocities.

Run the stages in order from an empty working directory (reads only the needed columns of about 530 GB of public files; about 10 GB stays on disk):
  python3 pipeline.py fetch      Gaia DR4 bulk files, only the columns and stars that are needed
  python3 pipeline.py orbits     orbits and their covariances as arrays
  python3 pipeline.py test       REAL / FALSE / undecided for every orbit with 8 or more velocities, and for borrowed orbits
  python3 pipeline.py features   one row of catalogue columns per orbit, none of them from spectra
  python3 pipeline.py model      warning signs: fit on 70% of the stars, score once on the rest and on companions below 80 Jupiter masses
  python3 pipeline.py apogee     the same test with APOGEE visits (needs apogee_visits.csv, see apogee())
  python3 pipeline.py dark       dark companions of the GAMS list, Gaia velocities only
Needs numpy, pandas, pyarrow, requests, numba, lightgbm, scikit-learn.
"""
import glob, io, json, os, re, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, pyarrow.parquet as pq
from numba import njit
import velocity_check as vc

CDN, LIST = "https://cdn.gea.esac.esa.int/", "https://gaia-dr4.eu-1.cdn77-storage.com/"
KIND = {"Orbital": 0, "OrbitalAlternative": 1, "OrbitalPoorlyConstrained": 2, "AstroSpectroSB1": 3}
LIGHT = 0.0764                                       # 80 Jupiter masses in Suns, compared with m2_lower
ORBIT = ("solution_type subtype gof significance efficiency bic obj_func_value correlations astrometric_n_obs_al astrometric_n_good_obs_al ra_error dec_error "
         "parallax parallax_error pmra_error pmdec_error period period_error t_periastron t_periastron_error eccentricity eccentricity_error inclination "
         "inclination_error arg_periastron arg_periastron_error semi_major_axis semi_major_axis_error astrometric_jitter tuwe").split()
STAR = ("l b phot_g_mean_mag bp_rp ruwe astrometric_excess_noise astrometric_gof_al astrometric_matched_transits visibility_periods_used astrometric_sigma5d_max "
        "ipd_gof_harmonic_amplitude ipd_frac_multi_peak ipd_frac_odd_win ipd_frac_high_gof blended phot_g_mean_flux_over_error ecl_lat ag").split()
SPUR = ("astro_circ_freq astro_circ_freq_fap astro_circ_scanangle_freq_offset astro_circ_scanangle_freq_fap astro_scanangle_ampl35 astro_scanangle_sig35 "
        "astro_scanangle_sig3 astro_scanangle_sig5 astro_scanangle_red_chi2 phot_g_freq phot_g_freq_fap phot_g_corr_exf phot_g_corr_ipd phot_g_scanangle_sig24 "
        "phot_g_scanangle_sig2 phot_g_scanangle_sig4").split()
RVS = "rv_validity_flag radial_velocity radial_velocity_error obs_time_rv".split()
TABLES = dict(orb=("Non-single_stars/NssTwoBodyOrbit", ORBIT), mass=("Non-single_stars/NssMasses", ["m2_lower", "combination_method"]),
              star=("GaiaSourceWithRv", STAR), spur=("SpuriousSignal", SPUR), rvs=("Spectroscopy/RvsEpochParametersSingle", RVS))


# ---------------------------------------------------------------- downloads
class Remote(io.RawIOBase):
    """Read-only file over HTTP range requests, so that parquet columns can be read without the whole file."""
    def __init__(s, url, size):
        import requests; s.s, s.url, s.size, s.p = requests.Session(), url, size, 0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = {0: 0, 1: s.p, 2: s.size}[w] + o; return s.p
    def read(s, n=-1):
        n = s.size - s.p if n < 0 else n
        if n == 0: return b""
        for _ in range(6):
            try:
                r = s.s.get(s.url, headers={"Range": f"bytes={s.p}-{s.p + n - 1}"}, timeout=90)
                if r.status_code == 206 and len(r.content) == n: s.p += n; return r.content
            except Exception: pass
            time.sleep(2)
        raise IOError(s.url)


def listing(prefix):
    import requests; tok, out = "", []
    while True:
        x = requests.get(LIST, params={"list-type": 2, "prefix": prefix, **({"continuation-token": tok} if tok else {})}, timeout=60).text
        out += [(k, int(z)) for k, z in zip(re.findall(r"<Key>([^<]*)", x), re.findall(r"<Size>(\d+)", x)) if k.endswith(".parquet")]
        m = re.search(r"<NextContinuationToken>([^<]*)", x)
        if not m: return out
        tok = m.group(1)


def member(ids, s):
    """Which of s are in the sorted array ids; fast because the files are sorted by source_id."""
    if not len(s): return np.zeros(0, bool)
    w = ids[np.searchsorted(ids, s.min()):np.searchsorted(ids, s.max(), "right")]
    return w[np.minimum(np.searchsorted(w, s), len(w) - 1)] == s if len(w) else np.zeros(len(s), bool)


def grab(a):
    name, key, size, cols = a; out = f"{name}/{os.path.basename(key)}"
    if os.path.exists(out): return
    f = pq.ParquetFile(Remote(CDN + key, size), pre_buffer=False)
    if name == "orb":
        d = f.read(columns=["source_id"] + cols).to_pandas(); d = d[d.solution_type.isin(KIND)]
    else:
        i = np.where(member(np.load("ids.npy"), f.read(columns=["source_id"]).column(0).to_numpy()))[0]
        d = f.read(columns=["source_id"] + cols).take(i).to_pandas()
    d.to_parquet(out + ".part"); os.rename(out + ".part", out)


def fetch():
    for name, (path, cols) in TABLES.items():
        os.makedirs(name, exist_ok=True); L = [(name, k, z, cols) for k, z in listing(f"Gaia/gdr4/{path}/data/")]
        with ProcessPoolExecutor(8) as ex: list(ex.map(grab, L, chunksize=2))
        if name == "orb": np.save("ids.npy", np.unique(np.concatenate([pq.read_table(f, columns=["source_id"]).column(0).to_numpy() for f in glob.glob("orb/*.parquet")])))
        print(name, len(L), "files")


# ---------------------------------------------------------------- orbits as arrays
def orbits():
    P = vc.PAR; out = dict(sid=[], sol=[], mu=[], sd=[], L=[])
    for f in sorted(glob.glob("orb/*.parquet")):
        d = pd.read_parquet(f, columns=["source_id", "solution_type", "correlations"] + P + [p + "_error" for p in P]); d = d[d.solution_type.isin(KIND)]
        for kind, x in d.groupby("solution_type"):
            n, k = vc.IDX[kind][0], list(vc.IDX[kind][1:]); c = np.nan_to_num(np.stack(x.correlations.values).astype(float)); i, j = np.triu_indices(n, 1); o = np.lexsort((i, j))
            m = np.zeros((len(x), n, n)); m[:, i[o], j[o]] = c; m = m + m.transpose(0, 2, 1); m[:, range(n), range(n)] = 1
            w, v = np.linalg.eigh(m[:, k][:, :, k]); s = x[[p + "_error" for p in P]].values.astype(float); s = np.where(np.isfinite(s) & (s < 1e5), s, 0); s[:, 2] = np.minimum(s[:, 2], 180)
            for key, val in (("sid", x.source_id.values), ("sol", np.full(len(x), KIND[kind], "i1")), ("mu", x[P].values.astype(float)), ("sd", s), ("L", (v * np.sqrt(np.clip(w, 0, None))[:, None]).astype("f4"))): out[key].append(val)
    o = np.lexsort((np.concatenate(out["sol"]), np.concatenate(out["sid"])))
    for k, v in out.items(): np.save(f"o_{k}.npy", np.concatenate(v)[o])
    print(len(o), "orbits")


# ---------------------------------------------------------------- the test (same rule as velocity_check.py, compiled)
@njit(cache=True)
def curve(x, t, out):
    p, a, w, i, e, P, T = x; e = min(max(e, 0.0), 0.97); w = np.radians(w); K = vc_AU * (a / p) * abs(np.sin(np.radians(i))) / (P / 365.25) / np.sqrt(1 - e * e); cw, sw = np.cos(w), np.sin(w)
    for j in range(len(t)):
        M = (2 * np.pi * (t[j] - T) / P + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
        for _ in range(12):
            d = min(max((E - e * np.sin(E) - M) / (1 - e * np.cos(E)), -1.0), 1.0); E -= d
            if abs(d) < 1e-7: break
        c = np.cos(E); r = 1 - e * c; out[j] = K * ((c - e) / r * cw - np.sqrt(1 - e * e) * np.sin(E) / r * sw + e * cw)
    return K

vc_AU = vc.AU

@njit(cache=True)
def sums(m, v, w):
    W = w.sum(); mb, vb = (w * m).sum() / W, (w * v).sum() / W
    return (w * (m - mb) ** 2).sum(), (w * (m - mb) * (v - vb)).sum(), (w * (v - vb) ** 2).sum()

@njit(cache=True)
def draw(mu, sd, L, z, n):
    X = np.empty((n, 7)); X[0] = mu; k = 1
    for q in range(len(z)):
        if k >= n: break
        for i in range(7): X[k, i] = mu[i] + (L[i] * z[q]).sum() * sd[i]
        if 0 <= X[k, 4] < 0.97 and X[k, 0] > 0 and X[k, 1] > 0 and X[k, 5] > 0: k += 1
    return X[:k]

@njit(cache=True)
def step(X, t, v, w):
    n = len(X); out = np.empty(len(t)); K = np.empty(n); cb = 1e300; u = e = c0 = 0.0
    for k in range(n):
        K[k] = curve(X[k], t, out); a, b, c0 = sums(out, v, w); a = max(a, 1e-30); c = c0 - b * b / a
        if c < cb: cb = c; u = abs(b) / a * K[k]; e = K[k] / np.sqrt(a)
    q = np.sqrt(max(1.0, cb / max(1, len(v) - 2))); K = np.sort(K); ex = c0 - (len(v) - 1); rho = 1 - max(0.0, cb - (len(v) - 2)) / ex if ex > 0 else 0.0
    return u, e * q, q, c0, cb, K[int(.1 * (n - 1))], K[int(.5 * (n - 1))], rho

RES = "u e q cnone cbest K10 K50 rho".split()

def orbit_arrays(): return {k: np.load(f"o_{k}.npy", mmap_mode="r") for k in ("sid", "sol", "mu", "sd", "L")}

def one_file(a):
    """All orbits of the stars in one velocity file; limit = largest useful instrument error on the speed ratio."""
    fn, limit, nd = a; O = orbit_arrays(); d = pd.read_parquet(fn, columns=["source_id"] + RVS); d.columns = ["source_id", "ok", "v", "s", "t"]
    v, s = d.v.values.astype(float), d.s.values.astype(float); k = (d.ok.values == True) & np.isfinite(v) & (s > 0); d, v, s = d[k], v[k], s[k]
    if not len(d): return None
    t = d.t.values - 2457936.875 + 2455197.5; u, i0, n = np.unique(d.source_id.values, return_index=True, return_counts=True); A, B = np.searchsorted(O["sid"], [u[0], u[-1] + 1])
    sid, sol, mu, sd = [np.array(O[c][A:B]) for c in ("sid", "sol", "mu", "sd")]; L = np.array(O["L"][A:B]).astype(float); Z = np.random.default_rng(2).standard_normal((4 * nd, 7)); rng = np.random.default_rng(int(u[0]) % 2 ** 32); out, pool = [], []
    for g, a0, m in zip(u, i0, n):
        if m < 8: continue
        T, V, S = vc.clean(t[a0:a0 + m], v[a0:a0 + m], s[a0:a0 + m]); w = 1 / S ** 2; c = np.empty(len(V)); lo = np.searchsorted(sid, g)
        while len(V) >= 8 and lo < len(sid) and sid[lo] == g:
            if mu[lo][0] > 0 and np.isfinite(mu[lo]).all():
                K = curve(mu[lo], T, c); p = sums(c, V, w)[0]
                if p > 1 / limit ** 2:
                    r = [g, sol[lo], len(V), 1 / np.sqrt(p), *step(draw(mu[lo], sd[lo], L[lo], Z, nd), T, V, w)]
                    if len(pool) >= 20:                              # control: another star's orbit, scaled to the same predicted speed
                        y = pool[rng.integers(len(pool))]; Y = draw(mu[y], sd[y], L[y], Z, nd); Y[:, 1] *= K / max(curve(Y[0], T, c), 1e-9); q = sums((curve(Y[0], T, c), c)[1], V, w)[0]; r += [1 / np.sqrt(max(q, 1e-9)), *step(Y, T, V, w)]
                    else: r += [np.nan] * 9
                    pool.append(lo); out.append(r)
            lo += 1
    return pd.DataFrame(out, columns=["source_id", "sol", "n", "s0"] + RES + ["bs0"] + ["b" + c for c in RES])

def test():
    F = sorted(glob.glob("rvs/*.parquet"), key=os.path.getsize, reverse=True)
    with ProcessPoolExecutor() as ex: r = pd.concat([x for x in ex.map(one_file, [(f, .25, 128) for f in F]) if x is not None and len(x)], ignore_index=True)
    r["real"], r["false"] = vc.verdict(r); b = r[[c for c in r if c[0] == "b"]].rename(columns=lambda c: c[1:]); r["breal"], r["bfalse"] = vc.verdict(b); r.to_parquet("verdicts.parquet")
    for lim in (.06, .12):
        a, sb = r[(r.s0 < lim) & (r.sol < 3)], r[(r.s0 < lim) & (r.sol == 3)]; bo = a[a.bs0 < lim]
        print(f"s0 < {lim}: {len(a)} orbits, real {a.real.sum()}, false {a.false.sum()} | orbits that used velocities {sb.real.mean():.4f} real {sb.false.mean():.4f} false | borrowed {bo.breal.mean():.3f} real {bo.bfalse.mean():.3f} false")


# ---------------------------------------------------------------- warning signs
def features():
    rd = lambda name: pd.concat([pd.read_parquet(f) for f in glob.glob(name + "/*.parquet")], ignore_index=True)
    o = pd.concat([pd.read_parquet(f, columns=["source_id"] + [c for c in ORBIT if c != "correlations"]) for f in glob.glob("orb/*.parquet")], ignore_index=True); o = o[o.solution_type.isin(KIND)]
    m = rd("mass"); m = m[m.combination_method.isin(["ORBITAL_M1", "ORBITAL_LIA_M1", "ORBITAL_SB1_M1", "ASTROSPECTROSB1_M1"])].sort_values("m2_lower").drop_duplicates("source_id")[["source_id", "m2_lower"]]
    o = o.merge(rd("star")[["source_id"] + STAR], on="source_id", how="left").merge(rd("spur")[["source_id"] + SPUR], on="source_id", how="left").merge(m, on="source_id", how="left"); o["sol"] = o.solution_type.map(KIND).astype("i1")
    o["MG"] = o.phot_g_mean_mag + 5 * np.log10(o.parallax.clip(1e-3) / 100); o["plx_snr"] = o.parallax / o.parallax_error; o["rel_period_error"] = o.period_error / o.period
    o["fm"] = np.log10((o.semi_major_axis / o.parallax.clip(1e-3)) ** 3 / (o.period / 365.25) ** 2); o["circ_df"] = abs(o.astro_circ_freq * o.period - 1); o["a_over_sigma5d"] = o.semi_major_axis / o.astrometric_sigma5d_max; o["jit_over_a"] = o.astrometric_jitter / o.semi_major_axis
    o["good_frac"] = o.astrometric_n_good_obs_al / o.astrometric_n_obs_al; o["abs_ecl_lat"] = abs(o.ecl_lat); o["abs_b"] = abs(o.b); o["sin_i"] = np.sin(np.radians(o.inclination)); o["orbits_covered"] = 2002 / o.period; o["is_circ"] = (o.subtype == "Circular") * 1.0; o["blend"] = o.blended.astype(float)
    o["fold"] = ((o.source_id.values.astype("u8") * np.uint64(11400714819323198485)) >> np.uint64(40)) % np.uint64(10); o.to_parquet("features.parquet"); print(o.shape)

def model():
    import lightgbm as lgb; from sklearn.metrics import roc_auc_score as auc
    v = pd.read_parquet("verdicts.parquet"); v = v[(v.sol < 3) & (v.s0 < .12)]; d = pd.read_parquet("features.parquet").merge(v[["source_id", "sol", "real", "false"]], on=["source_id", "sol"]); d = d[d.real | d.false]
    X = [c for c in d if c not in ("source_id", "solution_type", "subtype", "blended", "m2_lower", "fold", "real", "false")]; f = lambda q: q[X].astype("f4").replace([np.inf, -np.inf], np.nan)
    par = dict(objective="binary", learning_rate=.05, num_leaves=63, min_data_in_leaf=60, feature_fraction=.5, bagging_fraction=.8, bagging_freq=1, lambda_l2=5, verbose=-1, seed=1)
    light = d.m2_lower < LIGHT; tr, keep = d[(d.fold >= 3) & ~light], d[(d.fold < 3) & ~light]; m = lgb.train(par, lgb.Dataset(f(tr), tr.real * 1), 317); per = lgb.train({**par, "num_leaves": 15, "min_data_in_leaf": 200, "feature_fraction": 1}, lgb.Dataset(tr[["period"]].astype("f4"), tr.real * 1), 120)
    for name, q in (("kept aside", keep), ("below 80 Jupiter masses", d[light])):
        p = m.predict(f(q)); print(name, len(q), "orbits,", q.false.sum(), "false; area", dict(all_columns=round(auc(q.real, p), 3), period_only=round(auc(q.real, per.predict(q[["period"]].astype("f4"))), 3), size_over_error=round(auc(q.real, q.significance), 3)))
        for t, w in (("any orbit", q.period > 0), ("tilt known to 4.3 deg", q.inclination_error <= 4.29), ("tilt error above 4.3 deg", q.inclination_error > 4.29), ("size below 5 sigma", q.significance < 5), ("1600-1900 d", q.period.between(1600, 1900)), ("3-10 d", q.period.between(3, 10)), ("RUWE given, <= 1.11", q.ruwe <= 1.11), ("under 3 d", q.period < 3)): print(f"   {t:26s} {w.sum():6d} tested, {q.false[w].mean():.3f} false")


# ---------------------------------------------------------------- APOGEE and the dark companions
def apogee():
    """apogee_visits.csv: source_id (Gaia DR4), t (JD), v, s in km/s, from SDSS DR20 allVisit_MADGICS_th or mwm_apogee_allvisit, SNR above 10, matched through dr3_neighbourhood."""
    d = pd.read_csv("apogee_visits.csv"); O = {k: np.array(x) for k, x in orbit_arrays().items() if k in ("sid", "sol")}; A = orbit_arrays(); Z = np.random.default_rng(3).standard_normal((1600, 7)); out = []
    for g, x in d.groupby("source_id"):
        t, v, s = x.t.values - vc.T0, x.v.values, x.s.values; lo = np.searchsorted(O["sid"], g)
        if len(t) < 3 or np.ptp(t) < 5: continue
        while lo < len(O["sid"]) and O["sid"][lo] == g:
            c = np.empty(len(t)); curve(np.array(A["mu"][lo]), t, c); p = sums(c, v, 1 / s ** 2)[0]
            if p > 1 / .12 ** 2: out.append([g, O["sol"][lo], len(t), 1 / np.sqrt(p), *step(draw(np.array(A["mu"][lo]), np.array(A["sd"][lo]), np.array(A["L"][lo]).astype(float), Z, 400), t, v, 1 / s ** 2)])
            lo += 1
    r = pd.DataFrame(out, columns=["source_id", "sol", "n", "s0"] + RES); r["real"], r["false"] = vc.verdict(r); g = pd.read_parquet("verdicts.parquet"); g = g[g.s0 < .12].set_index(["source_id", "sol"])[["real", "false"]].add_prefix("gaia_")
    r = r.join(g, on=["source_id", "sol"]); r = r[r.sol < 3]; print(r.groupby(["gaia_real", "gaia_false"], dropna=False)[["real", "false"]].agg(["sum", "size"]))

def dark():
    """Orbits whose companion cannot be an ordinary star or a close pair (GAMS, Shahaf et al.): the velocities must match the full predicted speed."""
    x = vc.archive("https://tap.gams-triage.org/tap/sync", dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=100000, QUERY="select source_id,nss_solution_type,status,q_nss41_orbit_cuts,m1,q_min,period from gams_dr4.catalog_default where p_tr<0.1"))
    g = pd.read_csv(io.StringIO(x)); g = g[(g.status == "ok") & g.q_nss41_orbit_cuts.astype(bool)]; g["sol"] = g.nss_solution_type.map(KIND); g = g[g.sol < 3]; O = orbit_arrays(); sid = np.array(O["sid"]); Z = np.random.default_rng(7).standard_normal((1000, 7)); ids = np.sort(g.source_id.values); out = []
    R = pd.concat([q[member(ids, q.source_id.values)] for q in (pd.read_parquet(f, columns=["source_id"] + RVS) for f in glob.glob("rvs/*.parquet"))]); G = dict(list(R.groupby("source_id")))
    for _, r in g.iterrows():
        q = G.get(r.source_id)
        if q is None: continue
        q = q[(q.rv_validity_flag == True) & (q.radial_velocity_error > 0)]
        if len(q) < 8: continue
        t, v, s = vc.clean(q.obs_time_rv.values.astype(float) + 2455197.5 - vc.T0, q.radial_velocity.values.astype(float), q.radial_velocity_error.values.astype(float)); lo = np.searchsorted(sid, r.source_id)
        while O["sol"][lo] != r.sol: lo += 1
        X = draw(np.array(O["mu"][lo]), np.array(O["sd"][lo]), np.array(O["L"][lo]).astype(float), Z, 200)
        def fit(k, w):
            c = np.empty(k.sum()); a = np.array([(curve(y, t[k], c), sums(c, v[k], w[k]))[1] for y in X]); A = abs(a[:, 1]) / a[:, 0]; E = a[:, 0] ** -.5; chi = a[:, 2] - a[:, 1] ** 2 / a[:, 0]; p = np.exp(-.5 * (chi - chi.min())) * E; p /= p.sum(); m = (p * A).sum(); l = -.5 * (a[:, 0] - 2 * abs(a[:, 1]))
            return m, np.sqrt((p * (E ** 2 + (A - m) ** 2)).sum()), l.max() + np.log(np.exp(l - l.max()).mean()) - np.log(2), chi.min(), (a[:, 2] + a[:, 0] - 2 * abs(a[:, 1])).min()
        every = np.ones(len(t), bool); w = 1 / s ** 2; w = w / max(1, fit(every, w)[3] / (len(t) - 2)); A, E, B, free, full = fit(every, w); ok = E < .33 and abs(A - 1) < 2 * E and A / E > 4 and B > 8 and full - free < 9
        if ok:
            for j in range(len(t)): k = every.copy(); k[j] = False; z = fit(k, w); ok &= z[0] / z[1] > 3 and abs(z[0] - 1) < 3 * z[1] and z[2] > 5
        out.append([r.source_id, r.period, r.m1, r.m1 * r.q_min, len(t), A, E, B, ok, E < .25 and A < .5 and (1 - A) / E > 4])
    r = pd.DataFrame(out, columns="source_id period m1 m2_min n A A_err lnB confirmed refuted".split()); r.to_csv("dark.csv", index=False); print(len(r), "with velocities,", (r.A_err < .33).sum(), "testable,", r.confirmed.sum(), "confirmed,", r.refuted.sum(), "refuted")


if __name__ == "__main__":
    globals()[sys.argv[1]]()
