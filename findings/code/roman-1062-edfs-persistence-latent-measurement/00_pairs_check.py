"""Exposure-table pairing check for program 1062 (EDFS) persistence design.
Pure exposure-table logic (no pixel reads, no catalogue statistics):
builds the consecutive same-filter big-shift pairs (pred -> lag1 -> lag2)
and the far-lag null exposures, with all frozen asserts printed.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd

ROOT = os.environ.get("SKY_ROOT", ".")
E = pd.read_csv(ROOT + "/data/index/exposures_1062.csv").sort_values("mjd_mid").reset_index(drop=True)
E["date"] = E["start"].str.slice(0, 10)
E["t"] = pd.to_datetime(E["start"])
E["filtl"] = E["filt"].str.lower()
E["expid"] = E["exp"].str.slice(-9)  # e.g. 1001_0001

# block structure: consecutive runs of same filter; a "set-block" = maximal run of
# exposures with the same (date, ra_ref rounded to 2 arcmin, dec_ref rounded) is too
# crude; instead: group by (date, filter) -> 8 exposures; sort by time; the 4-exposure
# groups alternate pointing PA (first 2) / PB (next 2). Blocks = the 3rd exposure of a
# group starts a new block when the pointing of the group differs from the previous
# group of the same date by > 30 arcsec (set boundary), else same block.
pairs = []
for (date, filt), g in E.groupby(["date", "filtl"]):
    g = g.sort_values("mjd_mid").reset_index(drop=True)
    assert len(g) == 8, (date, filt, len(g))
    # 4 two-exposure groups
    groups = [g.iloc[2 * k:2 * k + 2] for k in range(4)]
    for gr in groups:
        dra = (gr.ra_ref.iloc[0] - gr.ra_ref.iloc[1]) * np.cos(np.radians(gr.dec_ref.iloc[0])) * 3600
        ddec = (gr.dec_ref.iloc[0] - gr.dec_ref.iloc[1]) * 3600
        assert np.hypot(dra, ddec) < 1.0, ("repeat pair not same pointing", date, filt, gr.expid.tolist())
    # blocks: groups 0,1 same pointing family? compare group0 vs group1 pointing distance
    def psep(g1, g2):
        dra = (g1.ra_ref.iloc[0] - g2.ra_ref.iloc[0]) * np.cos(np.radians(g1.dec_ref.iloc[0])) * 3600
        return np.hypot(dra, (g1.dec_ref.iloc[0] - g2.dec_ref.iloc[0]) * 3600)
    # block assignment for this (date,filt): groups whose pointings cluster
    # group order in time: g0,g1,g2,g3; blocks are (g0,g1) vs (g2,g3) OR all four distinct?
    d01 = psep(groups[0], groups[1]); d23 = psep(groups[2], groups[3])
    d02 = psep(groups[0], groups[2]); d13 = psep(groups[1], groups[3])
    # expected: d01 ~1500 (A->B), d02 ~60 (block boundary shift ~1 arcmin)
    # consecutive-in-time big-shift pairs: g0[1]->g1[0] and (if same block) g1[1]->g2[0] ...
    # General rule: for k in 0..2: pair = (groups[k].iloc[1], groups[k+1].iloc[0]) if
    #   same filter (always), shift > 60 arcsec, gap < 15 min.
    for k in range(3):
        pred = groups[k].iloc[1]; succ = groups[k + 1].iloc[0]; succ2 = groups[k + 1].iloc[1]
        shift = psep(groups[k], groups[k + 1])
        gap1 = (succ.t - pred.t).total_seconds() / 60.0
        gap2 = (succ2.t - succ.t).total_seconds() / 60.0
        same_block = shift > 60  # big shift => still consecutive pair across pointings
        ok = (shift > 60) and (0 < gap1 < 15) and (0 < gap2 < 15) and abs(pred.exptime - succ.exptime) <= 0.02 * pred.exptime
        pairs.append(dict(date=date, filt=filt, k=k, pred=str(pred.exp), lag1=str(succ.exp), lag2=str(succ2.exp),
                          shift_arcsec=float(shift), gap1_min=float(gap1), gap2_min=float(gap2),
                          exptime=float(pred.exptime), ok=bool(ok),
                          pred_t=str(pred.start), lag1_t=str(succ.start), lag2_t=str(succ2.start),
                          pred_ra=float(pred.ra_ref), pred_dec=float(pred.dec_ref)))
P = pd.DataFrame(pairs)
ok = P[P.ok].reset_index(drop=True)
print("candidate consecutive pairs:", len(P), " passing frozen pair cuts:", len(ok))
print(ok.groupby(["date", "filt"]).size().to_string())
print("\nshift/gap ranges: shift %.0f-%.0f arcsec, gap1 %.1f-%.1f min, gap2 %.1f-%.1f min" %
      (ok.shift_arcsec.min(), ok.shift_arcsec.max(), ok.gap1_min.min(), ok.gap1_min.max(), ok.gap2_min.min(), ok.gap2_min.max()))
# how many pairs share pred pointing family within a date (blocks)?
# far-lag check: for each passing pair, find the LAST exposure on the same date (any filter)
# whose pointing is within 30 arcsec of the pred pointing, that is AFTER pred; then count
# exposures between it and the far-lag candidate (same filter, same date, the LAST 4-exposure
# group = block-3, second-visited pointing first exposure).
E2 = E.copy()
E2["ra_ref2"] = E2.ra_ref; E2["dec_ref2"] = E2.dec_ref
far = []
for i, r in ok.iterrows():
    same_date = E2[E2.date == r.date].sort_values("mjd_mid").reset_index(drop=True)
    pred_mjd = float(same_date.set_index("exp").loc[r.pred, "mjd_mid"])
    # pred pointing family exposures after pred (direct re-illumination of the pred pixel)
    d = np.hypot((same_date.ra_ref - r.pred_ra) * np.cos(np.radians(r.pred_dec)) * 3600, (same_date.dec_ref - r.pred_dec) * 3600)
    fam = same_date[(d < 30) & (same_date.mjd_mid > pred_mjd)]
    # last direct illumination of the pred pixel: last family exposure after pred, else pred itself
    last_illum_mjd = float(fam.iloc[-1].mjd_mid) if len(fam) else pred_mjd
    # far-lag candidate: same filter, same date, the 7th of the 8 same-filter exposures
    # (block-3 second-visited-pointing first exposure)
    g = same_date[same_date.filtl == r.filt].sort_values("mjd_mid").reset_index(drop=True)
    cand = g.iloc[6]
    is_lag1 = (str(cand.exp) == r.lag1)  # block-3 pairs: candidate IS the pair's lag1 -> no far-lag
    dcand = np.hypot((cand.ra_ref - r.pred_ra) * np.cos(np.radians(r.pred_dec)) * 3600, (cand.dec_ref - r.pred_dec) * 3600)
    between = same_date[(same_date.mjd_mid > last_illum_mjd) & (same_date.mjd_mid <= cand.mjd_mid)]
    n_between = len(between)
    far.append(dict(pair=i, date=r.date, filt=r.filt, pred=r.pred, farlag=str(cand.exp),
                    is_lag1_duplicate=bool(is_lag1),
                    n_exp_after_last_illum=int(n_between),
                    pred_to_farlag_min=float((cand.mjd_mid - pred_mjd) * 1440.0),
                    farlag_shift_from_pred_arcsec=float(dcand)))
F = pd.DataFrame(far)
usable = F[~F.is_lag1_duplicate]
print("\nfar-lag candidates (block-3 second-pointing exposure, non-duplicate):", len(usable))
print("exposures between last direct illumination and far-lag: min=%d max=%d" %
      (usable.n_exp_after_last_illum.min(), usable.n_exp_after_last_illum.max()))
print(usable.groupby(["date", "filt"]).size().to_string())
print("\nfar-lag shift from pred pointing: %.0f-%.0f arcsec" % (usable.farlag_shift_from_pred_arcsec.min(), usable.farlag_shift_from_pred_arcsec.max()))
# which pairs have far-lag with >=3 exposures since last direct illumination?
good_far = usable[usable.n_exp_after_last_illum >= 3]
print("far-lag with >=3 exposures since last direct illumination:", len(good_far), "of", len(usable))
print(good_far[["date", "filt", "pred", "farlag", "n_exp_after_last_illum", "pred_to_farlag_min"]].to_string(index=False))
ok.to_csv(ROOT + "/work/muse_edfpersistence/pairs_check.csv", index=False)
F.to_csv(ROOT + "/work/muse_edfpersistence/farlag_check.csv", index=False)
print("\nwritten pairs_check.csv / farlag_check.csv")
