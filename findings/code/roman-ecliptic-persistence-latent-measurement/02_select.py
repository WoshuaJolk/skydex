import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from catread import read_remote_parquet_columns
from loadgate import load1, gate
from s3util import ls

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
os.makedirs(W+"catxy", exist_ok=True)
rng = np.random.default_rng(20261213)

SIZES = {}
for prog in ("1020", "1083"):
    _, keys = ls(f"roman/public/{prog}/L4/")
    for k, m, s in keys:
        if k.endswith("_cat.parquet") and "_p_" not in k:
            SIZES[k] = s
print("sizes", len(SIZES), flush=True)

PREDCOLS = ["x_psf","y_psf","ra","dec","kron_flux","psf_flux","aper02_flux","aper04_flux","image_flags"]
SUCCCOLS = ["x_psf","y_psf","ra","dec","aper02_flux","aper04_flux","aper04_flux_err"]
_cache = {}
def readcat(prog, exp, filt, det, cols):
    key = f"roman/public/{prog}/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    ck = (key, tuple(cols))
    if ck in _cache: return _cache[ck]
    out, meta, nb = read_remote_parquet_columns(key, SIZES[key], cols)
    _cache[ck] = out
    return out

def savexy(prog, exp, filt, det, succ):
    x = succ["x_psf"]; y = succ["y_psf"]; ok = np.isfinite(x) & np.isfinite(y)
    np.save(f"{W}catxy/{prog}_{exp}_{filt}_wfi{det:02d}.npy", np.c_[x[ok], y[ok]].astype("f4"))

def contam_flags(px, py, kron, succ, rad):
    n = len(px); flag = np.zeros(n, bool)
    info = dict(dist=np.full(n, np.nan), aper02=np.full(n, np.nan), aper04=np.full(n, np.nan),
                err=np.full(n, np.nan), ra=np.full(n, np.nan), dec=np.full(n, np.nan))
    x = succ["x_psf"]; y = succ["y_psf"]; ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() == 0: return flag, info
    tree = cKDTree(np.c_[x[ok], y[ok]])
    d, j = tree.query(np.c_[px, py], distance_upper_bound=rad)
    hit = np.isfinite(d)
    if hit.any():
        idx = np.where(ok)[0][j[hit]]
        info["dist"][hit] = d[hit]; info["aper02"][hit] = succ["aper02_flux"][idx]
        info["aper04"][hit] = succ["aper04_flux"][idx]; info["err"][hit] = succ["aper04_flux_err"][idx]
        info["ra"][hit] = succ["ra"][idx]; info["dec"][hit] = succ["dec"][idx]
        ap = succ["aper04_flux"][idx]; er = succ["aper04_flux_err"][idx]
        bad = (ap > 0.005*kron[hit]) & (ap > 10*np.maximum(er, 0))
        ii = np.nonzero(hit)[0]; flag[ii[bad]] = True
    return flag, info

BINS = [(-99,15),(15,16),(16,17),(17,18),(18,19),(19,20),(20,21)]
def select_targets(sample, item_id, prog, filt, det, pred_exp, pred_filt, succ_list, cap):
    """succ_list: list of (exp, filt) for lags 1..3 (entries may be None)."""
    pred = readcat(prog, pred_exp, pred_filt, det, PREDCOLS)
    x = pred["x_psf"].astype(float); y = pred["y_psf"].astype(float); kron = pred["kron_flux"].astype(float)
    ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(kron) & (kron > 0)
    ab = np.where(ok, 31.4-2.5*np.log10(np.maximum(kron, 1e-30)), np.nan)
    cand = np.where(ok & (x > 50) & (x < 4038) & (y > 50) & (y < 4038) & (ab < 21))[0]
    if len(cand) == 0: return []
    allidx = np.where(ok)[0]
    tree = cKDTree(np.c_[x[allidx], y[allidx]])
    pos = {v: i for i, v in enumerate(allidx)}
    neigh = tree.query_ball_point(np.c_[x[cand], y[cand]], 12.0)
    iso = np.ones(len(cand), bool)
    for k, m in enumerate(neigh):
        tk = kron[cand[k]]
        for j in m:
            if j != pos[cand[k]] and kron[allidx[j]] > 0.01*tk:
                iso[k] = False; break
    cand = cand[iso]
    if len(cand) == 0: return []
    px, py, pk = x[cand], y[cand], kron[cand]
    succs = []
    for se in succ_list:
        if se:
            s = readcat(prog, se[0], se[1], det, SUCCCOLS); savexy(prog, se[0], se[1], det, s); succs.append(s)
        else:
            succs.append(None)
    c1, info1 = contam_flags(px, py, pk, succs[0], 2.5) if succs[0] else (np.zeros(len(cand), bool), None)
    cm1, _ = contam_flags(px, py, pk, succs[0], 3.0) if len(succs) > 1 and succs[0] else (np.zeros(len(cand), bool), None)
    cm2, _ = contam_flags(px, py, pk, succs[1], 3.0) if len(succs) > 2 and succs[1] else (np.zeros(len(cand), bool), None)
    rows = []
    for lo, hi in BINS:
        sel = np.where((ab[cand] >= lo) & (ab[cand] < hi))[0]
        if not len(sel): continue
        sel = sel[rng.permutation(len(sel))[:cap]]
        for s in sel:
            ci = cand[s]
            r = dict(sample=sample, item_id=item_id, prog=prog, filt=filt, det=det,
                     x=float(px[s]), y=float(py[s]),
                     ra=float(pred["ra"][ci]), dec=float(pred["dec"][ci]), kron=float(pk[s]),
                     psf_flux=float(pred["psf_flux"][ci]),
                     pred_aper02=float(pred["aper02_flux"][ci]), pred_aper04=float(pred["aper04_flux"][ci]),
                     ab=float(ab[ci]), ab_bin=f"{lo}-{hi}" if lo > -90 else "<15",
                     sat=bool(int(pred["image_flags"][ci]) & 2), image_flags=int(pred["image_flags"][ci]),
                     contam1=bool(c1[s]), contam_mid1=bool(cm1[s]), contam_mid2=bool(cm2[s]))
            for L, se in enumerate(succ_list, 1):
                r[f"succ{L}_exp"] = se[0] if se else ""
                r[f"succ{L}_filt"] = se[1] if se else ""
            if info1 is not None:
                r.update(succ1_dist=float(info1["dist"][s]), succ1_aper02=float(info1["aper02"][s]),
                         succ1_aper04=float(info1["aper04"][s]), succ1_aper04_err=float(info1["err"][s]),
                         succ1_ra=float(info1["ra"][s]), succ1_dec=float(info1["dec"][s]))
            rows.append(r)
    return rows

def shift_arcsec(a, b):
    dra = ((b[0]-a[0] + 180) % 360 - 180) * 3600 * math.cos(math.radians(0.5*(a[1]+b[1])))
    return math.hypot(dra, (b[1]-a[1])*3600)

E = pd.read_csv(W+"exposures_full.csv", dtype={"prog": str})
E["start_ts"] = pd.to_datetime(E["start"])
items = []   # dicts with sample, prog, filt(pred), pred_exp, succ exps/filts, exptime, start
def add_item(sample, item_seq, prog, g, idxs):
    """g: exposure df subset sorted by start; idxs: positional indices [pred, succ1, ...]"""
    exps = [g.iloc[i] for i in idxs]
    filt = str(exps[0].filt)
    succ_list = [(str(e.exp), str(e.filt)) for e in exps[1:]]
    while len(succ_list) < 3: succ_list.append(None)
    t0 = exps[0].start_ts
    dts = [float((e.start_ts - t0).total_seconds()/60.0) for e in exps[1:]]
    while len(dts) < 3: dts.append(np.nan)
    dets = list(range(1, 7)) if item_seq % 3 == 0 else (list(range(7, 13)) if item_seq % 3 == 1 else list(range(13, 19)))
    items.append(dict(sample=sample, item_id=f"{sample}_{item_seq}", prog=str(prog), filt=filt,
                      pred_exp=str(exps[0].exp), pred_filt=filt,
                      succ1_exp=succ_list[0][0] if succ_list[0] else "", succ1_filt=succ_list[0][1] if succ_list[0] else "",
                      succ2_exp=succ_list[1][0] if succ_list[1] else "", succ2_filt=succ_list[1][1] if succ_list[1] else "",
                      succ3_exp=succ_list[2][0] if succ_list[2] else "", succ3_filt=succ_list[2][1] if succ_list[2] else "",
                      dets=",".join(map(str, dets)), dt1_min=dts[0], dt2_min=dts[1], dt3_min=dts[2],
                      exptime=float(exps[0].exptime), date=str(exps[0].start)[:10], start=str(exps[0].start)))

def quadruples(sample, prog, g):
    """g sorted by start. Earliest qualifying quadruple per filter, non-overlapping."""
    g = g.reset_index(drop=True)
    gaps = g.start_ts.diff().dt.total_seconds()/60.0
    shifts = [np.nan] + [shift_arcsec((g.ra_ref[i-1], g.dec_ref[i-1]), (g.ra_ref[i], g.dec_ref[i])) for i in range(1, len(g))]
    qual = []
    for i in range(len(g)-3):
        if not (g.filt[i] == g.filt[i+1] == g.filt[i+2] == g.filt[i+3]): continue
        if max(abs(g.exptime[i+k]-g.exptime[i]) for k in (1, 2, 3)) > 0.02*g.exptime[i]: continue
        if not all(0 < gaps[i+k] < 15 for k in (1, 2, 3)): continue
        if not all(shifts[i+k] > 60 for k in (1, 2, 3)): continue
        qual.append(i)
    print(sample, "qualifying quadruples", len(qual), flush=True)
    accepted = []; used = set(); seen_filt = set()
    for i in qual:
        f = str(g.filt[i])
        if f in seen_filt: continue
        if any((i+k) in used for k in range(4)): continue
        accepted.append(i); used.update(range(i, i+4)); seen_filt.add(f)
    accepted.sort()
    print(sample, "accepted", [(str(g.exp[i]), str(g.filt[i])) for i in accepted], flush=True)
    for seq, i in enumerate(accepted):
        add_item(sample, seq, prog, g, [i, i+1, i+2, i+3])

# S120: prog 1020, exptime ~120.17
g120 = E[(E.prog == "1020") & (np.abs(E.exptime - 120.17387) < 1)].sort_values("start")
quadruples("S120", "1020", g120)
# S294: prog 1083, exptime ~294.11, strip segments only (3 exposures per segment)
seg_n = E.groupby(["prog", "segment"]).size().rename("seg_n")
E2 = E.join(seg_n, on=["prog", "segment"])
g294 = E2[(E2.prog == "1083") & (np.abs(E2.exptime - 294.10974) < 1) & (E2.seg_n == 3)].sort_values("start")
quadruples("S294", "1083", g294)
# S307: prog 1020, exptime ~306.76, segments of 4; predecessor _0002, earliest segment per filter on 2026-09-15
g307 = E[(E.prog == "1020") & (np.abs(E.exptime - 306.75962) < 1)].sort_values("start").reset_index(drop=True)
segs = {}
for seg, gg in g307.groupby("segment"):
    gg = gg.sort_values("start")
    if len(gg) != 4: continue
    if str(gg.start.iloc[0])[:10] != "2026-09-15": continue
    segs[seg] = gg.reset_index(drop=True)
seen = set(); acc307 = []
for seg in sorted(segs, key=lambda s: segs[s].start.iloc[0]):
    f = str(segs[seg].filt.iloc[0])
    if f in seen: continue
    seen.add(f); acc307.append(seg)
print("S307 accepted segments", acc307, flush=True)
for seq, seg in enumerate(acc307):
    gg = segs[seg]
    # positions: sorted suffixes 0001..0004 -> idx 1,2,3
    add_item("S307", seq, "1020", gg, [1, 2, 3])
# S307Q (Amendment 2026-12-13): 306.76 s quadruples from 2026-10-24 onward stepping segments
g307q = E[(E.prog == "1020") & (np.abs(E.exptime - 306.75962) < 1) & (E.start >= "2026-10-01")].sort_values("start")
quadruples("S307Q", "1020", g307q)

I = pd.DataFrame(items)
I.to_csv(W+"quads.csv", index=False)
print(I[["sample", "item_id", "prog", "filt", "pred_exp", "succ1_exp", "succ2_exp", "succ3_exp", "dets", "dt1_min", "dt2_min", "dt3_min"]].to_string(), flush=True)

targets = []
for it in I.itertuples():
    gate()
    succ_list = []
    for L in (1, 2, 3):
        e = getattr(it, f"succ{L}_exp"); f = getattr(it, f"succ{L}_filt")
        succ_list.append((e, f) if isinstance(e, str) and e else None)
    for det in [int(v) for v in it.dets.split(",")]:
        rows = select_targets(it.sample, it.item_id, str(it.prog), str(it.filt), det,
                              str(it.pred_exp), str(it.pred_filt), succ_list, 8)
        # attach exptime_pred and item dt for fit scripts
        for r in rows: r["exptime_pred"] = float(it.exptime)
        targets += rows
        print(f"{it.item_id} {it.filt} wfi{det:02d} targets {len(rows)} load {load1():.1f}", flush=True)
T = pd.DataFrame(targets)
T.to_csv(W+"targets.csv", index=False)
print("TOTAL targets", len(T), flush=True)
print(T.groupby(["sample", "sat", "ab_bin"]).size().to_string(), flush=True)
print("DONE select")
