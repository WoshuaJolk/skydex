import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
"""01 inventory/audit: enumerate every on-disk L4 catalogue exposure of programs
1020 and 1083 from the public bucket, fetch wfi01 schema metadata (times,
exposure time, pointing) per exposure by HTTP range reads, and classify
segments and pointing clusters by consecutive separated repeats.
No pixel flux and no successor-catalogue latent match is computed here."""
import sys, math, csv, json, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from catread import read_remote_parquet_columns
from loadgate import load1, gate
from s3util import ls

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
os.makedirs(W, exist_ok=True)

def shift_arcsec(a, b):
    dra = ((b[0]-a[0] + 180) % 360 - 180) * 3600 * math.cos(math.radians(0.5*(a[1]+b[1])))
    return math.hypot(dra, (b[1]-a[1])*3600)

rows = []
for prog in ("1020", "1083"):
    _, keys = ls(f"roman/public/{prog}/L4/")
    cats = [(k, s) for k, m, s in keys if k.endswith("_cat.parquet") and "_p_" not in k]
    exps = {}
    for k, s in cats:
        base = os.path.basename(k)[:-len("_cat.parquet")]
        exp, det, filt = base.rsplit("_", 2)
        exps.setdefault(exp, dict(prog=prog, exp=exp, filt=filt.lower(), size_wfi01=None, ndet=0))
        exps[exp]["ndet"] += 1
        if det == "wfi01":
            exps[exp]["size_wfi01"] = s; exps[exp]["key_wfi01"] = k
    print(prog, "on-disk L4 exposures", len(exps), flush=True)
    for exp in sorted(exps):
        e = exps[exp]
        if e["size_wfi01"] is None:
            print("no wfi01 cat for", exp, flush=True); continue
        gate()
        out, meta, nb = read_remote_parquet_columns(e["key_wfi01"], e["size_wfi01"], ["x_psf"])
        rows.append(dict(prog=prog, exp=exp, filt=e["filt"], ndet=e["ndet"],
                         start=meta.get("roman.meta.exposure.start_time", ""),
                         end=meta.get("roman.meta.exposure.end_time", ""),
                         exptime=float(meta.get("roman.meta.exposure.exposure_time", "nan")),
                         ra_ref=float(meta.get("roman.meta.wcsinfo.ra_ref", "nan")),
                         dec_ref=float(meta.get("roman.meta.wcsinfo.dec_ref", "nan")),
                         roll_ref=float(meta.get("roman.meta.wcsinfo.roll_ref", "nan"))))
    print(prog, "meta fetched", sum(1 for r in rows if r["prog"] == prog), "load", load1(), flush=True)

E = pd.DataFrame(rows).sort_values(["prog", "start"]).reset_index(drop=True)
E["segment"] = E.exp.str.rsplit("_", n=1).str[0]
E["suffix"] = E.exp.str.rsplit("_", n=1).str[1]
E.to_csv(W+"exposures_full.csv", index=False)

pairs = []
for prog, g in E.groupby("prog"):
    g = g.reset_index(drop=True)
    for i in range(len(g)-1):
        a, b = g.iloc[i], g.iloc[i+1]
        gap = (pd.Timestamp(b.start) - pd.Timestamp(a.start)).total_seconds()/60.0
        sh = shift_arcsec((a.ra_ref, a.dec_ref), (b.ra_ref, b.dec_ref))
        pairs.append(dict(prog=str(prog), pred_exp=a.exp, succ_exp=b.exp, pred_seg=a.segment, succ_seg=b.segment,
                          pred_suffix=a.suffix, succ_suffix=b.suffix, filt_pred=a.filt, filt_succ=b.filt,
                          exptime_pred=a.exptime, exptime_succ=b.exptime, gap_min=gap, shift_arcsec=sh,
                          same_filter=bool(a.filt == b.filt), same_segment=bool(a.segment == b.segment)))
P = pd.DataFrame(pairs)
P.to_csv(W+"pairs_consecutive.csv", index=False)

# pointing clusters (0.05 deg) per program
clusters = []
E["pointing_id"] = -1
for prog, g in E.groupby("prog"):
    cents = []
    for ix, r in g.iterrows():
        hit = None
        for ci, (cra, cdec) in enumerate(cents):
            if shift_arcsec((cra, cdec), (r.ra_ref, r.dec_ref)) < 0.05*3600:
                hit = ci; break
        if hit is None:
            cents.append((r.ra_ref, r.dec_ref)); hit = len(cents)-1
        E.loc[ix, "pointing_id"] = hit
E.to_csv(W+"exposures_full.csv", index=False)

lines = [f"# Ecliptic persistence audit, programs 1020/1083 (on-disk L4 exposures, {len(E)} total)"]
lines.append(f"1020: {(E.prog=='1020').sum()} exposures, exposures times {sorted(E[E.prog=='1020'].exptime.unique())}")
lines.append(f"1083: {(E.prog=='1083').sum()} exposures, exposures times {sorted(E[E.prog=='1083'].exptime.unique())}")
# segment patterns
lines.append("\n### segment patterns (suffix set x exptime, count of segments)")
seg_rows = []
for (prog, seg), g in E.groupby(["prog", "segment"]):
    g = g.sort_values("start")
    suffixes = ",".join(g.suffix)
    steps = []
    for a, b in zip(g.iloc[:-1].itertuples(), g.iloc[1:].itertuples()):
        gap = (pd.Timestamp(b.start)-pd.Timestamp(a.start)).total_seconds()/60
        steps.append((round(gap, 2), round(shift_arcsec((a.ra_ref, a.dec_ref), (b.ra_ref, b.dec_ref)), 1)))
    seg_rows.append(dict(prog=str(prog), segment=seg, n_exp=len(g), suffixes=suffixes,
                         filt=g.filt.iloc[0], exptime=float(g.exptime.iloc[0]),
                         start=g.start.iloc[0], steps=str(steps)))
S = pd.DataFrame(seg_rows)
S.to_csv(W+"segment_audit.csv", index=False)
pat = S.groupby(["prog", "exptime", "n_exp", "suffixes"]).size().reset_index(name="n_segments")
for r in pat.itertuples():
    lines.append(f"{r.prog} exptime={r.exptime} n_exp/segment={r.n_exp} suffixes={r.suffixes} segments={r.n_segments}")
    ex = S[(S.prog==r.prog) & (S.exptime==r.exptime) & (S.suffixes==r.suffixes)].iloc[0]
    lines.append(f"   example segment {ex.segment} filt={ex.filt} steps(gap_min,shift_arcsec)={ex.steps}")

lines.append("\n### pointing clusters: consecutive repeats on disk (next same-program exposure, gap<30 min)")
cl_rows = []
pair_index = {(r.prog, r.pred_exp): r for r in P.itertuples()}
for (prog, pid), g in E.groupby(["prog", "pointing_id"]):
    g = g.sort_values("start")
    n_consec = 0; n_sep = 0
    for exp in g.exp:
        pr = pair_index.get((str(prog), exp))
        if pr is not None and pr.gap_min < 30:
            n_consec += 1
            if pr.shift_arcsec > 60: n_sep += 1
    verdict = "HAS separated consecutive repeats" if n_sep > 0 else "SCOPED STOP (no separated consecutive successor)"
    cl_rows.append(dict(prog=str(prog), pointing_id=int(pid), ra_c=float(g.ra_ref.iloc[0]), dec_c=float(g.dec_ref.iloc[0]),
                        n_exp=len(g), n_consec_steps=n_consec, n_separated_steps=n_sep, verdict=verdict,
                        exptimes=",".join(str(x) for x in sorted(g.exptime.unique())), filts=",".join(sorted(g.filt.unique()))))
C = pd.DataFrame(cl_rows).sort_values(["prog", "pointing_id"])
C.to_csv(W+"subfield_audit.csv", index=False)
for r in C.itertuples():
    lines.append(f"{r.prog} pointing {r.pointing_id} ({r.ra_c:.4f},{r.dec_c:.4f}) n_exp={r.n_exp} consec_steps={r.n_consec_steps} separated={r.n_separated_steps} exptimes={r.exptimes} filts={r.filts} -> {r.verdict}")

lines.append("\n### consecutive-step summaries per (prog, exptime_pred, same_filter)")
q = P[P.gap_min < 30].groupby(["prog", "exptime_pred", "same_filter"]).agg(
    n=("gap_min", "size"), gap_med=("gap_min", "median"), shift_med=("shift_arcsec", "median"),
    n_sep=("shift_arcsec", lambda s: int((s > 60).sum()))).reset_index()
for r in q.itertuples():
    lines.append(f"{r.prog} exptime={r.exptime_pred} same_filter={r.same_filter} steps={r.n} gap_med={r.gap_med:.2f}min shift_med={r.shift_med:.0f}arcsec separated={r.n_sep}")
open(W+"inventory_summary.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
print("DONE inventory")
