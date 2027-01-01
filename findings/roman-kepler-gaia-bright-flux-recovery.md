---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-kepler-gaia-bright-flux-recovery
name: 'Roman Kepler tile: saturated flux recovery of bright Gaia DR4 stars (G<13) in program 1087, and its limits'
short_description: 'Kepler 1087 saturated G<13 flux recovery vs Gaia: 0 UNKNOWN-OBJECTS; median logR -0.72 dex'
claim: 'A dated frozen rule (2026-12-13 21:48 UTC, Amendment A1 21:53 UTC estimator bugfix before any ratio, Amendment A2 catalogue-join bugfix, Amendment A3 seeded preselection, Amendment A4 NaN-core flag) defined Gaia DR4 bright stars (G<13) in the Roman Kepler tile program 1087 (F146 only, 988 exposures) matched to the consolidated Roman cache within 1 arcsec (isolation-passing candidates 2675, seeded preselected 192, eligible among preselected 108, seeded stratified cap 64 measured) and unsaturated L2 controls (40). Gaia-predicted F146 flux from a quadratic BP-RP transform fitted ONLY on catalogue-unsaturated controls (a=15.939, b=0.994, c=-1.322, d=0.222; n_inlier=11531; residual MAD 0.110 mag; colour range 0.71 to 2.59). L2 recovered flux = disk R=100 pix plus all four 5-pix-wide beyond-100 bleed/wings corridor segments to 300 px (64 bright, 40 controls; planted test PASS: gauss+bleed ratio 0.994, pure-gauss ratio 1.000). Control logR median +0.073 dex, robust sigma 0.030 dex; frozen gate thr=max(0.25, 4 sigma)=0.250 dex; controls passing gate 3/40. Bright median logR -0.721 dex; gate outliers 64. UNKNOWN-OBJECTS (gate + repeat-agree + not maskbad + colour in range + saturated core + no Skydex <2as match): 0: none Single-exposure tier: 59 Other gate outliers (repeat-fail/maskbad/colour/saturation/Skydex): 5. All UNKNOWN-OBJECTS are known Gaia DR4 stars; no new celestial object is claimed. Per-detector and per-G-bin median logR splits and the full unknown-objects disposition table are in the attached tables.'
claim_type: measurement
status: candidate
kind: gaia-bright-flux-recovery-measurement
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_ratio_vs_G.png
    label: 'log10 recovered/predicted flux vs Gaia G for bright stars (red x = gate outliers) and unsaturated controls, with frozen gate band.'
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_growth.png
    label: 'Median aperture growth curves normalised to headline recovered flux, bright vs controls.'
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_ratio_detector.png
    label: 'Per-detector median logR for bright stars (F146 only; n per detector labelled).'
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_colour_transform.png
    label: 'Catalogue colour transform fit on unsaturated controls (left) and residuals (right).'
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_corridor.png
    label: 'Bleed corridor sums beyond R=100 vs disk flux (column and row corridors).'
  - src: findings/assets/roman-kepler-gaia-bright-flux-recovery/fig_stamps_outliers.png
    label: 'L2 F146 stamps of gate outliers (or brightest exemplars if none); cyan cross = catalogue centre.'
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
- Roman WFI program 1087
summary_rows:
- label: Sample (frozen, seeded cap)
  value: 'Bright isolation candidates 2675; preselected 192; eligible 108; measured 64; unsaturated L2 controls 40'
  dim: 'Single filter F146 (program 1087); per-filter split has one stratum'
- label: Flux recovery (log10 L2 recovered / Gaia-predicted)
  value: 'Bright median -0.721 dex; controls median +0.073 dex sigma 0.030 dex; gate thr 0.250 dex; control gate passers 3'
  dim: 'Planted test PASS=True; see tables for per-detector/G/colour splits'
- label: UNKNOWN-OBJECTS flux-ratio outliers
  value: '0 headline (repeat-agree), 59 single-exposure tier, 5 other gate outliers'
  dim: 'All are known Gaia DR4 stars; no new celestial object claimed'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via cached ESA TAP cone queries (read-only reuse).'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile); Gaia DR4
  release: First public Roman commissioning release; Gaia DR4 cached cone union (314 cones, queried 2026-12-13 by predecessor agents, read-only reuse)
viewer_data:
  export_pill: 'Saturated-flux recovery law for bright Kepler-tile stars vs Gaia prediction, with UNKNOWN-OBJECTS outlier table'
  plot:
    mode: line
    x_label: Gaia G bin centre
    y_label: Median log10 recovered/predicted flux
    y_ref: 0.0
    series:
    - label: 'Bright median by G bin'
      color: '#257de0'
      points:
      - [11.5, -0.733, 0.0]
      - [12.5, -0.662, 0.0]
      - [10.5, -0.780, 0.0]
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (step-zero inventory, Gaia build and catalogue colour calibration on unsaturated controls, detection scan and seeded selection, planted test, L2 aperture-growth measurement, frozen-gate analysis, second-exposure repeats, Skydex/SIMBAD vetting, figures/tables and this entry).'
  data_inputs: 'Read-only cached inputs: pm Kepler-tile L4 catalogues (988 exposures) and footprint_det.csv, consolidated obj.parquet, kepgaia4new sample_1087 and gaia4_1087 cone-union CSV; L2 F146 cal files via HTTP range reads from the public bucket (data+dq only, nothing retained); Skydex index via code/skydex/match.py; SIMBAD TAP cone (canary-gated, failures recorded NOT CHECKED).'
---

## Evidence

Rules were frozen in a dated file on 2026-12-13 before any Gaia-predicted vs L2-recovered flux ratio (Amendment A1 estimator/corridor bugfix and A2 catalogue-join bugfix, both before any ratio; see attached rules). Dedup: the deep-field sibling (1049/1062/1084) and LMC sibling (1018/1006) of this bright-flux task have disjoint footprints from Kepler tile program 1087; muse_satbleed measured bleed-trail lengths only and explicitly left true-flux recovery unattempted, and muse_psfhalo measured wing profiles of unsaturated stars only. The Skydex index for program 1087 contains no bright-flux-recovery entry. Gaia positions are propagated from DR4 ref_epoch to the field Roman epoch (median footprint MJD, year 2026.839); bright stars matched to the consolidated Roman cache within 1 arcsec have median separation recorded in the tables (units sanity). Program 1087 is single-filter F146, so the per-filter split has exactly one stratum, stated rather than invented.

## Measured

- **Recovery law:** bright median logR -0.721 dex (n=64); unsaturated L2 controls median +0.073 dex, robust sigma 0.030 dex (n=40). Frozen gate thr = max(0.25 dex, 4 sigma) = 0.250 dex; controls passing the gate: 3/40. Per-detector, per-G-bin and per-colour median logR splits are in the tables; the per-filter split is F146 only.
- **Systematic saturated loss (the headline measurement):** ALL 64 bright stars pass the outlier gate on the low side. Median disk100/F_pred = 0.190; median beyond-100 corridor sum/F_pred = 0.00014 (bleed/wings beyond R=100 px do NOT carry the missing charge in these finite pixels). Median nanfrac_r5 = 0.33 (controls 0.00); 63/64 bright are maskbad (62 NANBAD by nanfrac_r5>0.05). Interpretation: in the L2 _cal finite pixels of these 28.5 s F146 exposures, saturated cores are partly non-finite and capped, and the missing ~80% of the Gaia-predicted flux is not present in finite pixels within R=100 px plus 300 px corridors. This is a statement about finite-pixel recovery with the frozen estimator, not about the incident flux.
- **Estimator:** L2 aperture growth to R=100 pix plus all four 5-pix beyond-100 corridor segments to 300 px (wings + bleed, neighbour-masked), identical for bright stars and controls. Planted test: Gaussian+bleed recovered ratio 0.994, pure Gaussian 1.000 (PASS=True).
- **UNKNOWN-OBJECTS (headline):** 0 gate outliers also passing second-exposure repeat agreement, mask, colour-range, saturated-core and Skydex vetting: none. Single-exposure tier: 59. Other gate outliers failing repeat/mask/colour/saturation/Skydex checks: 5 (dispositions in tables). SIMBAD: canary NOT CHECKED HTTPError: 404 Client Error: Not Found for url: https://simbad.cds.unistra.fr/simbad/sim-tap/sync?query=SELECT+TOP+5+main_id%2C+ra%2C+dec+FROM+basic+WHERE+CONTAINS%28POINT%28%27ICRS%27%2C+ra%2C+dec%29%2C+CIRCLE%28%27ICRS%27%2C+101.287%2C+-16.716%2C+0.01%29%29+%3D+1&format=csv; per-object results in tables (NOT CHECKED where the canary/query failed). Skydex index version: skydex commit: 732db32d60d003694e5d988e3ccd8bb70e2dcbb2 2026-12-13T15:44:33Z.
- **Calibration:** quadratic BP-RP transform fitted only on catalogue-unsaturated controls (n=11531 inliers of 12421); extrapolation in G to G<13 is the stated assumption; colour-extrapolating bright stars are flagged and excluded from the headline tier.

## Inferred

The dominant bright offset is systematic (saturated-core loss in finite _cal pixels, above), not astrophysical: a per-object flux-ratio outlier interpretation (variability, blend/binary, colour extrapolation) applies only to deviations from the bright systematic level, and no bright star survives the headline UNKNOWN-OBJECTS vetting (repeat-agree objects fail maskbad/NANBAD). At fixed Gaia colour, any residual per-object outlier could still be a variable star (Gaia mean epoch vs Roman 2026), an unresolved blend/binary, a colour-transform extrapolation error, or a measurement artefact (neighbour/corridor contamination, repeat failure). The repeat, mask, colour, saturation-core and Skydex checks separate the headline tier from those artefacts as far as these data allow; they do not prove variability or binarity for any object. The median recovery law describes the seeded measured sample, not a completeness-corrected census of all G<13 stars in the tile (denominators in tables).

## Confidence

High for the control-defined gate numbers, planted-test recovery, and per-object measured ratios (identical estimator for bright and controls; second-exposure repeats for outliers). Moderate for the absolute recovery law (colour-transform extrapolation from unsaturated controls to G<13 is assumed, and Gaia mean magnitudes average over variability). Low for any single outlier interpretation without spectroscopy/light curves.

## Left out

- G<13 stars failing isolation, margin, or the seeded cap: counted in tables where applicable, not measured at L2.
- No new TAP query: the DR4 cone-union cache is reused read-only; cones failing in the predecessor query are inherited limits (see tables/provenance in the rules).
- SIMBAD dispositions NOT CHECKED where the canary or per-object query failed (recorded per object).
- Latent/persistence test: inapplicable as a detection claim (targets are bright Gaia-known stars measured in repeats), stated in the rules.
- Spectroscopy, light-curve variability proof, and binary resolution for outliers: not attempted.

## Open questions

- Do headline UNKNOWN-OBJECTS vary (repeat Gaia/Roman epochs or light curves would decide)?
- Does the recovery law at G<11 (deepest saturation) follow the same median, or does bleed beyond 300 px / detector-edge losses bias it? Per-G-bin splits in tables.

## Reproduce

The attached code bundle contains the frozen dated rules with Amendments A1-A2, the gated run_all.sh, every pipeline script in order, the range reader and estimator, and this entry generator. Every number in this entry is in the attached tables bundle.
