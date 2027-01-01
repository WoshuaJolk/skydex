import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Target selection for program-1043 persistence (frozen RULES.md). Reads the
sibling deepvar F062/F158 compact L4 cache (read-only) for predecessor and
successor catalogues; computes per-(pair,detector) matched displacements
(astrometry); writes targets.csv, pairs.csv, pair_det_disp.csv and successor
catalogue xy caches for the photometry masking. No pixel flux is read."""
import sys, time, math, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
CACHE = ROOT + "/work/muse_1043deepvar/cache/catcompact/"
os.makedirs(W + "catxy", exist_ok=True)
rng = np.random.default_rng(20261213)

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

def gate():
    while load1() >= 40.0:
        if load1() >= 48.0: print("ABORT load>=48", flush=True); sys.exit(3)
        print("GATE WAIT", load1(), flush=True); time.sleep(15)

EXP = pd.read_csv(ROOT + "/work/muse_1043deepvar/exposures.csv", dtype={"exp": str, "filt": str})
expinfo = {(r.exp, r.filt): r for r in EXP.itertuples()}
TILET = pd.read_csv(W + "tile_exposure_times.csv")
TILET["start_dt"] = pd.to_datetime(TILET["start"]); TILET["end_dt"] = pd.to_datetime(TILET["end"])

PAIRS = [
    # Sample A: tile steps, pred F158 last repeat of tile A -> succ F062 tile B
    dict(samp="A", pair_id="A1", epoch_block="E2", pred_exp="r0104304001001005001_0004", pred_filt="f158",
         succ1_exp="r0104304002001001001_0001", succ1_filt="f062", succ2_exp="r0104304002001002001_0001", succ2_filt="f062",
         dets=list(range(1, 19)), cap=8, pred_tile="r01043040010"),
    dict(samp="A", pair_id="A2", epoch_block="E3", pred_exp="r0104305001001005001_0004", pred_filt="f158",
         succ1_exp="r0104305002001001001_0001", succ1_filt="f062", succ2_exp="r0104305002001002001_0001", succ2_filt="f062",
         dets=list(range(1, 19)), cap=8, pred_tile="r01043050010"),
    dict(samp="A", pair_id="A3", epoch_block="E3", pred_exp="r0104306001001005001_0004", pred_filt="f158",
         succ1_exp="r0104306002001001001_0001", succ1_filt="f062", succ2_exp="r0104306002001002001_0001", succ2_filt="f062",
         dets=list(range(1, 19)), cap=8, pred_tile="r01043060010"),
    # Sample B: cross-date jumps, same filter; pred = last repeat of filter on pred tile, succ = first of filter on succ tile
    dict(samp="B", pair_id="B1f062", epoch_block="E1", pred_exp="r0104302002001001001_0004", pred_filt="f062",
         succ1_exp="r0104303001001001001_0001", succ1_filt="f062", succ2_exp="", succ2_filt="",
         dets=list(range(1, 7)), cap=5, pred_tile="r01043020020"),
    dict(samp="B", pair_id="B1f158", epoch_block="E1", pred_exp="r0104302002001004001_0004", pred_filt="f158",
         succ1_exp="r0104303001001004001_0001", succ1_filt="f158", succ2_exp="", succ2_filt="",
         dets=list(range(7, 13)), cap=5, pred_tile="r01043020020"),
    dict(samp="B", pair_id="B2f062", epoch_block="E2", pred_exp="r0104304001001002001_0004", pred_filt="f062",
         succ1_exp="r0104304003001001001_0001", succ1_filt="f062", succ2_exp="", succ2_filt="",
         dets=list(range(13, 19)), cap=5, pred_tile="r01043040010"),
    dict(samp="B", pair_id="B2f158", epoch_block="E2", pred_exp="r0104304001001005001_0004", pred_filt="f158",
         succ1_exp="r0104304003001005001_0001", succ1_filt="f158", succ2_exp="", succ2_filt="",
         dets=list(range(1, 7)), cap=5, pred_tile="r01043040010"),
    dict(samp="B", pair_id="B3f062", epoch_block="E3", pred_exp="r0104305001001002001_0004", pred_filt="f062",
         succ1_exp="r0104305003001001001_0001", succ1_filt="f062", succ2_exp="", succ2_filt="",
         dets=list(range(7, 13)), cap=5, pred_tile="r01043050010"),
    dict(samp="B", pair_id="B3f158", epoch_block="E3", pred_exp="r0104305001001005001_0004", pred_filt="f158",
         succ1_exp="r0104305003001005001_0001", succ1_filt="f158", succ2_exp="", succ2_filt="",
         dets=list(range(13, 19)), cap=5, pred_tile="r01043050010"),
]

_cache = {}
def readcat(exp, filt):
    k = (exp, filt)
    if k in _cache: return _cache[k]
    t = pq.read_table(f"{CACHE}{exp}_{filt}.parquet")
    d = {c: t.column(c).to_numpy() for c in t.column_names}
    _cache[k] = d
    return d

def detslice(d, det):
    m = d["det"] == det
    return {c: v[m] for c, v in d.items()}

def disp_pair(det, pred_exp, pred_filt, succ_exp, succ_filt):
    gate()
    a = detslice(readcat(pred_exp, pred_filt), det); b = detslice(readcat(succ_exp, succ_filt), det)
    ra0, dec0, x0, y0 = a["ra_psf"].astype(float), a["dec_psf"].astype(float), a["x_psf"].astype(float), a["y_psf"].astype(float)
    ra1, dec1, x1, y1 = b["ra_psf"].astype(float), b["dec_psf"].astype(float), b["x_psf"].astype(float), b["y_psf"].astype(float)
    ok0 = np.isfinite(ra0) & np.isfinite(dec0) & np.isfinite(x0) & np.isfinite(y0)
    ok1 = np.isfinite(ra1) & np.isfinite(dec1) & np.isfinite(x1) & np.isfinite(y1)
    if ok0.sum() == 0 or ok1.sum() == 0: return dict(nmatch=0, med_dx=np.nan, med_dy=np.nan, med_disp_px=np.nan)
    cosd = math.cos(math.radians(float(np.median(dec0[ok0]))))
    tr = cKDTree(np.c_[ra1[ok1] * cosd, dec1[ok1]])
    dd, j = tr.query(np.c_[ra0[ok0] * cosd, dec0[ok0]], distance_upper_bound=0.5 / 3600.0)
    hit = np.isfinite(dd)
    if hit.sum() == 0: return dict(nmatch=0, med_dx=np.nan, med_dy=np.nan, med_disp_px=np.nan)
    x0h, y0h = x0[ok0][hit], y0[ok0][hit]; idx1 = np.where(ok1)[0][j[hit]]
    dx = x1[idx1] - x0h; dy = y1[idx1] - y0h
    return dict(nmatch=int(hit.sum()), med_dx=float(np.median(dx)), med_dy=float(np.median(dy)),
                med_disp_px=float(np.hypot(np.median(dx), np.median(dy))))

def nearest_info(px, py, pk, succ, rad):
    n = len(px); flag = np.zeros(n, bool)
    info = dict(dist=np.full(n, np.nan), aper02=np.full(n, np.nan), err=np.full(n, np.nan),
                ra=np.full(n, np.nan), dec=np.full(n, np.nan))
    x = succ["x_psf"].astype(float); y = succ["y_psf"].astype(float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() == 0: return flag, info
    tree = cKDTree(np.c_[x[ok], y[ok]]); xy = np.c_[x[ok], y[ok]]
    dd, j = tree.query(np.c_[px, py], distance_upper_bound=rad)
    hit = np.isfinite(dd)
    if hit.any():
        idx = np.where(ok)[0][j[hit]]
        info["dist"][hit] = dd[hit]; info["aper02"][hit] = succ["aper02_flux"][idx].astype(float)
        info["err"][hit] = succ["aper02_flux_err"][idx].astype(float)
        info["ra"][hit] = succ["ra_psf"][idx].astype(float); info["dec"][hit] = succ["dec_psf"][idx].astype(float)
        ap = succ["aper02_flux"][idx].astype(float); er = succ["aper02_flux_err"][idx].astype(float)
        bad = (ap > 0.005 * pk[hit]) & (ap > 10 * np.maximum(er, 0))
        ii = np.nonzero(hit)[0]; flag[ii[bad]] = True
    return flag, info

def savexy(exp, filt, det, succ):
    x = succ["x_psf"].astype(float); y = succ["y_psf"].astype(float)
    ok = np.isfinite(x) & np.isfinite(y)
    np.save(f"{W}catxy/{exp}_{filt}_wfi{det:02d}.npy", np.c_[x[ok], y[ok]].astype("f4"))

BINS = [(-99, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21)]
targets = []; pair_rows = []; disp_rows = []
for P in PAIRS:
    gate()
    pred = expinfo[(P["pred_exp"], P["pred_filt"])]; s1 = expinfo[(P["succ1_exp"], P["succ1_filt"])]
    dt1 = float((s1.mjd_mid - pred.mjd_mid) * 1440.0)
    dt2 = np.nan
    if P["succ2_exp"]:
        s2 = expinfo[(P["succ2_exp"], P["succ2_filt"])]
        dt2 = float((s2.mjd_mid - pred.mjd_mid) * 1440.0)
    # last tile-A exposure (any filter) end -> succ1 start (start times: succ1 start from exposures.csv)
    tile = TILET[TILET.tile == P["pred_tile"]]
    last_end = tile["end_dt"].max()
    succ_start = pd.to_datetime(s1.start)
    dt_lasttile = float((succ_start - last_end).total_seconds() / 60.0)
    pair_rows.append(dict(samp=P["samp"], pair_id=P["pair_id"], epoch_block=P["epoch_block"],
                          pred_exp=P["pred_exp"], pred_filt=P["pred_filt"], succ1_exp=P["succ1_exp"], succ1_filt=P["succ1_filt"],
                          succ2_exp=P["succ2_exp"], succ2_filt=P["succ2_filt"], dets=",".join(map(str, P["dets"])),
                          dt1_min=dt1, dt2_min=dt2, dt_lasttile_end_to_succstart_min=dt_lasttile,
                          last_tile_exp=str(tile.loc[tile["end_dt"].idxmax(), "exp"])))
    print(P["pair_id"], f"dt1={dt1:.2f}min dt2={dt2} dt_lasttile_end_to_succ={dt_lasttile:.2f}min", flush=True)
    for det in P["dets"]:
        gate()
        spe = disp_pair(det, P["pred_exp"], P["pred_filt"], P["succ1_exp"], P["succ1_filt"])
        disp_rows.append(dict(samp=P["samp"], pair_id=P["pair_id"], det=det, **spe))
        pr = detslice(readcat(P["pred_exp"], P["pred_filt"]), det)
        sc1 = detslice(readcat(P["succ1_exp"], P["succ1_filt"]), det)
        savexy(P["succ1_exp"], P["succ1_filt"], det, sc1)
        sc2 = None
        if P["succ2_exp"]:
            sc2 = detslice(readcat(P["succ2_exp"], P["succ2_filt"]), det)
            savexy(P["succ2_exp"], P["succ2_filt"], det, sc2)
        x = pr["x_psf"].astype(float); y = pr["y_psf"].astype(float); psf = pr["psf_flux"].astype(float)
        ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(psf) & (psf > 0)
        ab = np.where(ok, 31.4 - 2.5 * np.log10(np.maximum(psf, 1e-30)), np.nan)
        cand = np.where(ok & (x >= 60) & (x <= 4030) & (y >= 60) & (y <= 4030) & (ab < 21))[0]
        if len(cand) == 0: continue
        allidx = np.where(ok)[0]
        tree = cKDTree(np.c_[x[allidx], y[allidx]]); pos = {v: i for i, v in enumerate(allidx)}
        neigh = tree.query_ball_point(np.c_[x[cand], y[cand]], 12.0)
        iso = np.ones(len(cand), bool)
        for kk, m in enumerate(neigh):
            tk = psf[cand[kk]]
            for j in m:
                if j != pos[cand[kk]] and psf[allidx[j]] > 0.01 * tk: iso[kk] = False; break
        cand = cand[iso]
        if len(cand) == 0: continue
        px, py, pk = x[cand], y[cand], psf[cand]
        c1, info1 = nearest_info(px, py, pk, sc1, 2.5)
        cmid = np.zeros(len(cand), bool)
        if sc2 is not None:
            cmid, _ = nearest_info(px, py, pk, sc1, 3.0)
            c2, _ = nearest_info(px, py, pk, sc2, 2.5)
        else:
            c2 = np.zeros(len(cand), bool)
        nsel = 0
        for lo, hi in BINS:
            sel = np.where((ab[cand] >= lo) & (ab[cand] < hi))[0]
            if not len(sel): continue
            sel = sel[rng.permutation(len(sel))[:P["cap"]]]
            for s in sel:
                ci = cand[s]
                targets.append(dict(
                    samp=P["samp"], pair_id=P["pair_id"], epoch_block=P["epoch_block"], det=det,
                    pred_exp=P["pred_exp"], pred_filt=P["pred_filt"], succ1_exp=P["succ1_exp"], succ1_filt=P["succ1_filt"],
                    succ2_exp=P["succ2_exp"], succ2_filt=P["succ2_filt"],
                    x=float(px[s]), y=float(py[s]), ra=float(pr["ra_psf"][ci].astype(float)), dec=float(pr["dec_psf"][ci].astype(float)),
                    psf_flux=float(pk[s]), pred_aper02=float(pr["aper02_flux"][ci].astype(float)),
                    ab=float(ab[ci]), ab_bin=f"{lo}-{hi}" if lo > -90 else "<15",
                    sat=bool(int(pr["image_flags"][ci]) & 2), image_flags=int(pr["image_flags"][ci]),
                    contam1=bool(c1[s]), contam_mid1=bool(cmid[s]), contam2=bool(c2[s]),
                    disp_px=float(spe["med_disp_px"]) if np.isfinite(spe["med_disp_px"]) else np.nan,
                    succ1_dist=float(info1["dist"][s]), succ1_aper02=float(info1["aper02"][s]),
                    succ1_aper02_err=float(info1["err"][s]), succ1_ra=float(info1["ra"][s]), succ1_dec=float(info1["dec"][s]),
                    dt1_min=dt1, dt2_min=float(dt2) if np.isfinite(dt2) else np.nan,
                    dt_lasttile_min=dt_lasttile))
                nsel += 1
        print(f"  {P['pair_id']} wfi{det:02d} targets={nsel} disp_px={spe['med_disp_px']:.1f} nmatch={spe['nmatch']}", flush=True)

pd.DataFrame(pair_rows).to_csv(W + "pairs.csv", index=False)
pd.DataFrame(disp_rows).to_csv(W + "pair_det_disp.csv", index=False)
T = pd.DataFrame(targets); T.to_csv(W + "targets.csv", index=False)
print("TOTAL targets", len(T), flush=True)
print(T.groupby(["samp", "pair_id"]).size().to_string(), flush=True)
print("disp<20 pair-dets:", int((pd.DataFrame(disp_rows).med_disp_px < 20).sum()), "of", len(disp_rows), flush=True)
print("DONE select", flush=True)
