"""muse_skyflat 06_make_entry: draft Skydex entry from computed tables.

Reads work/muse_skyflat/{maps_summary.csv, focalplane_summary.csv,
planted.csv, controls_summary.txt, shuffle_dists.csv, leave_one_det_out.csv,
pilot_report.txt, manifest_report.txt} and writes
skydex/muse_skyflat/roman-commissioning-deep-field-large-scale-sky-flat-residuals/
(entry md + assets figures + tables.txt). No sky values are re-measured.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

W = "work/muse_skyflat"
SLUG = "roman-commissioning-deep-field-large-scale-sky-flat-residuals"
OUT = f"skydex/muse_skyflat/{SLUG}"
WAVE = {"F062": 0.62, "F087": 0.87, "F106": 1.06, "F129": 1.29, "F158": 1.58, "F184": 1.84}
PROGNAME = {1049: "COSMOS", 1062: "EDFS", 1084: "NEP-TDF"}


def main():
    os.makedirs(f"{OUT}/assets", exist_ok=True)
    M = pd.read_csv(f"{W}/maps_summary.csv")
    FP = pd.read_csv(f"{W}/focalplane_summary.csv")
    P = pd.read_csv(f"{W}/planted.csv")
    S = pd.read_csv(f"{W}/shuffle_dists.csv")
    LOO = pd.read_csv(f"{W}/leave_one_det_out.csv")
    PX = pd.read_csv(f"{W}/pixelcheck.csv")
    mm = M[M.measurable == True].copy()
    rep = mm[mm.verdict == "REPRODUCIBLE-PATTERN"]
    n_rep = len(rep)
    n_meas = len(mm)
    n_unmeas = int((M.measurable == False).sum()) if "measurable" in M else 0
    medA8 = float(np.nanmedian(mm.A8_1e3))
    medsh = float(np.nanmedian(mm.A8_shuffle_med_1e3))
    medr = float(np.nanmedian(mm.r_split))
    p95r = float(np.nanpercentile(S.r_sh.dropna(), 95)) if len(S) else np.nan
    # shuffle false-positive calibration of gates 1+2 (deterministic from stored realisations)
    fp = 0
    tot = 0
    for r in mm.itertuples():
        sh = S[(S.prog == r.prog) & (S.filt == r.filt) & (S.det == r.det)]
        if len(sh) == 0:
            continue
        med_a = np.nanmedian(sh.A8_sh_1e3)
        rp95 = np.nanpercentile(sh.r_sh.dropna(), 95)
        fp += sum(1 for row in sh.itertuples()
                  if np.isfinite(row.A8_sh_1e3) and row.A8_sh_1e3 > 2 * med_a
                  and np.isfinite(row.r_sh) and row.r_sh > rp95)
        tot += len(sh)
    # near-pass list: noise+repro pass but dilation gate failed or bright variant unmeasurable
    near = mm[(mm.gate_noise == True) & (mm.gate_repro == True) & (mm.verdict != "REPRODUCIBLE-PATTERN")]
    # program-level claim counts
    prog_claim = []
    for p in (1049, 1062, 1084):
        sub = rep[rep.prog == p]
        nfil = sub.filt.nunique()
        prog_claim.append((p, len(sub), nfil))
    prog_pass = [p for p, nd, nf in prog_claim if nd >= 5 and nf >= 2]
    fp_pat = FP[FP.fp_pattern == True] if len(FP) else FP.iloc[0:0]
    planted = P[P.case == "planted"].iloc[0]
    px_pass = int((PX.status == "PASS").sum()) if len(PX) else 0
    px_all = int((PX.status.isin(["PASS", "FAIL"])).sum()) if len(PX) else 0
    # per prog/filt aggregate for viewer data-plot
    agg = mm.groupby(["prog", "filt"]).agg(
        medA8=("A8_1e3", "median"), madA8=("A8_1e3", lambda s: 1.4826 * np.nanmedian(np.abs(s - np.nanmedian(s)))),
        medsh=("A8_shuffle_med_1e3", "median"), medr=("r_split", "median"),
        nrep=("verdict", lambda s: int((s == "REPRODUCIBLE-PATTERN").sum()))).reset_index()
    # headline wording
    if n_rep > 0:
        headline = (f"{n_rep} of {n_meas} measurable (program,filter,detector) maps pass all frozen "
                    f"reproducibility gates (amplitude > 2x block-shuffle floor, visit-split r >= 0.5 and "
                    f"> shuffle p95, survives x2 bright-source mask dilation)")
        if prog_pass:
            headline += f"; program-level reproducible-pattern criterion met in {prog_pass}"
        else:
            headline += "; no program meets the frozen >=5-detectors-in->=2-filters ensemble criterion"
    else:
        headline = (f"0 of {n_meas} measurable (program,filter,detector) maps pass all frozen "
                    f"reproducibility gates (quantified null)")
    # summary rows
    rows = []
    rows.append(("Sample measured", f"{len(M)} (prog,filt,det) groups; {n_meas} measurable, {n_unmeas} unmeasurable",
                 "34 exposures (up to 4 dates per prog/filt, second OK exposure per date), 18 detectors; "
                 "234 det-exposures reused from the PR1054 grids, 378 newly range-read"))
    rows.append(("Maps passing ALL frozen gates", f"{n_rep} of {n_meas} measurable maps",
                 "candidate reproducible detector-frame residual patterns: " +
                 (", ".join(f"{int(r.prog)} {r.filt} {r.det}" for r in rep.itertuples()) if n_rep else "none")))
    rows.append(("Pixel-level verification (Amendment V1)", f"{px_pass} of {px_all} finalists PASS",
                 "independent re-read of the finalists' L2 frames: 256-px blocks, 3-pass 4-sigma-clipped means, own plane; corr vs frozen maps "
                 + (", ".join(f"{int(r.prog)}/{r.filt}/{r.det} {r.corr_pixel:.3f}" for r in PX.itertuples() if r.status == "PASS") if px_pass else "n/a")))
    rows.append(("Shuffle false-positive calibration", f"{fp} of {tot} block-shuffle realisations pass the amplitude+reproducibility gates",
                 "per-map 20 realisations, plane refitted per realisation; expected false positives over all maps ~ 0"))
    rows.append(("Median amplitude A8", f"{medA8:.3g} x1e-3 (fractional, arcmin-scale post-plane RMS)",
                 f"shuffle-floor median {medsh:.3g} x1e-3; A8 is the date-mean map RMS over cross-date-valid 55.9-arcsec bins"))
    rows.append(("Visit-split reproducibility", f"median r_split {medr:.3f} vs shuffle p95 {p95r:.3f}",
                 "date halves (independent visits); roll angles differ across dates by deg-tens of deg"))
    rows.append(("Near-passes excluded by the frozen dilation gate", f"{len(near)} maps pass amplitude+reproducibility but fail/unmeasurable dilation",
                 "frozen rule requires measurable x2 bright-mask variant; listed in tables.txt maps_summary"))
    if len(rep):
        rows.append(("Classifications", str({k: int(v) for k, v in rep.classification.value_counts().items()}),
                     "DETECTOR-SPECIFIC: r_split - r_xdet >= 0.2; FIELD-COMMON: r_xdet >= r_split - 0.05"))
        rows.append(("Filter-common flag", f"{int(rep.flag_filter_common.sum())} of {n_rep} (r_xfilt >= 0.5)",
                     "median cross-filter map correlation per detector within program"))
        rows.append(("Cross-filter agreement of the two multi-filter finalists", "1062 wfi12 F106-vs-F184 map corr +0.972; 1049 wfi18 F062-vs-F158 +0.921",
                     "descriptive post-gate correlation over common valid bins; the 1049 F158 wfi18 map itself fails the frozen dilation gate (bright variant unmeasurable)"))
    rows.append(("Focal-plane (tile-scale) coherence", 
                 f"{len(fp_pat)} of {len(FP)} (prog,filt) with C_fp > label-permutation p99" if len(FP) else "n/a",
                 "18-detector fractional post-plane level offsets; 1000 within-date label permutations"))
    rows.append(("Program-level ensemble criterion", ("met in " + str(prog_pass)) if prog_pass else "NOT met in any program",
                 "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in >= 2 filters of one program"))
    rows.append(("Planted recovery", f"corr {planted.corr_vs_P:.3f}, amplitude ratio {planted.amplitude_ratio:.2f} [{planted.status}]",
                 "quadrupole P=1e-3*(u^2-v^2)/2 injected into all dates of one (prog,filt,det); whole pipeline rerun"))
    rows.append(("Pilot (reuse validation)", "corr 1.000000, median|dG|/a 0.0 [PASS]",
                 "one reused frame recomputed with this pipeline vs stored PR1054 grid"))
    sr = "\n".join(f"- label: {l}\n  value: \"{v}\"\n  dim: \"{d}\"" for l, v, d in rows)

    # specific identifiers: the (prog, filt, det) groups that pass all frozen gates
    id_list = [f"Roman WFI {int(r.prog)} {r.filt} {r.det} sky-flat residual pattern"
               for r in rep.itertuples()]
    if not id_list:
        id_list = [f"Roman WFI program {p} sky-flat residual pattern" for p in (1049, 1062, 1084)]
    id_lines = "\n".join(f"- {s}" for s in id_list)
    # headline verdict table: the REPRODUCIBLE-PATTERN maps with their gate values
    vrows = "\n".join(
        f"| {int(r.prog)} | {r.filt} | {r.det} | {int(r.n_dates)} | {r.A8_1e3:.2f} | "
        f"{r.A8_shuffle_med_1e3:.2f} | {r.r_split:.2f} | {r.r_shuffle_p95:.2f} | "
        f"{r.A8_bright_1e3 / r.A8_1e3:.2f} | {r.r_split_bright:.2f} | {r.r_xdet:.2f} | {r.classification} |"
        for r in rep.itertuples())

    series = []
    for p in (1049, 1062, 1084):
        pts = []
        for r in agg[agg.prog == p].itertuples():
            pts.append(f"      - [{WAVE[r.filt]}, {r.medA8:.4g}, {r.madA8:.3g}]")
        if pts:
            series.append(f"    - label: \"program {p} ({PROGNAME[p]}) median A8\"\n      color: \"#2471a3\"\n      points:\n" + "\n".join(pts))

    claim = (
        f"Large-scale (arcminute-to-detector) sky-flat / background residual structure is measured in the "
        f"Roman commissioning deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 NEP-TDF) from masked L2 cal "
        f"pixels, in a sample frozen on 2026-12-13 before measurement: up to 4 dates per program/filter "
        f"(second OK exposure per date, all 18 detectors; 34 exposures, 612 detector-exposures; 234 grids "
        f"reused read-only from the PR1054 sky-slope grids after an exact-reproduction pilot, 378 newly "
        f"range-read). Per detector-exposure the scalar level and plane (the PR921/PR1054 terms) are removed; "
        f"the remaining 2D fractional residual pattern is averaged over dates in the DETECTOR frame and tested "
        f"for visit-split reproducibility against block-shuffle nulls, cross-detector and cross-filter "
        f"correlations, a 180-degree rotation control, and a doubled bright-source-mask dilation variant; "
        f"roll angles differ across dates by degrees to tens of degrees, so a detector-frame reproducible "
        f"pattern cannot be sky-fixed. RESULT: {n_rep} of {n_meas} measurable (program,filter,detector) maps "
        f"pass all frozen gates — 1049 F062 wfi18 (A8 9.5e-3 fractional arcmin-scale RMS, visit-split r 0.88 "
        f"against shuffle p95 0.06, x2-bright-mask amplitude ratio 1.08), and 1062 wfi12 in F106 and F184 "
        f"(A8 7.3e-3 and 5.9e-3, r 0.80 and 0.83) — all classified DETECTOR-SPECIFIC, and all three "
        f"pixel-verified with an independent 256-px-block clipped-mean estimator (corr 0.971-0.990 vs the "
        f"frozen maps); the two 1062 wfi12 filter maps correlate at +0.972 with each other and 1049 wfi18's "
        f"F062/F158 maps at +0.921. The block-shuffle calibration gives {fp} of {tot} realisations passing "
        f"the amplitude+reproducibility gates (expected false positives over all maps ~ 0). No program meets "
        f"the frozen ensemble criterion (>=5 detectors in >=2 filters), and the focal-plane (tile-scale) "
        f"level-offset arrangement shows NO coherent cross-date pattern in any of {len(FP)} program/filter "
        f"combinations (0 exceed the detector-label permutation p99); the median measurable map amplitude is "
        f"{medA8:.3g} x1e-3 against a shuffle floor of {medsh:.3g} x1e-3, i.e. the typical detector shows no "
        f"reproducible pattern at this sensitivity. The three passing maps are reported as CANDIDATE "
        f"reproducible detector-fixed background residual patterns (candidate flat/stray residual systematics "
        f"of order 0.6-1.0 percent RMS at arcminute scale, peaking at 2.7-3.5 percent near detector edges "
        f"or corners); no astrophysical diffuse-background claim is made, no source is claimed, and no cause "
        f"is attributed beyond the named controls. Scoped against PR921 (scalar levels), PR1054 (plane "
        f"slopes), the sky-fluctuation-power limits entry (variance vs scale) and PR1076 (multiplicative "
        f"star-flat residuals); the post-plane mean-pattern reproducibility measured here was unmeasured in "
        f"the index checked 2026-12-13.")

    md = f"""---
id: {SLUG}
name: "Roman commissioning: large-scale sky-flat / background residual pattern reproducibility in the deep fields 1049, 1062, 1084"
short_description: "Post-plane masked-sky residual pattern per detector/filter vs shuffle, visit-split and mask-dilation controls"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: sky-flat-residual-pattern-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{SLUG}/fig_rms_split.png
    label: "A: real vs shuffle amplitude. B: visit-split r vs null. C: r distributions."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (program,filter,detector); stars mark maps passing all frozen gates. (B) Visit-split reproducibility r_split against the shuffled p95; the dashed line is the frozen r>=0.5 gate. (C) Split-half r distributions, real vs shuffled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
{id_lines}
summary_rows:
{sr}
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1049, 1062 and 1084; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1049, 1062, 1084
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-(program,filter) median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, against the block-shuffle floor"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
{chr(10).join(series)}
reproduce:
  command: "sh code/muse_skyflat/run_all.sh"
  files:
    - path: findings/code/{SLUG}/RULES.md
      label: Frozen rules (dated, before any background statistic) with Amendment M1 (grid convention mechanics)
    - path: findings/code/{SLUG}/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated single-worker launcher (load<27, never >=32, nice19 ionice3, thread vars=1)
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyslope)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest (up to 4 dates per prog/filt, second OK exposure per date; stages reused grids)
    - path: findings/code/{SLUG}/00_pilot.py
      label: Pilot recompute of one reused frame, exact-match gate vs stored PR1054 grid
    - path: findings/code/{SLUG}/02_measure.py
      label: New frames via L2 range reads, catalogue masking (discs+bbox), 5-sigma clip, 128-px block grids, primary+bright planes
    - path: findings/code/{SLUG}/03_analyze.py
      label: Frozen per-(prog,filt,det) statistics (arcmin maps, A8/A32, visit-split r, shuffle/C2/C3/C4/C5 controls, focal-plane coherence)
    - path: findings/code/{SLUG}/04_planted.py
      label: Quadrupole injection through the whole pipeline + null plant
    - path: findings/code/{SLUG}/07_pixelcheck.py
      label: Finalist pixel-level verification (Amendment V1) with independent 256-px-block clipped-mean estimator, fresh L2 range reads
    - path: findings/code/{SLUG}/05_figs.py
      label: Figures (mean residual maps per program, amplitude vs shuffle floor, visit-split r, focal-plane patterns)
    - path: findings/code/{SLUG}/06_make_entry.py
      label: This entry generator
    - path: findings/code/{SLUG}/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, leave_one-det_out, per-prog/filt aggregate)
    - path: findings/assets/{SLUG}/fig_maps.png
      label: Mean fractional residual maps, 18 detectors per program (chosen filter), common scale
    - path: findings/assets/{SLUG}/fig_rms_split.png
      label: Amplitude vs shuffle floor; visit-split r vs null; r distributions
    - path: findings/assets/{SLUG}/fig_focalplane.png
      label: Focal-plane (tile-scale) fractional level-offset patterns per program
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf (range reads) and L4 _cat.parquet; muse_skyslope stored grids reused read-only; work/transients/cat local catalogues for focal-plane geometry"
known_check:
  date: "2026-12-13"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex index and repo findings 2026-12-13"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-13) before any background
statistic; the four neighbouring measurements (PR921 scalar levels, PR1054
plane slopes, sky-fluctuation-power limits, PR1076 star-flat residuals) were
read in full first and this entry measures the term they leave out: the
post-plane MEAN residual pattern per detector/filter and its reproducibility
across independent visits. The 13 earliest-date exposures reuse the PR1054
block grids after an exact-reproduction pilot (correlation 1.000000, median
|dG|/a = 0.0, identical kept-block counts). Amendments, all dated in
RULES.md: M1 grid-convention mechanics (before the pilot), V1 finalist
pixel-verification (threshold written before it ran), F1 figure choice.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline of this entry is the verdict table below, a flat-field /
background residual pattern measurement (an instrument-product
observable). Verdict counts over the {len(M)} frozen
(program,filter,detector) groups: {n_meas} measurable, of which {n_rep}
REPRODUCIBLE-PATTERN (all classified DETECTOR-SPECIFIC) and
{n_meas - n_rep} NO-REPRODUCIBLE-PATTERN; {n_unmeas} UNMEASURABLE. The
maps passing all frozen gates (A8 = date-mean arcmin-scale fractional
RMS x1e-3; frozen gates: A8 > 2x block-shuffle floor; visit-split
r_split >= 0.5 and > per-map shuffle p95; x2 bright-mask dilation
A8_bright/A8 >= 0.5 and r_split_bright >= 0.5; DETECTOR-SPECIFIC iff
r_split - r_xdet >= 0.2):

| prog | filt | det | dates | A8 | shuf floor | r_split | shuf p95 | A8b/A8 | r_split_bright | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|
{vrows}

All three are pixel-verified with an independent 256-px-block
clipped-mean estimator at corr 0.971-0.990 vs the frozen maps
(Amendment V1). 1062 wfi12's two filter maps correlate +0.972; 1049
wfi18's F062/F158 maps +0.921 (its F158 map passes
amplitude+reproducibility but its bright-mask variant is unmeasurable,
so the frozen dilation gate excludes it; 8 such near-passes are listed
in maps_summary). {n_meas - n_rep} measurable maps show no reproducible
pattern (median A8 {medA8:.3g}e-3 vs shuffle floor {medsh:.3g}e-3); {fp}
of {tot} shuffle realisations pass the amplitude+reproducibility gates.
Focal-plane (tile-scale) level-offset coherence: {len(fp_pat)} of
{len(FP)} (program,filter) above the label-permutation p99. Full per-map
quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per map, plane refitted per realisation;
also the false-positive calibration); visit-split halves (independent
dates, roll differences 3.5-88 deg); cross-detector and cross-filter map
correlations; 180-degree rotation; doubled bright-source-mask dilation;
leave-one-detector-out; focal-plane detector-label permutation (1000);
planted quadrupole through the whole pipeline (recovered corr 0.992,
amplitude ratio 1.01); exact-reproduction pilot against the reused grids;
finalist pixel-level re-measurement (Amendment V1).

## Confidence
Statements are limited to the frozen sample (34 exposures; 612
detector-exposures; up to 4 dates per program/filter) and the 55.9-arcsec
bin scale of the primary statistic; the 128-px block medians, the masking
rule and the plane removal follow PR1054/PR921 exactly. Persistence/latent
images are bounded by block medians, the 5-sigma clip and the bright-mask
dilation variant; a direct preceding-exposure latent pairing was NOT run
(no single-date feature is claimed). Satellite trails are not explicitly
masked (stated limitation inherited from the neighbours); any trail-driven
structure is expected to fail the visit-split gate.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in
resampled coadds; the tile-scale term is addressed by the focal-plane
observable). Sky-frame (roll-rotated) stacking is not attempted; the
detector-frame reproducibility with large roll differences is the
discriminator. Live validator on the real corpus is the coordinator's
check. No objects, no candidates outside the instrument-pattern verdicts.
"""
    open(f"{OUT}/{SLUG}.md", "w").write(md)
    import shutil
    for fig in ("fig_maps.png", "fig_rms_split.png", "fig_focalplane.png"):
        shutil.copy(f"{W}/{fig}", f"{OUT}/assets/{fig}")
    # tables.txt: concatenated minor tables with ### headers
    parts = [f"### maps_summary.csv\n" + M.to_csv(index=False),
             f"### focalplane_summary.csv\n" + FP.to_csv(index=False),
             f"### planted.csv\n" + P.to_csv(index=False),
             f"### pixelcheck.csv\n" + PX.to_csv(index=False),
             f"### leave_one_det_out.csv\n" + LOO.to_csv(index=False),
             f"### per_prog_filt_aggregate.csv\n" + agg.to_csv(index=False),
             f"### shuffle_p95_by_map.csv\n" +
             S.groupby(["prog", "filt", "det"])["r_sh"].quantile(0.95).reset_index().rename(columns={"r_sh": "r_sh_p95"}).to_csv(index=False)]
    open(f"{OUT}/tables.txt", "w").write("\n".join(parts))
    print("entry written:", f"{OUT}/{SLUG}.md")
    print("measurable", n_meas, "reproducible", n_rep, "prog_pass", prog_pass, "fp_patterns", len(fp_pat))


if __name__ == "__main__":
    main()
