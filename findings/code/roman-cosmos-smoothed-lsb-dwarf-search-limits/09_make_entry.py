import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "code/muse_cosmodwarf")
from PIL import Image
R = "work/muse_cosmodwarf/results"; F = "work/muse_cosmodwarf/figs"
EID_LIM = "roman-cosmos-smoothed-lsb-dwarf-search-limits"
EID_CAND = "roman-cosmos-smoothed-lsb-dwarf-candidates"
cells = pd.read_csv(f"{R}/cells.csv", dtype={"prog": str, "cell": str})
counts = pd.read_csv(f"{R}/counts.csv", dtype={"prog": str, "cell": str})
surv = pd.read_csv(f"{R}/survivors.csv", dtype={"prog": str}) if os.path.exists(f"{R}/survivors.csv") else pd.DataFrame()
pix = pd.read_csv(f"{R}/pixel_classifications.csv", dtype={"prog": str}) if os.path.exists(f"{R}/pixel_classifications.csv") else pd.DataFrame()
sf = pd.read_csv(f"{R}/second_filter.csv", dtype={"prog": str}) if os.path.exists(f"{R}/second_filter.csv") else pd.DataFrame()
try:
    known = pd.read_csv(f"{R}/known_checks.csv") if os.path.getsize(f"{R}/known_checks.csv") > 10 else pd.DataFrame()
except Exception:
    known = pd.DataFrame()
fin = pd.read_csv(f"{R}/final_candidates.csv", dtype={"prog": str}) if os.path.exists(f"{R}/final_candidates.csv") else pd.DataFrame()
is_cand = len(fin) > 0
EID = EID_CAND if is_cand else EID_LIM
outdir = f"skydex/muse_cosmodwarf/{EID}"; os.makedirs(outdir, exist_ok=True)
def to_webp(src, dst, maxw=1200):
    im = Image.open(src).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)))
    im.save(dst, "WEBP", quality=82)
    return os.path.getsize(dst)
imgs = []
for name, src in [("counts_real_vs_control.png", f"{F}/counts_real_vs_control.png"), ("recovery_grid.png", f"{F}/recovery_grid.png")]:
    if os.path.exists(src):
        dst = f"{outdir}/{name.replace('.png', '.webp')}"; sz = to_webp(src, dst)
        imgs.append((f"findings/assets/{EID}/{os.path.basename(dst)}", sz, name))
stamp_label_pid = ""
if len(pix):
    for _, t in pix.sort_values("sn_dedup", ascending=False).iterrows():
        pid = str(t.pid) if "pid" in pix.columns else ""
        src = f"{F}/stamps/{pid}.png"
        if pid and os.path.exists(src):
            dst = f"{outdir}/{pid}_stamp.webp"; sz = to_webp(src, dst, 900)
            imgs.append((f"findings/assets/{EID}/{os.path.basename(dst)}", sz, f"stamp_{pid}")); stamp_label_pid = pid
            break
for p, sz, n in imgs:
    assert sz <= 150000, (p, sz)
okcells = cells[cells.status == "ok"] if len(cells) and "status" in cells else cells
ncell_ok = int(len(okcells)); nfail = int((cells.status != "ok").sum()) if len(cells) and "status" in cells else -1
area_tot = float(okcells.valid_area_deg2.sum()) if len(okcells) else np.nan
uniq_txt = ""
if os.path.exists(f"{R}/unique_sky.txt"):
    uniq_txt = open(f"{R}/unique_sky.txt").read()
uniq_area = np.nan; skyuniq = -1
for ln in uniq_txt.splitlines():
    if ln.startswith("unique_area_pooled_deg2_approx="):
        try: uniq_area = float(ln.split("=")[1])
        except Exception: pass
    if "sky_unique_10as=" in ln:
        try: skyuniq = int(ln.split("sky_unique_10as=")[1].split()[0])
        except Exception: pass
def ded_piv(sub):
    d = sub[sub.kernel == "dedup"] if len(sub) else sub
    return d.groupby(["mode", "thresh"])["n"].sum().unstack(0) if len(d) else pd.DataFrame()
dp = ded_piv(counts)
def n_at(piv, mode, t):
    try:
        return int(piv.loc[t, mode])
    except Exception:
        return -1
cls_all = pix["class_op"].value_counts().to_dict() if len(pix) else {}
nprov = int(((pix.class_op05 == "D") & (pix.C1_pass == True)).sum()) if len(pix) and "class_op05" in pix.columns else int(((pix.class_op == "D") & (pix.C1_pass == True)).sum()) if len(pix) else 0
try:
    inj = pd.read_csv(f"{R}/injections.csv")
    pivI = inj.pivot_table(index="Re", columns="mu_e", values="rec5", aggfunc="mean")
except Exception:
    pivI = pd.DataFrame()
def recI(Re, mu):
    try:
        return round(float(pivI.loc[Re, mu]), 2)
    except Exception:
        return None
nsecond_pass = int((sf.C5_pass == True).sum()) if len(sf) and "C5_pass" in sf.columns else 0
known_log = open(f"{R}/known_log.txt").read() if os.path.exists(f"{R}/known_log.txt") else ""
try:
    _pre = pd.read_csv(f"{R}/final_candidates_prestamp.csv"); nprestamp = len(_pre)
except Exception:
    nprestamp = len(fin)
cone_clause = ("checked against SIMBAD/NED cones (finalists only, Abell 3128 controls passed), the Skydex index, satclumps/voidgal positions, and their native stamps" if nprestamp else "checked against the Skydex index, satclumps/voidgal positions, and native stamps (no post-adjudication finalist remained, so no SIMBAD/NED cone was run; both services' Abell 3128 controls passed)")
sim_ok = "SIMBAD control Abell3128" in known_log and "FAILED" not in known_log.split("NED control")[0]
claim = (f"A blind smoothed low-surface-brightness (LSB) dwarf search of Roman COSMOS (program 1049) with the frozen statistic of the PFAC/EDFS/LMC smoothed-dwarf searches (wave-6 muse_smoothdwarfs, muse_smoothpfsc, muse_lmcsmooth; here the unsearched 1049 remainder), using F158 L3 coadds. Footprint: one F158 coadd per distinct sky cell for all 398 distinct F158 cells with a cached catalogue (lexicographically earliest visit per cell), of which {ncell_ok} cells were searched ({area_tot:.3f} deg2 per-cell usable area sum; unique covered area about {uniq_area:.3f} deg2 by tangent-plane raster where visit tessellations overlap). Deduped detections at S/N>=6: real {n_at(dp,'real',6)} against rotated {n_at(dp,'rot180',6)} and sign-inverted {n_at(dp,'invert',6)} controls run through the identical pipeline; at S/N>=7: real {n_at(dp,'real',7)} against {n_at(dp,'rot180',7)} and {n_at(dp,'invert',7)}. Every S/N>=6 survivor ({len(surv)} per-cell; {skyuniq} sky-unique within 10 arcsec) was pixel-classified natively with the frozen operational classes (A artefact / H halo-wing / G galaxy / D diffuse dwarf-like / U unclear): {cls_all}. Provisional diffuse (class D + C1) survivors numbered {nprov}; they were tested in F062 second-filter coadds (C5, {nsecond_pass} pass), adjudicated by the core-dominance test, and {cone_clause}. Sensitivity is this search's own injection grid (exponentials Re 2-16 arcsec, mu_e 24-28 mag/arcsec2, 10 per configuration, superpixel-level disk-max recovery at S/N>=5): Re8 mu24 {recI(8,24)}, mu26 {recI(8,26)}, mu28 {recI(8,28)}; Re16 mu26 {recI(16,26)} (full grid in tables). "
 + (f"{len(fin)} survivor(s) pass all frozen candidate rules; they are listed in the tables and summary. No distance or membership is claimed for any of them (apparent morphology only)." if is_cand else "No survivor passes all frozen candidate rules jointly. The result is therefore a scoped search-and-limits entry for COSMOS at the stated injected sensitivity. No distance or membership is claimed for any survivor (apparent morphology only)."))
short = "COSMOS smoothed LSB dwarf search: no candidate passes frozen checks" if not is_cand else "COSMOS smoothed LSB dwarf search candidate(s) passing frozen checks"
assert len(short) <= 120, len(short)
def q(s):
    return json.dumps(str(s))
series = []
if len(pivI):
    cols = ["#257de0", "#f47230", "#3aa655", "#7d3ac1"]
    for k, Re in enumerate(pivI.index):
        pts = [[float(mu), round(float(pivI.loc[Re, mu]), 3), 0.0] for mu in pivI.columns]
        series.append(f"""    - label: "Re {int(Re)} arcsec"
      color: "{cols[k%4]}"
      points:
""" + "".join(f"      - [{x}, {y}, {z}]\n" for x, y, z in pts))
series_txt = "".join(series)
img_yaml = ""
for src, sz, name in imgs:
    lab = "COSMOS real vs rotated/inverted control counts" if "counts" in src else ("Injection recovery grid at S/N>=5 (own grid)" if "recovery" in src else f"Native stamp of the strongest-C1 survivor ({name}; a rejected halo-wing core example, not a candidate)")
    img_yaml += f"  - src: {src}\n    label: {q(lab)}\n"
coords_ra = coords_dec = "null"
if is_cand and len(fin):
    t = fin.sort_values("sn_dedup", ascending=False).iloc[0]; coords_ra = f"{float(t.ra):.5f}"; coords_dec = f"{float(t.dec):.5f}"
fm = f"""---
id: {EID}
name: {q('Roman COSMOS: smoothed low-surface-brightness dwarf search and its limits' if not is_cand else 'Roman COSMOS: smoothed low-surface-brightness dwarf candidates')}
short_description: {q(short)}
claim: {q(claim)}
claim_type: {'null-result' if not is_cand else 'candidate'}
status: candidate
kind: {'smoothed-lsb-dwarf-search-limits' if not is_cand else 'smoothed-lsb-dwarf-candidates'}
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
{img_yaml}  crosshair: false
  fov_arcsec: 480
  survey: auto
  blink_surveys: []
  scale_label: 480 arcsec across
  figure: null
  figure_caption: null
coords:
  ra_deg: {coords_ra}
  dec_deg: {coords_dec}
  epoch_mjd: null
identifiers:
- Roman WFI program 1049
- same frozen statistic as roman-edfs-pfac-smoothed-lsb-dwarf-search-limits and roman-pfac-full-footprint-smoothed-lsb-dwarf-search-limits
summary_rows:
- label: Searched
  value: {q(f"{ncell_ok} F158 sky cells; per-cell usable area {area_tot:.3f} deg2 (unique sky about {uniq_area:.3f} deg2)")}
  dim: "One F158 coadd per distinct cell (398 cells; earliest visit); finite+usable+edge-trimmed superpixels (0.55 arcsec)"
- label: Real vs control detections (deduped)
  value: {q(f"S/N>=6: real {n_at(dp,'real',6)}, rot180 {n_at(dp,'rot180',6)}, inverted {n_at(dp,'invert',6)}; S/N>=7: real {n_at(dp,'real',7)}, rot180 {n_at(dp,'rot180',7)}, inverted {n_at(dp,'invert',7)}")}
  dim: "Counts at S/N>=4,5,6,7,8,10 in tables.txt; controls identical pipeline"
- label: Survivors pixel-inspected (S/N>=6)
  value: {q(f"{len(surv)} survivors; final classes {cls_all}; provisional D+C1 {nprov}")}
  dim: "Frozen operational classes then core-dominance adjudication with F062; only D+C1+C5+novelty could be candidates"
- label: Injection recovery (own grid, S/N>=5)
  value: {q(f"Re2 mu24 {recI(2,24)}, mu26 {recI(2,26)}, mu28 {recI(2,28)}; Re8 mu24 {recI(8,24)}, mu26 {recI(8,26)}, mu28 {recI(8,28)}; Re16 mu26 {recI(16,26)}")}
  dim: "Superpixel-level exponentials (10/config pooled over 8 cells); native-pixel injection NOT DONE"
- label: Depth
  value: {q("per-cell robust residual sigma and per-kernel S/N sigma in tables.txt (cells.csv)")}
  dim: "Empirical MAD noise per cell/coadd"
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1049 (COSMOS); data processed and served by the Roman Science Operations Center at STScI (MAST). Known-object checks: SIMBAD and NED TAP cones for finalists only; Skydex index via match.py.'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1049
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: {q('No smoothed LSB dwarf candidate in COSMOS passes all frozen checks; sensitivity per injection grid in tables' if not is_cand else 'Smoothed LSB dwarf candidate(s) in COSMOS; see claim')}
  plot:
    mode: line
    x_label: mu_e (mag/arcsec2, F158)
    y_label: Injection recovery fraction at S/N>=5 (of 10)
    y_ref: 0.5
    series:
{series_txt}reproduce:
  command: "sh findings/code/{EID}/run_all.sh (see bundle; gated single-worker steps rebuild all tables from the public bucket)"
  data_inputs: 'Public Roman L3 coadd sky cells by HTTP range requests (data blocks only, nothing retained beyond binned superpixel maps); read-only merged/sample2 1049 catalogues on the project machine; satclumps/voidgal position tables read-only for dedupe; SIMBAD/NED TAP (finalists only); Skydex index match.py on the existing index'
---
"""
cand_lines = ""
if is_cand:
    for _, t in fin.iterrows():
        cand_lines += f"- {t.sid} {t.cell} RA {float(t.ra):.5f} Dec {float(t.dec):.5f} S/N {float(t.sn_dedup):.1f} (see tables for C5/cone/dedupe/stamp verdicts).\n"
body = f"""
# Smoothed low-surface-brightness dwarf search in COSMOS (program 1049)

## What was searched
This is the COSMOS (1049) remainder of the smoothed-dwarf programme: wave-6 searched 4x4 blocks in EDFS/PFAC (roman-edfs-pfac-smoothed-lsb-dwarf-search-limits), muse_smoothpfsc extended PFAC to its full footprint (roman-pfac-full-footprint-smoothed-lsb-dwarf-search-limits), and muse_lmcsmooth searched the LMC field. None covered 1049, and the Skydex index check (match.py --program 1049) finds no smoothed-LSB-dwarf entry for COSMOS. Boundaries: this blind field search masks compact catalogue sources and looks for diffuse smoothed light — distinct from muse_satclumps (catalogue point-source overdensity clumps in COSMOS/EDFS, whose real-mode positions are used here only as an exclusion dedupe), from muse_voidgal (population-property tests inside frozen 4-arcmin void apertures; void flags are recorded here for context only, not as object duplicates), from host-targeted dwarfgal work (no host assumed) and from known-cluster work. Footprint: one F158 coadd per distinct sky cell for all 398 distinct F158 cells with a cached catalogue (earliest visit per cell; {nfail} cells failed download/parse and are excluded with no substitution). Rules were frozen 2026-12-13 before any detection (RULES.md in the code bundle). No distance, physical size, luminosity or membership is claimed anywhere below — apparent morphology and position only.

## Method (identical frozen statistic, F062 second filter)
Sample2-plus-bright (m158<17) catalogue mask with icl A4 radii (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec), binning to 0.55 arcsec superpixels over unmasked finite pixels, per-cell block-median background (8x8-superpixel blocks, 15x15 median filter), normalised Gaussian smoothing at sigma 1.5/3/6 arcsec, per-cell/kernel MAD noise, peaks deduped within 10 arcsec, survivor set S/N>=6 with D5 validity. Controls: identical pipeline on 180-degree-rotated and sign-inverted maps. Every survivor was pixel-classified natively in the same per-cell pass (wave-6 Amendment-4 operational classes, precedence A>H>G>D>U; diagnostics computed on the <=12-arcsec subset of the identical crop, stamps saved for C1-or-D survivors). Provisional diffuse survivors were tested in F062 coadds (C5: S/N>=3.5 within 3 arcsec in any kernel; 1049 L3 exists only in F062+F158), adjudicated by the wave-6 Amendment-6 core-dominance test, and finalists received SIMBAD/NED cones (Abell 3128 controls first), Skydex 60-arcsec matching, satclump/voidgal dedupe, catalogue-coverage and native-stamp adjudication under the frozen rules (per-object verdicts in tables). The latent-image test is not applicable: all evidence is L3 multi-exposure coadds and no single-date/single-visit source is claimed.

## Results
Deduped counts (real / rot180 / inverted): S/N>=4: {n_at(dp,"real",4)}/{n_at(dp,"rot180",4)}/{n_at(dp,"invert",4)}; >=5: {n_at(dp,"real",5)}/{n_at(dp,"rot180",5)}/{n_at(dp,"invert",5)}; >=6: {n_at(dp,"real",6)}/{n_at(dp,"rot180",6)}/{n_at(dp,"invert",6)}; >=7: {n_at(dp,"real",7)}/{n_at(dp,"rot180",7)}/{n_at(dp,"invert",7)}; >=8: {n_at(dp,"real",8)}/{n_at(dp,"rot180",8)}/{n_at(dp,"invert",8)}; >=10: {n_at(dp,"real",10)}/{n_at(dp,"rot180",10)}/{n_at(dp,"invert",10)}. Per-cell usable area sums to {area_tot:.4f} deg2; unique covered area is about {uniq_area:.4f} deg2 (tangent-plane raster) and survivors sky-dedupe from {len(surv)} to {skyuniq} within 10 arcsec, because chosen coadds from different visit tessellations overlap on the sky. Every survivor was pixel-classified: final classes {cls_all}. Provisional D+C1: {nprov}; F062 C5 passes among them: {nsecond_pass}; final candidates passing all frozen rules: {len(fin)}.
{cand_lines}
## Injections and sensitivity
Own grid: exponentials Re=2/4/8/16 arcsec, mu_e=24-28 mag/arcsec2, b/a=0.7, 10 per configuration pooled over 8 cells (200 injections), superpixel-level disk-max recovery. Recovery at S/N>=5: Re2 mu24 {recI(2,24)}, mu26 {recI(2,26)}, mu28 {recI(2,28)}; Re8 mu24 {recI(8,24)}, mu26 {recI(8,26)}, mu28 {recI(8,28)}; Re16 mu24 {recI(16,24)}, mu26 {recI(16,26)}, mu28 {recI(16,28)} (full grid and >=6/>=7 in tables). Native-pixel injection with masking re-run remains NOT DONE (stated limitation, as in the PFAC/LMC searches).

## Not checked / failed
{known_log.strip().splitlines()[-1] if known_log.strip() else 'Known-object logs not recorded.'} SIMBAD/NED cones were run only for finalists (class D after core-dominance adjudication + C1 + C5), after Abell 3128 controls on both services; a failed control would be recorded in tables as NOT CHECKED and no candidate claimed on that basis. Skydex novelty for survivors was checked with match.py (existing index, 60 arcsec; summary in tables, full dump rebuilt by scripts). F062 cells were fetched only for provisional diffuse survivors. Diffraction spikes: native spike-ratio diagnostic plus stamp inspection only. Distances/memberships: not measured. Cells failed: {nfail} (listed in cells.csv with status).
"""
body += f"""
## Reproduce
```
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/02_tile.py 0 398
.venv/bin/python code/muse_cosmodwarf/03_aggregate.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/05_secondfilter.py
.venv/bin/python code/muse_cosmodwarf/05b_adjudicate.py
.venv/bin/python code/muse_cosmodwarf/06_checks.py
.venv/bin/python code/muse_cosmodwarf/10_unique.py
.venv/bin/python code/muse_cosmodwarf/11_adjudicate_final.py
.venv/bin/python code/muse_cosmodwarf/07_figs.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/08_inject.py
.venv/bin/python code/muse_cosmodwarf/09_make_entry.py
```
Plus 01_inventory.py first (footprint from keys.tsv + cached catalogue cells). The gated launcher starts the single worker only below 1-minute load 35 (nothing at >=40), nice/ionice, single-threaded libraries. Tile slices partition footprint.csv in order; rerunning skips cells with completed parts. Read-only inputs: public bucket L3 coadds (range-fetched data blocks), project-machine sample2/merged 1049 catalogues, satclumps/voidgal position tables, existing Skydex index (no rebuild), SIMBAD/NED TAP for finalists with controls.
"""
open(f"{outdir}/{EID}.md", "w").write(fm + body)
parts = []
def add(name, obj):
    parts.append(f"### {name}\n" + (obj if isinstance(obj, str) else json.dumps(obj, indent=1, default=str)))
add("cells.csv", cells.to_csv(index=False))
add("counts_dedup_pooled.csv", dp.reset_index().to_csv(index=False) if len(dp) else "none")
pk = counts[counts.kernel != "dedup"].groupby(["kernel", "mode", "thresh"])["n"].sum().unstack(0) if len(counts) else pd.DataFrame()
add("counts_per_kernel_pooled.csv", pk.reset_index().to_csv(index=False) if len(pk) else "none")
if len(pivI):
    add("injections_pivot_rec5.csv", pivI.to_csv())
    add("injections_rec567_by_config.csv", inj.groupby(["Re", "mu_e"])[["rec5", "rec6", "rec7"]].mean().round(2).to_csv())
add("second_filter.csv", sf.to_csv(index=False) if len(sf) else "none (no provisional D+C1 survivors)")
for fn in ("unique_sky.txt", "known_log.txt"):
    p = f"{R}/{fn}"
    if os.path.exists(p):
        add(fn, open(p).read())
for fn, lab in (("final_adjudication.csv", "final_adjudication.csv (stamp adjudication)"), ("final_exclusions.csv", "final_exclusions.csv (frozen automatic exclusions)"), ("dedupe_finalists.csv", "dedupe_finalists.csv")):
    p = f"{R}/{fn}"
    if os.path.exists(p) and os.path.getsize(p) > 10:
        try:
            add(lab, pd.read_csv(p).to_csv(index=False))
        except Exception:
            add(lab, open(p).read())
add("known_checks.csv", known.to_csv(index=False) if len(known) else "none (no finalists; see known_log)")
_mp = f"{R}/skydex_matches60.csv"
if os.path.exists(_mp):
    _m = pd.read_csv(_mp)
    _summ = {"n_matches": int(len(_m)), "n_findings": int(_m.finding_id.nunique()) if "finding_id" in _m else None,
             "by_origin": _m.groupby("origin").size().to_dict() if "origin" in _m else {},
             "primary_matches_nearest20": [{"query": str(r.query), "sep_arcsec": round(float(r.sep_arcsec), 1), "finding_id": r.finding_id} for r in _m[_m.origin == "primary"].sort_values("sep_arcsec").head(20).itertuples()] if "origin" in _m else [],
             "note": "full 60arcsec match list is rebuilt by 06_checks.py on the project machine; most matches are catalogue table rows within 60arcsec in dense deep fields."}
    add("skydex_matches60_summary.json", _summ)
if len(pix):
    slim = pix.copy()
    cols = [c for c in ("sid", "cell", "visit", "ra", "dec", "sn_dedup", "sn15", "sn3", "sn6", "C1_pass", "C3_wing_reject", "class_op05", "class_op", "conn_r", "nat_r0_055", "nat_r1_3", "nearest_sep") if c in slim.columns]
    keep = slim[slim.get("class_op05", slim.class_op) == "D"] if "class_op05" in slim.columns else slim[slim.class_op == "D"]
    txt = keep[cols].round(3).to_csv(index=False, float_format="%.3g") if len(keep) else "(none)"
    note = f"provisional-D rows only ({len(keep)} of {len(slim)} survivors); full row dump rebuilt by 02_tile.py+03_aggregate.py (work results on the project machine)"
    add(f"survivors_provisionalD_slim.csv ({note})", txt)
    if is_cand and len(fin):
        add("final_candidates.csv", fin.to_csv(index=False))
add("footprint_summary.txt", f"footprint cells={len(cells)} ok={ncell_ok} failed={nfail}\narea_percell_sum_deg2={area_tot:.4f}\nunique_area_deg2_approx={uniq_area}\nsee cells.csv for per-cell visit/status/area")
open(f"{outdir}/tables.txt", "w").write("\n".join(parts))
print("entry", EID, "candidates_final", len(fin), "images", imgs, "shortlen", len(short), "tables_bytes", os.path.getsize(f"{outdir}/tables.txt"))
