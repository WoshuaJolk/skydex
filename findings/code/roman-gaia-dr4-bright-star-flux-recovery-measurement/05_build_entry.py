import os, json, shutil
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd

W = "./work/muse_gaiadr4brightflux"
ID = "roman-gaia-dr4-bright-star-flux-recovery-measurement"
S = f"./skydex/muse_gaiadr4brightflux/{ID}"
os.makedirs(S, exist_ok=True)
summ = open(f"{W}/summary.txt").read()
law_f = pd.read_csv(f"{W}/law_filter.csv")
law_g = pd.read_csv(f"{W}/law_filter_Gbin.csv")
cal = pd.read_csv(f"{W}/calibration.csv")
plant = open(f"{W}/planted_summary.txt").read()
gate = open(f"{W}/outlier_gate.txt").read()
unk = pd.read_csv(f"{W}/UNKNOWN-OBJECTS.csv") if os.path.exists(f"{W}/UNKNOWN-OBJECTS.csv") else pd.DataFrame()
n_bright_src = int(pd.read_csv(f"{W}/targets_bright.csv").source_id.nunique())

def fmt(x, p=3):
    return "nan" if not np.isfinite(x) else f"{x:.{p}g}"

def q(s):
    return json.dumps(s)

law_lines = "; ".join(f"{r.filt}: median R_corr {fmt(r.med_Rcorr)} (n={int(r.n)}, R_kron {fmt(r.med_Rkron)})" for r in law_f.itertuples())
cal_lines = "; ".join(f"{r.filt}: ncal={int(r.n_keep)}/{int(r.n)}, RMS {fmt(r.rms_dex)} dex" for r in cal.itertuples())
claim = (
    "Measurement only; no new source is claimed. Gaia DR4 stars with G<13 in Roman commissioning programs "
    "1049/1062/1084 (26 exposures: the 12-exposure satbleed set plus 14 added under the dated catalogue-stage amendment in RULES.md) were matched to Level-4 catalogue rows and "
    "measured on Level-2 stamps: circular aperture growth to R=100 px plus beyond-aperture bleed corridors "
    "(offsets 101-200 px, five pixels wide, all four directions; +x is the satbleed PR1093 bleed axis) give "
    f"the stamp-recovered total flux F_tot. Gaia-predicted Roman fluxes F_pred come from a per-filter "
    f"calibration log10(psf_flux)=a+b*G+c*(BP-RP)+d*(BP-RP)^2 fitted on unsaturated Gaia-matched controls "
    f"({cal_lines}); stamp totals are corrected by the per-filter control stamp/psf median. "
    f"Headline recovery (quality rows, G<13): {law_lines}. "
    "Per-filter x G-bin medians, growth curves, corridor fractions, per-detector medians and catalogue-ratio "
    "comparisons (kron/psf vs stamp) are in the attached tables. Frozen-gate flux-ratio outliers are listed "
    "in the attached UNKNOWN-OBJECTS table with repeatability dispositions; none is claimed as a new object here. "
    "A planted-PSF test on real Level-2 images validates the estimator (see tables). "
    "This completes the true-flux recovery measurement explicitly left out of the satbleed entry (PR1093) and "
    "is distinct from the psfhalo wing-profile measurement (PR1061), which excluded saturated stars and "
    "measured surface-brightness profiles, not total-flux recovery against Gaia fluxes."
)
short = "Gaia DR4 G<13 stars vs Roman saturated stamps: stamp-recovered/Gaia-predicted flux law per filter/detector"
body = f"""---
id: {ID}
name: 'Roman saturated photometry of very bright Gaia DR4 stars (G<13): stamp flux recovery vs Gaia-predicted fluxes in 1049, 1062 and 1084'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: bright-star-flux-recovery-measurement
batch_count: {int(law_f.n.sum()) if len(law_f) else 0}
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{ID}/fig_ratio.png
    label: 'Stamp-recovered/Gaia-predicted flux ratio R_corr vs Gaia G (left) and vs Gaia-predicted Roman AB (right), per filter; black line = 1.'
  - src: findings/assets/{ID}/fig_growth.png
    label: 'Median aperture growth F(R)/F_pred per filter: bright G<13 stars (solid) vs unsaturated controls (dashed).'
  - src: findings/assets/{ID}/fig_detector.png
    label: 'Per-detector median R_corr for bright stars (all filters pooled); numbers are counts.'
  - src: findings/assets/{ID}/fig_stamps.png
    label: 'Level-2 stamps of the brightest measured star per filter (asinh stretch; saturated core and bleed/wings as imaged). Per-stamp G and R_corr in example_stamps_info.txt in the bundle.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Gaia DR4 (cached box queries, programs 1049/1062/1084 footprints)
- Roman WFI program 1049
- Roman WFI program 1062
- Roman WFI program 1084
summary_rows:
- label: Searched
  value: '26 exposures (1049/1062/1084; 12 satbleed-set plus 14 added per dated amendment); Gaia DR4 G<13 matched to Roman catalogue rows, stamp-measured on Level-2'
  dim: 'Cached DR4 boxes from the project Gaia DR4 wave (read-only); unsaturated controls G 13-17.5 calibrate each filter'
- label: Recovery law
  value: {q(law_lines)}
  dim: 'R_corr = stamp F_tot (R=100 aperture + beyond-100 corridors) / Gaia-predicted psf-equivalent / control stamp correction; quality rows only'
- label: Calibration
  value: {q(cal_lines)}
  dim: 'Per-filter log10(psf_flux) vs G and BP-RP on unsaturated controls; G<13 use is an extrapolation along the fitted G term, stated in the entry'
- label: Unknown objects
  value: 'Frozen-gate outliers: {len(unk)} flagged rows, {unk.source_id.nunique() if len(unk) else 0} unique Gaia sources (see UNKNOWN-OBJECTS in the bundle)'
  dim: 'Repeatable vs single-exposure dispositions recorded; no new object claimed'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1049, 1062 and 1084; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia positions and magnitudes are from the public Gaia DR4 release (cached project queries, read-only).'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1049, 1062 and 1084; Gaia DR4 cached box queries
  release: First public Roman commissioning release (bucket listing of 2026-12-09); Gaia DR4 release of 2026-12-02
viewer_data:
  export_pill: 'Bright-end flux recovery law: tables give median R_corr per filter, G bin and detector'
  plot:
    mode: line
    x_label: Filter index (f062=1, f106=2, f158=3, f184=4)
    y_label: 'Median R_corr (G<13)'
    y_ref: 1.0
    series:
    - label: "Median R_corr per filter"
      color: "#257de0"
      points: {json.dumps([[float(i+1), float(r.med_Rcorr), 0.0] for i, r in enumerate(law_f.itertuples())])}
reproduce:
  command: 'bash code bundle run_all.sh (listed in order, gated steps)'
  data_inputs: 'Public Roman bucket Level-2 calibrated images read by HTTP range requests (anonymous, read-only; images are not written to disk), existing per-exposure Level-4 catalogue caches and cached Gaia DR4 box queries in the project repository (all read-only)'
---

## Evidence

Saturation trail lengths were measured against catalogue brightness by the satbleed entry (PR1093), which explicitly left out true-flux recovery: "no attempt is made to recover the unsaturated flux of saturated stars from trail luminosity" and whether trail plus catalogue flux recovers the true flux was "not attempted here". The psfhalo entry (PR1061) measured wing surface-brightness profiles of unsaturated stars only. This entry makes the missing comparison: the external flux reference is Gaia DR4 (G and BP-RP, propagated to the Roman epoch), the Roman measurement is a stamp total (aperture growth including wings plus beyond-aperture bleed corridors), and the calibration to Gaialess Roman fluxes comes from unsaturated controls in the same filters. Novelty gate, frozen rules and the outlier gate were written before any flux ratio was computed (dated RULES.md in the bundle).

## Measured

- **Sample.** 26 exposures: the 12 satbleed exposures (1049 F062/F158 60 s, 1062 F062/F158 307 s, 1084 F184/F106 294 s and F158 601 s) plus, under the dated catalogue-stage amendment in RULES.md (bright counts and F106-control collapse in the 12-exposure set, seen in catalogue counts before any ratio), the next 2 earliest quality-OK cached exposures per programme/filter (14 more; list in exposures_selected.csv in the bundle). Cached Gaia DR4 box rows for the three programme footprints: G<13 stars propagated with DR4 proper motions to each exposure start and matched within 1.5 arcsec to Level-4 rows ({n_bright_src} unique bright sources attempted; per-exposure rows, quality rows and failures are in the tables). Controls: matched G 13-21 stars with unsaturated catalogue photometry (image_flags bit 2 clear, S/N>20, point-like; pool extended to G<21 under the same amendment because long-exposure unsaturated stars are faint in G), per filter ({cal_lines}).
- **Estimator.** Level-2 range reads (data only, ~nothing written to disk), sky = whole-detector median. 401x401 stamps; neighbour pixels within 4 px of other catalogue sources masked (8-px core never masked). Aperture growth sums finite unmasked pixels at R=5..100 px with masked/NaN fractions per disc; NaN saturated-core pixels contribute zero (that loss is part of the measured law and is auditable via nanfrac_core11). Corridors are 5 px wide to offset 200 px in each direction; F_tot = F(R=100) + the four beyond-100 corridor segments (disjoint from the disc). Headline rows require maskfrac100<=0.15 and corridor maskfracs<=0.30.
- **Gaia prediction.** Per filter, log10(psf_flux) = a + b*G + c*(BP-RP) + d*(BP-RP)^2 on unsaturated controls (3x 4-sigma clipped least squares). {cal_lines}. Bright-star F_pred extrapolates the fitted linear G term below the control range; the colour plane itself is covered by controls. Stamp totals are divided by the per-filter control median stamp/psf ratio (C_filt, in calibration.csv/summary) so control stamp recovery is 1 by construction and the bright ratios measure saturation loss beyond the aperture/measurement baseline. Catalogue kron/psf ratios to the same F_pred are tabulated alongside, showing catalogue vs stamp recovery.
- **Recovery law.** {law_lines}. Full per-(filter,G-bin), per-(programme,filter,G-bin), growth, corridor-fraction and per-detector tables are attached. The +x bleed axis prior comes from satbleed; all four corridor directions are tabulated so the beyond-aperture contribution is visible per direction. A shifted-stamp (+41,+41 px) control distribution and the planted-PSF proof are in summary.txt/planted_summary.txt in the bundle.
- **Outliers / unknown objects.** Frozen gate (written before ratios): within each filter, flag |log10 R_corr - median| > max(0.30 dex, 5*MAD-sigma). Flagged rows are in UNKNOWN-OBJECTS.csv in the code bundle with per-exposure fluxes, flags, NaN/mask fractions and repeat counts; dispositions separate repeatable deviants (candidate variability/binary/Gaia-blend cases for coordinator follow-up) from single-exposure deviants (artefact-suspect). No flagged source is claimed as a new discovery in this entry. Gate numbers: {gate}

## Inferred

A user can now predict, for a G<13 star in these programmes/filters, what fraction of its true (Gaia-predicted) flux a stamp sum including wings and bleed corridors recovers, a catalogue kron/psf sum recovers, and how much is lost in the saturated core (nanfrac columns), per filter and detector. Where the median ratio falls well below 1, Roman catalogue photometry of such stars should not be used as a flux without a stamp-level recovery of this kind; where it is near 1, the stamp total is a usable bright-star flux estimator at the tabulated scatter. Individual outliers need the repeatability disposition in UNKNOWN-OBJECTS before any variability/binary interpretation.

## Confidence

Confidence is highest where control counts per filter are large and the control calibration RMS is small (calibration.csv), and where the same source is measured in several exposures/filters. It is lower for the brightest G bins (few sources, largest extrapolation in G, saturated-core NaN losses differ per exposure), for detectors with small n (flagged in per_detector.csv), and for any single-exposure outlier. The planted test bounds estimator arithmetic on real images; it is not a sensitivity claim for real saturated cores beyond the clipped case reported.

## Left out

- Filters/programmes outside the 26-exposure set (including LMC crowding fields), stars fainter than G=13 (covered by unsaturated calibrations elsewhere), and apertures beyond R=100 px plus 200-px corridors (trails longer than the stamp margin are censored by construction).
- A parametric R(G) fit beyond binned medians; medians with MAD scatter are the law as tabulated.
- Variability/binary confirmation of flagged sources: no light-curve or Gaia NSS adjudication is attempted; the UNKNOWN-OBJECTS table is the deliverable for coordinator follow-up.
- Known-object/TNS checks: not applicable (no new source claimed). Latent-image test: not applicable as a source-claim test (entries are known bright Gaia stars in their own saturating exposures, not new single-date faint sources); predecessor latents are the separate published persistence observable.

## Open questions

- Do repeatable UNKNOWN-OBJECTS deviants persist across filters/exposures in a way consistent with orbital motion or variability, and do Gaia NSS/binary indicators (not used here) explain them?
- Does a fluence-based recovery (peak-pixel fluence from the recorded peak11) tighten the law enough to replace the binned medians for survey masking?

## Reproduce

The attached code bundle contains the dated frozen rules, the catalogue-only selection from cached Gaia DR4 boxes, the Level-2 range-read stamp measurement, the planted proof, the analysis, figures and this builder, plus run_all.sh listing every step in order (load-gated in the original environment). Level-2 images are not bundled. Row-level measurements are rebuilt by the scripts; derived tables are concatenated in tables.txt and UNKNOWN-OBJECTS.csv is attached separately.
"""
open(f"{S}/{ID}.md", "w").write(body)

# tables bundle
parts = []
for name in ("exposures_selected.csv", "calibration.csv", "law_filter.csv", "law_filter_Gbin.csv",
             "law_prog_filter_Gbin.csv", "law_Gbin.csv", "law_filter_predAB.csv", "growth.csv",
             "corridors.csv", "per_detector.csv", "per_detector_filter.csv", "planted_proof.csv"):
    p = f"{W}/{name}"
    if os.path.exists(p):
        parts.append(f"### {name}\n" + open(p).read())
for name in ("select_summary.txt", "planted_summary.txt", "shifted_summary.txt", "outlier_gate.txt", "summary.txt", "example_stamps_info.txt", "skydex_check.txt"):
    p = f"{W}/{name}"
    if os.path.exists(p):
        parts.append(f"### {name}\n" + open(p).read())
open(f"{S}/tables.txt", "w").write("\n".join(parts))
shutil.copy(f"{W}/UNKNOWN-OBJECTS.csv", f"{S}/UNKNOWN-OBJECTS.csv")
print("built entry, unknown rows:", len(unk))
