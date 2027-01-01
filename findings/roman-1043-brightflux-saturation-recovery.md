---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1043-brightflux-saturation-recovery
name: "Roman saturated-flux recovery for bright Gaia DR4 stars in program 1043 (F062/F158/F213)"
short_description: "Bright Gaia G<13 stars in program 1043 vs Roman catalogue flux: gated saturation-loss outliers per filter/epoch"
claim: 'Measurement, not a discovery claim: every subject is a catalogued Gaia DR4 star. For Gaia DR4 stars with G<13 in the program 1043 pointings (451 in the searched box, 241 matched to Roman L4 detections, 210 with no Roman detection), the Roman per-exposure catalogue flux in F062/F158/F213 (as on disk, 2026-09-20 to 2026-12-06) is compared with the magnitude predicted from Gaia G plus a per-filter quadratic in BP-RP fitted on unsaturated controls (15<=G<18) in the same data. Residual = measured - predicted (positive = flux missing). Applying the frozen gate (resid >= max(0.20 mag, 5 sigma) with aper02 confirmation), 391 bright star-filter rows are gated outliers (366 flux-loss, 25 flux-excess); the rest are recovered within 0.10 mag or intermediate, per the tables. Control false-outlier rates, the G-binned onset curve, a planted-loss recovery test, and capped L2 pixel stamps are reported in the bundle.'
claim_type: measurement
status: candidate
kind: brightflux-saturation-recovery
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-14'
viewer: figure
images:
  cutouts: []
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1043-brightflux-saturation-recovery/fig1_onset.webp
  figure_caption: 'Residual (Roman psf magnitude minus Gaia-predicted magnitude; positive = flux missing) vs Gaia G per filter. Grey: unsaturated controls (fit sample family, 15<=G<18); dark: near-bright 13<=G<15; pink: bright G<13 stars. Dashed red line = 0.10 mag recovery band; dotted = frozen outlier gate. Bright-star residuals reaching +10 mag are above the plotted range; fig2 shows the full bright range.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Gaia DR4 stars G<13 in the program-1043 footprint box (RA 293.60-295.05, Dec 45.80-46.82), Roman WFI program 1043 filters F062/F158/F213
- Distinct from the program-1087-tile brightflux entry by the program-1087 agent (kepbrightflux): this entry measures the program-1043 pointings only; a star in the footprint overlap could appear in both
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (CAR-201 Ice Characterization (Imaging)), public products via STScI'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
reproduce:
  command: sh findings/code/roman-1043-brightflux-saturation-recovery/run_all.sh
  files:
  - path: findings/code/roman-1043-brightflux-saturation-recovery/RULES.md
    label: 'Frozen rules dated 2026-12-13 (gates fixed before any bright-star flux was inspected), with amendments'
  - path: findings/code/roman-1043-brightflux-saturation-recovery/HANDOFF.md
    label: Handover note with counts, gates, staging and validator results
  - path: findings/code/roman-1043-brightflux-saturation-recovery/run_all.sh
    label: Commands in order, with the load gate (1 worker, wait while load>=40, never >=48)
  - path: findings/code/roman-1043-brightflux-saturation-recovery/00_bucket.py
    label: Bucket census for program 1043 L4 catalogues by filter (F062/F158/F213 as on disk)
  - path: findings/code/roman-1043-brightflux-saturation-recovery/01_download.py
    label: Compact per-exposure catalogues for F062/F158/F213 (sibling-cache reuse with bucket fallback for F062/F158; F213 downloaded here)
  - path: findings/code/roman-1043-brightflux-saturation-recovery/02_gaia.py
    label: Gaia DR4 box query (canary-gated TAP, tiled cones), PM propagation to 2026.80
  - path: findings/code/roman-1043-brightflux-saturation-recovery/03_match.py
    label: Nearest-detection matching within 2.5 arcsec per exposure-filter, no quality cuts (saturation diagnostics retained)
  - path: findings/code/roman-1043-brightflux-saturation-recovery/04_gates.py
    label: Per-star-filter aggregates, Gaia-predicted magnitudes from unsaturated controls, frozen categories, control rates C1/C2, epoch table
  - path: findings/code/roman-1043-brightflux-saturation-recovery/05_planted.py
    label: Planted-loss recovery test, BP-RP scramble (C3), split-half refit (C4), epoch planting
  - path: findings/code/roman-1043-brightflux-saturation-recovery/06_pixel_skydex.py
    label: Capped L2 cal pixel stamps (DQ SATURATED core counts) and Skydex index dedup cones
  - path: findings/code/roman-1043-brightflux-saturation-recovery/07_figs.py
    label: Figures (onset, gates, per-epoch residuals, stamps) and the tables bundle
  - path: findings/code/roman-1043-brightflux-saturation-recovery/08_entry.py
    label: This entry text and WEBP figures, numbers read from the measured tables
  - path: findings/code/roman-1043-brightflux-saturation-recovery/tables.txt
    label: 'Fit coefficients, gate/control/planted summaries, gated outlier table, full bright-star measurements, epoch outliers, pixel vet, Skydex checks'
  - path: findings/assets/roman-1043-brightflux-saturation-recovery/fig1_onset.webp
    label: 'Residual vs Gaia G per filter (controls, near-bright, bright stars)'
  - path: findings/assets/roman-1043-brightflux-saturation-recovery/fig2_bright_gates.webp
    label: 'Bright-star residuals vs G with frozen gate lines, SAT-flagged marked'
  - path: findings/assets/roman-1043-brightflux-saturation-recovery/fig3_epochs.webp
    label: 'Per-epoch (per-date) residuals for headline flux-loss outliers'
  - path: findings/assets/roman-1043-brightflux-saturation-recovery/fig4_stamps.webp
    label: 'L2 cal stamps with DQ SATURATED overlay for pixel-vetted outliers'
  data_inputs: 'Roman program 1043 public L2/L4 products (STScI public bucket, anonymous HTTPS), filters F062/F158/F213; Gaia DR4 gaiadr4.gaia_source via TAP (GEA endpoint, tiling and canary in 02_gaia.py log in the bundle); Skydex local index (match.py --program 1043 and 10 arcsec cones). Compact F062/F158 catalogues reused read-only from the sibling program-1043 processing cache when present, otherwise downloaded by 01_download.py.'
summary_rows:
- label: bright stars searched
  value: 451
  dim: 'Gaia DR4 G<13 in RA 293.60-295.05, Dec 45.80-46.82; 241 matched to >=1 Roman detection in F062/F158/F213, 210 with no Roman detection'
- label: gated outliers
  value: 391
  dim: 'star-filter rows passing the frozen outlier gate (366 flux-loss, 25 flux-excess); full bright table in the bundle'
- label: by filter (bright categories)
  value: 'F062: RECOVERED 35, FLUX-LOSS-OUTLIER 138, FLUX-EXCESS-OUTLIER 1, INTERMEDIATE 9, INSUFFICIENT-EPOCHS 34, COLOUR-EXTRAPOLATED 11; F158: RECOVERED 20, FLUX-LOSS-OUTLIER 138, FLUX-EXCESS-OUTLIER 0, INTERMEDIATE 2, INSUFFICIENT-EPOCHS 37, COLOUR-EXTRAPOLATED 26; F213: RECOVERED 61, FLUX-LOSS-OUTLIER 90, FLUX-EXCESS-OUTLIER 24, INTERMEDIATE 37, INSUFFICIENT-EPOCHS 16, COLOUR-EXTRAPOLATED 12'
  dim: 'frozen categories per RULES.md'
- label: control scatter (fit)
  value: 'F062 sigma=0.028 mag, n_fit=908, widened=False; F158 sigma=0.032 mag, n_fit=1139, widened=False; F213 sigma=0.038 mag, n_fit=2216, widened=False'
  dim: 'per-filter robust sigma of unsaturated-control residuals; gate = max(0.20 mag, 5 sigma) with aper02 confirmation for flux-loss'
- label: epoch outliers
  value: 323
  dim: 'bright star-filter-dates with residual >=0.20 mag while the star-filter median is recovered (<0.10 mag)'
known_check:
  date: '2026-12-14'
  sources:
  - 'Skydex index (local build): match.py --program 1043 and 10 arcsec cones per bright star (skydex_checks.csv in tables.txt)'
  - 'Gaia DR4 phot_variable_flag per bright star (vari flag column in bright_measurements.csv)'
  result: 'Every subject is a catalogued Gaia DR4 source by construction; no new-object claim is made. Skydex cone outcomes are per star in the bundle.'
reported_to: not yet
---

# Roman saturated-flux recovery for bright Gaia DR4 stars in program 1043 (F062/F158/F213)

Measurement only. No new object is claimed: the subjects of this entry are
catalogued Gaia DR4 stars with G < 13 that fall in the program-1043
pointings. The question is instrumental: when Roman's per-exposure L4
catalogue measures a bright star, how much flux is missing (saturation),
per filter (F062, F158, F213 as on disk) and per epoch (UTC date)?

**Method in brief** (full frozen rules, dated 2026-12-13 before any
bright-star flux was inspected, in the staged RULES.md). Gaia DR4 sources
are PM-propagated to 2026.80 and matched to the nearest Roman detection
within 2.5 arcsec per exposure-filter, with **no** sharpness/flag cuts at
measurement stage (those would hide saturation). Per filter, a quadratic
in BP-RP predicting (Roman psf mag - G) is fitted robustly on unsaturated
controls (16<=G<18 controls with zero SATURATED-bit fraction, sharpness in
[0.3,1.3], not extended; pre-declared widening to 15<=G<18 if n<100).
Residual = measured - predicted; positive means flux missing. Frozen
categories: RECOVERED (|resid| <= 0.10 mag), FLUX-LOSS-OUTLIER
(resid >= max(0.20 mag, 5 sigma_filter) and aper02 resid >= 0.15 mag),
FLUX-EXCESS-OUTLIER (resid <= -gate), INTERMEDIATE, plus
INSUFFICIENT-EPOCHS, COLOUR-EXTRAPOLATED and NO-ROMAN-DETECTION rows that
are listed, never silently dropped. A flag-fraction label (catalogue image_flags bit-1 fraction >= 0.5)
is reported verbatim, not as a synonym for loss: sibling code disagrees
on that bit's catalogue identification (SATURATED vs JUMP_DET conventions),
and it is set in most detections of G<17 stars here, so no physical claim
rests on it. Physical saturation is tested at pixel level from the L2 DQ
array (bit 1 = SATURATED there) for the capped outliers.

## Gated outlier table (headline)

| Gaia_DR4_id | filt | G | BP_RP | resid_psf_mag | resid_aper02_mag | sat_frac | n_dates | category |
|---|---|---|---|---|---|---|---|---|
| 2128197393717509504 | F062 | 7.98 | 1.75 | 10.069 | 9.494 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128120943299682176 | F062 | 12.61 | 0.43 | 9.78 | 9.333 | 0.18 | 15 | FLUX-LOSS-OUTLIER |
| 2128174819369945856 | F062 | 12.89 | 0.45 | 9.688 | 9.087 | 0.21 | 9 | FLUX-LOSS-OUTLIER |
| 2128151042430552576 | F062 | 12.86 | 0.48 | 9.657 | 9.397 | 0.34 | 17 | FLUX-LOSS-OUTLIER |
| 2128120015589155840 | F062 | 9.29 | 1.9 | 9.608 | 8.945 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128145716671044352 | F062 | 11.11 | 1.13 | 9.504 | 8.739 | 0.78 | 6 | FLUX-LOSS-OUTLIER |
| 2128142108898708992 | F062 | 12.83 | 0.54 | 9.485 | 9.111 | 0.17 | 15 | FLUX-LOSS-OUTLIER |
| 2128123863877315072 | F062 | 12.81 | 0.9 | 9.362 | 8.866 | 0.12 | 8 | FLUX-LOSS-OUTLIER |
| 2128166018974220032 | F062 | 9.02 | 0.69 | 9.203 | 8.699 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128119775068504576 | F062 | 11.84 | 0.38 | 9.197 | 8.48 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2080097814452909952 | F062 | 12.64 | 0.77 | 9.147 | 8.874 | 0.32 | 14 | FLUX-LOSS-OUTLIER |
| 2128174505831171712 | F062 | 8.16 | 0.42 | 9.144 | 8.59 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128162106265996544 | F062 | 12.86 | 0.78 | 9.114 | 8.837 | 0.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128135438808651008 | F062 | 12.84 | 0.74 | 8.965 | 9.026 | 0.22 | 9 | FLUX-LOSS-OUTLIER |
| 2128166091996278656 | F062 | 9.0 | 0.38 | 8.915 | 8.433 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128146610024316672 | F062 | 9.43 | 1.79 | 8.905 | 8.318 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128197428077263360 | F062 | 12.8 | 0.71 | 8.886 | 8.593 | 0.29 | 16 | FLUX-LOSS-OUTLIER |
| 2128133067986720896 | F062 | 10.43 | 1.2 | 8.839 | 8.215 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128198969964875264 | F062 | 12.94 | 0.86 | 8.734 | 9.125 | 0.22 | 8 | FLUX-LOSS-OUTLIER |
| 2128171653972898816 | F062 | 12.48 | 1.0 | 8.572 | 8.232 | 0.54 | 14 | FLUX-LOSS-OUTLIER |
| 2128121905372322432 | F062 | 9.88 | 1.64 | 8.459 | 7.865 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128172070590231680 | F062 | 12.86 | 0.68 | 8.448 | 8.918 | 0.36 | 17 | FLUX-LOSS-OUTLIER |
| 2128120359184082944 | F062 | 10.81 | 0.52 | 8.334 | 7.649 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128121080738613888 | F062 | 11.06 | 1.15 | 8.283 | 7.62 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128123863877315072 | F158 | 12.81 | 0.9 | 8.221 | 7.999 | 0.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128171967511009280 | F062 | 9.68 | 2.12 | 8.145 | 7.556 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128174303973259136 | F062 | 10.7 | 1.49 | 8.043 | 7.821 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128151484806459520 | F062 | 9.84 | 1.18 | 7.955 | 7.564 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128141593502618496 | F062 | 10.62 | 0.44 | 7.881 | 7.44 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128126990613327744 | F062 | 10.31 | 0.92 | 7.879 | 7.276 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128107199403993216 | F062 | 10.87 | 1.41 | 7.829 | 7.222 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128116339094582272 | F062 | 10.28 | 2.11 | 7.827 | 7.302 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128177563847880960 | F062 | 10.95 | 1.19 | 7.823 | 7.04 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128198969964875264 | F158 | 12.94 | 0.86 | 7.806 | 7.88 | 0.29 | 8 | FLUX-LOSS-OUTLIER |
| 2128114758546519936 | F158 | 12.52 | 0.68 | 7.692 | 7.828 | 0.17 | 5 | FLUX-LOSS-OUTLIER |
| 2128138947802823424 | F062 | 12.65 | 1.52 | 7.686 | 9.495 | 0.29 | 16 | FLUX-LOSS-OUTLIER |
| 2128121802293106048 | F062 | 10.99 | 1.13 | 7.647 | 7.053 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128141696581841536 | F158 | 12.12 | 0.54 | 7.636 | 7.799 | 0.29 | 13 | FLUX-LOSS-OUTLIER |
| 2128169386228577152 | F062 | 10.54 | 0.69 | 7.631 | 7.47 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128177327630794112 | F062 | 11.01 | 0.4 | 7.623 | 6.849 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128166018974220032 | F158 | 9.02 | 0.69 | 7.533 | 7.165 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128139703717089920 | F158 | 12.43 | 0.65 | 7.522 | 7.45 | 0.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128174505831171712 | F158 | 8.16 | 0.42 | 7.514 | 7.236 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2080097814452909952 | F158 | 12.64 | 0.77 | 7.504 | 7.823 | 0.36 | 15 | FLUX-LOSS-OUTLIER |
| 2128114758546516480 | F062 | 9.57 | 1.88 | 7.466 | 7.028 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128197428077263360 | F158 | 12.8 | 0.71 | 7.452 | 7.375 | 0.46 | 15 | FLUX-LOSS-OUTLIER |
| 2128139153963797632 | F062 | 10.55 | 0.71 | 7.392 | 7.007 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128165198642533888 | F158 | 12.9 | 0.72 | 7.345 | 7.688 | 0.48 | 10 | FLUX-LOSS-OUTLIER |
| 2128157910077522304 | F158 | 12.25 | 0.57 | 7.334 | 7.186 | 0.27 | 8 | FLUX-LOSS-OUTLIER |
| 2128151484806459520 | F158 | 9.84 | 1.18 | 7.321 | 7.036 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128171722692373760 | F158 | 10.1 | 1.42 | 7.279 | 6.952 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128198321431012224 | F158 | 12.91 | 0.77 | 7.276 | 7.348 | 0.2 | 8 | FLUX-LOSS-OUTLIER |
| 2128138088809362048 | F062 | 10.81 | 0.77 | 7.254 | 6.934 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128177563847880960 | F158 | 10.95 | 1.19 | 7.214 | 6.895 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128140975027346816 | F158 | 11.07 | 1.11 | 7.179 | 6.994 | 0.72 | 13 | FLUX-LOSS-OUTLIER |
| 2128137573413245568 | F062 | 10.84 | 0.4 | 7.147 | 7.655 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128141318624681088 | F158 | 10.53 | 1.47 | 7.129 | 7.007 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128174097814836736 | F062 | 11.14 | 1.18 | 7.113 | 6.617 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128166091996278656 | F158 | 9.0 | 0.38 | 7.094 | 7.069 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128177499429500672 | F158 | 12.96 | 0.76 | 7.089 | 7.004 | 0.26 | 11 | FLUX-LOSS-OUTLIER |
| 2128141318624681088 | F062 | 10.53 | 1.47 | 7.088 | 7.204 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128174303973259136 | F158 | 10.7 | 1.49 | 7.073 | 6.961 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128172860864235392 | F158 | 12.11 | 0.63 | 7.072 | 7.382 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128104618123369600 | F062 | 10.95 | 0.53 | 7.003 | 6.72 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128169390533598976 | F062 | 11.31 | 0.8 | 7.002 | 6.932 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2080089499396114560 | F158 | 10.27 | 1.58 | 6.991 | 6.631 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128174097814836736 | F158 | 11.14 | 1.18 | 6.935 | 6.778 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128197393717509504 | F213 | 7.98 | 1.75 | 6.92 | 6.959 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128120015589155840 | F213 | 9.29 | 1.9 | 6.919 | 6.711 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128177873085526400 | F158 | 11.86 | 1.51 | 6.896 | 6.73 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128171722692373760 | F062 | 10.1 | 1.42 | 6.878 | 9.042 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128121802293106048 | F158 | 10.99 | 1.13 | 6.863 | 6.773 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128139153963797632 | F158 | 10.55 | 0.71 | 6.861 | 6.693 | 0.97 | 11 | FLUX-LOSS-OUTLIER |
| 2128144651519171968 | F213 | 11.57 | 0.4 | 6.854 | 6.933 | 0.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128102801357490048 | F158 | 12.56 | 0.68 | 6.804 | 7.808 | 0.31 | 8 | FLUX-LOSS-OUTLIER |
| 2128137466033219712 | F158 | 11.83 | 1.29 | 6.794 | 6.645 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128199661460864896 | F158 | 12.27 | 1.33 | 6.793 | 6.638 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080090667627201408 | F062 | 10.19 | 0.37 | 6.772 | 6.502 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128141627862366720 | F158 | 11.01 | 1.11 | 6.731 | 6.819 | 0.95 | 10 | FLUX-LOSS-OUTLIER |
| 2128121493055456512 | F062 | 11.34 | 0.43 | 6.718 | 6.637 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128126990613327744 | F158 | 10.31 | 0.92 | 6.702 | 6.999 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128199661460867840 | F158 | 11.74 | 1.12 | 6.675 | 6.487 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128107199403993216 | F158 | 10.87 | 1.41 | 6.661 | 6.862 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128108745594158080 | F062 | 11.41 | 0.43 | 6.656 | 7.151 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2128149290078439552 | F213 | 11.44 | 0.33 | 6.656 | 6.981 | 0.09 | 17 | FLUX-LOSS-OUTLIER |
| 2128198321431012224 | F213 | 12.91 | 0.77 | 6.638 | 6.551 | 0.33 | 8 | FLUX-LOSS-OUTLIER |
| 2128171967511009280 | F213 | 9.68 | 2.12 | 6.616 | 6.699 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2080091079944085632 | F062 | 12.76 | 0.69 | 6.613 | 9.043 | 0.33 | 13 | FLUX-LOSS-OUTLIER |
| 2128139703717089920 | F213 | 12.43 | 0.65 | 6.596 | 6.817 | 0.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128143311489560192 | F158 | 11.68 | 1.08 | 6.593 | 6.403 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128133067986720896 | F158 | 10.43 | 1.2 | 6.585 | 6.971 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128121905372322432 | F213 | 9.88 | 1.64 | 6.574 | 6.695 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128120943299682176 | F158 | 12.61 | 0.43 | 6.564 | 7.584 | 0.45 | 17 | FLUX-LOSS-OUTLIER |
| 2128146610024316672 | F213 | 9.43 | 1.79 | 6.563 | 6.591 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128120359184082944 | F158 | 10.81 | 0.52 | 6.542 | 6.473 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128138947802823424 | F158 | 12.65 | 1.52 | 6.534 | 6.381 | 0.82 | 8 | FLUX-LOSS-OUTLIER |
| 2128138088809362048 | F158 | 10.81 | 0.77 | 6.486 | 6.653 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128140975027346816 | F062 | 11.07 | 1.11 | 6.485 | 6.151 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128116236015337088 | F158 | 12.15 | 1.3 | 6.462 | 6.314 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128172860864235392 | F213 | 12.11 | 0.63 | 6.451 | 6.639 | 0.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128116339094582272 | F213 | 10.28 | 2.11 | 6.448 | 6.321 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128114758546519936 | F213 | 12.52 | 0.68 | 6.435 | 7.232 | 0.17 | 5 | FLUX-LOSS-OUTLIER |
| 2128121080738613888 | F158 | 11.06 | 1.15 | 6.411 | 5.992 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128126509578874624 | F158 | 10.26 | 1.09 | 6.388 | 6.303 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2128132243353007232 | F062 | 11.28 | 0.58 | 6.384 | 7.275 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2128177327630794112 | F158 | 11.01 | 0.4 | 6.343 | 6.526 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128169386228577152 | F158 | 10.54 | 0.69 | 6.342 | 6.322 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128177873085526400 | F062 | 11.86 | 1.51 | 6.338 | 6.29 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128138776004160512 | F158 | 12.15 | 1.34 | 6.333 | 6.359 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128141593502618496 | F158 | 10.62 | 0.44 | 6.317 | 6.057 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128114758546516480 | F213 | 9.57 | 1.88 | 6.31 | 6.125 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128169390533598976 | F158 | 11.31 | 0.8 | 6.23 | 6.239 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128200481793358592 | F158 | 12.2 | 1.55 | 6.227 | 5.908 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128151484806459520 | F213 | 9.84 | 1.18 | 6.168 | 6.269 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128133067986720896 | F213 | 10.43 | 1.2 | 6.131 | 6.351 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128136229082643072 | F158 | 12.44 | 1.45 | 6.118 | 6.036 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128141318624681088 | F213 | 10.53 | 1.47 | 6.088 | 5.901 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128165709736577536 | F158 | 12.68 | 1.08 | 6.055 | 7.201 | 0.86 | 5 | FLUX-LOSS-OUTLIER |
| 2128104618123369600 | F158 | 10.95 | 0.53 | 5.999 | 6.75 | 0.97 | 8 | FLUX-LOSS-OUTLIER |
| 2128137573413245568 | F158 | 10.84 | 0.4 | 5.996 | 5.532 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128143311489560192 | F062 | 11.68 | 1.08 | 5.991 | 5.84 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128199661460867840 | F062 | 11.74 | 1.12 | 5.949 | 5.692 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128166018974220032 | F213 | 9.02 | 0.69 | 5.906 | 6.191 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128145716671044352 | F158 | 11.11 | 1.13 | 5.849 | 5.756 | 0.8 | 12 | FLUX-LOSS-OUTLIER |
| 2128171722692373760 | F213 | 10.1 | 1.42 | 5.823 | 5.921 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128126509578874624 | F213 | 10.26 | 1.09 | 5.816 | 5.96 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2128174505831171712 | F213 | 8.16 | 0.42 | 5.777 | 6.01 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2080089499396114560 | F213 | 10.27 | 1.58 | 5.723 | 5.717 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2080090667627201408 | F158 | 10.19 | 0.37 | 5.685 | 5.969 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128174303973259136 | F213 | 10.7 | 1.49 | 5.682 | 5.974 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128145716671044352 | F213 | 11.11 | 1.13 | 5.595 | 5.323 | 0.85 | 16 | FLUX-LOSS-OUTLIER |
| 2128132243353007232 | F158 | 11.28 | 0.58 | 5.576 | 5.535 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128126990613327744 | F213 | 10.31 | 0.92 | 5.569 | 5.939 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2080098536007525120 | F158 | 10.7 | 1.16 | 5.564 | 5.523 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128120221745121920 | F062 | 11.47 | 0.36 | 5.541 | 8.314 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128141627862366720 | F213 | 11.01 | 1.11 | 5.528 | 5.527 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128121802293106048 | F213 | 10.99 | 1.13 | 5.516 | 6.062 | 0.99 | 17 | FLUX-LOSS-OUTLIER |
| 2128177563847880960 | F213 | 10.95 | 1.19 | 5.512 | 5.488 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2080095782926208256 | F213 | 11.45 | 2.0 | 5.509 | 5.415 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128121080738613888 | F213 | 11.06 | 1.15 | 5.505 | 5.346 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128140975027346816 | F213 | 11.07 | 1.11 | 5.502 | 5.408 | 0.96 | 16 | FLUX-LOSS-OUTLIER |
| 2128157742579607296 | F158 | 11.37 | 1.51 | 5.438 | 5.55 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128157742579607296 | F213 | 11.37 | 1.51 | 5.417 | 5.638 | 0.96 | 8 | FLUX-LOSS-OUTLIER |
| 2128147022341188352 | F213 | 10.92 | 1.12 | 5.376 | 5.437 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128166091996278656 | F213 | 9.0 | 0.38 | 5.309 | 5.62 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128174097814836736 | F213 | 11.14 | 1.18 | 5.299 | 5.72 | 0.97 | 17 | FLUX-LOSS-OUTLIER |
| 2128152416820070400 | F062 | 12.75 | 0.76 | 5.236 | 7.946 | 0.36 | 13 | FLUX-LOSS-OUTLIER |
| 2128174024794840576 | F158 | 12.07 | 1.27 | 5.211 | 5.487 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128138088809362048 | F213 | 10.81 | 0.77 | 5.192 | 5.279 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2080098536007525120 | F213 | 10.7 | 1.16 | 5.173 | 5.239 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128177873085526400 | F213 | 11.86 | 1.51 | 5.139 | 5.302 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2080090186590849024 | F062 | 12.94 | 0.77 | 5.038 | 7.929 | 0.49 | 13 | FLUX-LOSS-OUTLIER |
| 2128147022341188352 | F158 | 10.92 | 1.12 | 5.025 | 7.661 | 0.95 | 11 | FLUX-LOSS-OUTLIER |
| 2128138157528853632 | F213 | 12.44 | 1.99 | 5.014 | 4.769 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128145510512609920 | F062 | 12.99 | 0.51 | 4.877 | 9.288 | 0.47 | 13 | FLUX-LOSS-OUTLIER |
| 2128200481793358592 | F213 | 12.2 | 1.55 | 4.823 | 4.939 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128177701286835200 | F158 | 12.53 | 1.32 | 4.735 | 5.734 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2128199691519378688 | F213 | 12.17 | 2.43 | 4.722 | 5.305 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128175777141493888 | F158 | 12.25 | 1.14 | 4.691 | 5.628 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128198561949166592 | F062 | 12.69 | 0.45 | 4.69 | 8.781 | 0.56 | 4 | FLUX-LOSS-OUTLIER |
| 2128171653972898816 | F158 | 12.48 | 1.0 | 4.555 | 5.931 | 0.51 | 14 | FLUX-LOSS-OUTLIER |
| 2128126509578874624 | F062 | 10.26 | 1.09 | 4.481 | 8.935 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128140528350743552 | F062 | 12.87 | 1.23 | 4.301 | 8.96 | 0.46 | 14 | FLUX-LOSS-OUTLIER |
| 2080091079944085632 | F158 | 12.76 | 0.69 | 4.284 | 4.874 | 0.5 | 13 | FLUX-LOSS-OUTLIER |
| 2080089499396114560 | F062 | 10.27 | 1.58 | 4.203 | 8.139 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128137466033219712 | F213 | 11.83 | 1.29 | 4.133 | 4.903 | 0.95 | 17 | FLUX-LOSS-OUTLIER |
| 2128134171799075456 | F158 | 11.77 | 1.39 | 4.045 | 7.109 | 0.88 | 5 | FLUX-LOSS-OUTLIER |
| 2128141627862366720 | F062 | 11.01 | 1.11 | 3.994 | 7.369 | 0.95 | 6 | FLUX-LOSS-OUTLIER |
| 2128199661460867840 | F213 | 11.74 | 1.12 | 3.892 | 4.791 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128139153963797632 | F213 | 10.55 | 0.71 | 3.828 | 4.658 | 0.98 | 14 | FLUX-LOSS-OUTLIER |
| 2128107199403993216 | F213 | 10.87 | 1.41 | 3.823 | 5.916 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128134171799075456 | F213 | 11.77 | 1.39 | 3.779 | 4.884 | 0.94 | 17 | FLUX-LOSS-OUTLIER |
| 2128198321431012224 | F062 | 12.91 | 0.77 | 3.725 | 4.457 | 0.94 | 8 | FLUX-LOSS-OUTLIER |
| 2128120943299682176 | F213 | 12.61 | 0.43 | 3.684 | 6.555 | 0.47 | 17 | FLUX-LOSS-OUTLIER |
| 2080088395582464128 | F062 | 11.19 | 0.48 | 3.64 | 6.218 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2128121213876982016 | F062 | 11.82 | 0.41 | 3.6 | 8.522 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128133450244555392 | F062 | 11.17 | 1.13 | 3.591 | 8.088 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2080062389562355712 | F062 | 11.18 | 1.23 | 3.533 | 5.977 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2080062389562355712 | F213 | 11.18 | 1.23 | 3.517 | 5.271 | 0.93 | 6 | FLUX-LOSS-OUTLIER |
| 2128149290078439552 | F062 | 11.44 | 0.33 | 3.502 | 6.115 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2128135855426313856 | F062 | 12.8 | 0.59 | 3.38 | 8.791 | 0.46 | 14 | FLUX-LOSS-OUTLIER |
| 2128122008451552768 | F158 | 12.75 | 1.35 | 3.353 | 6.944 | 0.98 | 17 | FLUX-LOSS-OUTLIER |
| 2128171653972898816 | F213 | 12.48 | 1.0 | 3.352 | 4.732 | 0.59 | 14 | FLUX-LOSS-OUTLIER |
| 2128140528350743552 | F158 | 12.87 | 1.23 | 3.332 | 5.477 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2080095782926208256 | F062 | 11.45 | 2.0 | 3.311 | 6.498 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128198110971418752 | F158 | 11.76 | 0.71 | 3.257 | 5.596 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128157742579607296 | F062 | 11.37 | 1.51 | 3.207 | 5.342 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2128513945687235968 | F158 | 11.19 | 1.15 | 3.194 | 8.701 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128513945687235968 | F213 | 11.19 | 1.15 | 3.182 | 4.85 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2080090942505160832 | F062 | 11.8 | 1.34 | 3.161 | 7.191 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2080088223783772416 | F213 | 12.35 | 1.84 | 3.138 | 4.69 | 0.89 | 13 | FLUX-LOSS-OUTLIER |
| 2128125749362441344 | F158 | 12.38 | 0.96 | 3.129 | 5.849 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128152416820070400 | F158 | 12.75 | 0.76 | 3.115 | 5.689 | 0.67 | 13 | FLUX-LOSS-OUTLIER |
| 2128121493055456512 | F158 | 11.34 | 0.43 | 3.026 | 6.081 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128108294615372544 | F158 | 12.21 | 0.84 | 3.003 | 6.437 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128133450244555392 | F213 | 11.17 | 1.13 | 3.002 | 5.445 | 0.93 | 9 | FLUX-LOSS-OUTLIER |
| 2128154409685007488 | F158 | 12.84 | 0.67 | 2.995 | 5.392 | 0.6 | 10 | FLUX-LOSS-OUTLIER |
| 2128132621310122880 | F062 | 11.44 | 0.46 | 2.955 | 10.723 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128141593502619264 | F158 | 11.86 | 0.51 | 2.918 | 4.831 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128136229082643072 | F213 | 12.44 | 1.45 | 2.789 | 4.897 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2080090667627201408 | F213 | 10.19 | 0.37 | 2.74 | 4.545 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128142413835532928 | F158 | 11.87 | 0.69 | 2.735 | 5.204 | 0.96 | 13 | FLUX-LOSS-OUTLIER |
| 2080090942505160832 | F213 | 11.8 | 1.34 | 2.721 | 4.733 | 0.92 | 16 | FLUX-LOSS-OUTLIER |
| 2128113246718154368 | F158 | 12.89 | 1.4 | 2.713 | 6.895 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128152416820070400 | F213 | 12.75 | 0.76 | 2.683 | 4.116 | 0.58 | 13 | FLUX-LOSS-OUTLIER |
| 2128169386228577152 | F213 | 10.54 | 0.69 | 2.664 | 4.801 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128116236015337088 | F213 | 12.15 | 1.3 | 2.597 | 4.851 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128132621310122880 | F158 | 11.44 | 0.46 | 2.574 | 8.813 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2080091011220721792 | F213 | 10.9 | 0.84 | 2.572 | 3.574 | 0.98 | 13 | FLUX-LOSS-OUTLIER |
| 2128132763049713664 | F158 | 12.87 | 1.32 | 2.522 | 5.106 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128131968475099648 | F213 | 12.9 | 1.72 | 2.471 | 2.996 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128162209345193472 | F213 | 11.07 | 1.02 | 2.467 | 5.796 | 0.89 | 4 | FLUX-LOSS-OUTLIER |
| 2128171211597328256 | F213 | 12.98 | 1.72 | 2.418 | 4.557 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128132247653622912 | F213 | 12.94 | 1.72 | 2.391 | 3.433 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128142418131506176 | F158 | 12.4 | 0.68 | 2.274 | 4.621 | 0.96 | 13 | FLUX-LOSS-OUTLIER |
| 2128138776004160512 | F213 | 12.15 | 1.34 | 2.24 | 3.981 | 0.98 | 10 | FLUX-LOSS-OUTLIER |
| 2128198110971418752 | F062 | 11.76 | 0.71 | 2.209 | 9.523 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128174024794840576 | F213 | 12.07 | 1.27 | 2.178 | 5.414 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128141593502618496 | F213 | 10.62 | 0.44 | 2.15 | 4.845 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128143311489560192 | F213 | 11.68 | 1.08 | 2.147 | 4.761 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2128140352251239808 | F158 | 12.56 | 0.7 | 2.145 | 7.84 | 0.57 | 13 | FLUX-LOSS-OUTLIER |
| 2128142413835532928 | F062 | 11.87 | 0.69 | 2.121 | 5.733 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128120359184082944 | F213 | 10.81 | 0.52 | 2.093 | 3.901 | 0.99 | 17 | FLUX-LOSS-OUTLIER |
| 2128158051817817600 | F158 | 11.89 | 0.71 | 2.083 | 41.313 | 0.86 | 5 | FLUX-LOSS-OUTLIER |
| 2128177701286835200 | F213 | 12.53 | 1.32 | 2.068 | 4.209 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128138947802823424 | F213 | 12.65 | 1.52 | 2.064 | 4.768 | 0.86 | 17 | FLUX-LOSS-OUTLIER |
| 2128114067050212352 | F158 | 12.69 | 1.04 | 2.017 | 41.04 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128199661460864896 | F213 | 12.27 | 1.33 | 1.997 | 4.581 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080098536007525120 | F062 | 10.7 | 1.16 | 1.988 | 6.266 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128135438808651008 | F158 | 12.84 | 0.74 | 1.961 | 7.863 | 0.55 | 13 | FLUX-LOSS-OUTLIER |
| 2128172070590231680 | F158 | 12.86 | 0.68 | 1.94 | 4.21 | 1.0 | 15 | FLUX-LOSS-OUTLIER |
| 2080091079944085632 | F213 | 12.76 | 0.69 | 1.932 | 2.639 | 0.57 | 13 | FLUX-LOSS-OUTLIER |
| 2128104618123369600 | F213 | 10.95 | 0.53 | 1.921 | 6.841 | 0.71 | 8 | FLUX-LOSS-OUTLIER |
| 2128121213876982016 | F158 | 11.82 | 0.41 | 1.893 | 26.423 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128144651519171968 | F158 | 11.57 | 0.4 | 1.879 | 12.783 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128120221745121920 | F158 | 11.47 | 0.36 | 1.84 | 41.159 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128147773954724736 | F158 | 12.41 | 0.8 | 1.807 | 8.405 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128103248034099840 | F158 | 12.34 | 0.89 | 1.777 | 41.162 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128175777141493888 | F213 | 12.25 | 1.14 | 1.767 | 3.852 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128169390533598976 | F213 | 11.31 | 0.8 | 1.756 | 5.234 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2080086299638422784 | F158 | 12.86 | 1.31 | 1.746 | 41.283 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128108706931869440 | F158 | 11.62 | 0.43 | 1.727 | 41.122 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128121286897010432 | F158 | 12.98 | 1.06 | 1.709 | 7.008 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128116236015337088 | F062 | 12.15 | 1.3 | 1.706 | 7.287 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2080090186590849024 | F158 | 12.94 | 0.77 | 1.683 | 7.381 | 0.54 | 13 | FLUX-LOSS-OUTLIER |
| 2080090083511715072 | F213 | 12.09 | 1.34 | 1.672 | 5.522 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128120634061986560 | F158 | 12.03 | 0.4 | 1.648 | 8.615 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128140146092810368 | F158 | 11.89 | 0.36 | 1.625 | 28.097 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128141593502619264 | F213 | 11.86 | 0.51 | 1.611 | 2.603 | 0.92 | 10 | FLUX-LOSS-OUTLIER |
| 2128134893353563904 | F158 | 11.64 | 0.36 | 1.594 | 12.215 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128142418131506176 | F062 | 12.4 | 0.68 | 1.593 | 4.923 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2080086166501496064 | F158 | 12.81 | 1.14 | 1.575 | 8.02 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128153447612322176 | F158 | 12.58 | 0.75 | 1.569 | 7.289 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128177327630794112 | F213 | 11.01 | 0.4 | 1.561 | 4.141 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128108883031497856 | F158 | 12.27 | 0.48 | 1.558 | 8.674 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128141417403122944 | F158 | 12.17 | 0.48 | 1.555 | 7.279 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128108917391248640 | F158 | 12.18 | 0.53 | 1.523 | 7.039 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128132552590648320 | F158 | 11.95 | 0.39 | 1.501 | 7.904 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128151660905893504 | F158 | 12.88 | 0.8 | 1.496 | 6.381 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128118881715293440 | F158 | 12.54 | 0.47 | 1.476 | 6.848 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128121974091822208 | F158 | 12.44 | 0.78 | 1.464 | 5.602 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080089666892781440 | F158 | 11.75 | 0.47 | 1.426 | 41.059 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128199627103781376 | F158 | 12.82 | 0.57 | 1.426 | 7.295 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128134549756169856 | F158 | 12.04 | 0.36 | 1.419 | 7.604 | 0.78 | 14 | FLUX-LOSS-OUTLIER |
| 2128123348481283584 | F158 | 12.85 | 0.82 | 1.419 | 6.674 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128108779954517888 | F158 | 12.7 | 0.7 | 1.418 | 6.742 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128120565342516736 | F158 | 12.11 | 0.39 | 1.415 | 6.443 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128146743162576896 | F158 | 12.56 | 0.77 | 1.386 | 6.093 | 0.92 | 16 | FLUX-LOSS-OUTLIER |
| 2080092832290843520 | F158 | 12.23 | 0.55 | 1.37 | 3.873 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128132758749075456 | F158 | 11.93 | 0.35 | 1.352 | 8.283 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128109089189939200 | F158 | 11.96 | 0.36 | 1.339 | 6.563 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128131251221231360 | F158 | 12.26 | 0.49 | 1.296 | 6.998 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128141593502619264 | F062 | 11.86 | 0.51 | 1.292 | 5.589 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128132930547764992 | F158 | 12.08 | 0.34 | 1.272 | 6.738 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128132316373102208 | F158 | 12.36 | 0.4 | 1.271 | 6.362 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128144823317868288 | F158 | 12.2 | 0.46 | 1.255 | 6.34 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2080098840942920704 | F158 | 12.69 | 0.78 | 1.252 | 7.933 | 0.78 | 7 | FLUX-LOSS-OUTLIER |
| 2128162106265996544 | F158 | 12.86 | 0.78 | 1.248 | 7.029 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128129498874247296 | F158 | 12.92 | 0.67 | 1.242 | 7.127 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128130529666798336 | F158 | 12.51 | 0.67 | 1.237 | 5.162 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128133003570600960 | F158 | 12.42 | 0.67 | 1.23 | 6.575 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128135855426313856 | F158 | 12.8 | 0.59 | 1.229 | 7.185 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128153477671286784 | F158 | 12.47 | 0.39 | 1.188 | 8.617 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128122008451552768 | F213 | 12.75 | 1.35 | 1.188 | 4.963 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128108706931869440 | F062 | 11.62 | 0.43 | 1.173 | 7.575 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128162312427797632 | F158 | 12.97 | 0.96 | 1.168 | 4.982 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128145819752999680 | F158 | 12.65 | 0.78 | 1.165 | 9.572 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128147121119697024 | F158 | 12.49 | 0.77 | 1.155 | 9.133 | 0.89 | 15 | FLUX-LOSS-OUTLIER |
| 2128128360702575616 | F158 | 12.07 | 0.46 | 1.129 | 5.513 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128140146092810368 | F062 | 11.89 | 0.36 | 1.11 | 8.211 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128157910077522304 | F062 | 12.25 | 0.57 | 1.105 | 7.551 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128141662222092544 | F213 | 12.61 | 1.34 | 1.103 | 4.133 | 0.98 | 17 | FLUX-LOSS-OUTLIER |
| 2128174024794840576 | F062 | 12.07 | 1.27 | 1.094 | 7.837 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128142413835532928 | F213 | 11.87 | 0.69 | 1.09 | 2.077 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128131178201123584 | F158 | 12.57 | 0.58 | 1.085 | 9.106 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128138260608070144 | F158 | 12.62 | 0.5 | 1.084 | 7.263 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2080086166501496064 | F062 | 12.81 | 1.14 | 1.062 | 9.143 | 0.58 | 13 | FLUX-LOSS-OUTLIER |
| 2128172650403721344 | F158 | 12.93 | 0.8 | 1.055 | 5.813 | 0.91 | 17 | FLUX-LOSS-OUTLIER |
| 2080088125006477952 | F062 | 12.33 | 1.29 | 1.039 | 8.165 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2080084448514931584 | F158 | 12.91 | 0.92 | 1.027 | 4.688 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128154409685007488 | F062 | 12.84 | 0.67 | 1.014 | 8.274 | 0.54 | 10 | FLUX-LOSS-OUTLIER |
| 2128158670293091712 | F062 | 12.62 | 0.67 | 0.986 | 6.62 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128174819369945856 | F158 | 12.89 | 0.45 | 0.944 | 5.91 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128149771120202240 | F062 | 12.57 | 1.38 | 0.929 | 6.547 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128132763049713664 | F213 | 12.87 | 1.32 | 0.929 | 2.823 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128134030059387648 | F213 | 12.37 | 1.29 | 0.925 | 5.433 | 0.97 | 17 | FLUX-LOSS-OUTLIER |
| 2128199627103781376 | F062 | 12.82 | 0.57 | 0.902 | 5.883 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128126956253587840 | F062 | 12.47 | 0.97 | 0.837 | 5.732 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128162312427797632 | F062 | 12.97 | 0.96 | 0.812 | 6.498 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128108294615372544 | F062 | 12.21 | 0.84 | 0.812 | 6.251 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128135095211273344 | F213 | 12.12 | 1.3 | 0.783 | 5.214 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128109089189939200 | F062 | 11.96 | 0.36 | 0.769 | 8.982 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128142108898708992 | F158 | 12.83 | 0.54 | 0.764 | 6.167 | 0.76 | 17 | FLUX-LOSS-OUTLIER |
| 2128132930547764992 | F062 | 12.08 | 0.34 | 0.738 | 7.453 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080064073189542784 | F062 | 12.68 | 1.3 | 0.713 | 7.735 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080089666892781440 | F062 | 11.75 | 0.47 | 0.681 | 8.094 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2080062630080516864 | F062 | 12.86 | 0.67 | 0.676 | 8.309 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128148774690498688 | F158 | 12.82 | 0.56 | 0.615 | 4.588 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128101182155387520 | F062 | 11.94 | 1.21 | 0.612 | 9.675 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128132213293950720 | F062 | 12.26 | 1.07 | 0.61 | 7.643 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128141417403122944 | F062 | 12.17 | 0.48 | 0.599 | 7.665 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128113246718154368 | F213 | 12.89 | 1.4 | 0.588 | 6.393 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128146644384064512 | F062 | 12.83 | 0.47 | 0.565 | 9.802 | 1.0 | 17 | FLUX-LOSS-OUTLIER |
| 2128153653770761472 | F062 | 12.91 | 1.34 | 0.563 | 7.946 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128142418131506176 | F213 | 12.4 | 0.68 | 0.551 | 1.537 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128108913090657536 | F062 | 12.52 | 0.43 | 0.516 | 7.424 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128107543004110848 | F062 | 12.65 | 1.13 | 0.506 | 7.272 | 1.0 | 4 | FLUX-LOSS-OUTLIER |
| 2128132556891272320 | F062 | 12.67 | 0.45 | 0.494 | 7.462 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128147121119697024 | F062 | 12.49 | 0.77 | 0.491 | 9.066 | 0.85 | 14 | FLUX-LOSS-OUTLIER |
| 2080092832290843520 | F213 | 12.23 | 0.55 | 0.488 | 2.098 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128108883031497856 | F062 | 12.27 | 0.48 | 0.482 | 9.347 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128122008451552768 | F062 | 12.75 | 1.35 | 0.473 | 5.977 | 0.86 | 16 | FLUX-LOSS-OUTLIER |
| 2128132385092596352 | F062 | 12.35 | 0.44 | 0.47 | 7.125 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128146472585333888 | F062 | 12.93 | 1.45 | 0.47 | 8.015 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2080088223783772416 | F062 | 12.35 | 1.84 | 0.465 | 8.835 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128171211597328256 | F062 | 12.98 | 1.72 | 0.461 | 10.276 | 1.0 | 5 | FLUX-LOSS-OUTLIER |
| 2128134171799075456 | F062 | 11.77 | 1.39 | 0.433 | 7.088 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128149771120202240 | F213 | 12.57 | 1.38 | 0.432 | 5.243 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128133003570600960 | F062 | 12.42 | 0.67 | 0.425 | 11.562 | 0.92 | 10 | FLUX-LOSS-OUTLIER |
| 2080086299638422784 | F062 | 12.86 | 1.31 | 0.42 | 7.516 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2080092797931095808 | F062 | 12.44 | 1.38 | 0.415 | 9.556 | 1.0 | 12 | FLUX-LOSS-OUTLIER |
| 2128134103082238592 | F062 | 12.88 | 0.54 | 0.403 | 7.558 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128151660905893504 | F062 | 12.88 | 0.8 | 0.357 | 7.957 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128137573413245568 | F213 | 10.84 | 0.4 | 0.345 | 4.154 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128121286897010432 | F062 | 12.98 | 1.06 | 0.33 | 7.44 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2080098123690631552 | F062 | 12.7 | 1.49 | 0.314 | 8.359 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128153447612322176 | F062 | 12.58 | 0.75 | 0.311 | 8.215 | 1.0 | 11 | FLUX-LOSS-OUTLIER |
| 2128132552590648320 | F062 | 11.95 | 0.39 | 0.306 | 7.389 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080090083511715072 | F062 | 12.09 | 1.34 | 0.302 | 8.542 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128128360702575616 | F062 | 12.07 | 0.46 | 0.299 | 8.716 | 1.0 | 7 | FLUX-LOSS-OUTLIER |
| 2128125577563746304 | F213 | 11.8 | 0.9 | 0.295 | 8.65 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128141181185747072 | F062 | 12.94 | 0.69 | 0.277 | 9.067 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128103248034099840 | F062 | 12.34 | 0.89 | 0.258 | 11.386 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128135095211273344 | F062 | 12.12 | 1.3 | 0.252 | 7.537 | 1.0 | 9 | FLUX-LOSS-OUTLIER |
| 2128108676873071488 | F062 | 12.12 | 0.37 | 0.24 | 7.71 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128134103082238592 | F158 | 12.88 | 0.54 | 0.237 | 3.444 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128132900488689664 | F062 | 12.7 | 1.13 | 0.235 | 8.56 | 1.0 | 10 | FLUX-LOSS-OUTLIER |
| 2128132556891274752 | F062 | 12.82 | 0.6 | 0.228 | 7.262 | 1.0 | 14 | FLUX-LOSS-OUTLIER |
| 2128177499429500672 | F062 | 12.96 | 0.76 | 0.227 | 6.739 | 1.0 | 3 | FLUX-LOSS-OUTLIER |
| 2080092729211597568 | F062 | 12.95 | 1.39 | 0.226 | 7.832 | 1.0 | 16 | FLUX-LOSS-OUTLIER |
| 2128132591251003008 | F062 | 12.67 | 0.52 | 0.216 | 8.042 | 0.93 | 17 | FLUX-LOSS-OUTLIER |
| 2128107474281894784 | F062 | 12.84 | 0.6 | 0.209 | 9.595 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2080086166501496064 | F213 | 12.81 | 1.14 | 0.208 | 6.558 | 0.56 | 13 | FLUX-LOSS-OUTLIER |
| 2128149049565656320 | F062 | 12.99 | 0.74 | 0.206 | 7.988 | 1.0 | 13 | FLUX-LOSS-OUTLIER |
| 2128146541304841088 | F062 | 11.46 | 0.49 | 0.206 | 7.163 | 1.0 | 6 | FLUX-LOSS-OUTLIER |
| 2128102801357490048 | F062 | 12.56 | 0.68 | 0.203 | 7.897 | 1.0 | 8 | FLUX-LOSS-OUTLIER |
| 2128174819369945856 | F213 | 12.89 | 0.45 | -0.201 | -0.171 | 1.0 | 13 | FLUX-EXCESS-OUTLIER |
| 2128108706931869440 | F213 | 11.62 | 0.43 | -0.209 | 4.805 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128128360702575616 | F213 | 12.07 | 0.46 | -0.212 | 3.357 | 1.0 | 7 | FLUX-EXCESS-OUTLIER |
| 2128118881715293440 | F213 | 12.54 | 0.47 | -0.212 | 2.644 | 1.0 | 5 | FLUX-EXCESS-OUTLIER |
| 2128108745594158080 | F213 | 11.41 | 0.43 | -0.219 | 5.683 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128132621310123904 | F213 | 12.41 | 0.48 | -0.223 | 2.781 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128120634061986560 | F213 | 12.03 | 0.4 | -0.228 | 3.866 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128119775068504576 | F213 | 11.84 | 0.38 | -0.233 | 3.822 | 1.0 | 12 | FLUX-EXCESS-OUTLIER |
| 2128121213876982016 | F213 | 11.82 | 0.41 | -0.235 | 3.692 | 1.0 | 13 | FLUX-EXCESS-OUTLIER |
| 2128132621310122880 | F213 | 11.44 | 0.46 | -0.235 | 4.826 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128120221745121920 | F213 | 11.47 | 0.36 | -0.241 | 4.337 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128120565342516736 | F213 | 12.11 | 0.39 | -0.244 | 3.075 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128121493055456512 | F213 | 11.34 | 0.43 | -0.245 | 5.742 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128109089189939200 | F213 | 11.96 | 0.36 | -0.247 | 3.374 | 1.0 | 14 | FLUX-EXCESS-OUTLIER |
| 2128108676873071488 | F213 | 12.12 | 0.37 | -0.253 | 2.614 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128144479720487424 | F213 | 11.04 | 0.4 | -0.261 | 8.104 | 1.0 | 10 | FLUX-EXCESS-OUTLIER |
| 2128153477671286784 | F213 | 12.47 | 0.39 | -0.265 | 2.262 | 1.0 | 13 | FLUX-EXCESS-OUTLIER |
| 2128132552590648320 | F213 | 11.95 | 0.39 | -0.272 | 3.333 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128132316373102208 | F213 | 12.36 | 0.4 | -0.274 | 2.441 | 1.0 | 17 | FLUX-EXCESS-OUTLIER |
| 2128134893353563904 | F213 | 11.64 | 0.36 | -0.282 | 5.262 | 1.0 | 10 | FLUX-EXCESS-OUTLIER |
| 2128134549756169856 | F213 | 12.04 | 0.36 | -0.294 | 3.389 | 0.82 | 14 | FLUX-EXCESS-OUTLIER |
| 2128132758749075456 | F213 | 11.93 | 0.35 | -0.301 | 3.12 | 1.0 | 10 | FLUX-EXCESS-OUTLIER |
| 2128132930547764992 | F213 | 12.08 | 0.34 | -0.301 | 3.171 | 1.0 | 13 | FLUX-EXCESS-OUTLIER |
| 2128140146092810368 | F213 | 11.89 | 0.36 | -0.325 | 3.926 | 1.0 | 13 | FLUX-EXCESS-OUTLIER |
| 2128148774690498688 | F062 | 12.82 | 0.56 | -1.088 | 7.665 | 1.0 | 5 | FLUX-EXCESS-OUTLIER |

## Measured

- Bright sample: 451 Gaia DR4 stars with G<13 in the box; 241 matched to at least one Roman detection in F062/F158/F213; 210 with no Roman detection (inside the box but outside a detector footprint, in a gap, or absent from the catalogues — listed in the bundle, no residual assigned).
- Per-filter bright categories — F062: RECOVERED 35, FLUX-LOSS-OUTLIER 138, FLUX-EXCESS-OUTLIER 1, INTERMEDIATE 9, INSUFFICIENT-EPOCHS 34, COLOUR-EXTRAPOLATED 11; F158: RECOVERED 20, FLUX-LOSS-OUTLIER 138, FLUX-EXCESS-OUTLIER 0, INTERMEDIATE 2, INSUFFICIENT-EPOCHS 37, COLOUR-EXTRAPOLATED 26; F213: RECOVERED 61, FLUX-LOSS-OUTLIER 90, FLUX-EXCESS-OUTLIER 24, INTERMEDIATE 37, INSUFFICIENT-EPOCHS 16, COLOUR-EXTRAPOLATED 12.
- Control fits: F062 sigma=0.028 mag, n_fit=908, widened=False; F158 sigma=0.032 mag, n_fit=1139, widened=False; F213 sigma=0.038 mag, n_fit=2216, widened=False.
- Controls (identical gate applied to non-bright stars) and the G-binned onset curve are in the bundle (controls_summary.txt), including the false-outlier rate for the fit sample itself, for near-bright 13<=G<15 controls, and for 15<=G<16 controls that never entered the fit.
- Planted test (bundle, planted_summary.txt): synthetic flux losses of 0.00/0.15/0.30/0.60 mag injected into fit-sample median mags are recovered by the identical gate at the rates stated there; a single-date +0.40 mag planting tests the per-epoch outlier rule.

```
== f062: n_fit=908 sigma=0.0279
  planted delta=0.00 mag: FLUX-LOSS frac=0.000 RECOVERED=0.999 INTERMEDIATE=0.001 n=908
  planted delta=0.15 mag: FLUX-LOSS frac=0.026 RECOVERED=0.061 INTERMEDIATE=0.913 n=908
  planted delta=0.30 mag: FLUX-LOSS frac=0.999 RECOVERED=0.000 INTERMEDIATE=0.001 n=908
  planted delta=0.60 mag: FLUX-LOSS frac=1.000 RECOVERED=0.000 INTERMEDIATE=0.000 n=908
  C3 BP-RP scramble: sigma_scr=0.0321 FLUX-LOSS frac=0.010
  C4 split-half refit: n_train=454 n_eval=454 med_eval=+0.0034 sigma_eval=0.0286 FLUX-LOSS frac=0.000 RECOVERED frac=0.998
== f158: n_fit=1139 sigma=0.0320
  planted delta=0.00 mag: FLUX-LOSS frac=0.003 RECOVERED=0.987 INTERMEDIATE=0.009 n=1139
  planted delta=0.15 mag: FLUX-LOSS frac=0.063 RECOVERED=0.076 INTERMEDIATE=0.860 n=1139
  planted delta=0.30 mag: FLUX-LOSS frac=0.990 RECOVERED=0.002 INTERMEDIATE=0.008 n=1139
  planted delta=0.60 mag: FLUX-LOSS frac=1.000 RECOVERED=0.000 INTERMEDIATE=0.000 n=1139
  C3 BP-RP scramble: sigma_scr=0.1792 FLUX-LOSS frac=0.001
  C4 split-half refit: n_train=570 n_eval=569 med_eval=+0.0023 sigma_eval=0.0328 FLUX-LOSS frac=0.005 RECOVERED frac=0.981
== f213: n_fit=2216 sigma=0.0381
  planted delta=0.00 mag: FLUX-LOSS frac=0.000 RECOVERED=0.982 INTERMEDIATE=0.014 n=2216
  planted delta=0.15 mag: FLUX-LOSS frac=0.097 RECOVERED=0.111 INTERMEDIATE=0.790 n=2216
  planted delta=0.30 mag: FLUX-LOSS frac=0.985 RECOVERED=0.002 INTERMEDIATE=0.013 n=2216
  planted delta=0.60 mag: FLUX-LOSS frac=1.000 RECOVERED=0.000 INTERMEDIATE=0.000 n=2216
  C3 BP-RP scramble: sigma_scr=0.2418 FLUX-LOSS frac=0.000
  C4 split-half refit: n_train=1108 n_eval=1108 med_eval=-0.0003 sigma_eval=0.0377 FLUX-LOSS frac=0.000 RECOVERED frac=0.977
epoch planting (f062, +0.40 mag on one date): hosts=200 EPOCH-OUTLIER fires=199 (0.995); overall FLUX-LOSS (should be ~0)=0
```

- Pixel vet: capped at 6 flux-loss star-filters (all F062, the largest residuals, +9.5 to +10.1 mag). By the frozen rule (>=1 DQ SATURATED pixel in the 3x3 core at the catalogue position): 4 PASS-SATURATED-CORE, 2 FAIL-NO-SATURATED-CORE. I inspected every stamp (fig4): the two FAIL stamps each show a large saturated core offset from the catalogue centre, which is why the frozen 3x3-at-centre rule misses them; the verdict is unchanged (the gate was frozen), and the offset is reported here because the stamps show it plainly. Verdicts and DQ counts are in the bundle (pixel_vet.csv).
- Centroid displacement: flux-loss outliers have median catalogue-Gaia separations of 0.34-0.49 arcsec (per filter) versus 0.015-0.032 arcsec for RECOVERED bright stars, and the largest residuals (up to +10.1 mag in F062, +8.2 in F158, +6.9 in F213) have measured psf magnitudes as faint as AB 19-23. In other words, for the worst cases the L4 PSF fit has not merely lost a few tenths of a magnitude on a saturated profile: its centroid is displaced by ~1-2 arcsec and the fitted flux can be orders of magnitude below the star. Measured median magnitudes of loss outliers are AB 14.8 (F062), 15.3 (F158) and 15.0 (F213), against predicted magnitudes near the Gaia G values themselves for these stars.
- Epoch bimodality (fig3): some headline outliers are near zero residual on early dates and jump to +7 to +10 mag on later dates, on the same detector, tracking the centroid offset (e.g. one G=12.61 F062 star: median sep 0.03-0.12 arcsec and mag ~12.8-13.3 before 2026-10-18; sep ~1.75 arcsec and mag ~22.7 after). The cause (pointing/roll/subpixel dependence of the saturated-profile fit) was not determined here; the per-date table in the bundle (epoch_table) carries the date, detector and separation for every bright measurement so this can be followed up.

## Per-epoch behaviour

Per-date residuals for every bright star-filter are in the bundle
(epoch_table). 323 star-filter-dates pass the frozen epoch-outlier
rule (date residual >= 0.20 mag while the star-filter overall median is
recovered); those rows are listed in the bundle (epoch_outliers.csv) and
fig3 shows the per-date series for the headline outliers. A star whose
overall category is RECOVERED but which has epoch outliers is exactly the
case the median alone would hide, which is why the epoch table is part of
the deliverable.

## Inferred

Where the gated flux-loss outliers sit in G, the per-filter onset curve
(fig1, bundle C2 table) states the predicted/measured magnitude at which
the L4 catalogue flux begins to fall short in each filter, and the planted
test states how completely the gate would catch a loss of a given size.
The F213 panel needs its own caveat: its bright-star residuals scatter in
both directions (90 flux-loss and 24 flux-excess outliers, median near
zero, no monotonic onset in the G-binned table), and residual correlates
with BP-RP (r ~ 0.5) there, so for F213 the Gaia-colour prediction is
itself part of the scatter for very red bright stars; the F213 outlier
rows are tabled as gated measurements, not read as a clean saturation
onset the way the F062/F158 median shifts (+0.90 and +2.53 mag for the
bright sample) can be. A FLUX-LOSS-OUTLIER with a saturated L2 core (fig4) is a measured
instrumental loss, not an astrophysical dimming; a flux-loss row whose
Gaia variability flag is set (bundle) carries the additional caveat that
the Gaia-mean brightness and the Roman-epoch brightness can differ
legitimately, and its epoch scatter should be read before any saturation
interpretation is attached.

## Confidence and limits

Confidence rests on the unsaturated controls in the same data (same
filters, same exposures), the identical gate applied to those controls,
the split-half refit and BP-RP scramble (bundle), and the planted-loss
recovery rates. Limits, stated plainly:

- kepbrightflux's object list (program 1087 tile) is not on this host;
  dedup against that entry is by program + observable + the Skydex
  position index only. A star in the 1043/1087 footprint overlap could
  appear in both entries.
- Gaia BP-RP for the brightest stars can be unreliable or absent;
  such rows are COLOUR-EXTRAPOLATED and carry no residual.
- Gaia G is a baseline mean; variable bright stars can show genuine
  epoch-to-epoch residuals (vari flag + epoch MAD reported per row).
- No spectroscopy; SIMBAD per-star checks were not run (every subject is
  already a catalogued Gaia DR4 source; the Skydex cone is the dedup
  check) — recorded as not checked.
- Pixel vet is capped at 6 star-filters and is confirmatory only; it
  moves no row into or out of the outlier table.
- progress-muse.md and PLAN_BACKGROUND.md are not present on this host
  (checked 2026-12-13); dedup is by program/observable plus the Skydex
  index, as recorded in RULES.md.

## Reproduce

Code and frozen rules are staged under findings/code/roman-1043-brightflux-saturation-recovery/ (run_all.sh
lists the commands in order). Inputs: program 1043 L2/L4 public products
from the STScI bucket (anonymous HTTPS; F062/F158 compact catalogues are
reused read-only from the sibling program-1043 cache when present,
otherwise downloaded), Gaia DR4 via TAP (GEA endpoint; canary, tiling and
per-tile row counts in the query log in the bundle), and the Skydex local
index. Python 3.12 with numpy, pandas, scipy, matplotlib, Pillow, asdf
and pyarrow. Raw catalogues and cal images are downloaded one at a time
and deleted after the compact tables/stamps are extracted; the staged
tables.txt carries the resulting measurements.

## Corrections

None yet.
