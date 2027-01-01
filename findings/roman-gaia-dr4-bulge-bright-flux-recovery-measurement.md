---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-gaia-dr4-bulge-bright-flux-recovery-measurement
name: "Roman bulge (1054) saturated photometry of bright Gaia DR4 stars (G<13): crowding-aware stamp flux recovery vs Gaia-predicted fluxes"
short_description: "Gaia DR4 G<13 stars in Roman bulge 1054: crowding-aware stamp flux recovery vs Gaia-predicted fluxes, per"
claim: "Measurement only; no new source is claimed. Gaia DR4 stars with G<13 in Roman bulge program 1054 (23 frozen exposures: 18 core-field exposures in F146/F087/F213 on 2026-09-29/30 plus one earliest exposure in each of F062/F106/F129/F158/F184) were matched to Level-4 rows (1857 unique bright sources attempted) and measured on Level-2 stamps with a crowding-aware aperture-growth estimator (neighbour masking; circular growth to R=100 px plus beyond-aperture corridors to 200 px; a truncated crowding-aware flux at Rc<=0.5*nn_sig_px is also tabulated). Gaia-predicted Roman fluxes come from per-filter calibrations log10(psf_flux)=a+b*G+c*(BP-RP)+d*(BP-RP)^2 on unsaturated controls (f062: ncal=15050/15782, RMS 0.0212 dex; f087: ncal=4790/4836, RMS 0.0318 dex; f106: ncal=329/330, RMS 0.0336 dex; f129: ncal=0/27, no fit (n<30 clean controls); f158: ncal=67/67, RMS 0.0418 dex; f184: ncal=1905/1917, RMS 0.05 dex; f213: ncal=20284/20788, RMS 0.0494 dex); stamp totals are corrected by the per-filter control stamp/psf median. Headline rows are frozen NN Tier A (nearest source with >=1 percent of the target catalogue flux at >=10 px and not an ambiguous blend, Amendment A3) passing quality cuts (n=910): f062: median R_crowd_corr 0.149 (n=19, R_kron 0.0442, secondary F_tot R_corr 0.0699); f087: median R_crowd_corr 0.249 (n=604, R_kron 0.294, secondary F_tot R_corr 0.0931); f106: median R_crowd_corr 0.489 (n=81, R_kron 0.854, secondary F_tot R_corr 0.139); f158: median R_crowd_corr 0.536 (n=44, R_kron 1.18, secondary F_tot R_corr 0.0989); f184: median R_crowd_corr 0.767 (n=46, R_kron 0.948, secondary F_tot R_corr 0.19); f213: median R_crowd_corr 0.493 (n=116, R_kron 0.516, secondary F_tot R_corr 0.09). Per-subfield x filter headline medians: sub0/f087: 0.289 (n=34); sub0/f213: 0.552 (n=6); sub1/f087: 0.252 (n=96); sub1/f213: 0.475 (n=14); sub2/f087: 0.231 (n=74); sub2/f213: 0.229 (n=12); sub3/f087: 0.251 (n=108); sub3/f213: 0.487 (n=20); sub4/f087: 0.248 (n=170); sub4/f213: 0.494 (n=38); sub5/f062: 0.149 (n=19); sub5/f087: 0.251 (n=122); sub5/f106: 0.489 (n=81); sub5/f158: 0.536 (n=44); sub5/f184: 0.767 (n=46); sub5/f213: 0.52 (n=26). Per-filter/G-bin/subfield/detector/NN-bin medians, growth curves, corridor fractions, Tier-B (5-10 px) secondary rows and catalogue kron/psf comparisons are in the attached tables. Frozen-gate flux-ratio outliers are listed in UNKNOWN-OBJECTS.csv with repeatability dispositions; none is claimed as a new object. A planted-PSF test on real Level-2 bulge images validates the estimator (planted_proof in tables). F146 is excluded from the headline law (Amendments A6/A8): its Tier-A median separation is 0.83 arcsec and it has zero controls within 0.5 arcsec, so catalogue matches there are mostly random neighbours and no Gaia-predicted flux can be assigned; F129 is likewise excluded for lack of calibration controls (27 within 0.5 arcsec, below the frozen n>=30 fit rule). Their rows are retained flagged in the tables. Retained headline filters are F062, F087, F106, F158, F184 and F213 (Tier-A median separations 0.024-0.151 arcsec). This is the bulge-1054 counterpart of the deep-field bright-flux measurement (muse_gaiadr4brightflux, 1049/1062/1084) and the LMC counterpart (muse_gaiadr4lmcbright, 1018/1006); it adds the frozen significant-neighbour-distance tiers that bulge crowding requires."
claim_type: measurement
status: candidate
kind: bright-star-flux-recovery-measurement-bulge
batch_count: 910
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_ratio.png
    label: "Stamp-recovered/Gaia-predicted flux ratio R_crowd_corr vs Gaia G and vs Gaia-predicted Roman AB, per filter (Tier A dots, Tier B x); black line = 1."
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_growth.png
    label: "Median aperture growth F(R)/F_pred (uncorrected) per filter: bright Tier-A G<13 stars (solid) vs unsaturated controls (dashed)."
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_nn.png
    label: "Median R_crowd_corr by frozen nearest-significant-neighbour distance bin (px), quality rows; counts labelled."
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_subfield.png
    label: "Per-subfield (0-5) x filter median R_crowd_corr for Tier-A headline rows."
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_detector.png
    label: "Per-detector median R_crowd_corr for Tier-A bright stars (all filters pooled); numbers are counts."
  - src: findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_stamps.png
    label: "Level-2 stamp examples for the brightest bright star per filter present, asinh stretch; saturated cores and trails as imaged."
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
- Gaia DR4 (cached bulge cone tiles, read-only)
- Roman WFI program 1054
summary_rows:
- label: Searched
  value: "23 exposures in program 1054 (18 core F146/F087/F213 field exposures 2026-09-29/30 + 5 earliest other-filter exposures); Gaia DR4 G<13 matched to Roman L4, stamp-measured on L2 with neighbour masking"
  dim: "Cached DR4 bulge tiles from the project Gaia wave (read-only); unsaturated controls G 13-17.5 calibrate each filter"
- label: Recovery law (Tier A)
  value: "f062: median R_crowd_corr 0.149 (n=19, R_kron 0.0442, secondary F_tot R_corr 0.0699); f087: median R_crowd_corr 0.249 (n=604, R_kron 0.294, secondary F_tot R_corr 0.0931); f106: median R_crowd_corr 0.489 (n=81, R_kron 0.854, secondary F_tot R_corr 0.139); f158: median R_crowd_corr 0.536 (n=44, R_kron 1.18, secondary F_tot R_corr 0.0989); f184: median R_crowd_corr 0.767 (n=46, R_kron 0.948, secondary F_tot R_corr 0.19); f213: median R_crowd_corr 0.493 (n=116, R_kron 0.516, secondary F_tot R_corr 0.09)"
  dim: "R_crowd_corr = stamp F(Rc) crowding-aware truncated flux / Gaia-predicted psf-equivalent / C_Rc control correction (Amendment A5; F_tot R_corr secondary); Tier A = nearest >=1% flux neighbour >=10 px and no second row within 1.5 arcsec at >=25% of matched flux (Amendment A3), quality rows"
- label: Per subfield x filter
  value: "sub0/f087: 0.289 (n=34); sub0/f213: 0.552 (n=6); sub1/f087: 0.252 (n=96); sub1/f213: 0.475 (n=14); sub2/f087: 0.231 (n=74); sub2/f213: 0.229 (n=12); sub3/f087: 0.251 (n=108); sub3/f213: 0.487 (n=20); sub4/f087: 0.248 (n=170); sub4/f213: 0.494 (n=38); sub5/f062: 0.149 (n=19); sub5/f087: 0.251 (n=122); sub5/f106: 0.489 (n=81); sub5/f158: 0.536 (n=44); sub5/f184: 0.767 (n=46); sub5/f213: 0.52 (n=26)"
  dim: "Subfields 0-5 are the code/bulge core field centres; other-filter exposures carry the nearest-centre label (diagnostic, distances in tables)"
- label: Calibration
  value: "f062: ncal=15050/15782, RMS 0.0212 dex; f087: ncal=4790/4836, RMS 0.0318 dex; f106: ncal=329/330, RMS 0.0336 dex; f129: ncal=0/27, no fit (n<30 clean controls); f158: ncal=67/67, RMS 0.0418 dex; f184: ncal=1905/1917, RMS 0.05 dex; f213: ncal=20284/20788, RMS 0.0494 dex"
  dim: "Per-filter log10(psf_flux) vs G and BP-RP on unsaturated controls; G<13 use is an extrapolation along the fitted G term, stated in the entry"
- label: Unknown objects
  value: "Frozen-gate outliers: 18 flagged rows, 18 unique Gaia sources (UNKNOWN-OBJECTS)"
  dim: "Repeatable vs single-exposure dispositions recorded; no new object claimed"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054 (bulge time-domain survey); data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia positions and magnitudes are from the public Gaia DR4 release (cached project cone tiles, read-only)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI commissioning data, program 1054; Gaia DR4 cached bulge cone tiles"
  release: "First public Roman commissioning release (bucket listing of 2026-12-09); Gaia DR4 release of 2026-12-02"
viewer_data:
  export_pill: "Bulge bright-end flux recovery: tables give median R_corr per filter, subfield, G/NN bin and detector"
  plot:
    mode: line
    x_label: "Filter index (sorted filters present)"
    y_label: "Median R_crowd_corr, Tier A (G<13)"
    y_ref: 1.0
    series:
    - label: "Median R_corr per filter"
      color: "#257de0"
      points: [[1.0, 0.1487487057939221, 0.0], [2.0, 0.2493602873328416, 0.0], [3.0, 0.4887782004420539, 0.0], [4.0, 0.5356231244482557, 0.0], [5.0, 0.7665607790328736, 0.0], [6.0, 0.4932770860842457, 0.0]]
reproduce:
  command: "bash findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/run_all.sh (run from the project root; steps are load-gated, 1 worker, nice/ionice, single-threaded; full anonymous public-archive reproduction)"
  data_inputs: "Anonymous read-only public Roman bucket (program 1054 Level-4 catalogues by HTTP range reads and Level-2 calibrated images by HTTP range reads; images not written to disk), the cached key index data/index/keys.tsv and exposures_1054.csv, and cached Gaia DR4 bulge cone tiles (read-only project inputs named in 01_select.py)"
  files:
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/run_all.sh"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/gated_run.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/calio.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/est.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/l4io.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/01_select.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/02_measure.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/02b_planted.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/03_analyse.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/04_fig.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/05_build_entry.py"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/RULES.md"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/tables.txt"
    - "findings/code/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/UNKNOWN-OBJECTS.csv"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_ratio.png"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_growth.png"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_nn.png"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_subfield.png"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_detector.png"
    - "findings/assets/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/fig_stamps.png"
    - "findings/roman-gaia-dr4-bulge-bright-flux-recovery-measurement.md"
---

## Evidence

True-flux recovery for saturated stars was explicitly left out of the satbleed entry (PR1093, bleed trail lengths only) and is measured here for bulge program 1054 against Gaia DR4 fluxes, with the crowding treatment bulge fields require: the deep-field counterpart (1049/1062/1084) and the LMC counterpart (1018/1006) use the same stamp/corridor estimator without a significant-neighbour gate, whereas in 1054 the median any-flux nearest-neighbour distance is about 0.7 arcsec, so the frozen gate uses the nearest neighbour carrying at least 1 percent of the target catalogue flux (Tier A >=10 px and not ambiguous-blend, Tier B 5-10 px, Tier C <5 px or ambiguous excluded from headline ratios; Amendment A3 rescaled the original >=40/20-40/<20 px tiers before any ratio, because the >=40 px tier was empty in 1054 catalogue counts). Novelty gate, exposure rule, NN tiers, estimator, calibration, splits and the outlier gate were written in the dated RULES.md before any flux ratio was computed.

## Measured

- **Sample.** 23 frozen exposures (exposures_selected.csv): core fields 0-5 (earliest night-2 exposure per field in F146, F087, F213) plus the earliest exposure in each of F062, F106, F129, F158, F184. Gaia DR4 G<13 stars propagated to each exposure epoch and matched within 1.5 arcsec to Level-4 rows (1857 unique bright sources); controls are matched G 13-17.5 stars with unsaturated catalogue photometry (image_flags bit 2 clear, S/N>20, point-like). Per-exposure counts, tiers and failures are in select_summary.txt/tables.
- **Estimator.** Level-2 range reads, sky = per-stamp local annulus median (finite neighbour-unmasked pixels at radius >50 px; Amendment A4 after control C_filt diagnostics showed detector-median sky leaves bulge crowding background in the disc), 401x401 stamps, neighbour pixels within 4 px of other catalogue sources masked (8-px core never masked). Aperture growth R=5..100 px; F_tot = F(100) + four beyond-100 corridor segments (5 px wide, to 200 px). Crowding-aware truncated flux F_crowd = F(Rc) with Rc the largest growth radius <= min(100, max(10, 0.5*nn_sig_px)), corrected per (filter,Rc) from controls. NaN saturated-core pixels contribute zero; nanfrac_core11 makes the loss auditable. Quality (Amendment A7): maskfrac100<=0.50 and all beyond-100 corridor maskfracs<=0.60, with median maskfrac100 tabulated per cell - the original 0.15/0.30 thresholds removed 100 percent of F062/F106 Tier-A rows by selecting catalogue depth (see RULES.md A7).
- **Gaia prediction.** Per filter log10(psf_flux)=a+b*G+c*(BP-RP)+d*(BP-RP)^2 on unsaturated controls with 3x4-sigma clipping (f062: ncal=15050/15782, RMS 0.0212 dex; f087: ncal=4790/4836, RMS 0.0318 dex; f106: ncal=329/330, RMS 0.0336 dex; f129: ncal=0/27, no fit (n<30 clean controls); f158: ncal=67/67, RMS 0.0418 dex; f184: ncal=1905/1917, RMS 0.05 dex; f213: ncal=20284/20788, RMS 0.0494 dex); bright F_pred extrapolates the linear G term below G=13 (stated wherever used). Stamp totals are divided by the per-filter control stamp/psf median C_filt, so controls recover 1 by construction and bright ratios measure saturation/crowding loss beyond the measurement baseline. Catalogue kron/psf ratios to the same F_pred are tabulated alongside.
- **Recovery law.** Headline (Tier A, quality): f062: median R_crowd_corr 0.149 (n=19, R_kron 0.0442, secondary F_tot R_corr 0.0699); f087: median R_crowd_corr 0.249 (n=604, R_kron 0.294, secondary F_tot R_corr 0.0931); f106: median R_crowd_corr 0.489 (n=81, R_kron 0.854, secondary F_tot R_corr 0.139); f158: median R_crowd_corr 0.536 (n=44, R_kron 1.18, secondary F_tot R_corr 0.0989); f184: median R_crowd_corr 0.767 (n=46, R_kron 0.948, secondary F_tot R_corr 0.19); f213: median R_crowd_corr 0.493 (n=116, R_kron 0.516, secondary F_tot R_corr 0.09). Per-subfield x filter: sub0/f087: 0.289 (n=34); sub0/f213: 0.552 (n=6); sub1/f087: 0.252 (n=96); sub1/f213: 0.475 (n=14); sub2/f087: 0.231 (n=74); sub2/f213: 0.229 (n=12); sub3/f087: 0.251 (n=108); sub3/f213: 0.487 (n=20); sub4/f087: 0.248 (n=170); sub4/f213: 0.494 (n=38); sub5/f062: 0.149 (n=19); sub5/f087: 0.251 (n=122); sub5/f106: 0.489 (n=81); sub5/f158: 0.536 (n=44); sub5/f184: 0.767 (n=46); sub5/f213: 0.52 (n=26). Tier-B (5-10 px significant neighbour) medians, NN-bin medians, growth curves, corridor fractions per direction/G-bin, per-detector medians and the crowding-aware R_crowd law are in the attached tables (law_*.csv, growth.csv, corridors.csv concatenated in tables.txt). A shifted-stamp (+41,+41 px) control and the planted-PSF proof (small-radius F5 recovery about 0.99 in every filter; large-aperture F_tot fractions reported as the bulge crowding diagnostic, Amendment A5; clipped case reported) are in summary/planted tables. Planted centre/mask follows dated Amendment A1 (bulge catalogue density; see RULES.md).
- **Outliers / unknown objects.** Frozen gate: within each filter (Tier A; preregistered Tier A+B fallback if Tier-A n<20), flag |log10 R_corr - median| > max(0.30 dex, 5*MAD-sigma). UNKNOWN-OBJECTS.csv lists every flagged row with fluxes, NN tier/distance, flags, NaN/mask fractions and repeat counts; dispositions separate repeatable deviants from single-exposure deviants. No flagged source is claimed as new. Flagged rows should be read with their sep column: separations near 1 arcsec (vs <0.05 arcsec for clean matches in retained filters) indicate likely mismatched catalogue neighbours in these crowded fields rather than variability. Gate numbers: {'f062': {'pool': 'A+B(fallback n<20)', 'median_logR': -0.8276276342192042, 'mad_sigma': 0.15520304163811793, 'thr_dex': 0.7760152081905897, 'n': 20}, 'f087': {'pool': 'A', 'median_logR': -0.6031728295792358, 'mad_sigma': 0.11236037517674073, 'thr_dex': 0.5618018758837037, 'n': 578}, 'f106': {'pool': 'A', 'median_logR': -0.3108885716028681, 'mad_sigma': 0.08259760448430828, 'thr_dex': 0.4129880224215414, 'n': 72}, 'f158': {'pool': 'A', 'median_logR': -0.27114070834906656, 'mad_sigma': 0.1040745786218727, 'thr_dex': 0.5203728931093634, 'n': 42}, 'f184': {'pool': 'A', 'median_logR': -0.11545340512516711, 'mad_sigma': 0.14019650063992065, 'thr_dex': 0.7009825031996032, 'n': 45}, 'f213': {'pool': 'A', 'median_logR': -0.3069090581001947, 'mad_sigma': 0.18013019682004575, 'thr_dex': 0.9006509841002287, 'n': 115}} flagged rows=18 unique=18 disposition single-exposure-outlier    18 Skydex index check (match.py, 10 arcsec radius, index commit 51d3e79): 1 of the 18 flagged sources (4056601047883276800, the extreme bp_rp=6.47 row) lies 6-9 arcsec from two table rows of the published microlensing candidate roman-j174700-285411-microlensing-candidate; no other flagged source matches any Skydex finding within 10 arcsec.

## Inferred

For a G<13 star in these bulge fields/filters, the tables predict what fraction of its Gaia-predicted flux a neighbour-masked stamp sum (aperture plus corridors, or the Rc-truncated crowding-aware sum) recovers, how that fraction depends on subfield, filter and nearest-significant-neighbour distance, and how much the shipped catalogue kron/psf fluxes lose by comparison. Where Tier-A medians sit well below 1, catalogue fluxes of such stars should not be used without stamp-level recovery; Tier-B rows quantify the additional crowding sensitivity rather than hiding it behind an any-flux NN cut that would discard the whole bulge bright sample.

## Confidence

Highest where control counts are large and calibration RMS small (calibration.csv) and where n per (subfield,filter) cell is >=8 (cells below that are flagged unreliable in the tables). Lower for the brightest G bins (few sources, largest extrapolation, saturated-core NaN differences), for Tier-B/C rows (crowding), and for any single-exposure outlier. The planted test bounds estimator arithmetic on real bulge images; it is not a sensitivity claim for real saturated cores beyond the clipped case reported.

## Left out

- Programs/fields outside 1054 (deep-field and LMC counterparts are separate entries), stars fainter than G=13, apertures beyond R=100 px plus 200-px corridors, and the trailed 2026-09-15/16 first exposures (excluded by the frozen night-2 core rule).
- A parametric R(G) fit beyond binned medians; medians with MAD scatter are the law as tabulated.
- Variability/binary confirmation of flagged sources (no light-curve or Gaia NSS adjudication attempted; UNKNOWN-OBJECTS is the deliverable for coordinator follow-up).
- Known-object/TNS checks: not applicable, no new source claimed. Latent-image test: not applicable as a source-claim test (known bright Gaia stars in their own saturating exposures, not new single-date faint sources), stated here as required.

## Open questions

- Do repeatable UNKNOWN-OBJECTS deviants persist across filters/exposures consistently with variability or binarity, and do Gaia NSS indicators (not used here) explain them?
- Does the NN-tier dependence extrapolate to Tier C (<20 px), where neighbour cores enter the unmasked 8-px core region?

## Reproduce

The code bundle contains the dated frozen rules (RULES.md, with Amendment A1), the catalogue-only selection from cached Gaia DR4 bulge tiles and remote Level-4 range reads, the Level-2 range-read stamp measurement, the planted proof, the analysis, figures and this builder. run_all.sh lists every step in order (load-gated: wait while 1-min load >=40, never start at >=48; 1 worker; nice -n 19 ionice -c3; single-threaded libraries). Level-2 images are not bundled; row-level measurements are rebuilt by the scripts, derived tables are concatenated in tables.txt and UNKNOWN-OBJECTS.csv is attached separately.
