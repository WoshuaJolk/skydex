---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-edfs-wfi-static-defect-pixel-census
name: "Roman EDFS (program 1062): static defective-pixel census by WFI detector (empirical persistence vs DQ HOT/WARM maps)"
batch_count: 114
short_description: "Static-defect census for Roman EDFS program 1062 F158: empirical-static hot/warm pixels vs DQ flags"
claim: 'Measurement, not a candidate list. Empirical static-pixel census in program 1062 (EDFS), the deep field omitted from the published 1049/1084 census (PR1055): 108 Roman L2 detector-exposures, F158 306.75962 s, all 18 WFI detectors, 6 exposures per detector drawn from 2 dates (2026-09-29, 2026-10-11), 4 visits, 4 rolls (115.7-130.2 deg) and 6 distinct pointings, never both members of a co-pointed exposure pair. 16,866 pixels are seed-positive in >=5 of 6 exposures at the same detector pixel (9,178 HOT-tier median sig>=20, 7,688 WARM-tier 10-20), i.e. 0.006% of detector pixels pooled; per-detector rates span 145 (wfi12) to 4,105 (wfi01), median 28.8 per 10^6 pixels vs 12.7 per 10^6 for the published 1049/1084 values (quoted, not re-measured). DQ static HOT/WARM recovery of empirical-static pixels is 92.5% (any of HOT/WARM/DNU static: 95.8%); 99.0% of static DQ HOT/WARM pixels are not empirical-static at the frozen sharp-seed definition. Inverted persistent control 223,650 pixels (cold/low, not hot); RTN-like switching candidates 621; transient-like single-exposure seeds 10,305; analytic random >=5/6 expectation <1e-8 per detector. Planted single-pixel spikes recovered 30/30, PSF-like 3x3 stamps 0/10 (star rejection by design). F062 second-filter subset on 6 detectors recovers 93-97% of the primary static pixels. No sky source is claimed.'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-edfs-wfi-static-defect-pixel-census/per_detector.webp
    label: "Program 1062 empirical HOT/WARM static fractions per detector (pixels per 1e6) with DQ static HOT+WARM (black dots), and DQ-vs-empirical overlap per detector."
  - src: findings/assets/roman-edfs-wfi-static-defect-pixel-census/sig_dist.webp
    label: "Median significance distribution of program 1062 empirical static pixels pooled over detectors; HOT/WARM tier boundary at sig=20."
  figure: findings/assets/roman-edfs-wfi-static-defect-pixel-census/comparison.webp
  figure_caption: "Empirical static >=5/6 rate per detector: 1062 EDFS (this census, F158 306.8 s x6) beside the published 1049+1084 census values (PR1055, F158 294/60 s x6; quoted, not re-measured)."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "Roman WFI program 1062 (EDFS), F158 306.75962 s, exposures r0106201001001005001_0001, r0106201001001005002_0001, r0106201002001005001_0001 (2026-09-29) and r0106202001001005001_0001, r0106202001001005002_0001, r0106202002001005001_0001 (2026-10-11); second-filter F062 r0106201001001001001_0001"
- "EDFS remainder of the published static-defect census roman-wfi-static-defect-pixel-census (PR1055: 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates); its per-detector values are quoted for comparison, never re-measured here"
- "Distinct from PR923 cosmic-rate (transient sharp events), PR920/persistence family (latent-image decay), PR1428 skyflat (large-scale flat-field patterns including 1062 F106/F184 wfi12), PR1084 pixel-noise covariance, and the six-pixel roman-wfi-hot-pixel-false-transients case list"
summary_rows:
- label: "Sample"
  value: "6 F158 exposures x 18 detectors = 108 detector-exposures (+6 F062 second-filter); empirical static 16,866 pixels pooled (9,178 HOT-tier, 7,688 WARM-tier)"
  dim: "Sharp-seed (local max, sigN>=10, neighbour-max ratio <=0.35, sum3 ratio <=1.90) in >=5 of 6 exposures at the same detector pixel; definitions copied unchanged from the PR1055 census"
- label: "Per detector"
  value: "wfi01 4,105; wfi02 431; wfi03 518; wfi04 1,623; wfi05 500; wfi06 1,092; wfi07 1,592; wfi08 451; wfi09 270; wfi10 2,665; wfi11 483; wfi12 145; wfi13 1,123; wfi14 405; wfi15 481; wfi16 467; wfi17 174; wfi18 341"
  dim: "Empirical-static pixels per detector (headline >=5/6); pooled fraction 0.006% of detector pixels"
- label: "Comparison (stated, not re-measured)"
  value: "1062 median 28.8 per 10^6 pixels per detector vs published 1049/1084 median 12.7 per 10^6"
  dim: "Published values quoted from the PR1055 census outputs (work tables of that entry); this census re-measures nothing in 1049/1084"
- label: "DQ recovery / false rate (static HOT/WARM)"
  value: "recovery 92.5%; false 99.0%"
  dim: "Measured overlap with per-detector DQ bit maps static in >=5/6 exposures; DQ HOT/WARM static maps identical across the 42-day E1-E6 span (Jaccard 1.00-1.00 hot, 1.00-1.00 warm)"
- label: "Controls"
  value: "inverted persistent 223,650; RTN-like candidates 621; transient-like 1/6 seeds 10,305; random >=5/6 expectation <1e-8/detector; planted singles 30/30 at sig 12/20/40, PSF stamps 0/10"
  dim: "Early/late date split seed>=2/3: early 23,078 vs late 23,731, overlap 17,773; all 15 pairwise seed overlaps max 5,506 (tables)"
- label: "Second-filter subset (F062, 6 detectors)"
  value: "93-97% of primary static pixels seed-positive"
  dim: "Same exposure time as F158 (306.75962 s), isolating wavelength; detectors wfi01/04/07/10/13/16, one exposure"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1062 (Euclid Deep Field South; L2 calibrated detector images); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: "Roman Space Telescope WFI commissioning data, program 1062 EDFS (L2 _cal.asdf detector images: roman/data SCI, roman/err, roman/dq)"
  release: First public commissioning release (bucket listing of 2026-12-09)
  data_inputs: "Public bucket roman/public/1062: L2 _cal.asdf data/err/dq arrays for the 6 frozen F158 primary exposures x 18 detectors and the F062 second-filter exposure x 6 detectors (114 detector-exposures), read by HTTP range requests, nothing retained on disk; published per-detector values of the 1049/1084 census (PR1055) quoted read-only from that entry's work tables. Frozen rules dated 2026-12-14 in the code bundle."
viewer_data:
  export_pill: "1062 EDFS empirical static 16,866 pixels of 302M detector pixels (0.006%); DQ HOT/WARM recovery 92.5%; median rate 28.8 per 1e6 vs published 1049/1084 12.7 per 1e6"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: empirical static pixels per 1e6 detector pixels
    series: [{"label":"1062 EDFS this census","points":[[1, 245.636], [2, 25.79], [3, 30.996], [4, 97.117], [5, 29.919], [6, 65.343], [7, 95.262], [8, 26.987], [9, 16.156], [10, 159.469], [11, 28.902], [12, 8.677], [13, 67.198], [14, 24.234], [15, 28.782], [16, 27.944], [17, 10.412], [18, 20.405]]},{"label":"published 1049+1084 (PR1055, quoted)","points":[[1, 64.087], [2, 10.891], [3, 10.831], [4, 52.179], [5, 18.131], [6, 16.096], [7, 38.416], [8, 13.224], [9, 7.779], [10, 47.152], [11, 14.481], [12, 2.872], [13, 22.32], [14, 11.968], [15, 10.292], [16, 12.267], [17, 3.291], [18, 5.445]]}]
reproduce:
  command: "sh findings/code/roman-edfs-wfi-static-defect-pixel-census/run_all.sh"
  files:
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/run_all.sh
    label: "Gated pipeline in order (census, analysis, figures, entry build; each detector-exposure launch gated on 1-min load below 27)"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/RULES.md
    label: "Frozen rules dated 2026-12-14 before counting, with the novelty gate, exposure-selection justification and all thresholds"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/01_census.py
    label: "Per-detector-exposure sharp-seed and loose lists, inverted arm, DQ bit counts and static maps by HTTP range reads (114 det-exp)"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/02_analyze.py
    label: "Empirical-static >=5/6 counts per detector, tiers, DQ recovery/false rates, controls, pairwise overlaps, published-value quoting"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/03_figs.py
    label: "Per-detector, significance-distribution and published-comparison figures (WebP)"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/04_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/calio.py
    label: "HTTP range reader for Level-2 _cal.asdf data/err/dq arrays (copied from the PR1055 census code)"
  - path: findings/code/roman-edfs-wfi-static-defect-pixel-census/tables.txt
    label: "Per-detector table, published comparison, second-filter subset, DQ Jaccard, pairwise overlaps, planted proof, census log, summary"
  - path: findings/assets/roman-edfs-wfi-static-defect-pixel-census/per_detector.webp
    label: "Program 1062 per-detector static fractions and DQ overlap"
  - path: findings/assets/roman-edfs-wfi-static-defect-pixel-census/sig_dist.webp
    label: "Median significance distribution of 1062 empirical static pixels"
  - path: findings/assets/roman-edfs-wfi-static-defect-pixel-census/comparison.webp
    label: "1062 vs published 1049/1084 per-detector static rates (quoted comparison)"
---
## Evidence
Frozen rules (attached RULES.md, 2026-12-14, written before counting) copy the published 1049/1084 census definitions (PR1055) unchanged: a DQ-blind sharp-seed pixel (local maximum, sigN>=10 over the 3x3 neighbour median, neighbour-max ratio <=0.35, 3x3 sum ratio <=1.90, the PR923 sharp-event family, with the PR1055 Amendment-A2 non-finite-fill fix inherited) is empirical-static only if seed-positive in >=5 of 6 exposures at the same detector pixel. The 6 primary exposures are one per distinct visit-pointing of program 1062 (F158 306.75962 s; 2026-09-29 x3, 2026-10-11 x3; rolls 115.7/120.3/125.2/130.2 deg), never both members of a co-pointed _0001/_0002 pair, so no sky position repeats at a detector pixel across the sample; PSF-profile rejection is re-proven by the planted stamps. Transient cosmic-ray-like events seed in 1 exposure (transient-like counts in tables) and cannot pass >=5/6 except at the analytic random expectation computed per detector. DQ bits (HOT 2048, WARM 4096, DO_NOT_USE 1) are read afterwards; static-DQ means the bit in >=5/6 exposures; the DQ HOT/WARM static maps are identical across the 42-day E1-E6 span (Jaccard table). Recovery/false rates are the measured overlaps. The headline comparison quotes the published per-detector values of the 1049/1084 census from that entry's work tables; nothing in 1049/1084 is re-measured here.
## Limitations
Six epochs per detector on 2 dates: RTN-like pixels are switching candidates, not proven random-telegraph noise, and date-stability is limited to one early/late split (pairwise overlap table attached). The empirical definition requires a sharp isolated excess (sig>=10, neighbour/sum ratios), so static DQ pixels failing it may be broad, sub-threshold, negative or sky-suppressed; the DQ false rate is definition-relative, not a statement that DQ is wrong. Exposure-time sensitivity: 1062 F158 is 306.76 s (like 1084's 294 s, unlike 1049's 60 s), so rates are closest to the 1084 component of the published comparison. The comparison figure quotes pooled 1084+1049 census values measured under the same seed definition but mixed exposure times. Second-filter subset covers 6 detectors and one F062 exposure. No full-release claim: one program (1062), F158 primary. Figures were generated but not viewed by the analysis agent (text-only); the coordinator views them via scp.
