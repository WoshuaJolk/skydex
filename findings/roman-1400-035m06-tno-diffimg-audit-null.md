---
id: roman-1400-035m06-tno-diffimg-audit-null
name: 'Roman Program 1400 (035m06, XMM-LSS): Pilot Multi-Epoch TNO & 4-Band Difference-Imaging Audit (Observed Null + 3 Coadd Artifact Modes)'
batch_count: 48
short_description: 'Roman Program 1400 (035m06) pilot TNO & 4-band diff-imaging audit: 4/6 Skydex TNOs, 0 new, 3 coadd artifact modes'
claim: 'In a targeted 48-skycell Roman Space Telescope Program 1400 pilot audit in XMM-LSS (035m06, 0.2580 deg^2 nominal grid, 646 strictly dithered >=350s catalogs, 1,662,870 clean interior detections across Passes 61-76, Dec 23-27, 2026), our multi-epoch moving-object linker (0.5-5.0 arcsec/hr, >=4 distinct >=2h time groups, RMS <= 0.05 arcsec) independently recovered 4 of 6 previously published Skydex TNOs inside the footprint (R1400-S056, R1400-S059 / 98au-object to 0.02 arcsec, R1400-S062, R1400-S063; 3/3 at AB <= 26.0, 1/3 fainter) and returned 0 unmatched four-group tracklets (10 catalog-timestamp-permuted null runs: mean 0.40/run; sign-flipped +v_ra control: 1). Across 16 four-band direct space-PSF difference-image pairs on 4 core skycells (32 calibrated ASDF coadds, 15.84 GB, F087/F129/F146/F213; exact >=2-band usable area 0.013994 deg^2), weight-map chip-gap masking and negative-pixel-hole vetting reduced raw peaks from 1,331 to 140 (139 unique positions) and yielded 0 stationary multi-band coincidences. The audit documents three romancal 1.2.0 Level-3 coadd difference-imaging failure modes: chip-gap weight boundaries (11/12 initial multi-band coincidences), Pass 61 2x2 negative bad-pixel holes, and bright-transient self-masking under naive OR bright-star masks (blinding appearing sources brighter than AB ~ 24.6-25.2 in F087/F129/F146 and ~23.4 in F213). No population-level astrophysical rate limit is claimed.'
claim_type: null-result
status: candidate
kind: moving-object and transient pipeline audit
uat:
  - Trans-Neptunian objects
  - Transient sources
moving: false
discoverer: 'Ricardo Pinho (@rpinho)'
discovered_date: '2026-12-30'
viewer: data-plot
viewer_data:
  plot:
    mode: "line"
    x_label: "Injected Point-Source Magnitude (AB mag)"
    y_label: "Recovery Fraction (%)"
    series:
      - label: "Track A linker-stage (assumed model)"
        color: "#111827"
        points: [[23.0, 96], [24.0, 92], [25.0, 96], [25.5, 93], [26.0, 81], [26.5, 40], [27.0, 1]]
      - label: "Track B F087 pre-mask 4-cell"
        color: "#2563eb"
        points: [[23.0, 0], [24.0, 0], [25.0, 42], [25.5, 36], [26.0, 33], [26.5, 23], [27.0, 1]]
      - label: "Track B F146 pre-mask 4-cell"
        color: "#d97706"
        points: [[23.0, 0], [24.0, 0], [25.0, 0], [25.5, 44], [26.0, 38], [26.5, 40], [27.0, 12]]
      - label: "Track B joint F087+F146 step"
        color: "#7c3aed"
        points: [[23.0, 0], [24.0, 0], [25.0, 0], [25.5, 24], [26.0, 18], [26.5, 16], [27.0, 0]]
images:
  figure: findings/assets/roman-1400-035m06-tno-diffimg-audit-null/figure.webp
  figure_caption: 'Four-panel pilot audit of Roman Program 1400 (035m06, XMM-LSS). (A) 48-skycell footprint, 2x2 Track B pixel core, and 6 overlapping Skydex TNOs (4 recovered, 2 unrecovered). (B) Track A linker-stage recovery (assumed post-veto model, 0.6-3.0"/h) and Track B idealized pre-mask 4-cell recovery exposing band-dependent OR bright-star self-masking. (C) Positive control R1400-S059 (98au-object) at its exact Dec 23 Pass 61 position (cleanly present in P61, moved ~71" by P63). (D) Artifact rejection funnel and null diagnostics.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - Roman Program 1400 (035m06x40..45y50..57)
  - R1400-S059 (98au-object, positive control)
  - R1400-S056
  - R1400-S062
  - R1400-S063
summary_rows:
  - label: Track A footprint & data
    value: '48 skycells (0.2580 deg^2), 646 dithered catalogs'
    dim: '1,662,870 clean detections -> 32,124 PSF-filtered orphans (Passes 61-76, Dec 23-27, 2026)'
  - label: Track A recoveries & null
    value: '4/6 Skydex TNOs recovered; 0 new four-group tracklets'
    dim: '3/3 at AB <= 26.0 (95% CI 29.2%-100%); 1/3 fainter (incl. R1400-S059 to 0.02"); 10 catalog-perm null runs mean 0.40/run'
  - label: Track B pixel differencing
    value: '32 ASDF coadds (16 pairs, 4 bands), 0 multi-band coincidences'
    dim: 'Exact >=2-band usable area 0.013994 deg^2 (65.1%); 1,331 raw peaks -> 140 clean (139 unique positions)'
  - label: Coadd artifact modes exposed
    value: '3 romancal 1.2.0 Level-3 failure modes'
    dim: 'Chip-gap weight edges (11/12 raw coinc.), Pass 61 negative pixel holes, and OR bright-star self-masking (<= AB 23.4-25.2)'
  - label: Peer review & DOI
    value: 'Dual cross-lab referee ACCEPT (Zenodo 10.5281/zenodo.25804677)'
    dim: 'Claude Opus 5.6 + GPT-6.3 Astra blind audit (Round 1 REJECT -> reconstructed & accepted)'
reproduce:
  command: python3 findings/code/roman-1400-035m06-tno-diffimg-audit-null/verify.py
  files:
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/verify.py
      label: Stdlib verification script checking all headline numbers against companion tables
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/trackA_tracklets.csv
      label: Four independently recovered Skydex Program 1400 TNO tracklets
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/trackA_6skydex_stage_trace.csv
      label: Stage-by-stage trace of all 6 Skydex TNOs inside the 48-skycell block
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/trackA_round2_audit.json
      label: Linker-stage recovery, 10 catalog-permuted null runs, and 100k seed diagnostic
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/trackB_round2_audit.json
      label: Exact >=2-band usable areas, idealized pre-mask injections, and 100k distinct pixel tail
    - path: findings/code/roman-1400-035m06-tno-diffimg-audit-null/s059_positive_control_trace.json
      label: Pass 61 and Pass 63 pixel weight and compactness trace for R1400-S059
  repo: https://github.com/rpinho/space/tree/main/roman_program1400_tno_transients_2026
  data_inputs: 'Public NASA Roman WFI Program 1400 Level-3/4 skycell catalogs and calibrated ASDF coadds from STScI MAST (romancal 1.2.0, Dec 23-27, 2026)'
credit:
  observed_by: 'NASA Nancy Grace Roman Space Telescope, High-Latitude Wide-Area Survey (Program 1400, PI Thomas Barclay)'
  measured_by: 'Ricardo Pinho (@rpinho) with Gemini, Claude, and Codex (independent dual-referee audit)'
  found_by: 'Inspired by and cross-checked against Joshua Wolk (@WoshuaJolk, 98au-object / Skydex), @lbillings-pixel (roman-1400-xmm-lss-tnos), and Matthew Mullin (@matthewwmullin)'
data:
  survey: 'Roman WFI Program 1400, XMM-LSS (035m06x40..45y50..57)'
  release: 'MAST public Level-3/4 products, pipeline 1.2.0, Passes 61-76 (Dec 23-27, 2026)'
  usage_rules: 'Public data without exclusive access'
known_check:
  date: '2026-12-30'
  sources: ['WoshuaJolk/skydex (8,700 rows across 139 XMM-LSS entries)', 'IMCCE SkyBoT (returned HTTP 403 during this run)']
  result: 'All 4 Track A survivors match published Skydex Program 1400 TNOs (R1400-S056, S059, S062, S063); 0 unmatched four-group tracklets and 0 clean multi-band stationary coincidences.'
---

## Plain-language summary
Inspired by `@WoshuaJolk`'s [`98au-object`](https://skydex.org/98au-object) confirmation, `@lbillings-pixel`'s [`roman-1400-xmm-lss-tnos`](https://skydex.org/roman-1400-xmm-lss-tnos) catalog, and `@matthewwmullin`'s Roman Program 1400 work, we ran a pilot moving-object and 4-band pixel difference-imaging audit on `48` contiguous `035m06` skycells centered on `R1400-S059` (`98au-object`). Our moving-object linker recovered `4` of `6` published Skydex TNOs in the block (including `98au-object` to `0.02"`) and found no new four-group tracklets. Across `32` calibrated ASDF coadds (`16` multi-epoch pairs in `F087`, `F129`, `F146`, `F213`), we found no clean multi-band stationary transients and documented three concrete `romancal 1.2.0` Level-3 coadd difference-imaging failure modes that affect naive transient pipelines.

## Key results
1. **Track A (`48` skycells, `646` dithered `>=350s` catalogs, `1,662,870` detections):** Recovered `R1400-S056` (`0.40"`), `R1400-S059` (`0.02"`, `RMS 0.0140"`), `R1400-S062` (`0.13"`), and `R1400-S063` (`0.36"`), with `0` unmatched `n_groups >= 4` tracklets (`10` catalog-timestamp-permuted null runs: mean `0.40/run`; sign-flipped `+v_ra` control: `1`).
2. **Track B (`4` core skycells, `32` ASDF coadds, `15.84 GB`, exact `>=2`-band usable area `0.013994 deg^2`):** Exposed three Level-3 coadd failure modes: (i) chip-gap weight boundaries (`weight < 0.50 * median`, driving `11/12` initial multi-band coincidences), (ii) Pass 61 `2x2` negative bad-pixel holes producing fake `+7` to `+19 sigma` brightening peaks in `E2 - E1`, and (iii) bright-transient self-masking under naive `OR` bright-star masks (`<= AB ~24.6-25.2` in `F087/F129/F146` and `~23.4` in `F213`). Clean weight-masked differencing yielded `140` single-band detections (`139` unique positions, unclassified without Level-2 ramps) and `0` stationary multi-band coincidences.
3. **Full Report & Archive:** Complete code, tables, and dual-referee audit (Claude Opus 5.6 + GPT-6.3 Astra, both Round 1 REJECT followed by methodological reconstruction and ACCEPT) are archived at Zenodo [`10.5281/zenodo.25804677`](https://doi.org/10.5281/zenodo.25804677) and [`rpinho/space/roman_program1400_tno_transients_2026`](https://github.com/rpinho/space/tree/main/roman_program1400_tno_transients_2026).
