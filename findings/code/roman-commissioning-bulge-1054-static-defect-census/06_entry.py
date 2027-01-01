import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import numpy as np, pandas as pd, glob, re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
S_DIR=os.path.join(ROOT,"skydex","muse_bulgehotpixels")+os.sep
ID="roman-commissioning-bulge-1054-static-defect-census"
def parse_summary():
    d={}
    for line in open(W+"summary_numbers.txt"):
        m=re.match(r"([A-Za-z_0-9]+)=(.*)",line.strip())
        if m and not line.startswith("det") and not line.startswith("sf"):
            try: d[m.group(1)]=float(m.group(2))
            except: d[m.group(1)]=m.group(2)
    return d
def main():
    D=pd.read_csv(W+"per_detector.csv"); E=pd.read_csv(W+"per_detexp.csv"); Sf=pd.read_csv(W+"per_subfield.csv")
    P=pd.read_csv(W+"planted.csv")
    try: cat=pd.read_csv(W+"catalogue_control.csv"); catlines=open(W+"catalogue_summary.txt").read().strip().splitlines()
    except Exception: cat=None; catlines=["Catalogue control not completed (see bundle log)."]
    po=parse_summary()
    inv=open(W+"inventory.txt").read()
    cens=open(W+"census.log").read() if os.path.exists(W+"census.log") else ""
    planted_txt="\n".join(",".join(str(v) for v in r) for r in P.to_csv(index=False).strip().splitlines())
    # bundle
    parts=[]
    parts.append("### RULES.md (frozen 2026-12-13 before any pixel statistic)\n"+open(W+"RULES.md").read())
    parts.append("### inventory.txt\n"+inv)
    parts.append("### summary_numbers.txt\n"+open(W+"summary_numbers.txt").read())
    parts.append("### per_detector.csv\n"+D.to_csv(index=False))
    parts.append("### per_subfield.csv\n"+Sf.to_csv(index=False))
    parts.append("### per_detexp.csv (108 rows)\n"+E.to_csv(index=False))
    parts.append("### planted.csv\n"+P.to_csv(index=False))
    if os.path.exists(W+"planted_v1.csv"): parts.append("### planted_v1.csv (superseded position selection, Amendment A2)\n"+open(W+"planted_v1.csv").read())
    if cat is not None: parts.append("### catalogue_control.csv\n"+cat.to_csv(index=False)+"\n### catalogue_summary.txt\n"+"\n".join(catlines)+"\n### catalogue_log.txt\n"+(open(W+"catalogue_log.txt").read() if os.path.exists(W+"catalogue_log.txt") else ""))
    parts.append("### census.log tail\n"+"\n".join(cens.strip().splitlines()[-25:]))
    bundle="\n".join(parts)
    os.makedirs(S_DIR+ID,exist_ok=True)
    open(S_DIR+ID+"/tables_bundle.txt","w").write(bundle)
    for f in ["fig_perdetector.png","fig_persubfield.png"]:
        import shutil; shutil.copy(W+f,S_DIR+ID+"/"+f)
    g=lambda k: po.get(k,float("nan"))
    pooled_static=int(g("static_ge3")); hw=int(g("hw_any")); ov=int(g("static_and_hwany"))
    def fp(x): return f"{x:.3f}"
    det_lines="; ".join(f"wfi{int(r.det):02d}: static {int(r.static_ge3)} ({int(r.static_ge3)/4088**2*1e6:.2f} per 10^6 px), classic {int(r.classic_ge3)}, shifted {int(r.shifted_static_ge3)}, inv-static {int(r.invstatic_ge3)}, DQ hot/warm-any {int(r.hw_any)}, overlap {int(r.static_and_hwany)}" for r in D.itertuples())
    sf_lines="; ".join(f"sf{int(r.sf)} ({r.exps}): raw sharp {int(r.n_real_raw)}, at empirical-static peak {int(r.n_real_at_static)}, at DQ hot/warm-union peak {int(r.n_real_at_hwany)}, jump-any {int(r.n_real_jumpany)}, clean {int(r.n_real_clean)}, inverted clean {int(r.n_inv_clean)}, sharp-seeds {int(r.n_sharpseed)}, classic seeds {int(r.n_seed)}" for r in Sf.sort_values("sf").itertuples())
    planted_lines="; ".join(f"{r.cell}: sharp-seed hits per exposure [{r.hits_per_exp}], >=3/6 {int(r.n_ge3of6)}/{int(r.n)}" for r in P.itertuples())
    cat_pooled = catlines[0] if catlines else ""
    claim=(f"Measurement, not a candidate list. Static-defect census in Roman bulge program 1054 (F146, 66.41188 s) only: pixels that are sharp-seeds "
           f"(local maximum, excN/ERR and excB/ERR >=10, neighbour-max ratio <=0.35, sum3 ratio <=1.90, sum5 ratio <=2.40 at the peak) in at least 3 of 6 "
           f"primary exposures of the same detector, counted across six different subfield pointings (one F146 _0002 exposure per subfield, 2026-09-29; "
           f"108 detector-exposures, all 18 detectors). Headline empirical-static count is {pooled_static} pixels pooled over 18 detectors "
           f"({pooled_static/18/4088**2*1e6:.2f} per 10^6 pixels per detector); {fp(g('frac_hwany_given_static'))} of them carry a pipeline DQ HOT/WARM flag in at "
           f"least one of the 6 exposures, and {fp(g('frac_static_given_hwany'))} of the {hw} HOT/WARM-any-union pixels are empirical static. Per-detector and "
           f"per-subfield counts, DQ recovery both ways, inverted and detector-shifted coincidence controls, a Level-4 catalogue-star control, and planted "
           f"static/single/PSF injections are reported. In this crowded bulge field the sharp-seed plus cross-pointing repeat criteria are mandatory: "
           f"same-pointing repeats would recount stars. This is the bulge-1054 counterpart of the hotpix census (PR1055 in the brief); no other program "
           f"is pooled and no source is claimed.")
    sd="Static-defect census for Roman bulge program 1054 F146: empirical-static pixels vs DQ flags"
    assert len(sd)<=120
    det_short="; ".join(f"wfi{int(r.det):02d} {int(r.static_ge3)}" for r in D.itertuples())
    entry=f"""---
id: {ID}
name: "Static-defect census in Roman bulge program 1054 (F146): empirical-static pixels vs DQ flags"
batch_count: 108
short_description: "{sd}"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: static-defect-census-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_perdetector.png
    label: "Per-detector empirical-static pixel counts (sharp-seed in >=3 of 6 cross-subfield exposures) beside the DQ HOT/WARM-any union, the classic-seed static count without sharp cuts, and the detector-shifted coincidence control. All 18 detectors, F146 bulge program 1054 only."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_persubfield.png
  figure_caption: "Sharp clusters per subfield (one primary F146 exposure per subfield, 18 detectors pooled), split into clean clusters, clusters at an empirical-static peak pixel, and clusters excluded only by the DQ HOT/WARM union. Black ticks are the inverted-image clean counts."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge), F146 66.41188 s, subfields 0-5, 2026-09-29 exposures _0002
- Bulge-1054 counterpart of the hotpix static census (PR1055 in the task brief): this entry measures program 1054 only and pools no number with it
- Distinct from PR923 cosmic-ray sharp-pixel rate (1049/1084; rate headline there, static exclusion as a veto there), PR920 persistence (1084/1049 latents), and muse_bulgepersistence (1054 latent fluxes)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1054 (bulge survey), public products via the STScI public bucket; Level-2 calibrated images read by HTTP range requests, nothing retained"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (inventory, census, planted test, analysis, catalogue control, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker, nice -n 19, single-threaded env)"
  - path: findings/code/{ID}/00_inventory.py
    label: "Bucket listing counts and wfi01 wcs verification of the frozen 6-exposure primary sample"
  - path: findings/code/{ID}/01_census.py
    label: "Per-detector-exposure sharp clusters, sharp-seeds, classic seeds, inverted arm and DQ bit positions by range reads"
  - path: findings/code/{ID}/02_planted.py
    label: "Planted static, single-exposure, PSF-static and pair injections on wfi01, recovered with the same detector"
  - path: findings/code/{ID}/03_analyze.py
    label: "Empirical-static (>=3/6 sharp-seed) counts per detector/subfield, DQ recovery both ways, shifted and inverted controls, clean rates"
  - path: findings/code/{ID}/04_catalogue.py
    label: "Level-4 catalogue-star control: bright isolated rows near sharp-seeds and near empirical-static pixels"
  - path: findings/code/{ID}/05_figures.py
    label: "Per-detector and per-subfield figures"
  - path: findings/code/{ID}/06_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/{ID}/detect_fast.py
    label: "Sharp-cluster / sharp-seed detector (PR923-mirror definitions, frozen in the rules)"
  - path: findings/code/{ID}/calio.py
    label: "HTTP range reader for Level-2 _cal.asdf data/err/dq arrays"
  - path: findings/assets/{ID}/fig_perdetector.png
    label: "Per-detector empirical-static counts vs DQ union, classic-seed static and shifted control"
  - path: findings/assets/{ID}/fig_persubfield.png
    label: "Per-subfield sharp-cluster breakdown with inverted clean ticks"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Frozen rules, inventory, summary numbers, per-detector/subfield/detector-exposure tables, planted results, catalogue control, census log tail"
  data_inputs: "Public bucket roman/public/1054: L2 *_wcs.asdf headers for the 6 frozen primary exposures (verification only) and L2 *_cal.asdf data/err/dq by HTTP range reads (108 detector-exposures, no image retained); L4 *_cat.parquet for the same 6 exposures for the catalogue-star control only (downloaded, slimmed in memory, deleted). Frozen rules dated 2026-12-13 in the bundle; progress-muse.md and PLAN_BACKGROUND.md do not exist on this host (checked 2026-12-13), so dedup is by program/observable plus the Skydex program check in the bundle rules."
summary_rows:
- label: "Sample"
  value: "6 F146 exposures (one per subfield, _0002, 2026-09-29) x 18 detectors = 108 detector-exposures; empirical static {pooled_static} pixels pooled"
  dim: "Sharp-seed in >=3 of 6 cross-subfield exposures per detector (headline); sensitivities >=2/>=4/6 of 6 in the bundle"
- label: "DQ recovery"
  value: "HOT/WARM any-of-6 given empirical static {fp(g('frac_hwany_given_static'))}; empirical static given HOT/WARM-any {fp(g('frac_static_given_hwany'))} of {hw} union pixels; HOT/WARM >=3/6 given static {fp(g('frac_hwge3_given_static'))}; static DO_NOT_USE given static {fp(g('frac_dnstat_given_static'))}"
  dim: "Per-detector fractions in the bundle per_detector table"
- label: "Per detector"
  value: "{det_short}"
  dim: "Empirical-static pixels per detector (headline >=3/6)"
- label: "Controls"
  value: "classic-seed static >=3/6 pooled {int(g('classic_ge3'))}; inverted empirical static {int(g('invstatic_ge3'))}; detector-shifted coincidence {int(g('shifted_static_ge3'))}; clean sharp clusters real {int(g('n_real_clean'))} vs inverted {int(g('n_inv_clean'))}"
  dim: "Catalogue-star control: {cat_pooled}"
- label: "Planted"
  value: "{planted_lines}"
  dim: "wfi01 substrate, 20 positions per cell; recovery reported separately, not folded into headline counts"
---

# Static-defect census in Roman bulge program 1054 (F146)

Measurement only. No candidate is claimed. This entry counts detector
pixels that behave as static defects in the bulge field under a frozen
empirical definition, and measures how completely the pipeline DQ flags
recover them. It is the bulge-1054 counterpart of the hotpix census
(PR1055 in the task brief): the same sharp-seed plus repeat-static
wording, applied to program 1054 only, with no pooled number.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any primary-sample pixel
statistic was computed (bundle). Inputs are public Level-2 F146
calibrated images (data/err/dq read by HTTP range requests; no image
retained) for six exposures on 2026-09-29: one _0002 exposure per bulge
subfield (sf0 r0105402002001002006_0002, sf1 ...2005_0002, sf2 ...2004_0002,
sf3 ...2003_0002, sf4 ...2002_0002, sf5 ...2001_0002; F146, 66.41188 s),
all 18 detectors, 108 detector-exposures. The _0001 sequences and the
2026-09-15/16 dates are excluded by rule (trailed first exposures).

Crowding is the central complication, stated plainly. Within a subfield
the bulge F146 exposures are same-pointing staring repeats, so a star
falls on the same detector pixel in every same-subfield exposure and
within-subfield repetition cannot separate a defect from a star. The
headline definition therefore requires BOTH (1) a sharp-seed in each
counted exposure — a 3x3 local maximum with excN/ERR and excB/ERR at
least 10, neighbour-max ratio at most 0.35, sum3 ratio at most 1.90 and
sum5 ratio at most 2.40, the PR923 sharp morphology at seed significance
— and (2) repetition at the same detector pixel in at least 3 of the 6
exposures, which are six different subfield pointings separated by
about 0.8-1.0 degrees. A classic-seed count without the sharp cuts, an
inverted-image arm, a detector-shifted coincidence control, and a
Level-4 catalogue-star control are reported beside the headline so the
stellar contribution is bounded, not assumed away.

## Measured

- **Headline empirical-static pixels.** Pooled over 18 detectors:
  {pooled_static} pixels are sharp-seeds in >=3 of 6 cross-subfield
  exposures ({pooled_static/18/4088**2*1e6:.2f} per 10^6 pixels per
  detector). Sensitivities: >=2/6 {int(g('static_ge2'))} pooled,
  >=4/6 {int(g('static_ge4'))}, 6/6 {int(g('static_6'))}. Per detector:
  {det_lines}.
- **DQ recovery, both ways.** Of the empirical-static pixels,
  {fp(g('frac_hwany_given_static'))} carry DQ HOT(2048) or WARM(4096) in
  at least one of the 6 exposures and the same fraction in at least 3 of
  6 (the flags are persistent: the HOT/WARM-any union has {hw} pixels and
  the >=3/6 set {int(g('hw_ge3'))}); {fp(g('frac_dnstat_given_static'))}
  are static DO_NOT_USE (DQ&1 in >=3/6). Conversely, only
  {fp(g('frac_static_given_hwany'))} of the HOT/WARM-any union pixels,
  and {fp(g('frac_static_given_dnstat'))} of the static-DO_NOT_USE
  pixels, are empirical static. DQ flags are therefore highly complete
  for the empirical sharp-static population, but the flagged union is
  about two orders of magnitude larger: most flagged pixels do not pass
  the sharp-seed >=3/6 criteria (low-amplitude warm pixels, or pixels
  whose neighbours in crowded bulge images break the sharp morphology).
  Per-detector fractions are in the bundle.
- **Per subfield.** {sf_lines}. Pooled raw sharp clusters
  {int(g('n_real_raw'))}, of which {int(g('n_real_at_static'))} peak at an
  empirical-static pixel and {int(g('n_real_jumpany'))} carry a JUMP_DET
  flag on some cluster pixel in their own exposure. After excluding
  clusters touching empirical-static pixels, the HOT/WARM-any union, or
  static DO_NOT_USE, {int(g('n_real_clean'))} clean sharp clusters remain
  against {int(g('n_inv_clean'))} inverted; the clean net rate is
  {g('clean_rate_per_1e6pixs'):.3f} +- {g('clean_rate_err'):.3f} per
  10^6 pixel-seconds (labelled by the stated area definition). This clean
  count is NOT interpreted as a cosmic-ray rate: in this crowded field
  most clean sharp clusters are expected to be faint uncatalogued
  sources and sharp peaks of faint stars (classic-seed counts reach
  {int(g('n_seed_total'))} over the 108 detector-exposures), and the
  catalogue control bounds only the bright isolated-star contribution.
- **Controls.** Classic-seed static (>=3/6, no sharp cuts) pooled
  {int(g('classic_ge3'))} pixels — the population the sharp cuts remove
  as repeat-PSF/star contamination in this crowded field (the
  catalogue-star control below shows bright stars are essentially never
  at sharp-seeds, so most classic-static pixels are repeat faint-source
  peaks, not detector defects). Inverted empirical static
  {int(g('invstatic_ge3'))} pixels: negative sharp-static pixels
  (cold/low detector pixels repeating across pointings) are MORE
  numerous than positive ones, so the inverted arm is a different defect
  population, not a noise floor for positive defects, and no
  positive-minus-inverted headline is formed from it. Detector-shifted
  coincidence (exposure k rolled by k*(+137,-89) px, Amendment A1)
  sharp-seed >=3/6 pooled {int(g('shifted_static_ge3'))} pixels: the
  chance-coincidence level for cross-pointing repeats at bulge
  sharp-seed densities. Catalogue-star control: {cat_pooled} (bright
  isolated Level-4 rows are essentially never at sharp-seeds or at
  empirical-static pixels, bounding bright-star contamination of both).
- **Planted validation (wfi01, 20 positions per cell).** {planted_lines}.
  Positions are quiet in all 6 substrate exposures including 5x5
  neighbourhoods (Amendment A2; the first planted run, planted_v1.csv in
  the bundle, chose positions quiet on one exposure only and recovered
  ~0 because neighbouring star pixels in the other pointings exceed
  spikes of these amplitudes — a crowding result in itself, kept in the
  bundle). ERR-scaled sig12/20/40 plants are only a few to ~16 counts in
  these images (ERR ~0.3-0.5 counts) and mostly fail the block-background
  significance in crowded bulge blocks (Amendment A6); the sig100/300
  static cells test the same detector at headline-like absolute
  excesses. Single-exposure plants cannot be empirical static by
  construction; PSF-shaped plants at a fixed detector pixel test the
  sharp cuts. Planted recovery is reported per cell above and is not
  folded into any headline count.

## Inferred

The pipeline DQ HOT/WARM flags recover {fp(g('frac_hwany_given_static'))}
of the pixels that behave as sharp static defects across bulge
pointings, but the flagged union ({hw} pixels) is about two orders of
magnitude larger than the empirical sharp-static set ({pooled_static}):
DQ alone does not identify the sharp-static subset, and the empirical
cross-pointing repeat criteria select a much smaller, sharper
population whose coincidence floor is the shifted control
({int(g('shifted_static_ge3'))} pooled). The inverted arm
({int(g('invstatic_ge3'))} negative static pixels) shows the detector
also carries a larger cold-pixel static population that a positive-only
census does not count.

## Confidence and limits

Confidence rests on the controls as measured: the shifted-coincidence
level reported beside every headline count, the catalogue-star bound
(bright stars essentially never at sharp-seeds), the classic-seed
comparison showing what the sharp cuts remove, and the planted cells
above (with the superseded v1 planted run kept in the bundle).
Limits: F146 only at 66.41 s, one exposure per subfield; empirical
static is a detector-coordinate repeat measurement at exact pixels (no
subpixel matching), not a physical classification of every counted
pixel — chance cross-pointing coincidences at bulge densities are
estimated by the shifted control and stated per detector; DQ bit
meanings as in the release data model; no within-subfield repeat claim
(same-pointing stars repeat by design, which is why the headline
repeats across subfields); other filters/exposure times not measured;
no latent-image test applies because no sky source is claimed; no
external query was made.
"""
    open(S_DIR+ID+f"/{ID}.md","w").write(entry)
    print("ENTRY DONE id",ID,"claimed static",pooled_static,"bundle bytes",len(bundle),flush=True)
if __name__=="__main__": main()
