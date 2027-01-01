---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1087-kepler-crosstalk-coefficient
name: "Roman program 1087 (Kepler tile) L2: saturated-star crosstalk ghost coefficients in F146"
short_description: "Kepler-tile 1087 F146 saturated-star crosstalk coefficients, intra- and inter-detector, with shifted controls"
claim: 'Crosstalk ghost coefficient measurement in program 1087 Kepler tile F146 (2 exposures x 18 detectors, frozen readout geometry): intra-detector pooled coefficients per unit recorded saturated excess are ALT-A 1.37e-07 +/- 3.83e-06, ALT-B -7.66e-06 +/- 4.76e-06, SAME -9.23e-06 +/- 4.91e-06 and MIRR 1.72e-06 +/- 4.62e-06 (sigma_cons); inter-detector pooled coefficients are SAMEPOS -2.05e-07 +/- 6.85e-07, XMIRR -3.25e-06 +/- 1.02e-06, YMIRR -3.64e-06 +/- 8.84e-07 and XYMIRR -2.21e-06 +/- 4.94e-07; per-pair tables cover 992 intra output pairs per family and 306 ordered detector pairs per family, with 22 intra and 5 inter pair-families passing the frozen detection rule. Pooled families passing the frozen detection rule: inter XYMIRR.'
claim_type: measurement
status: candidate
kind: crosstalk-coefficient-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  cutouts:
  - src: findings/assets/roman-1087-kepler-crosstalk-coefficient/pooled_coefficients.webp
    label: "Pooled intra-detector (ALT-A, ALT-B, SAME, MIRR) and inter-detector (SAMEPOS, XMIRR, YMIRR, XYMIRR) crosstalk coefficients per unit recorded saturated excess, with sigma_cons error bars and shifted-control coefficients as grey crosses."
  - src: findings/assets/roman-1087-kepler-crosstalk-coefficient/inter_pair_heatmap.webp
    label: "Inter-detector coefficient significance C/sigma_cons for every ordered detector pair (rows aggressor detector, columns victim detector) in each flip family, clipped at +/-4. The diagonal is not measured."
  - src: findings/assets/roman-1087-kepler-crosstalk-coefficient/planted_recovery.webp
    label: "Planted ghost recovery: recovered versus planted crosstalk coefficient for the ALT-A intra-detector and SAMEPOS inter-detector planted cells, measured through the identical code path as the real data. Linear axes; the smallest cells sit at the origin."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector readout coordinates; no sky field of view"
  figure: findings/assets/roman-1087-kepler-crosstalk-coefficient/pooled_coefficients.webp
  figure_caption: "Pooled crosstalk coefficients in program 1087 F146 (2 exposures x 18 detectors) per unit recorded saturated excess: intra-detector output families and inter-detector flip families, with shifted controls. Per-pair tables are attached."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1087 Kepler tile crosstalk coefficient measurement
summary_rows:
- label: "1087 F146 intra pooled ALT-A / ALT-B coefficients (per recorded saturated excess)"
  value: "1.37e-07 / -7.66e-06"
  dim: "sigma_cons 3.83e-06 / 4.76e-06; SAME -9.23e-06, MIRR 1.72e-06"
- label: "1087 F146 inter pooled SAMEPOS / XMIRR / YMIRR / XYMIRR coefficients"
  value: "-2.05e-07 / -3.25e-06 / -3.64e-06 / -2.21e-06"
  dim: "sigma_cons 6.85e-07 / 1.02e-06 / 8.84e-07 / 4.94e-07"
- label: "Per-pair detections under the frozen rule"
  value: "22 intra output-pair families, 5 inter detector-pair families"
  dim: "of 3968 intra and 1224 inter pair-families; full tables attached"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler-field mega-tile, F146; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1087 F146 crosstalk pooled ALT-A 1.37e-07 +/- 3.83e-06 per recorded saturated excess"
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1087 L2 bucket and confirms the 2 frozen exposures from wcs headers; planted validation, pass A (intra-detector) and pass B (inter-detector) fetch each _cal.asdf by HTTP range reads (remote ASDF and full-download fallbacks, fallback file deleted after parsing), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the aggregate npz tables and csv products, which are not attached because the scripts rebuild them from the public products."
  files:
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/RULES.md
    label: attached file RULES.md
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/xtlib.py
    label: attached file xtlib.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/calio.py
    label: attached file calio.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/00_inventory.py
    label: attached file 00_inventory.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/07_planted.py
    label: attached file 07_planted.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/11_passA_intra.py
    label: attached file 11_passA_intra.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/12_passB_inter.py
    label: attached file 12_passB_inter.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/13_analyze.py
    label: attached file 13_analyze.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/15_figs.py
    label: attached file 15_figs.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/16_make_entry.py
    label: attached file 16_make_entry.py
  - path: findings/code/roman-1087-kepler-crosstalk-coefficient/tables.txt
    label: attached tables bundle (pooled, per-pair, planted, inventory and aggressor tables)
---

## What was measured

This entry measures electrical crosstalk ghost coefficients in Roman program 1087 (Kepler-field mega-tile, F146, 28.46223 s) L2 detector images. It is a detector measurement, not a sky-source claim, and it is distinct from the program 1062 transient vetting in code/transients2 (d1062_xtalk.py, d1062_shape.py), which asked whether two difference-image candidates were ghosts; that work is program 1062 vetting, and no coefficient was measured there. The frozen rules (RULES.md, dated 2026-12-14, written before any victim-position flux was counted) define the sample, the readout geometry, the aggressor and victim gates, the shifted controls, the estimator and the detection rule. Coefficients are quoted per unit recorded saturated excess throughout: a saturated pixel value is clipped at saturation, so the true aggressor flux is unknown and exceeds the recorded excess; a coefficient redefined per unit true flux would therefore be smaller in magnitude than the values quoted here. This limitation is part of every number below.

Scope: 2 of the 988 program 1087 F146 exposures (r0108701001001001001_0001 on 2026-10-09 and r0108702029001001012_0001 on 2026-11-03, the first exposure of each of the two pre-existing 1087 census epochs), all 18 detectors in each, 36 detector-exposures in total. The two dates are different tiles about 3 degrees apart; detector readout coordinates repeat. Aggressor-side scale from the containing chunks: 57715 interior saturated aggressor pixels with positive recorded excess (of 186333 saturated pixels in total), median recorded saturated excess 6.78e+02 and median ERR 3.08e-01 in data units (median over detector-exposures).

## Geometry, gates and estimator (frozen)

Geometry follows the readout description used for program 1062: the 4088x4088 science image is read through 32 outputs of 128 columns, raw column = science column + 4, output c = (x+4)//128, offset o = (x+4)%128, neighbouring outputs expected to read in opposite directions. Intra-detector victim columns in every other output were tested under four frozen families (ALT-A: offset preserved for even output separation and mirrored for odd; ALT-B: the flipped assignment; SAME: offset preserved in all outputs; MIRR: offset mirrored in all outputs), at the aggressor row. Inter-detector victims were tested on the other 17 detectors of the same exposure at the four flip positions (same, x-mirrored 4087-x, y-mirrored, both-mirrored), because detector mounting flips are unknown per pair. Aggressors are DQ SATURATED pixels (bit 2), finite, with recorded excess over their 128x128 block median positive and at least 20 px from the edge, selected with no victim information. Victims must be in bounds, finite, DQ == 0, and have no saturated pixel within Chebyshev distance 3 in the victim detector; victim flux is SCI minus its 128-block median and sigma is ERR, in the same data units. Row-shift controls (intra: aggressor row shifted by +37, -37, +101, -101 px through the same column mapping) and shifted-aggressor controls (inter: aggressor coords shifted by (+37,+101) and (-101,+37) before the family transform) use identical gates. The estimator is weighted least squares through the origin, v = C a, with no outlier rejection. sigma_cons is the maximum of the formal sigma, the RMS of the matched shifted-control coefficients, and (intra) half the flipped-family coefficient. A coefficient is detected only if it exceeds 4 sigma_cons and 4 sigma_formal and is consistent in sign and size in both exposures; otherwise it is a limit at 2 sigma_cons. Per-pair tables (992 intra output pairs per family; 306 ordered detector pairs per family) are attached in compact form in tables.txt and rebuilt in full by the attached scripts.

## Pooled results

Intra-detector pooled coefficients (sigma_cons in parentheses as +/-): ALT-A 1.37e-07 +/- 3.83e-06 (formal 1.63e-07; shifted controls 5.187e-06;1.122e-06;-1.006e-07;1.019e-06; usable pairs 1726749.0 of 1789165.0); ALT-B -7.66e-06 +/- 4.76e-06 (controls -2.520e-06;-8.301e-06;-1.044e-06;-3.802e-06); SAME -9.23e-06 +/- 4.91e-06 (controls -1.777e-06;-8.449e-06;-2.035e-06;-4.206e-06); MIRR 1.72e-06 +/- 4.62e-06 (controls 4.443e-06;1.278e-06;8.883e-07;1.416e-06). Exposure-split values are in tables.txt. Pooled families passing the frozen detection rule: inter XYMIRR.

Inter-detector pooled coefficients over all 306 ordered detector pairs: SAMEPOS -2.05e-07 +/- 6.85e-07 (formal 2.17e-07; shifted controls -3.257e-07;-9.127e-07; usable pairs 956570.0 of 981155.0); XMIRR -3.25e-06 +/- 1.02e-06 (controls -1.167e-06;8.384e-07); YMIRR -3.64e-06 +/- 8.84e-07 (controls -1.229e-06;-2.239e-07); XYMIRR -2.21e-06 +/- 4.94e-07 (controls -3.504e-07;-6.049e-07).

Per-pair detected counts under the frozen rule: 22 of 3968 intra output-pair families and 5 of 1224 inter detector-pair families. Detected intra pairs (first 12): out15->14 ALT-A C=5.85e-05; out17->18 ALT-A C=6.19e-05; out21->20 ALT-A C=1.03e-04; out24->25 ALT-A C=6.71e-05; out26->27 ALT-A C=1.66e-04; out30->29 ALT-A C=7.43e-05; out31->24 ALT-A C=-3.40e-05; out31->30 ALT-A C=1.25e-04; out5->23 ALT-B C=5.21e-05; out7->21 ALT-B C=4.22e-05; out24->10 ALT-B C=7.37e-05; out5->23 MIRR C=5.21e-05. Detected inter pairs (first 12): Da17->Dv1 SAMEPOS C=-1.97e-05; Da1->Dv17 XYMIRR C=7.89e-05; Da3->Dv6 XYMIRR C=-1.85e-05; Da7->Dv4 XYMIRR C=4.85e-05; Da9->Dv6 XYMIRR C=1.56e-04. A per-pair detection at the frozen rule is a measurement for that pair, not a sky source; the full per-pair coefficient and sigma_cons tables are the primary product and are attached. The heatmap figure shows C/sigma_cons for every ordered detector pair and family. Per-pair coefficient distributions (descriptive, from the attached tables): intra ALT-A (median -7.44e-06, fraction negative 0.70, median sigma_cons 1.43e-05, range -7.67e-04 to 2.36e-03), ALT-B (median -6.23e-06, fraction negative 0.67, median sigma_cons 1.47e-05, range -2.30e-03 to 1.04e-03), SAME (median -7.12e-06, fraction negative 0.70, median sigma_cons 1.45e-05, range -2.30e-03 to 1.04e-03), MIRR (median -6.38e-06, fraction negative 0.66, median sigma_cons 1.45e-05, range -7.67e-04 to 2.36e-03); inter SAMEPOS (median -3.96e-06, fraction negative 0.63, median sigma_cons 1.01e-05, range -1.29e-04 to 3.33e-04), XMIRR (median -3.81e-06, fraction negative 0.64, median sigma_cons 1.04e-05, range -1.50e-04 to 2.02e-04), YMIRR (median -4.94e-06, fraction negative 0.69, median sigma_cons 9.66e-06, range -8.55e-05 to 1.50e-04), XYMIRR (median -4.50e-06, fraction negative 0.65, median sigma_cons 9.89e-06, range -8.27e-05 to 1.56e-04). The per-family medians are all displaced negative at the few-times-1e-6 level, which is a common-mode aggressor-correlated offset shared to a large degree with the shifted controls (whose pooled coefficients are listed above); sigma_cons is built from those controls precisely so this systematics floor, not the formal error, sets the detection bar. Against that floor, the ALT-A intra detections are concentrated in adjacent output pairs: 7 of 62 ordered adjacent ALT-A pairs pass the frozen rule (out15->14 C=5.85e-05; out17->18 C=6.19e-05; out21->20 C=1.03e-04; out24->25 C=6.71e-05; out26->27 C=1.66e-04; out30->29 C=7.43e-05; out31->30 C=1.25e-04), all positive, while the remaining ALT-A detection is the non-adjacent pair out31->24 at C=-3.40e-05. Adjacent outputs are the pairs read in opposite directions under the ALT-A assignment, so this subset is the physically expected signal channel; family labels overlap for specific separations (for odd output separation ALT-A and MIRR specify the same victim column, and the MIRR/ALT-B detection lists share those pairs), so family detection counts are not independent. The pooled XYMIRR detection is a small negative coefficient whose per-pair median is likewise negative; it passes the frozen rule as written, but the common negative shift across families means an electronic origin for the pooled inter values is not separated from an aggressor-correlated background systematic beyond the frozen controls, and the per-pair table should be used for any single detector-pair number.

## Planted recovery

Planted ghosts were injected into real wfi01 (intra) and wfi02 (inter victim) frames of the first frozen exposure and measured through the identical measurement functions (240 quiet positions, planted aggressor excess 2000 x median ERR; see planted.csv in tables.txt for every family and control). Qualifying cells: Ctrue 0.00e+00 recovered -3.29e-06 +/- 5.87e-06 (n 7278.0/7440.0); Ctrue 1.00e-04 recovered 9.67e-05 +/- 5.87e-06 (n 7278.0/7440.0); Ctrue 3.00e-04 recovered 2.97e-04 +/- 5.87e-06 (n 7278.0/7440.0); Ctrue 1.00e-03 recovered 9.97e-04 +/- 5.87e-06 (n 7278.0/7440.0); Ctrue 3.00e-03 recovered 3.00e-03 +/- 5.87e-06 (n 7278.0/7440.0); Ctrue 0.00e+00 recovered -5.45e-06 +/- 3.12e-05 (n 238.0/240.0); Ctrue 1.00e-03 recovered 9.95e-04 +/- 3.12e-05 (n 238.0/240.0). The recovery figure plots recovered against planted coefficients. Planted recovery validates the estimator and geometry code paths; it is not folded into any measured coefficient.

## Limitations and what was not done

- Coefficients are per unit recorded saturated excess. Saturated core pixels are clipped at saturation, so the recorded excess understates the true aggressor flux; a coefficient redefined per unit true flux would therefore be smaller in magnitude than the per-recorded-excess values quoted here (v = C_recorded x a_recorded = C_true x a_true, with a_true > a_recorded, so C_recorded = C_true x a_true/a_recorded). The recorded-excess definition is stated with every number.
- Saturated aggressors cluster in star cores. Pixel pairs within one core share victim-region systematics; the exposure-split consistency requirement, the shifted controls, the flipped-family null and the cluster-parity split (tables.txt) are the safeguards, and sigma_formal alone is never quoted as the uncertainty.
- Only 2 of 988 exposures, one filter (F146) and one exposure time (28.46223 s). No full-release coefficient is claimed and no pooling with program 1062 vetting or any other program is made.
- Persistence (latent images in later exposures) is a different mechanism and is not measured here; this entry is within-exposure readout crosstalk only. The latent-image test for single-date sky sources does not apply because no sky source is claimed.
- Not checked: unsaturated bright aggressors, other filters or readout modes, the remaining 986 exposures, and any time dependence within the two dates.

## Attachments

run_all.sh lists every step in order. xtlib.py is the frozen readout geometry, gates and measurement functions shared by the real-data passes and the planted test. calio.py is the HTTP range reader for the public cal files (copied from the transients2 range reader; full-download fallback in xtlib if a range read fails). 00_inventory.py re-lists the public bucket and confirms the two frozen exposures from wcs headers. 07_planted.py is the injection test. 11_passA_intra.py measures intra-detector families and records aggressor lists. 12_passB_inter.py measures inter-detector families. 13_analyze.py builds the pooled and per-pair coefficients, detection classification and tables. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt (this file). tables.txt bundles the pooled summary, aggressor metadata, planted cells, inventory, and the compact per-pair intra and inter coefficient tables; the scripts rebuild the full csv tables.
