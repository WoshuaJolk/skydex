"""muse_1043skyflat 06_make_entry: draft Skydex entry from computed tables.

Reads work/muse_1043skyflat/{maps_summary.csv, focalplane_summary.csv,
planted.csv, pixelcheck.csv, shuffle_dists.csv, leave_one_det_out.csv,
controls_summary.txt, frames_new.csv, sample.csv} and writes
skydex/muse_1043skyflat/<slug>/ (entry md + assets + tables.txt).
No values are re-measured; every number is read from pipeline outputs.
Epoch discipline: every pooled number is stated with its epoch splits.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import shutil
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
W = "work/muse_1043skyflat"
SLUG = "roman-commissioning-1043-sky-flat-residuals"
OUT = f"skydex/muse_1043skyflat/{SLUG}"
WAVE = {"F062": 0.62, "F158": 1.58}


def read_csv(path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        try:
            return pd.read_csv(path)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


def fmt(x, nd=2):
    try:
        return f"{float(x):.{nd}f}" if np.isfinite(float(x)) else "n/a"
    except Exception:
        return "n/a"


def main():
    os.makedirs(f"{OUT}/assets", exist_ok=True)
    M = pd.read_csv(f"{W}/maps_summary.csv")
    FP = read_csv(f"{W}/focalplane_summary.csv")
    P = read_csv(f"{W}/planted.csv")
    S = read_csv(f"{W}/shuffle_dists.csv")
    LOO = read_csv(f"{W}/leave_one_det_out.csv")
    PX = read_csv(f"{W}/pixelcheck.csv")
    man = read_csv(f"{W}/sample.csv")
    fr = read_csv(f"{W}/frames_new.csv")
    mm = M[M.measurable == True].copy() if len(M) else M
    rep = mm[mm.verdict == "REPRODUCIBLE-PATTERN"].copy() if len(mm) else mm
    n_rep = len(rep); n_meas = len(mm)
    n_unmeas = int((M.measurable == False).sum()) if len(M) else 0
    n_exp_sample = len(man)
    n_frames_ok = int((fr.status == "OK").sum()) if len(fr) and "status" in fr else 0
    medA8 = float(np.nanmedian(mm.A8_1e3)) if n_meas else np.nan
    medsh = float(np.nanmedian(mm.A8_shuffle_med_1e3)) if n_meas else np.nan
    medrw = float(np.nanmedian(mm.r_within_median)) if n_meas and "r_within_median" in mm else np.nan
    medrc = float(np.nanmedian(mm.r_cross_min)) if n_meas and "r_cross_min" in mm else np.nan
    # shuffle false-positive calibration: realisations passing gates 1-3 combined (noise+within+cross)
    fp = 0; tot = 0
    if len(S) and "r_cross_sh" in S:
        for r in mm.itertuples():
            sh = S[(S.filt == r.filt) & (S.det == r.det)]
            if len(sh) == 0:
                continue
            med_a = np.nanmedian(sh.A8_sh_1e3)
            rwp = np.nanpercentile(sh.r_within_sh.dropna(), 95) if sh.r_within_sh.notna().any() else np.nan
            rcp = np.nanpercentile(sh.r_cross_sh.dropna(), 95) if sh.r_cross_sh.notna().any() else np.nan
            fp += int(sum(1 for row in sh.itertuples()
                          if np.isfinite(row.A8_sh_1e3) and np.isfinite(med_a) and row.A8_sh_1e3 > 2 * med_a
                          and np.isfinite(row.r_within_sh) and np.isfinite(rwp) and row.r_within_sh > rwp
                          and np.isfinite(row.r_cross_sh) and np.isfinite(rcp) and row.r_cross_sh > rcp))
            tot += len(sh)
    near = mm[(mm.gate_noise == True) & (mm.gate_repro == True) & (mm.verdict != "REPRODUCIBLE-PATTERN")] if n_meas else mm
    filt_pass = [f for f, s in rep.groupby("filt") if len(s) >= 5] if n_rep else []
    if len(FP) and "epoch" in FP:
        fp_all = FP[FP.epoch == "ALL"]
        fp_ep = FP[FP.epoch != "ALL"]
    else:
        fp_all = FP; fp_ep = FP.iloc[0:0]
    fp_pat_all = fp_all[fp_all.fp_pattern == True] if len(fp_all) and "fp_pattern" in fp_all else fp_all.iloc[0:0]
    fp_pat_ep = fp_ep[fp_ep.fp_pattern == True] if len(fp_ep) and "fp_pattern" in fp_ep else fp_ep.iloc[0:0]
    planted = P[P.case == "planted"].iloc[0] if len(P) and "case" in P else None
    if len(PX) and "status" in PX:
        px_pass = int((PX.status == "PASS").sum())
        px_all = int(PX.status.isin(["PASS", "FAIL"]).sum())
        px_list = ", ".join(f"{r.filt} {r.det} corr {r.corr_pixel:.3f}" for r in PX.itertuples() if r.status == "PASS")
    else:
        px_pass = 0; px_all = 0; px_list = "n/a"
    verified = rep
    if len(PX) and "status" in PX and n_rep:
        pv = set((r.filt, r.det) for r in PX.itertuples() if r.status == "PASS")
        verified = rep[rep.apply(lambda r: (r.filt, r.det) in pv, axis=1)]
    n_ver = len(verified)
    usable_med = float(np.nanmedian(fr.frac_usable0)) if len(fr) and "frac_usable0" in fr else np.nan
    nblocks_med = float(np.nanmedian(fr.nblocks)) if len(fr) and "nblocks" in fr else np.nan
    epoch_counts = man.groupby(["epoch", "filt"]).size().to_dict() if len(man) and "epoch" in man else {}

    agg = mm.groupby(["filt"]).agg(
        medA8=("A8_1e3", "median"),
        madA8=("A8_1e3", lambda s: 1.4826 * np.nanmedian(np.abs(s - np.nanmedian(s)))),
        medsh=("A8_shuffle_med_1e3", "median"),
        medrw=("r_within_median", "median"), medrc=("r_cross_min", "median"),
        nrep=("verdict", lambda s: int((s == "REPRODUCIBLE-PATTERN").sum()))).reset_index() if n_meas else pd.DataFrame()

    rows = []
    rows.append(("Sample measured", f"{len(M)} (filter,detector) groups; {n_meas} measurable, {n_unmeas} unmeasurable",
                 f"{n_exp_sample} exposures (4 per filter per epoch across epochs E1-E3, main+overlap pointings), 18 detectors; {n_frames_ok} detector-exposures measured OK"))
    rows.append(("Maps passing ALL frozen gates", f"{n_rep} of {n_meas} measurable maps",
                 "candidate reproducible detector-frame residual patterns: " +
                 (", ".join(f"{r.filt} {r.det}" for r in rep.itertuples()) if n_rep else "none")))
    rows.append(("Pixel-level verification", f"{px_pass} of {px_all} finalists PASS",
                 "independent 256-px-block clipped-mean estimator on fresh L2 range reads; corr vs frozen pooled maps " + (px_list if px_pass else "n/a") + "; per-epoch corrs in tables.txt"))
    rows.append(("Verified headline maps", f"{n_ver} of {n_meas} measurable maps",
                 "maps passing all frozen gates AND the pre-stated pixel-verification threshold corr >= 0.5 (pooled)"))
    rows.append(("Shuffle false-positive calibration", f"{fp} of {tot} block-shuffle realisations pass gates 1-3 combined",
                 "per-map 20 realisations, plane refitted per realisation, identical epoch-split pipeline"))
    rows.append(("Median amplitude A8 (pooled, splits stated)", f"{medA8:.3g} x1e-3 (fractional, arcmin-scale post-plane RMS)",
                 f"shuffle-floor median {medsh:.3g} x1e-3; pooled = mean of per-epoch maps over cross-epoch-valid bins; per-epoch A8_E1/E2/E3 in tables.txt"))
    rows.append(("Epoch reproducibility", f"median within-epoch date-split r {fmt(medrw,3)}, median cross-epoch min-pair r {fmt(medrc,3)}",
                 "within = corr between the two sampled dates inside an epoch (median over epochs); cross = minimum of the E1-E2, E1-E3, E2-E3 pairwise epoch-map correlations"))
    rows.append(("Near-passes excluded by the frozen dilation gate", f"{len(near)} maps pass amplitude+within+cross gates but fail the bright-disc-mask variant",
                 "frozen rule requires A8_bright/A8 >= 0.5 and bright within/cross splits >= 0.5"))
    if n_rep:
        rows.append(("Classifications", str({k: int(v) for k, v in rep.classification.value_counts().items()}),
                     "DETECTOR-SPECIFIC means r_cross_min - r_xdet >= 0.2; FIELD-COMMON means r_xdet >= r_cross_min - 0.05 (r_xdet on pooled maps)"))
        rows.append(("Filter-common flag", f"{int(rep.flag_filter_common.sum())} of {n_rep} (r_xfilt >= 0.5)",
                     "median cross-filter pooled-map correlation per detector"))
    rows.append(("Focal-plane (tile-scale) coherence",
                 f"pooled {len(fp_pat_all)} of {len(fp_all)} filters and {len(fp_pat_ep)} of {len(fp_ep)} (filter,epoch) cells above the label-permutation p99" if len(FP) else "n/a",
                 "18-detector fractional post-plane level offsets per exposure; 1000 within-exposure label permutations; per-epoch values stated in tables.txt"))
    rows.append(("Filter ensemble criterion", ("met in " + ", ".join(filt_pass)) if filt_pass else "NOT met in any filter",
                 "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in one filter"))
    if planted is not None and "corr_vs_P" in P:
        ep_corr = ", ".join(f"{e} {fmt(planted.get('corr_vs_P_' + e, np.nan),3)}" for e in ("E1", "E2", "E3"))
        rows.append(("Planted recovery", f"pooled corr {fmt(planted.corr_vs_P,3)}, amplitude ratio {fmt(planted.amplitude_ratio,2)} [{planted.status}]; per-epoch corrs {ep_corr}",
                     "quadrupole pattern injected into all exposures of one group; identical epoch-split aggregation rerun"))
    rows.append(("Coverage", f"median usable fraction {fmt(usable_med,3)}, median kept blocks {fmt(nblocks_med,0)} of 1024",
                 "per detector-exposure after catalogue masking; blocks need >=1000 usable px"))
    sr = "\n".join(f'- label: {l}\n  value: "{v}"\n  dim: "{d}"' for l, v, d in rows)

    if n_rep:
        id_list = [f"Roman WFI 1043 {r.filt} {r.det} sky-flat residual pattern" for r in rep.itertuples()]
    else:
        id_list = [f"Roman WFI 1043 {f} sky-flat residual pattern" for f in sorted(M.filt.unique())] or ["Roman WFI 1043 sky-flat residual pattern"]
    id_lines = "\n".join(f"- {s}" for s in id_list)
    if n_rep:
        vrows = "\n".join(
            f"| {r.filt} | {r.det} | {int(r.n_exp)} | {fmt(r.A8_1e3)} | {fmt(r.A8_E1_1e3)} | {fmt(r.A8_E2_1e3)} | {fmt(r.A8_E3_1e3)} | {fmt(r.A8_shuffle_med_1e3)} | "
            f"{fmt(r.r_within_median)} | {fmt(r.r_cross_min)} | {fmt(r.A8_bright_1e3 / r.A8_1e3 if r.A8_1e3 else np.nan)} | {fmt(r.r_within_bright)} | {fmt(r.r_cross_min_bright)} | {fmt(r.r_xdet)} | {r.classification} |"
            for r in rep.itertuples())
    else:
        vrows = "| (none) | | | | | | | | | | | | | | |"

    series = []
    allpts = []
    for r in agg.itertuples() if len(agg) else []:
        allpts.append(f"      - [{WAVE.get(r.filt, 0)}, {r.medA8:.4g}, {r.madA8:.3g}]")
    if allpts:
        series.append("    - label: \"program 1043 median pooled A8 per filter (epoch splits in tables)\"\n      color: \"#2471a3\"\n      points:\n" + "\n".join(allpts))
    else:
        series.append("    - label: \"program 1043 median pooled A8 per filter (epoch splits in tables)\"\n      color: \"#2471a3\"\n      points:\n      - [1.1, 0, 0]")

    grp_list = (", ".join(f"{r.filt} {r.det} pooled A8 {r.A8_1e3:.2f}e-3 (E1 {r.A8_E1_1e3:.2f}, E2 {r.A8_E2_1e3:.2f}, E3 {r.A8_E3_1e3:.2f}e-3) cross-epoch min-pair r {r.r_cross_min:.2f}" for r in rep.itertuples())
                if n_rep else "none")
    claim = (
        f"Large-scale (arcminute-to-detector) sky-flat residual structure is measured in Roman commissioning "
        f"program 1043 (main+overlap pointings, epochs E1 2026-09-20 to 2026-10-08, E2 2026-10-14 to 2026-11-06, "
        f"E3 2026-11-11 to 2026-12-06) from masked L2 cal pixels, in a sample frozen on 2026-12-14 before "
        f"measurement: 4 exposures per filter (F062, F158) per epoch (earliest and latest date of each epoch, "
        f"second repeat plus overlap-pointing second repeat where present), all 18 detectors; {n_exp_sample} "
        f"exposures, {n_frames_ok} detector-exposures measured OK. Per detector-exposure the scalar level and "
        f"plane are removed (128-px block medians of catalogue-masked pixels, blocks need >=1000 usable px; "
        f"median usable fraction {fmt(usable_med,3)}). Reproducibility is tested per epoch first: a "
        f"within-epoch date-split correlation (the two sampled dates inside each epoch), the three pairwise "
        f"cross-epoch map correlations E1-E2/E1-E3/E2-E3 (headline = their minimum), block-shuffle nulls "
        f"(20 realisations, identical epoch-split pipeline), cross-detector and cross-filter correlations, a "
        f"180-degree rotation control, and a bright-source disc-mask dilation variant. Pooled maps are quoted "
        f"only with these splits stated alongside. RESULT: {n_rep} of {n_meas} measurable (filter,detector) "
        f"maps pass all frozen gates ({grp_list}); {px_pass} of {px_all} finalists pass the pre-stated "
        f"independent pixel-level verification (pooled corr >= 0.5), leaving {n_ver} verified maps. The "
        f"block-shuffle calibration gives {fp} of {tot} realisations passing gates 1-3 combined. No filter "
        f"meets the frozen ensemble criterion (>=5 of 18 detectors in one filter)" + (f" except {', '.join(filt_pass)}" if filt_pass else "") +
        f". Median measurable pooled amplitude is {medA8:.3g} x1e-3 against a shuffle floor of {medsh:.3g} x1e-3 "
        f"(per-epoch amplitudes in tables.txt). Passing maps are CANDIDATE reproducible detector-fixed "
        f"background residual patterns (candidate flat/stray residual systematics); no astrophysical claim, "
        f"no source, and no cause beyond the named controls. Scoped to program 1043 main+overlap pointings "
        f"only: disjoint from the deep-field sky-flat measurement in programs 1049/1062/1084 (PR1428), the "
        f"bulge 1054 and other wave-27 skyflat siblings, PR921 scalar levels, PR1054 plane slopes, the "
        f"sky-fluctuation-power limits, and PR1076 star-flat residuals.")
    claim = claim.replace('"', "'")

    md = f"""---
id: {SLUG}
name: "Roman commissioning: large-scale sky-flat residual pattern in program 1043, epochs E1-E3"
short_description: "Post-plane residual pattern per filter/detector in 1043 vs shuffle, within-epoch and cross-epoch splits"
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
    label: "A amplitude vs shuffle floor, B cross-epoch r vs null, C cross-epoch r distributions"
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/fig_rms_split.png
  figure_caption: "(A) Real pooled arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (filter,detector) in program 1043 (pooled = mean of the three epoch maps; per-epoch amplitudes in tables.txt); stars mark maps passing all frozen gates. (B) Cross-epoch minimum-pairwise reproducibility r_cross_min against the shuffled p95; dashed line is the frozen r>=0.5 gate. (C) Cross-epoch r distributions, real vs shuffled. Within-epoch date splits are tabled per group."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
{id_lines}
summary_rows:
{sr}
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1043 (CAR-201 ice characterization imaging, main and overlap pointings); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable pooled arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, program 1043 (epoch splits in tables.txt)"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median pooled A8 (fractional x1e-3)"
    series:
{chr(10).join(series)}
reproduce:
  command: "sh code/muse_1043skyflat/run_all.sh"
  files:
    - path: findings/code/{SLUG}/RULES.md
      label: Frozen rules (dated 2026-12-14, before any 1043 background statistic) including epoch-split gates and pixel-verification threshold
    - path: findings/code/{SLUG}/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated single-worker launcher (starts only below load 40, never at 48 or above, nice19 ionice3, thread vars 1)
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest (per filter and epoch E1-E3, earliest/latest dates, second repeat plus overlap second repeat where present)
    - path: findings/code/{SLUG}/02_measure.py
      label: L2 frames via range reads, catalogue disc+bbox masking, 5-sigma clip, 128-px block medians, primary and bright variants; epoch/pointing tags carried
    - path: findings/code/{SLUG}/03_analyze.py
      label: Frozen per-(filter,detector) epoch-split statistics with arcmin maps, within-epoch and cross-epoch splits, shuffle and focal-plane controls
    - path: findings/code/{SLUG}/04_planted.py
      label: Quadrupole injection through the whole epoch-split pipeline plus null plant
    - path: findings/code/{SLUG}/07_pixelcheck.py
      label: Finalist pixel-level verification with an independent 256-px-block clipped-mean estimator on fresh range reads (pooled and per-epoch corrs)
    - path: findings/code/{SLUG}/05_figs.py
      label: Figures (pooled mean residual maps, amplitude vs shuffle floor, cross-epoch r, focal-plane patterns)
    - path: findings/code/{SLUG}/06_make_entry.py
      label: This entry generator (all numbers read from pipeline outputs)
    - path: findings/code/{SLUG}/tables.txt
      label: Concatenated tables (maps_summary with per-epoch splits, focalplane_summary per epoch and pooled, planted, pixelcheck, leave-one-detector-out, per-filter aggregate)
    - path: findings/assets/{SLUG}/fig_maps.png
      label: Pooled (mean of epoch maps) fractional residual maps for 18 detectors in the chosen filter, common scale
    - path: findings/assets/{SLUG}/fig_rms_split.png
      label: Amplitude vs shuffle floor, cross-epoch r vs null, and cross-epoch r distributions
    - path: findings/assets/{SLUG}/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns per filter (pooled over epochs; per-epoch in tables.txt)
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf range reads and L4 _cat.parquet per detector-exposure (in memory only, nothing retained); sibling exposure list work/muse_1043deepvar/exposures.csv (metadata only)"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex findings listing"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the findings listing and on-disk neighbour entries 2026-12-14"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-14) before any 1043
background statistic; neighbours read first (PR1428 deep-field sky-flat
in 1049/1062/1084, wave-27 bulge 1054 skyflat, PR921 scalar levels,
PR1054 plane slopes, sky-fluctuation-power limits, PR1076 star-flat).
This entry measures the post-plane MEAN residual pattern per
(filter,detector) in program 1043 main+overlap pointings only, with the
epoch discipline stated in the claim: per-epoch maps first, within-epoch
date splits and all three cross-epoch pairwise correlations tabled, and
pooled maps (mean of epoch maps, equal weight per epoch) quoted only
with those splits alongside. Companion latent/persistence behaviour on
this program is measured separately (program 1043 persistence entry);
no latent pairing is run here (aggregate measurement).

Discrimination limit (stated): within-date repeats in 1043 are
same-pointing and cross-date returns to a tile are near-identical in
detector coordinates, so the pattern test rests on repetition across
pointings (main vs overlap), sampled dates and epochs, not on large
roll changes. roll_ref is not carried in the sibling 1043 exposure
index used for the manifest and is recorded as unmeasured (NaN) in the
frames table; no roll-based claim is made.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below, a flat-field pattern measurement.
Verdict counts over the {len(M)} frozen (filter,detector) groups:
{n_meas} measurable, of which {n_rep} REPRODUCIBLE-PATTERN and
{n_meas - n_rep} NO-REPRODUCIBLE-PATTERN; {n_unmeas} UNMEASURABLE.
Epoch sample counts (exposures per epoch/filter): {epoch_counts}.
Gates (frozen): pooled A8 > 2x shuffle floor; within-epoch median
date-split r >= 0.5 and > shuffle p95; cross-epoch minimum-pairwise r
>= 0.5 and > shuffle p95; bright variant A8_bright/A8 >= 0.5 with bright
within/cross splits >= 0.5; all three epochs measurable.

| filt | det | n_exp | A8 pooled | A8 E1 | A8 E2 | A8 E3 | shuf floor | r_within med | r_cross min | A8b/A8 | r_within_bright | r_crossmin_bright | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{vrows}

Pixel-level verification (independent 256-px-block clipped-mean
estimator on fresh range reads, pre-stated pooled threshold
corr >= 0.5; per-epoch corrs in tables.txt): {px_pass} of {px_all}
finalists PASS ({px_list if px_pass else 'none'}). Only maps passing
both frozen gates and pixel verification ({n_ver}) are carried as
verified headline patterns. Shuffle calibration: {fp} of {tot}
realisations pass gates 1-3 combined. Near-passes excluded by the
dilation gate: {len(near)}. Median pooled A8 {medA8:.3g}e-3 vs shuffle
floor {medsh:.3g}e-3; median within-epoch r {fmt(medrw,3)}, median
cross-epoch min-pair r {fmt(medrc,3)}. Focal-plane coherence: pooled
{len(fp_pat_all)} of {len(fp_all)} filters and {len(fp_pat_ep)} of
{len(fp_ep)} (filter,epoch) cells above the permutation p99 (full
per-epoch table in tables.txt). Coverage: median usable fraction
{fmt(usable_med,3)}, median kept blocks {fmt(nblocks_med,0)} of 1024.

## Controls
Block-shuffle (20 realisations per group, plane refitted, identical
epoch-split pipeline; also the false-positive calibration);
within-epoch date splits; all three cross-epoch pairwise splits;
cross-detector and cross-filter correlations (pooled and per epoch in
tables); 180-degree rotation; bright-source disc-mask variant;
leave-one-detector-out; focal-plane detector-label permutation
(1000 per filter-epoch cell and pooled); planted quadrupole through
the whole pipeline{(' (pooled corr ' + fmt(planted.corr_vs_P,3) + ', amplitude ratio ' + fmt(planted.amplitude_ratio,2) + ', ' + str(planted.status) + ')') if planted is not None and 'corr_vs_P' in P and np.isfinite(planted.corr_vs_P) else ''};
finalist pixel-level re-measurement with an independent estimator.

## Confidence
Limited to the frozen sample ({n_exp_sample} exposures, {n_frames_ok}
detector-exposures OK), F062/F158 only, and the 55.9-arcsec arcmin bin
scale. Only two dates per epoch are sampled, so within-epoch splits
compare those two dates (main/overlap pointings where present), and
cross-epoch splits rest on three epoch maps. Persistence/latents are
bounded by >=1000-px block medians, the 5-sigma clip and the dilation
variant; a direct preceding-exposure latent pairing was NOT run here
(aggregate measurement; see the program 1043 persistence entry).
Satellite trails are not explicitly masked; trail-driven structure is
expected to fail the split gates. roll_ref is unmeasured in the frames
table (not in the sibling index), so detector-vs-sky attribution rests
on pointing/epoch repetition as stated, not on roll.

## Left out
Other 1043 filters (F087/F106/F129/F146/F184/F213 tile exposures) are
not measured (scope: F062/F158 sibling cache filters). L3 coadd pixels
are not measured (detector attribution lost in resampling; the
tile-scale term is addressed by the focal-plane observable). Sky-frame
stacking is not attempted. Live validator on the real corpus is the
coordinator's check. No objects outside the instrument-pattern verdicts.
"""
    open(f"{OUT}/{SLUG}.md", "w").write(md)
    for fig in ("fig_maps.png", "fig_rms_split.png", "fig_focalplane.png"):
        shutil.copy(f"{W}/{fig}", f"{OUT}/assets/{fig}")
    parts = ["### maps_summary.csv\n" + M.to_csv(index=False),
             "### focalplane_summary.csv\n" + (FP.to_csv(index=False) if len(FP) else "(none)\n"),
             "### planted.csv\n" + (P.to_csv(index=False) if len(P) else "(none)\n"),
             "### pixelcheck.csv\n" + (PX.to_csv(index=False) if len(PX) else "(none)\n"),
             "### leave_one_det_out.csv\n" + (LOO.to_csv(index=False) if len(LOO) else "(none)\n"),
             "### per_filter_aggregate.csv\n" + (agg.to_csv(index=False) if len(agg) else "(none)\n")]
    if len(S):
        parts.append("### shuffle_p95_by_map.csv\n" + S.groupby(["filt", "det"])[["r_sh", "r_within_sh", "r_cross_sh"]].quantile(0.95).reset_index().rename(columns={"r_sh": "r_sh_p95", "r_within_sh": "r_within_sh_p95", "r_cross_sh": "r_cross_sh_p95"}).to_csv(index=False))
    open(f"{OUT}/tables.txt", "w").write("\n".join(parts))
    print("entry written:", f"{OUT}/{SLUG}.md")
    print("measurable", n_meas, "reproducible", n_rep, "verified", n_ver, "filt_pass", filt_pass, "fp_patterns_pooled", len(fp_pat_all), "fp_patterns_epoch", len(fp_pat_ep))


if __name__ == "__main__":
    main()
