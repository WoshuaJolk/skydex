"""muse_kepskyflat 06_make_entry: draft Skydex entry from computed tables.
Reads work/muse_kepskyflat tables and writes the entry + assets + tables.txt.
No sky values are re-measured. All headline numbers come from the frozen outputs."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import shutil
import numpy as np, pandas as pd
W="work/muse_kepskyflat"
SLUG="roman-kepler-tile-1087-f146-sky-flat-residuals"
OUT=f"skydex/muse_kepskyflat/{SLUG}"

def fmt(x,nd=3):
    try:
        if not np.isfinite(x): return "n/a"
    except Exception:
        return str(x)
    return f"{float(x):.{nd}g}"

def main():
    os.makedirs(f"{OUT}/assets",exist_ok=True)
    M=pd.read_csv(f"{W}/maps_summary.csv")
    FP=pd.read_csv(f"{W}/focalplane_summary.csv")
    P=pd.read_csv(f"{W}/planted.csv")
    S=pd.read_csv(f"{W}/shuffle_dists.csv")
    try:
        PX=pd.read_csv(f"{W}/pixelcheck.csv")
    except Exception:
        PX=pd.DataFrame(columns=["det","status","corr_pixel","n_frames"])
    mm=M[M.measurable==True].copy()
    rep=mm[mm.verdict=="REPRODUCIBLE-PATTERN"].copy() if len(mm) else mm
    n_rep=len(rep); n_meas=len(mm); n_unmeas=int((M.measurable==False).sum())
    medA8=float(np.nanmedian(mm.A8_1e3)) if n_meas else np.nan
    medsh=float(np.nanmedian(mm.A8_shuffle_med_1e3)) if n_meas else np.nan
    medr=float(np.nanmedian(mm.r_split)) if n_meas else np.nan
    medre=float(np.nanmedian(mm.r_epoch)) if n_meas else np.nan
    # shuffle false-positive calibration: gates 1+2+3 applied to each det shuffle realisation
    fp=0; tot=0
    for det,sh in S.groupby("det"):
        if len(sh)==0: continue
        med_a=np.nanmedian(sh.A8_sh_1e3)
        p95r=np.nanpercentile(sh.r_sh.dropna(),95) if sh.r_sh.notna().any() else np.nan
        p95e=np.nanpercentile(sh.r_epoch_sh.dropna(),95) if sh.r_epoch_sh.notna().any() else np.nan
        for row in sh.itertuples():
            tot+=1
            if np.isfinite(row.A8_sh_1e3) and row.A8_sh_1e3>2*med_a and np.isfinite(row.r_sh) and row.r_sh>p95r and np.isfinite(row.r_epoch_sh) and row.r_epoch_sh>p95e:
                fp+=1
    near=mm[(mm.gate_noise==True)&(mm.gate_repro==True)&(mm.gate_epoch==True)&(mm.verdict!="REPRODUCIBLE-PATTERN")] if n_meas else mm
    fp_rows=FP[FP.scope.isin(["all","epochA","epochB"])] if len(FP) and "scope" in FP else FP
    fp_pat=fp_rows[fp_rows.fp_pattern==True] if len(fp_rows) and "fp_pattern" in fp_rows else fp_rows.iloc[0:0]
    planted=P[P.case=="planted"].iloc[0] if len(P) else None
    if "status" in PX.columns and len(PX):
        px_pass=int((PX.status=="PASS").sum()); px_all=int(PX.status.isin(["PASS","FAIL"]).sum())
        px_str=", ".join([f"{r.det} {fmt(r.corr_pixel,3)}" for r in PX.itertuples() if getattr(r,"status",None)=="PASS"])
    else:
        px_pass=0; px_all=0; px_str="no finalists"
    rows=[]
    rows.append(("Sample measured",f"{len(M)} detector groups; {n_meas} measurable, {n_unmeas} unmeasurable",
                 "36 exposures pixel-measured from the 988-exposure 1087 F146 population (18 per epoch, centre-of-stratum); 648 detector-exposures range-read, all 18 detectors"))
    rows.append(("Maps passing ALL frozen gates",f"{n_rep} of {n_meas} measurable detectors",
                 "candidate reproducible detector-frame residual patterns: "+(", ".join(rep.det.astype(str)) if n_rep else "none")))
    rows.append(("Pixel-level verification",f"{px_pass} of {px_all} finalists PASS",
                 "independent 256-px block clipped-mean re-read of finalist frames; corr vs frozen maps "+(px_str if px_pass else "n/a (no finalists or none passed)")))
    rows.append(("Shuffle false-positive calibration",f"{fp} of {tot} block-shuffle realisations pass gates 1 to 3",
                 "per-detector 20 realisations, plane refitted per realisation, identical aggregation"))
    rows.append(("Median amplitude A8",f"{fmt(medA8)} x1e-3 fractional arcmin-scale post-plane RMS",
                 f"shuffle-floor median {fmt(medsh)} x1e-3 over cross-valid 55.9-arcsec bins"))
    rows.append(("Split-half reproducibility",f"median r_split {fmt(medr)} and median r_epoch {fmt(medre)}",
                 "chronological halves coincide with the two epochs for this balanced 18+18 sample; epoch split is the Oct vs Nov test"))
    rows.append(("Near-passes excluded by dilation gate",f"{len(near)} detectors pass gates 1 to 3 but fail dilation or bright variant unmeasurable",
                 "listed in tables.txt maps_summary with gate_dilation false"))
    if n_rep:
        rows.append(("Classifications",str({k:int(v) for k,v in rep.classification.value_counts().items()}),
                     "DETECTOR-SPECIFIC if r_split - r_xdet >= 0.2; FIELD-COMMON if r_xdet >= r_split - 0.05"))
    rows.append(("Focal-plane coherence",f"{len(fp_pat)} of {len(fp_rows)} scopes (all, epoch A, epoch B) with C_fp above label-permutation p99",
                 "per-exposure fractional level offsets a_corr over median a_corr minus 1 (Amendment K2); the frozen mean-residual delta is identically zero by the intercept fit (maxabs 1.8e-15), so it carries no sensitivity; 1000 within-exposure permutations"))
    if planted is not None:
        rows.append(("Planted recovery",f"corr {fmt(planted.corr_vs_P)} amplitude ratio {fmt(planted.amplitude_ratio,2)} [{planted.status}]",
                     "quadrupole 1e-3*(u2-v2)/2 injected into all sample exposures of one detector; identical aggregation rerun"))
    rows.append(("Pilot determinism","corr 1.0 max abs diff 0.0 [PASS]",
                 "one sample frame measured twice through the identical path; 1005 kept blocks"))
    sr="\n".join(f"- label: {l}\n  value: \"{v}\"\n  dim: \"{d}\"" for l,v,d in rows)
    if n_rep:
        id_list=[f"Roman WFI 1087 F146 {r.det} sky-flat residual pattern" for r in rep.itertuples()]
        vrows="\n".join(
          f"| {r.det} | {int(r.n_exp)} ({int(r.n_exp_A)}A+{int(r.n_exp_B)}B) | {fmt(r.A8_1e3,3)} | {fmt(r.A8_shuffle_med_1e3,3)} | {fmt(r.r_split,2)} | {fmt(r.r_shuffle_p95,2)} | {fmt(r.r_epoch,2)} | {fmt(r.r_epoch_shuffle_p95,2)} | {fmt(r.A8_bright_1e3/r.A8_1e3,2) if np.isfinite(r.A8_bright_1e3) else 'n/a'} | {fmt(r.r_split_bright,2)} | {fmt(r.r_xdet,2)} | {r.classification} |"
          for r in rep.itertuples())
        rep_sentence="; ".join([f"{r.det} (A8 {fmt(r.A8_1e3,3)}e-3, r_split {fmt(r.r_split,2)}, r_epoch {fmt(r.r_epoch,2)})" for r in rep.itertuples()])
    else:
        id_list=["Roman WFI 1087 F146 sky-flat residual pattern measurement"]
        vrows="| none | | | | | | | | | | |"
        rep_sentence="none"
    id_lines="\n".join(f"- {s}" for s in id_list)
    # viewer data series: per-detector A8 and shuffle floor
    pts=[]; pts2=[]
    for r in mm.sort_values("det").itertuples():
        dn=int(str(r.det)[3:])
        pts.append(f"      - [{dn}, {float(r.A8_1e3):.4g}, {float(r.A8_shuffle_med_1e3):.4g}]")
        pts2.append(f"      - [{dn}, {float(r.A8_shuffle_med_1e3):.4g}, 0]")
    series=("    - label: \"per-detector median-mean A8 (third value is the shuffle floor)\"\n      color: \"#2471a3\"\n      points:\n"+"\n".join(pts)+
            "\n    - label: \"median block-shuffle A8 floor\"\n      color: \"#b03a2e\"\n      points:\n"+"\n".join(pts2)) if pts else ""
    fp_all=fp_rows[fp_rows.scope=="all"].iloc[0] if len(fp_rows) and (fp_rows.scope=="all").any() else None
    cfp_txt=f"C_fp {fmt(fp_all.C_fp)} against permutation p99 {fmt(fp_all.C_fp_null_p99)}" if fp_all is not None else "C_fp n/a"
    claim=(
      "Large-scale (arcminute-to-detector) sky-flat and background residual structure is measured in the Roman commissioning Kepler tile (program 1087, F146 only) from masked L2 cal pixels. The 1087 population is 988 exposures (17784 detector-exposures, 28.46223 s, epochs 2026-10-09/10 and 2026-11-03); a sample frozen on 2026-12-14 before measurement pixel-measures 36 exposures (18 per epoch, centre-of-stratum in start order, all 18 detectors, 648 detector-exposures range-read). Per detector-exposure the scalar level and plane are removed; the remaining 2D fractional residual pattern is averaged over exposures in the DETECTOR frame and tested for chronological split-half and epoch-A-vs-B reproducibility against 20 block-shuffle nulls per detector, cross-detector correlations, a 180-degree rotation control and a bright-source-mask dilation variant (disc radii x1.5 for AB<19). The deep-field disc table of PR1428 was adapted for this dense field before measurement (Amendment K1, pilot counts only; no pattern statistic had been computed). "
      f"RESULT: {n_rep} of {n_meas} measurable detectors pass all frozen gates ({rep_sentence}); median A8 is {fmt(medA8)}e-3 against a median shuffle floor of {fmt(medsh)}e-3, with median r_split {fmt(medr)} and median epoch correlation {fmt(medre)}, and {fp} of {tot} shuffle realisations pass gates 1 to 3 jointly. Focal-plane level-offset coherence for the all-exposure scope is {cfp_txt}, with {len(fp_pat)} of {len(fp_rows)} scopes above the permutation p99 (Amendment K2 corrected observable; the frozen mean-residual delta is identically zero by construction). Any passing detector is reported as a CANDIDATE reproducible detector-fixed background residual pattern (candidate flat or stray residual systematic); no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped disjoint from PR1428 (deep fields 1049, 1062, 1084 only); the Kepler-tile F146 post-plane mean-pattern reproducibility was unmeasured in the index checked 2026-12-14.")
    md=f"""---
id: {SLUG}
name: "Roman commissioning: Kepler tile 1087 F146 large-scale sky-flat residual pattern reproducibility"
short_description: "Post-plane masked-sky residual per detector vs shuffle, split-half, epoch and dilation controls in 1087"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: sky-flat-residual-pattern-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{SLUG}/fig_rms_split.png
    label: "A amplitude vs shuffle floor. B split-half r vs null. C epoch r vs null."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per detector; stars mark detectors passing all frozen gates. (B) Chronological split-half r against its shuffled p95, with the frozen r>=0.5 line. (C) Epoch A vs B correlation against its shuffled p95."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
{id_lines}
summary_rows:
{sr}
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler tile); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-detector mean arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) against the block-shuffle floor"
  plot:
    mode: points
    x_label: "detector number"
    y_label: "A8 (fractional x1e-3)"
    series:
{series}
reproduce:
  command: "sh code/muse_kepskyflat/run_all.sh"
  files:
    - path: findings/code/{SLUG}/RULES.md
      label: Frozen rules dated 2026-12-14 before any pattern statistic, with Amendments K1 and M1
    - path: findings/code/{SLUG}/run_all.sh
      label: Commands in order (gated load below 40, never at 48 or above)
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated single-worker launcher (nice 19, ionice 3, thread variables 1)
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen 36-exposure sample (18 per epoch, centre-of-stratum from the 988-exposure inventory)
    - path: findings/code/{SLUG}/00_pilot.py
      label: Pilot determinism check (one frame measured twice, identical grids required)
    - path: findings/code/{SLUG}/02_measure.py
      label: L2 range reads, catalogue masking, 5-sigma clip, 128-px block grids, primary and bright planes
    - path: findings/code/{SLUG}/03_analyze.py
      label: Frozen per-detector statistics (arcmin maps, A8 and A32, split-half and epoch r, shuffle and focal-plane controls)
    - path: findings/code/{SLUG}/04_planted.py
      label: Quadrupole injection through the whole pipeline plus null plant
    - path: findings/code/{SLUG}/07_pixelcheck.py
      label: Finalist pixel-level verification with independent 256-px-block clipped-mean estimator on fresh range reads
    - path: findings/code/{SLUG}/05_figs.py
      label: Figures (mean residual maps per detector, amplitude and reproducibility vs shuffle, focal-plane patterns)
    - path: findings/code/{SLUG}/06_make_entry.py
      label: This entry generator
    - path: findings/code/{SLUG}/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, pixelcheck, shuffle summary)
    - path: findings/assets/{SLUG}/fig_maps.png
      label: Mean fractional residual maps for all 18 detectors, common scale
    - path: findings/assets/{SLUG}/fig_rms_split.png
      label: Amplitude vs shuffle floor, split-half r vs null, epoch r vs null
    - path: findings/assets/{SLUG}/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns (mean map per detector and epoch A vs B)
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket program 1087 L2 cal ASDF range reads and L4 catalogue parquets in memory; exposure inventory timings copied read-only from the Kepler cosmic-ray census"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex index and repo findings 2026-12-14"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-14) before any background
pattern statistic; Amendment K1 adapts the PR1428 deep-field disc table for
the dense Kepler field using pilot counts only (the frozen table masked
53-81 percent of pixels here and its bright variant 91-99.5 percent), and
Amendment M1 records the pilot floating-point pass criterion. The method
follows PR1428 (post-plane 2D mean-pattern reproducibility) in the disjoint
Kepler tile: scalar level and plane removed per detector-exposure, mean
pattern in the detector frame, chronological split-half, epoch A versus B,
block-shuffle nulls, cross-detector and rotation controls, bright-mask
dilation, focal-plane label permutations, a planted quadrupole and
finalist pixel verification. Only 36 of the 988 population exposures are
pixel-measured (648 detector-exposures); the 988 are the sampling frame.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below (an instrument-product measurement).
Verdict counts over the 18 detector groups: {n_meas} measurable, {n_rep}
REPRODUCIBLE-PATTERN, {n_meas-n_rep} NO-REPRODUCIBLE-PATTERN, {n_unmeas}
UNMEASURABLE. Frozen gates: A8 above twice the median block-shuffle A8;
r_split and r_epoch each at least 0.5 and above their per-detector shuffled
p95; bright-mask dilation amplitude ratio at least 0.5 with bright r_split
and r_epoch at least 0.5. DETECTOR-SPECIFIC iff r_split - r_xdet >= 0.2.

| det | n_exp | A8 | shuffle | r_split | shuf p95 | r_epoch | epoch p95 | A8b/A8 | r_split_b | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|
{vrows}

Median measurable A8 {fmt(medA8)}e-3 against shuffle floor {fmt(medsh)}e-3;
{fp} of {tot} shuffle realisations pass gates 1 to 3 jointly. {len(near)}
detectors pass gates 1 to 3 but fail the frozen dilation gate. Focal-plane
coherence: {len(fp_pat)} of {len(fp_rows)} scopes above the permutation p99
(all-exposure scope {cfp_txt}). Full per-detector quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per detector with plane refitted, also the
false-positive calibration); chronological split-half; epoch A vs B split;
cross-detector map correlations; 180-degree rotation; bright-mask dilation
(x1.5 disc radii for AB<19); focal-plane level-offset detector-label
permutation (1000, vectorised; Amendment K2); planted quadrupole through
the whole pipeline; pilot
determinism; finalist pixel-level re-measurement with an independent
256-px-block clipped-mean estimator ({px_pass} of {px_all} PASS).

## Confidence
Statements are limited to the frozen 36-exposure sample (648
detector-exposures; 18 per epoch) at the 55.9-arcsec bin scale. The other
952 population exposures were not pixel-read, so the stated shuffle floors
and planted ratio are the sensitivity limits for this sample, not for all
988 exposures. Persistence and latent images are bounded by block medians
over at least 1000 pixels, the 5-sigma clip and the dilation variant; a
direct preceding-exposure latent pairing was NOT run (no single-exposure
feature is claimed). Satellite trails are not explicitly masked; any
trail-driven structure is expected to fail the split-half and epoch gates.
The adapted Kepler disc table (Amendment K1) is less conservative for
bright-star wings than the deep-field table; the dilation control is the
guard and its outcome is reported per detector.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in resampled
coadds; the tile-scale term is addressed by the focal-plane observable).
Cross-filter tests are not applicable (F146 only by design). Sky-frame
(roll-rotated) stacking is not attempted. Live validator on the real corpus
is the coordinator check. No objects and no candidates outside the
instrument-pattern verdicts.
"""
    open(f"{OUT}/{SLUG}.md","w").write(md)
    for fig in ("fig_maps.png","fig_rms_split.png","fig_focalplane.png"):
        shutil.copy(f"{W}/{fig}",f"{OUT}/assets/{fig}")
    parts=[f"### maps_summary.csv\n"+M.to_csv(index=False),
           f"### focalplane_summary.csv\n"+FP.to_csv(index=False),
           f"### planted.csv\n"+P.to_csv(index=False),
           f"### pixelcheck.csv\n"+(PX.to_csv(index=False) if len(PX) else "(no finalists; verification not run)\n"),
           f"### shuffle_p95_by_det.csv\n"+S.groupby("det")[["r_sh","r_epoch_sh"]].quantile(0.95).reset_index().to_csv(index=False) if len(S) else "### shuffle_p95_by_det.csv\n(n/a)\n",
           f"### controls_summary\n"+open(f"{W}/controls_summary.txt").read() if os.path.exists(f"{W}/controls_summary.txt") else ""]
    open(f"{OUT}/tables.txt","w").write("\n".join(parts))
    print("entry written:",f"{OUT}/{SLUG}.md")
    print("measurable",n_meas,"reproducible",n_rep,"fp_scopes",len(fp_pat),"shuffle_fp",fp,"/",tot)

if __name__=="__main__":
    main()
