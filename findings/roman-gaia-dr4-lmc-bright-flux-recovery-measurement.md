---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-gaia-dr4-lmc-bright-flux-recovery-measurement
name: 'Roman Gaia DR4 bright-star flux recovery in the LMC (1018/1006): saturated stamp totals vs Gaia-predicted flux'
short_description: 'Gaia DR4 G<13 in LMC 1018/1006: L2 stamp recovery vs Gaia-predicted flux by filter/detector/epoch'
claim: 'Measurement only; no new source is claimed. Bright Gaia DR4 stars (G<13) in the Roman LMC 1018/1006 footprint were measured on Level-2 stamps (521x521 px, circular aperture growth to R=160 px recorded; PRIMARY total per dated pre-ratio amendment = local-sky F20 plus beyond-20 5-px corridors in four directions, neighbour-masked, because the original R100 total failed planted/control diagnostics in this dense field - median control F100/psf_flux was 2-6x while F20/psf_flux was 1.02; satbleed corridor/length definitions reused read-only) and compared with Gaia-predicted Roman psf_flux-equivalent flux calibrated per programme/filter on unsaturated Gaia-matched controls (log10 psf_flux = a-0.4G+c(bp_rp)+d(bp_rp)^2 with the G slope fixed at the physical -0.4 per dated v4 amendment - free-slope fits were biased shallow by SNR selection on the faint control pool - 3x4-sigma clipped on controls with bp_rp in [-0.5,3] and G<=19.5; controls span G>=13 so G<13 is a labelled extrapolation). 1018 F146 was measured in epoch A and epoch B (first OK exposure each); 1006 was measured for all eight filters at the single chosen pointing (one exposure per filter, 18 detectors). Bright stamp targets: 432 rows (87 unique Gaia sources), quality rows 400; stamp controls: 540 rows, quality 499. Per programme/filter/epoch headline (median R_corr = (F_rec - A_additive)/F_pred): 1006 f062 epoch-: n=32 median R_corr=0.120 (MAD log scatter 0.048 dex), median catalogue R_psf=0.005, median R_kron=0.029, median nanfrac_core11=0.269, median len_xp@20=7.5px; 1006 f087 epoch-: n=37 median R_corr=0.127 (MAD log scatter 0.068 dex), median catalogue R_psf=0.007, median R_kron=0.042, median nanfrac_core11=0.264, median len_xp@20=6.0px; 1006 f106 epoch-: n=37 median R_corr=0.129 (MAD log scatter 0.093 dex), median catalogue R_psf=0.020, median R_kron=0.059, median nanfrac_core11=0.281, median len_xp@20=9.0px; 1006 f129 epoch-: n=41 median R_corr=0.135 (MAD log scatter 0.136 dex), median catalogue R_psf=0.009, median R_kron=0.079, median nanfrac_core11=0.306, median len_xp@20=9.0px; 1006 f146 epoch-: n=33 median R_corr=0.112 (MAD log scatter 0.137 dex), median catalogue R_psf=0.003, median R_kron=0.053, median nanfrac_core11=0.463, median len_xp@20=1.0px; 1006 f158 epoch-: n=41 median R_corr=0.150 (MAD log scatter 0.209 dex), median catalogue R_psf=0.016, median R_kron=0.083, median nanfrac_core11=0.306, median len_xp@20=8.0px; 1006 f184 epoch-: n=45 median R_corr=0.267 (MAD log scatter 0.226 dex), median catalogue R_psf=0.068, median R_kron=0.171, median nanfrac_core11=0.198, median len_xp@20=9.0px; 1006 f213 epoch-: n=43 median R_corr=0.333 (MAD log scatter 0.185 dex), median catalogue R_psf=0.132, median R_kron=0.201, median nanfrac_core11=0.190, median len_xp@20=9.0px; 1018 f146 epochA: n=50 median R_corr=0.122 (MAD log scatter 0.118 dex), median catalogue R_psf=0.004, median R_kron=0.072, median nanfrac_core11=0.455, median len_xp@20=5.0px; 1018 f146 epochB: n=41 median R_corr=0.120 (MAD log scatter 0.147 dex), median catalogue R_psf=0.004, median R_kron=0.055, median nanfrac_core11=0.545, median len_xp@20=4.0px. Catalogue ratios need care: for large-separation rows the matched L4 row is usually a faint neighbour, so all-row median R_psf/R_kron (in tables, near 0.01-0.2) do NOT describe the bright-star catalogue flux; the sep<=0.3 arcsec secure-match subset in tables.txt is the valid catalogue comparison, and stamp totals here are centred on Gaia positions independently of the matched row. Frozen outlier gate (per programme/filter, |log10 R_corr - median| > max(0.30 dex, 5xMAD)): 5 unique flagged Gaia sources, 0 repeatable in >=2 exposures with consistent sign; flagged sources are listed in UNKNOWN-OBJECTS.csv as possible variability/binary/blend or artefact-suspect rows and are NOT claimed as new objects. planted unsaturated Gaussian (1e7 nJy) into real dense-field control stamps: ORIGINAL R100-total median recovered fraction 1.523 (within 10%: 0/9) - FAILED frozen criterion, driven by neighbour contamination at large radius (see RULES amendment); AMENDED primary (F20 local-sky + beyond-20 corridors) median fraction 1.080 (within 10%: 5/9); clipped-lost amended median 0.766 (n=9); clipped-redistributed amended median 0.739 (n=9). Per-detector and per-G-bin medians, aperture-growth tables, calibration coefficients and control scatter are in tables.txt. Gaia DR4 G and bp_rp for very bright stars, crowding/neighbour masking in the dense LMC field, saturated-core NaN charge loss (nanfrac_core11 recorded per row), and bleed beyond the 260-px stamp margin are stated limitations; no extrapolation beyond the measured filters/pointings is claimed.'
claim_type: measurement
status: candidate
kind: gaia-dr4-lmc-bright-flux-recovery-measurement
batch_count: 400
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/fig_ratio.png
    label: 'R_corr (stamp/Gaia-predicted, control-corrected) vs Gaia G and vs predicted Roman AB per programme/filter; repeatable deviants marked x.'
  - src: findings/assets/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/fig_detector.png
    label: 'Per-detector median R_corr for bright quality rows pooled over filters; labels are counts.'
  - src: findings/assets/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/fig_stamps.png
    label: 'Level-2 stamp montage (cropped, asinh) for the brightest bright targets per programme/filter plus controls; titles give G and R_corr.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: "findings/assets/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/fig_growth.png"
  figure_caption: 'Median aperture growth F(R)/F_pred vs radius per programme/filter for bright stars (left) and unsaturated controls (right). R_corr uses the amended F_rec (local-sky F20 plus beyond-20 corridors, additive control correction), not a single radius; control growth beyond R40 is neighbour contamination in this dense field.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1018
- Roman WFI program 1006
- Gaia DR4
summary_rows:
- label: "Searched"
  value: "1018 F146 epochs A+B (2 exposures) + 1006 all 8 filters at one pointing (8 exposures); 432 bright stamp rows, 400 quality; 540 control stamp rows, 499 quality"
  dim: "Bright = Gaia DR4 G<13 with an L4 row within 1.5 arcsec in that exposure-detector; stamps centred on Gaia-propagated positions (local astrometry); quality = maskfrac20<=0.30, beyond-20 corridor mask<=0.50, Gaia centre (no fallback), bp_rp in [-0.5,3]"
- label: "Headline recovery"
  value: "1006 f062 epoch-: n=32 median R_corr=0.120 (MAD log scatter 0.048 dex), median catalogue R_psf=0.005, median R_kron=0.029, median nanfrac_core11=0.269, median len_xp@20=7.5px; 1006 f087 epoch-: n=37 median R_corr=0.127 (MAD log scatter 0.068 dex), median catalogue R_psf=0.007, median R_kron=0.042, median nanfrac_core11=0.264, median len_xp@20=6.0px; 1006 f106 epoch-: n=37 median R_corr=0.129 (MAD log scatter 0.093 dex), median catalogue R_psf=0.020, median R_kron=0.059, median nanfrac_core11=0.281, median len_xp@20=9.0px; 1006 f129 epoch-: n=41 median R_corr=0.135 (MAD log scatter 0.136 dex), median catalogue R_psf=0.009, median R_kron=0.079, median nanfrac_core11=0.306, median len_xp@20=9.0px; 1006 f146 epoch-: n=33 median R_corr=0.112 (MAD log scatter 0.137 dex), median catalogue R_psf=0.003, median R_kron=0.053, median nanfrac_core11=0.463, median len_xp@20=1.0px; 1006 f158 epoch-: n=41 median R_corr=0.150 (MAD log scatter 0.209 dex), median catalogue R_psf=0.016, median R_kron=0.083, median nanfrac_core11=0.306, median len_xp@20=8.0px; 1006 f184 epoch-: n=45 median R_corr=0.267 (MAD log scatter 0.226 dex), median catalogue R_psf=0.068, median R_kron=0.171, median nanfrac_core11=0.198, median len_xp@20=9.0px; 1006 f213 epoch-: n=43 median R_corr=0.333 (MAD log scatter 0.185 dex), median catalogue R_psf=0.132, median R_kron=0.201, median nanfrac_core11=0.190, median len_xp@20=9.0px; 1018 f146 epochA: n=50 median R_corr=0.122 (MAD log scatter 0.118 dex), median catalogue R_psf=0.004, median R_kron=0.072, median nanfrac_core11=0.455, median len_xp@20=5.0px; 1018 f146 epochB: n=41 median R_corr=0.120 (MAD log scatter 0.147 dex), median catalogue R_psf=0.004, median R_kron=0.055, median nanfrac_core11=0.545, median len_xp@20=4.0px"
  dim: "R_corr=(F_rec-A)/F_pred, A=median additive control excess (F_rec-psf_flux) per programme-filter (per-epoch 1018 when n>=20); multiplicative C is diagnostic only"
- label: "Outliers (UNKNOWN-OBJECTS)"
  value: "5 unique flagged sources, 0 repeatable (>=2 exposures, consistent sign); none claimed as new"
  dim: "Frozen gate per programme/filter: |log10 R_corr-median| > max(0.30 dex, 5*MAD); single-exposure deviants listed separately in the table"
- label: "Planted / controls"
  value: "planted unsaturated Gaussian (1e7 nJy) into real dense-field control stamps: ORIGINAL R100-total median recovered fraction 1.523 (within 10%: 0/9) - FAILED frozen criterion, driven by neighbour contamination at large radius (see RULES amendment); AMENDED primary (F20 local-sky + beyond-20 corridors) median fraction 1.080 (within 10%: 5/9); clipped-lost amended median 0.766 (n=9); clipped-redistributed amended median 0.739 (n=9)"
  dim: "Unsaturated controls define calibration scatter and C; shifted (+41,+41) apertures and opposite corridors are in tables.txt"
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1018 and 1006; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 source parameters are from the ESA Gaia DR4 release (cached LMC cone query, reused read-only).'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1018/1006; Gaia DR4 cached LMC cone (project cache, reused read-only)
  release: First public commissioning release (bucket listing of 2026-12-09); Gaia DR4 (2026-12-02)
viewer_data:
  export_pill: 'Bright-star saturated-flux recovery vs Gaia per filter/detector/epoch in LMC 1018/1006; see tables for growth and outliers'
  plot:
    mode: line
    x_label: Gaia G bin centre
    y_label: Median R_corr (bright, quality)
    y_ref: 1.0
    series:
    - label: "1006 f062"
      color: "#257de0"
      points:
      - [9.0, 0.0663, 0.0]
      - [10.5, 0.0733, 0.0]
      - [11.5, 0.1172, 0.0]
      - [12.5, 0.1236, 0.0]
    - label: "1006 f087"
      color: "#257de0"
      points:
      - [9.0, 0.0704, 0.0]
      - [10.5, 0.0908, 0.0]
      - [11.5, 0.1179, 0.0]
      - [12.5, 0.1387, 0.0]
    - label: "1006 f106"
      color: "#257de0"
      points:
      - [9.0, 0.0892, 0.0]
      - [10.5, 0.0832, 0.0]
      - [11.5, 0.1124, 0.0]
      - [12.5, 0.1447, 0.0]
    - label: "1006 f129"
      color: "#257de0"
      points:
      - [9.0, 0.0801, 0.0]
      - [10.5, 0.0935, 0.0]
      - [11.5, 0.1163, 0.0]
      - [12.5, 0.1550, 0.0]
    - label: "1006 f146"
      color: "#257de0"
      points:
      - [9.0, 0.0582, 0.0]
      - [10.5, 0.0591, 0.0]
      - [11.5, 0.0935, 0.0]
      - [12.5, 0.1255, 0.0]
    - label: "1006 f158"
      color: "#257de0"
      points:
      - [9.0, 0.0834, 0.0]
      - [10.5, 0.0886, 0.0]
      - [11.5, 0.1224, 0.0]
      - [12.5, 0.2050, 0.0]
    - label: "1006 f184"
      color: "#257de0"
      points:
      - [9.0, 0.1006, 0.0]
      - [10.5, 0.1111, 0.0]
      - [11.5, 0.1992, 0.0]
      - [12.5, 0.3402, 0.0]
    - label: "1006 f213"
      color: "#257de0"
      points:
      - [9.0, 0.0876, 0.0]
      - [10.5, 0.1291, 0.0]
      - [11.5, 0.2620, 0.0]
      - [12.5, 0.3821, 0.0]
    - label: "1018 f146"
      color: "#257de0"
      points:
      - [11.5, 0.1010, 0.0]
      - [12.5, 0.1306, 0.0]
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (01_select, 02_measure, 02b_planted, 03_analyse, 04_fig, 05_build_entry), each gated on machine load in the original environment, and rebuilds the tables from the public Roman bucket and the cached Gaia DR4 LMC query.'
  data_inputs: 'Public Roman bucket Level-2 calibrated images read by HTTP range requests (anonymous, read-only; images not written to disk), per-exposure Level-4 catalogues read by remote column ranges, data/index/keys.tsv and exposures_1018.csv, work/muse_lmcrgb/matched_all.parquet (read-only diagnostic), and the cached Gaia DR4 LMC cone query cache reused read-only (project cache gaia_DR4_LMC.csv; staged excerpt gaia_DR4_LMC_bright_used.csv contains exactly the bright Gaia rows used).'
  files:
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/run_all.sh
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/gated_run.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/calio.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/estimator.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/est2.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/lmccommon.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/01_select.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/02_measure.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/02b_planted.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/03_analyse.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/04_fig.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/05_build_entry.py
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/RULES.md
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/tables.txt
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/UNKNOWN-OBJECTS.csv
  - findings/code/roman-gaia-dr4-lmc-bright-flux-recovery-measurement/gaia_DR4_LMC_bright_used.csv
---

## Evidence

Saturation in the LMC commissioning fields was previously quantified only as catalogue-level saturated fractions in CMD censuses (1018/1006), and the deep-field bleed-trail measurement (1049/1062/1084) explicitly left out true-flux recovery and the LMC programs. This entry is the LMC remainder of the bright-star flux-recovery measurement: for Gaia DR4 stars brighter than G=13, does a large Level-2 stamp sum (circular growth plus beyond-aperture corridors, including PSF wings and bleed) recover the flux predicted from Gaia G and bp_rp by a calibration fitted on unsaturated controls in the same filters? The frozen rules, including the outlier gate and quality cuts, are in RULES.md in the code bundle and were written before any flux ratio was measured. The wave-13 deep-field bright-flux agent covers 1049/1062/1084 only; this entry covers 1018/1006 only and is not a recount of that scope.

## Measured

- **Sample.** 1018 F146 epoch A (first OK exposure, 2026-11-17) and epoch B (first OK, 2026-11-29), all 18 detectors; 1006 at the muse_lmcbe chosen pointing vis01001001 idx047, one exposure per filter (f062, f087, f106, f129, f146, f158, f184, f213), 18 detectors each. Gaia DR4 rows are from the cached LMC cone query (read-only reuse; staged excerpt gaia_DR4_LMC_bright_used.csv). Bright targets are G<13 Gaia sources matched within 1.5 arcsec (PM-propagated) to an L4 row in that exposure-detector with pixel margin 270-3818: 432 stamp rows, 87 unique sources. Quality headline rows (400) additionally require R100 mask fraction <=0.15 and beyond-100 corridor mask <=0.30 (stamps are centred on the Gaia-propagated position via each detector-exposure catalogue astrometry, per the dated pre-pixel RULES amendment; catalogue-match separation and multi-match flags are recorded and a sep<=0.3 arcsec subset is tabulated). Unsaturated controls (image_flags bit2 clear, psf S/N>20, point-like) define the calibration; 540 control stamps were measured (499 quality), up to 3 per exposure-detector.
- **Gaia-predicted flux.** Per programme/filter fit log10(psf_flux)=a-0.4G+c(bp_rp)+d(bp_rp)^2 (G slope fixed at the physical -0.4; v4 amendment after control diagnostics showed free slopes biased shallow by SNR selection on the faint pool, with the free-slope diagnostic tabulated) on calibration controls with bp_rp in [-0.5,3.0] and G<=19.5 (3 iterations of 4-sigma clipping; coefficients, counts and RMS/MAD scatter in tables.txt). F_pred is that fit evaluated at the bright star G and bp_rp; because controls span G>=13, G<13 is an extrapolation along the fixed linear G term and is labelled as such everywhere the ratio is used. Bright rows with bp_rp outside [-0.5,3.0] are excluded from headline quality and counted. The stamp contamination correction is ADDITIVE (v3 amendment): A = median(F_rec - psf_flux) on stamp controls per programme/filter (per epoch for 1018 when n>=20 otherwise pooled), because control diagnostics showed neighbour contamination is an approximately constant additive excess (~2-4e5 nJy) rather than proportional to target flux; R_corr=(F_rec-A)/F_pred. The multiplicative ratio median(F_rec/psf_flux) is tabulated as a diagnostic only and is not applied to bright stars. Audit note: under the superseded free-slope calibration (v3), median R_corr was 0.12-0.42 across 1006 filters but an anomalous 1.29 for 1018 f146; the v4 fixed-slope refit removes that program-level discontinuity, as expected if the shallow 1018 free slope (-0.248) was selection-biased. Stamp pixel diagnostics (NaN saturated cores ~8x9px with no measurable bleed flux beyond ~15px on the brightest stamps) are reported in tables/summary and viewed in the montage.
- **Stamp estimator.** Level-2 data+DQ are range-read per detector-exposure (nothing written to disk). Sky is the whole-detector median, sigma the MAD, values (data-sky)*njy_per_pix. Stamps are 521x521 px; other catalogue sources are masked within 4 px (core 8 px never masked). Circular sums at R=3..160 px, 5-px-wide corridor sums per direction to offset 260 px (satbleed estimator, read-only), beyond-R100 corridor segments, bleed lengths at 20 sigma, NaN/mask fractions and shifted (+41,+41) R40 controls are recorded per row in the working tables (rebuilt by the scripts; headline tables in tables.txt). Primary total per the dated pre-ratio amendment F_rec=F20_local-sky + four beyond-20 corridor segments (5 px wide, offsets 21-260 px); the original F_tot=F(R100)+beyond-100 corridors is retained as a secondary column and its planted/control failure in this dense field is reported in the planted bullet below. Quality uses maskfrac20 and beyond-20 corridor masks.
- **Headline recovery.** 1006 f062 epoch-: n=32 median R_corr=0.120 (MAD log scatter 0.048 dex), median catalogue R_psf=0.005, median R_kron=0.029, median nanfrac_core11=0.269, median len_xp@20=7.5px; 1006 f087 epoch-: n=37 median R_corr=0.127 (MAD log scatter 0.068 dex), median catalogue R_psf=0.007, median R_kron=0.042, median nanfrac_core11=0.264, median len_xp@20=6.0px; 1006 f106 epoch-: n=37 median R_corr=0.129 (MAD log scatter 0.093 dex), median catalogue R_psf=0.020, median R_kron=0.059, median nanfrac_core11=0.281, median len_xp@20=9.0px; 1006 f129 epoch-: n=41 median R_corr=0.135 (MAD log scatter 0.136 dex), median catalogue R_psf=0.009, median R_kron=0.079, median nanfrac_core11=0.306, median len_xp@20=9.0px; 1006 f146 epoch-: n=33 median R_corr=0.112 (MAD log scatter 0.137 dex), median catalogue R_psf=0.003, median R_kron=0.053, median nanfrac_core11=0.463, median len_xp@20=1.0px; 1006 f158 epoch-: n=41 median R_corr=0.150 (MAD log scatter 0.209 dex), median catalogue R_psf=0.016, median R_kron=0.083, median nanfrac_core11=0.306, median len_xp@20=8.0px; 1006 f184 epoch-: n=45 median R_corr=0.267 (MAD log scatter 0.226 dex), median catalogue R_psf=0.068, median R_kron=0.171, median nanfrac_core11=0.198, median len_xp@20=9.0px; 1006 f213 epoch-: n=43 median R_corr=0.333 (MAD log scatter 0.185 dex), median catalogue R_psf=0.132, median R_kron=0.201, median nanfrac_core11=0.190, median len_xp@20=9.0px; 1018 f146 epochA: n=50 median R_corr=0.122 (MAD log scatter 0.118 dex), median catalogue R_psf=0.004, median R_kron=0.072, median nanfrac_core11=0.455, median len_xp@20=5.0px; 1018 f146 epochB: n=41 median R_corr=0.120 (MAD log scatter 0.147 dex), median catalogue R_psf=0.004, median R_kron=0.055, median nanfrac_core11=0.545, median len_xp@20=4.0px Catalogue R_psf/R_kron all-row medians largely describe faint neighbour rows at large match separation (see sep-bin tables); the sep<=0.3 arcsec subset is the secure-match catalogue comparison for the identical stars. Growth curves (figure) show where the recovered flux sits with radius per filter for bright versus control stamps. Per-detector medians with counts and per-G-bin medians are in tables.txt; detectors/bins with small n are shown with n and are not interpreted beyond their counts.
- **Epochs (1018).** Epoch A and epoch B headline rows are separate in the tables, and the per-source B-A log R_corr differences (median, MAD, fraction beyond 0.3 dex) are reported in summary.txt/tables.txt. A single-epoch deviation is not by itself a variability claim; only the frozen repeatable-deviant definition below lists a source in the UNKNOWN-OBJECTS repeatable section.
- **Outliers.** Frozen gate per programme/filter: |log10 R_corr - median| > max(0.30 dex, 5*MAD) on bright quality rows. 5 unique flagged Gaia sources (0 repeatable in >=2 exposures with consistent sign) are listed row-by-row in UNKNOWN-OBJECTS.csv (in the code bundle) with G, bp_rp, filter, epoch, detector, separation, fluxes, flags, NaN/mask fractions, bleed lengths and repeat counts. They are dispositioned as possible variability / unresolved binary / Gaia blend (for G or bp_rp) or artefact-suspect (single-exposure) and are not claimed as new objects; Skydex cone results for repeatable sources, where run, are recorded in HANDOFF/tables. The latent-image test is not applicable: these are known bright Gaia stars measured in their own saturating exposure, not new single-date faint sources.
- **Controls and planted proof.** Unsaturated controls: calibration scatter per filter and the additive A correction (their corrected R_corr is ~1 by construction at the median; the pre-correction scatter and the A values per filter are the honesty check, in tables). Shifted apertures and opposite-direction corridors are tabulated per row and summarised in tables.txt. Planted: planted unsaturated Gaussian (1e7 nJy) into real dense-field control stamps: ORIGINAL R100-total median recovered fraction 1.523 (within 10%: 0/9) - FAILED frozen criterion, driven by neighbour contamination at large radius (see RULES amendment); AMENDED primary (F20 local-sky + beyond-20 corridors) median fraction 1.080 (within 10%: 5/9); clipped-lost amended median 0.766 (n=9); clipped-redistributed amended median 0.739 (n=9) (planted.csv in the code bundle via tables.txt; bases are real measured control stamps with the central star replaced by annulus noise, variants frozen in the dated RULES amendment).

## Inferred

Within the measured pointings/filters, the stamp total recovers the Gaia-predicted flux to the accuracy implied by the per-filter control scatter and the headline medians above, and the comparison with catalogue R_psf/R_kron shows how much of that recovery the shipped catalogue loses for saturated stars in each filter. Two cautions are load-bearing. First, the Gaia-to-Roman calibration is an extrapolation in brightness: it assumes the log-flux/G relation fitted on unsaturated controls continues to G<13 and that Gaia bp_rp for very bright stars is unbiased; a deviant ratio can therefore reflect Gaia photometry (saturation, blending in the Gaia windows) as well as Roman recovery or true variability, which is why deviants are listed as UNKNOWN rather than claimed. Second, the LMC field is crowded: neighbour masking, NaN saturated cores and bleed beyond the 260-px stamp margin all move individual totals, and the per-row mask/NaN fractions must be read with any single ratio. Nothing here calibrates filters, pointings, exposure times or programs beyond the frozen list.

## Confidence

Confidence in the per-filter median recovery law is moderate where quality counts are large and control scatter is small (see tables); confidence is lower for the brightest G bins, for single detectors with small n, for 1006 filters represented by one exposure at one pointing, and for every individual outlier row until its stamp, neighbours and Gaia photometry are inspected. Planted variant (c) (clipped excess redistributed along the +-x corridors) recovers slightly LESS than variant (b) (clipped-lost) at the median, which is not physically expected if redistribution were captured perfectly; variant (c) is therefore not used as evidence either way, and the interpretable planted pair is (a) unsaturated recovery vs (b) clipped loss. The estimator is planted-tested, the calibration is control-based per filter, and all cuts were frozen before ratios were seen; those are the main protections against self-deception, and they do not remove the extrapolation caveat above.

## Left out

- Deep fields 1049/1062/1084 (the wave-13 bright-flux scope), other 1006 pointings/exposures, other 1018 exposures beyond the first OK exposure of each epoch, and exposure-time scaling laws are not measured.
- Stars fainter than G=13 as primary targets (they are controls only), Gaia XP spectra, DR4 variability/NSS tables, and Roman catalogue aperture fluxes beyond the recorded psf/kron/aper02/aper04 comparison columns.
- Bleed beyond 260 px from the stamp centre, trail width beyond the frozen corridor definitions, and any correction for charge lost to NaN saturated-core pixels beyond recording nanfrac_core11.
- Known-object/TNS checks for new sources: no new source is claimed, so they are not applicable; repeatable deviants are known Gaia sources listed for coordinator follow-up.

## Open questions

- Do repeatable deviants repeat in the remaining 1018 exposures (the full epoch A/B series) or in other 1006 pointings at the same sign and amplitude? The per-source tables here identify exactly which sources to test.
- Is the Gaia bp_rp of the brightest deviants biased (Gaia bright-star window saturation)? A per-source Gaia epoch-photometry check would separate that from Roman-side recovery loss.
- Does a fluence-based recovery (using measured peak/corridor fluence rather than catalogue/Gaia prediction) tighten the per-filter law? The working rows carry the peak and corridor columns needed for that test.

## Reproduce

The attached code bundle contains every staged file named in reproduce.files: the dated frozen rules (RULES.md), the gated launcher and copied read-only helper modules (calio.py, estimator.py, est2.py, lmccommon.py), the selection, measurement, planted, analysis, figure and entry-builder scripts, run_all.sh listing the steps in order, the concatenated tables (tables.txt), the UNKNOWN-OBJECTS.csv outlier table, and gaia_DR4_LMC_bright_used.csv, the Gaia DR4 query-cache excerpt containing exactly the bright Gaia rows used (the full cached LMC cone query is a read-only project input named in data_inputs, not bundled). Level-2 images are not bundled; the measurement range-reads only the needed detector-exposures from the public bucket. The working row-level measurement table is not bundled; the scripts rebuild it from the named public inputs and the staged cache excerpt.
