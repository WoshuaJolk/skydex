import os, sys, re, json, io
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Targeted Roman L4 download/slim + 2.5arcsec matching + characterization +
disposition (RULES secs. Matching/Disposition). Sibling muse_1007brightflux
slim cache read read-only where a needed file already exists (logged);
otherwise fresh download, raw deleted after slimming."""
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1007nss")
from common import gate, W, sep_as
from nsslib import unit, chord_to_arcsec
import numpy as np, pandas as pd, requests
import pyarrow as pa, pyarrow.parquet as pq
from scipy.spatial import cKDTree
from s3util import B

OUT = f"{W}/cache/catcompact"; os.makedirs(OUT, exist_ok=True)
SIB = "work/muse_1007brightflux/cache/catcompact"
UA = {"User-Agent": "nss1007/1.0"}
COLS = ["ra_psf","dec_psf","x_psf","y_psf","psf_flux","psf_flux_err","aper02_flux","aper02_flux_err",
        "aper08_flux","aper16_flux","sharpness","is_extended","image_flags","image_flags2",
        "psf_flags","warning_flags","label","nn_distance"]

# --- visit mapping: F213 exp -> per-filter exp by nearest visit centre ---
vis = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", low_memory=False)
vis = vis[vis.prog.astype(str) == "1007"].copy()
f213 = vis[vis.filt == "f213"].drop_duplicates("exp")
fmap = {}
for _, r in f213.iterrows():
    fmap[r.exp] = {}
    for filt, g in vis.groupby("filt"):
        d = np.hypot((g.ra_ref.values - r.ra_ref)*np.cos(np.radians(r.dec_ref)), g.dec_ref.values - r.dec_ref)
        j = int(np.argmin(d))
        assert d[j] < 0.05, (r.exp, filt, d[j])
        fmap[r.exp][filt] = str(g.exp.values[j])
json.dump(fmap, open(f"{W}/filter_exp_map.json","w"), indent=1)

sysfp = pd.read_csv(f"{W}/systems_fp.csv", low_memory=False)
sysfp["in_footprint"] = sysfp.in_footprint.map(lambda v: v is True or str(v).lower() in ("true","1"))
infp = sysfp[sysfp.in_footprint]
needed = {}   # (exp,det,filt) -> key
reuse = []
for _, s in infp.iterrows():
    cells = []
    for cell in str(s.bbox_cells).split(";"):
        if "|" not in cell: continue
        e, d = cell.split("|"); cells.append((e, int(d)))
    # containment cells for this source's F213 exp (bbox may include neighbouring exps' dets; keep all)
    for (e_f213, det) in cells:
        if e_f213 not in fmap: continue
        for filt, e_filt in fmap[e_f213].items():
            needed[(e_filt, det, filt)] = (e_filt, det, filt)
print(f"in-footprint systems={len(infp)} needed cells={len(needed)}", flush=True)

frames = []
used_rows = []
for i, (exp, det, filt) in enumerate(sorted(needed)):
    gate(f"cat {i}/{len(needed)}")
    dest = f"{OUT}/{exp}_{filt}_wfi{det:02d}.parquet"
    sib = f"{SIB}/{exp}_{filt}_wfi{det:02d}.parquet"
    src = None
    if os.path.exists(dest):
        src = dest
    elif os.path.exists(sib):
        src = sib; reuse.append(dest)
    else:
        key = f"roman/public/1007/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
        raw = f"{W}/cache/rawtmp_cat.parquet"; os.makedirs(f"{W}/cache", exist_ok=True)
        ok = False
        for att in range(4):
            try:
                with requests.get(B + key, headers=UA, timeout=300, stream=True) as r:
                    r.raise_for_status()
                    with open(raw, "wb") as f:
                        for ch in r.iter_content(1 << 20): f.write(ch)
                ok = True; break
            except Exception as e:
                print("retry", key, att, repr(e)[:120], flush=True)
        if not ok: raise RuntimeError(key)
        t = pq.read_table(raw)
        cols = [c for c in COLS if c in t.column_names]
        t = t.select(cols)
        for c in COLS:
            if c not in t.column_names: t = t.append_column(c, pa.array(np.full(t.num_rows, np.nan)))
        pf = t.column("psf_flux").to_numpy(zero_copy_only=False)
        with np.errstate(divide="ignore", invalid="ignore"):
            m1 = np.where(pf > 0, 31.4 - 2.5*np.log10(np.where(pf > 0, pf, 1)), 99)
        t = t.filter(pa.array(m1 < 21.5))
        t = t.append_column("det", pa.array(np.full(t.num_rows, det, np.int16)))
        pq.write_table(t, dest + ".part", compression="zstd"); os.replace(dest + ".part", dest)
        os.remove(raw); src = dest
    t = pq.read_table(src).to_pandas()
    t["exp"] = exp; t["filt"] = filt; t["det_file"] = det
    frames.append(t)
    v = vis[(vis.exp == exp)]
    used_rows.append(dict(exp=exp, filt=filt, det=det, source=("sibling_cache" if src == sib else "own_or_cached"),
                          nrows_slim=len(t),
                          start=(v.start.iloc[0] if len(v) else ""), exptime=(v.exptime.iloc[0] if len(v) else np.nan)))
    if i % 50 == 0: print(i, exp, filt, det, len(t), flush=True)
open(f"{W}/sibling_reuse.txt","w").write("\n".join(reuse) + ("\n" if reuse else "(none)\n"))
pd.DataFrame(used_rows).to_csv(f"{W}/exposures_used.csv", index=False)
R = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
print("roman rows (slim, all needed cells):", len(R), flush=True)
R.to_parquet(f"{W}/roman_all.parquet")

# --- matching (real positions) ---
def snr5(df):
    pf = pd.to_numeric(df.psf_flux, errors="coerce"); pe = pd.to_numeric(df.psf_flux_err, errors="coerce")
    s = np.where(pe > 0, pf/pe, np.nan)
    return (pf > 0) & np.isfinite(pf) & ((s >= 5) | ~np.isfinite(s))

def match_all(systems, R):
    ok = R[snr5(R) & np.isfinite(R.ra_psf) & np.isfinite(R.dec_psf)].reset_index(drop=True)
    tree = cKDTree(unit(ok.ra_psf.values, ok.dec_psf.values))
    rows = []
    for _, s in systems.iterrows():
        # candidates within 2.5arcsec via ball query (chord)
        chord = 2*np.sin(np.radians(2.5/206264.806)/2)
        idxs = tree.query_ball_point(unit([s.ra_p],[s.dec_p]), chord)[0]
        for j in idxs:
            m = ok.iloc[j]
            sep = float(sep_as(s.ra_p, s.dec_p, m.ra_psf, m.dec_psf))
            if sep <= 2.5:
                rows.append(dict(source_id=s.n_source_id, exp=m.exp, filt=m.filt, det=int(m.det_file),
                                 ra_psf=m.ra_psf, dec_psf=m.dec_psf, sep_arcsec=sep,
                                 psf_flux=m.psf_flux, psf_flux_err=m.psf_flux_err,
                                 aper02_flux=m.aper02_flux, aper08_flux=m.aper08_flux, aper16_flux=m.aper16_flux,
                                 sharpness=m.sharpness, is_extended=bool(m.is_extended) if pd.notna(m.is_extended) else False,
                                 image_flags=m.image_flags, nn_distance=m.nn_distance))
    M = pd.DataFrame(rows)
    if len(M):
        M["psf_mag"] = 31.4 - 2.5*np.log10(M.psf_flux.where(M.psf_flux > 0))
        M["aper02_mag"] = 31.4 - 2.5*np.log10(M.aper02_flux.where(M.aper02_flux > 0))
        M["satbit"] = (pd.to_numeric(M.image_flags, errors="coerce").fillna(0).astype(int) & 2) != 0
        # nearest kept per (source, exp): duplicates across dets counted
        M = M.sort_values("sep_arcsec").drop_duplicates(["source_id","exp"], keep="first")
    return M

systems = pd.read_csv(f"{W}/nss_systems.csv", low_memory=False)
M = match_all(systems.rename(columns={}), R)
M.to_csv(f"{W}/roman_matches.csv", index=False)
print("matches (source x exp kept):", len(M), "systems matched:", M.source_id.nunique() if len(M) else 0, flush=True)

# --- characterization + disposition ---
def mad(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(np.median(np.abs(x-np.median(x)))*1.4826) if len(x) else np.nan

char_rows = []
if len(M):
    for (sid, filt), g in M.groupby(["source_id","filt"]):
        char_rows.append(dict(source_id=sid, filt=filt, n_det=len(g), n_exp=g.exp.nunique(),
            psf_mag_med=float(g.psf_mag.median()), psf_mag_mad=mad(g.psf_mag.values),
            aper02_mag_med=float(g.aper02_mag.median()), sharp_med=float(pd.to_numeric(g.sharpness,errors="coerce").median()),
            ext_frac=float(g.is_extended.mean()), sat_frac=float(g.satbit.mean()),
            nn_med=float(pd.to_numeric(g.nn_distance,errors="coerce").median()), sep_med=float(g.sep_arcsec.median()),
            sep_max=float(g.sep_arcsec.max())))
X = pd.DataFrame(char_rows)
X.to_csv(f"{W}/characterization_filter.csv", index=False)

disp = []
fpmap = sysfp.set_index("source_id")
for _, s in systems.iterrows():
    sid = s.n_source_id
    f = fpmap.loc[sid] if sid in fpmap.index else None
    infp_flag = bool(f.in_footprint) if f is not None else False
    ms = M[M.source_id == sid] if len(M) else M
    nf = int(ms.filt.nunique()) if len(ms) else 0
    if not infp_flag:
        cat = "BOX-ONLY-OUTSIDE-FOOTPRINT"
    elif len(ms) == 0:
        cat = "IN-FOOTPRINT-NO-ROMAN-DETECTION"
    else:
        cat = "IN-FOOTPRINT-ROMAN-DETECTED"
    # descriptive labels
    lab = ""
    if len(ms):
        extf = float(ms.is_extended.mean()); sh = float(pd.to_numeric(ms.sharpness,errors="coerce").median())
        lab = ("POINT-LIKE" if (extf <= 0.5 and 0.3 <= sh <= 1.3) else "EXTENDED-LEANING")
        if float(ms.satbit.mean()) >= 0.5: lab += "+SAT-FLAGGED"
    disp.append(dict(source_id=sid, disposition=cat, char_label=lab,
        in_footprint=infp_flag, fp_exp=(f.fp_exp if f is not None else ""), fp_det=(f.fp_det if f is not None else 0),
        edge_flag=(bool(f.edge_flag) if f is not None else False), edge_dist_arcsec=(f.edge_dist_arcsec if f is not None else np.nan),
        n_solutions=int(s.n_solutions), solution_type=s.n_solution_type, subtype=s.n_subtype,
        solution_id=s.n_solution_id, period=s.n_period, period_err=s.n_period_error,
        eccentricity=s.n_eccentricity, inclination=s.n_inclination, semi_major_axis=s.n_semi_major_axis,
        k1=s.n_semi_amplitude_primary, k2=s.n_semi_amplitude_secondary, significance=s.n_significance, gof=s.n_gof,
        g_mag=s.g_mag, bp_rp=s.g_bp_rp, ruwe=s.g_ruwe, varflag=s.g_varflag,
        ra_p=s.ra_p, dec_p=s.dec_p, ra_cat=s.ra, dec_cat=s.dec,
        n_filt_det=nf, n_det_total=int(len(ms)),
        sep_med=(float(ms.sep_arcsec.median()) if len(ms) else np.nan),
        f146_mag=(float(ms[ms.filt=="f146"].psf_mag.median()) if (len(ms) and (ms.filt=="f146").any()) else np.nan)))
D = pd.DataFrame(disp)
# finalists (frozen): in-fp + detected + >=3 filters, rank nf desc, G asc, period asc, cap 12
fin = D[(D.disposition=="IN-FOOTPRINT-ROMAN-DETECTED") & (D.n_filt_det>=3)].copy()
fin = fin.sort_values(["n_filt_det","g_mag","period","source_id"], ascending=[False,True,True,True]).reset_index(drop=True)
fin["finalist_rank"] = np.arange(1, len(fin)+1)
fin["simbad_check"] = np.where(fin.finalist_rank<=12, "IN_CAP", "NOT-SIMBAD-CHECKED-CAP")
fin.to_csv(f"{W}/simbad_finalists.csv", index=False)
D.to_csv(f"{W}/disposition.csv", index=False)
print(D.disposition.value_counts().to_string())
print("finalists>=3filt:", len(fin), "in cap:", int((fin.simbad_check=="IN_CAP").sum()))
print("done")
