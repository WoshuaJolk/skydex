"""01_select.py — pair table + predecessor targets + contamination flags + positive controls
for program 1062 (EDFS) persistence measurement. Implements work/muse_edfpersistence/RULES.md
(frozen 2026-12-14) exactly. Catalogues: cached L4 parquets at work/transients/cat/1062
(read-only reuse); no downloads.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

ROOT = os.environ.get("SKY_ROOT", ".")
OUT = ROOT + "/work/muse_edfpersistence/"
CAT = ROOT + "/work/transients/cat/1062/"
SEED = 20261214
rng = np.random.default_rng(SEED)

E = pd.read_csv(ROOT + "/data/index/exposures_1062.csv").sort_values("mjd_mid").reset_index(drop=True)
E["date"] = E["start"].str.slice(0, 10)
E["filtl"] = E["filt"].str.lower()

def catpath(exp, filtl):
    return "%s%s_%s.parquet" % (CAT, exp, filtl)

COLS = ["det", "x_psf", "y_psf", "ra", "dec", "kron_flux", "psf_flux",
        "aper02_flux", "aper04_flux", "aper04_flux_err", "image_flags"]

def loadcat(exp, filtl):
    f = catpath(exp, filtl)
    if not os.path.exists(f):
        raise FileNotFoundError(f)
    t = pd.read_parquet(f, columns=COLS)
    t["det"] = t["det"].astype(int)
    t["image_flags"] = t["image_flags"].astype(int)
    return t

def psep(ra1, dec1, ra2, dec2):
    return float(np.hypot((ra1 - ra2) * np.cos(np.radians(dec1)), dec1 - dec2) * 3600.0)

# ---------------- pairs (frozen definition) ----------------
pairs = []
for (date, filt), g in E.groupby(["date", "filtl"], sort=True):
    g = g.sort_values("mjd_mid").reset_index(drop=True)
    assert len(g) == 8
    groups = [g.iloc[2 * k:2 * k + 2] for k in range(4)]
    for gr in groups:  # same-pointing repeat assert
        assert psep(gr.ra_ref.iloc[0], gr.dec_ref.iloc[0], gr.ra_ref.iloc[1], gr.dec_ref.iloc[1]) < 1.0
    for k in range(3):
        pred, s1, s2 = groups[k].iloc[1], groups[k + 1].iloc[0], groups[k + 1].iloc[1]
        shift = psep(groups[k].ra_ref.iloc[0], groups[k].dec_ref.iloc[0],
                     groups[k + 1].ra_ref.iloc[0], groups[k + 1].dec_ref.iloc[0])
        gap1 = (pd.Timestamp(s1.start) - pd.Timestamp(pred.start)).total_seconds() / 60.0
        gap2 = (pd.Timestamp(s2.start) - pd.Timestamp(s1.start)).total_seconds() / 60.0
        ok = (shift > 60) and (0 < gap1 < 15) and (0 < gap2 < 15) and \
             abs(pred.exptime - s1.exptime) <= 0.02 * pred.exptime
        if not ok:
            continue
        # far-lag candidate: 7th same-filter exposure (block-3 second-visited pointing, first exposure)
        cand = g.iloc[6]
        is_dup = (str(cand.exp) == str(s1.exp))
        # last direct illumination of the pred pixel: last exposure on this date at the pred
        # pointing family (<30") after pred, else pred itself
        gd = g  # same date+filter; need whole-date table for family search
        date_tab = E[E.date == date].sort_values("mjd_mid").reset_index(drop=True)
        pred_mjd = float(date_tab.set_index("exp").loc[str(pred.exp), "mjd_mid"])
        d = np.array([psep(r.ra_ref, r.dec_ref, pred.ra_ref, pred.dec_ref) for r in date_tab.itertuples()])
        fam = date_tab[(d < 30) & (date_tab.mjd_mid > pred_mjd)]
        last_illum_mjd = float(fam.iloc[-1].mjd_mid) if len(fam) else pred_mjd
        cand_mjd = float(date_tab.set_index("exp").loc[str(cand.exp), "mjd_mid"])
        n_between = int(((date_tab.mjd_mid > last_illum_mjd) & (date_tab.mjd_mid <= cand_mjd)).sum())
        has_far = (not is_dup) and (n_between >= 3)
        # block index: 1 for the first 4-exposure group pair of the date's first half, etc.
        # assign: k==0 pairs from groups 0->1; k==2 pairs from groups 2->3 (block 3)
        block = 3 if k == 2 else None  # filled below
        pairs.append(dict(date=date, filt=str(filt), exptime=float(pred.exptime), k=k,
                          pred_exp=str(pred.exp), lag1_exp=str(s1.exp), lag2_exp=str(s2.exp),
                          pred_start=str(pred.start), lag1_start=str(s1.start),
                          shift_arcsec=shift, gap1_min=gap1, gap2_min=gap2,
                          cand_far=str(cand.exp), cand_is_lag1=bool(is_dup),
                          n_exp_after_last_illum=n_between, has_far=bool(has_far),
                          pred_ra=float(pred.ra_ref), pred_dec=float(pred.dec_ref)))
P = pd.DataFrame(pairs).sort_values(["date", "filt", "k"]).reset_index(drop=True)
assert len(P) == 24, len(P)
# block tag: the k==2 pair of each (date,filt) is the block-3 pair; k==0 pairs are block 1 or 2
def block_of(r):
    if r.k == 2:
        return 3
    # block 1 = filters F062,F106,F129 (first three in time); block 2 = F158,F184,F087
    return 1 if r.filt in ("f062", "f106", "f129") else 2
P["block"] = P.apply(block_of, axis=1)
P["pair_id"] = ["p%02d" % i for i in range(len(P))]
# far-lag detector rotation among pairs that have a far-lag (frozen: block = faridx mod 3)
far_idx = {pid: i for i, pid in enumerate(P[P.has_far].pair_id)}
P["farlag_exp"] = ""
P["farlag_dets"] = ""
for i, r in P.iterrows():
    if r.has_far:
        b = far_idx[r.pair_id] % 3
        P.loc[i, "farlag_exp"] = r.cand_far
        P.loc[i, "farlag_dets"] = ",".join(str(d) for d in range(1 + 6 * b, 7 + 6 * b))
P.drop(columns=["cand_far", "cand_is_lag1"]).to_csv(OUT + "pairs.csv", index=False)
print("pairs:", len(P), "with far-lag:", int(P.has_far.sum()))
print(P.groupby(["block", "filt"]).size().to_string())

# ---------------- targets + flags ----------------
BINS = [(-99, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21)]
targets, controls = [], []
cat_cache = {}
def getcat(exp, filt):
    key = (exp, filt)
    if key not in cat_cache:
        cat_cache[key] = loadcat(exp, filt)
    return cat_cache[key]

def iso_flag(p):  # p: pred rows for one detector, finite xy, kron>0
    xy = np.c_[p.x_psf, p.y_psf]
    tree = cKDTree(xy)
    idxs = tree.query_ball_point(xy, 12.0)
    kron = p.kron_flux.to_numpy()
    iso = np.ones(len(p), bool)
    for k, m in enumerate(idxs):
        for j in m:
            if j != k and kron[j] > 0.01 * kron[k]:
                iso[k] = False
                break
    return iso

def contam_flag(p, succ, det, radius):
    """flag targets whose pixel has a real successor source: within radius px with
    aper04 > 0.005*pred_kron and aper04 > 10*aper04_err"""
    out = np.zeros(len(p), bool)
    s = succ[(succ.det == det) & np.isfinite(succ.x_psf) & np.isfinite(succ.y_psf)]
    if not len(s):
        return out
    st = cKDTree(np.c_[s.x_psf, s.y_psf])
    d, j = st.query(np.c_[p.x_psf, p.y_psf], distance_upper_bound=radius)
    ok = np.isfinite(d)
    if ok.any():
        ap = s.aper04_flux.to_numpy()[np.minimum(j[ok], len(s) - 1)]
        er = s.aper04_flux_err.to_numpy()[np.minimum(j[ok], len(s) - 1)]
        bad = (ap > 0.005 * p.kron_flux.to_numpy()[ok]) & (ap > 10 * np.maximum(er, 0))
        ii = np.nonzero(ok)[0]
        out[ii[bad]] = True
    return out

for i, r in P.iterrows():
    pred = getcat(r.pred_exp, r.filt)
    s1 = getcat(r.lag1_exp, r.filt)
    s2 = getcat(r.lag2_exp, r.filt)
    far = getcat(r.farlag_exp, r.filt) if r.farlag_exp else None
    far_dets = [int(x) for x in r.farlag_dets.split(",")] if r.farlag_dets else []
    pc_dets = [1 + (i * 5 + k * 6) % 18 for k in range(3)]
    for det in range(1, 19):
        p = pred[(pred.det == det) & np.isfinite(pred.x_psf) & np.isfinite(pred.y_psf) & (pred.kron_flux > 0)].copy()
        if not len(p):
            continue
        p = p[(p.x_psf > 25) & (p.x_psf < 4063) & (p.y_psf > 25) & (p.y_psf < 4063)]
        if not len(p):
            continue
        p["ab"] = 31.4 - 2.5 * np.log10(p.kron_flux)
        p = p.reset_index(drop=True)
        p["iso"] = iso_flag(p)
        p = p[p.iso].reset_index(drop=True)
        if not len(p):
            continue
        p["contam1"] = contam_flag(p, s1, det, 2.5)
        p["contam2"] = contam_flag(p, s2, det, 2.5)
        p["interv_cat"] = contam_flag(p, s1, det, 3.0)   # lag-2 rows: intervening exposure rule
        p["contamF"] = contam_flag(p, far, det, 2.5) if (far is not None and det in far_dets) else False
        for lo, hi in BINS:
            q = p[(p.ab >= lo) & (p.ab < hi)]
            cap = 25 if hi <= 19 else 8
            if not len(q):
                continue
            take = min(cap, len(q))
            q = q.iloc[rng.permutation(len(q))[:take]]
            for t in q.itertuples():
                targets.append(dict(pair_id=r.pair_id, date=r.date, filt=r.filt, exptime=r.exptime,
                                    block=r.block, det=det, x=float(t.x_psf), y=float(t.y_psf),
                                    ra=float(t.ra), dec=float(t.dec), kron=float(t.kron_flux),
                                    psf_flux=float(t.psf_flux), pred_aper02=float(t.aper02_flux),
                                    pred_aper04=float(t.aper04_flux), ab=float(t.ab),
                                    ab_bin="%d-%d" % (max(lo, -99), hi), sat=bool(t.image_flags & 2),
                                    image_flags=int(t.image_flags), contam1=bool(t.contam1),
                                    contam2=bool(t.contam2), interv_cat=bool(t.interv_cat),
                                    contamF=bool(t.contamF),
                                    has_far=bool(r.has_far)))
        # positive controls: up to 3 sat AB<17 on the rotating pc detectors
        if det in pc_dets:
            c = p[((p.image_flags & 2) != 0) & (p.ab < 17)]
            if len(c):
                c = c.iloc[rng.permutation(len(c))[:3]]
                for t in c.itertuples():
                    controls.append(dict(pair_id=r.pair_id, filt=r.filt, det=det, x=float(t.x_psf),
                                         y=float(t.y_psf), kron=float(t.kron_flux), ab=float(t.ab)))
T = pd.DataFrame(targets)
T.to_csv(OUT + "targets.csv", index=False)
C = pd.DataFrame(controls)
C.to_csv(OUT + "controls_targets.csv", index=False)
print("targets:", len(T))
print(T.groupby(["ab_bin"]).size().to_string())
print("sat frac %.3f  contam1 frac %.4f  contam2 frac %.4f  interv_cat frac %.4f" % (
    T.sat.mean(), T.contam1.mean(), T.contam2.mean(), T.interv_cat.mean()))
print("positive controls:", len(C))
print("per-detector targets:"); print(T.groupby("det").size().to_string())
print("per-filter targets:"); print(T.groupby("filt").size().to_string())
