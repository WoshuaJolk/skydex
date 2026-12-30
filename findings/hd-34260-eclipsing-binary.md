---
id: hd-34260-eclipsing-binary
name: HD 34260
batch_count: null
short_description: Very bright (V = 7.64, G = 7.54) TESS eclipsing binary (P = 12.6104 d, 3.5% eclipses) in Taurus
subtitle: TESS-SPOC S43-45, S71, S1751 | P = 12.610358 d | V = 7.64 | 5 clean eclipses (~3.5%), no secondary
claim: Candidate first identification of HD 34260 (TIC 5809203, HIP 24619, Gaia DR3 3413777828068633344; V = 7.64,
  G = 7.54, Tmag = 7.26, d = 221.9 pc) as a bright detached eclipsing binary (EA) in TESS-SPOC and QLP photometry
  across Sectors 43, 44, 45, 71, and 1751. Five clean quality-0 primary eclipses of 2.8-3.8% depth (0.042 mag at
  minimum, T14 = 0.22-0.24 d) recur with P = 12.610358 +/- 0.000006 d, with odd/even depth ratio 1.00 and on-target
  difference-image centroid offset 0.36 px. The short eclipse duration relative to the TIC stellar radius (4.24
  Rsun) and Gaia Dup = 1 flag indicate either an eccentric periastron eclipse or a blended hierarchical companion.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- Eclipsing binary stars
- Detached binary stars
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-11-15'
viewer: data-plot
images:
  cutout: findings/assets/hd-34260-eclipsing-binary/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); HD 34260 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/hd-34260-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded TESS-SPOC light curve of HD 34260 across Sectors 43, 44, 45, 71, and 1751 (left)
    and zoomed primary eclipse profile (right), showing the crisp 0.042 mag eclipse and subtle pre-eclipse brightening.
coords:
  ra_deg: 79.20569
  dec_deg: 20.118296
  epoch_mjd: null
identifiers:
- HD 34260
- TIC 5809203
- HIP 24619
- BD+19 884
- SAO 77076
- TYC 1291-325-1
- Gaia DR3 3413777828068633344
- 2MASS J05164936+2007060
summary_rows:
- label: period
  value: 12.610358 d
  dim: +/- 0.000006 d (5 clean q=0 eclipses, S43/45/71)
- label: epoch (Min I)
  value: BJD_TDB 2459474.28242
  dim: +/- 0.00034 d (HJD_UTC 2459474.28160)
- label: variability type
  value: EA
  dim: detached eclipsing binary; odd/even ratio = 1.00
- label: magnitude
  value: T = 7.26 - 7.31
  dim: V = 7.64 (Tycho-2); G = 7.54; d = 221.9 pc
- label: primary eclipse
  value: 3.5% (3.8% min)
  dim: 0.042 mag; T14 = 0.22-0.24 d; subtle pre-eclipse rise
- label: secondary eclipse
  value: none (< 0.10%)
  dim: 'phase scan 0.15-0.85: max 0.096% (1 sigma = 0.035%)'
- label: localization
  value: 0.36 px offset
  dim: 8 TESScut measurements; no Gaia neighbor can mimic
viewer_data:
  export_pill: "P = 12.610358 d \xB7 Min I BJD 2459474.2824 \xB7 TESS-SPOC S43-45, S71"
  plot:
    mode: phase
    x_label: Orbital phase (P = 12.610358 d, Min I = BJD_TDB 2459474.2824)
    y_label: 'TESS magnitude (zero point: Tmag 7.264 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 7.2543
    y_max: 7.312
    legend_pos: bottom-right
    annotations:
    - x: 0
      y: 7.308
      text: Min I (3.5-3.8%)
      align: center
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24732
        - 7.26409
      - - -0.24196
        - 7.26407
      - - -0.23661
        - 7.26377
      - - -0.23125
        - 7.26376
      - - -0.22589
        - 7.26379
      - - -0.22054
        - 7.26382
      - - -0.21518
        - 7.26378
      - - -0.20982
        - 7.26387
      - - -0.20446
        - 7.26391
      - - -0.19911
        - 7.26387
      - - -0.19375
        - 7.26386
      - - -0.18839
        - 7.26394
      - - -0.18304
        - 7.26399
      - - -0.17768
        - 7.26417
      - - -0.17232
        - 7.26427
      - - -0.16696
        - 7.26432
      - - -0.16161
        - 7.26442
      - - -0.15625
        - 7.26442
      - - -0.15089
        - 7.26438
      - - -0.14554
        - 7.26414
      - - -0.14018
        - 7.26394
      - - -0.13482
        - 7.26375
      - - -0.12946
        - 7.26358
      - - -0.12411
        - 7.26344
      - - -0.11875
        - 7.26319
      - - -0.11339
        - 7.26302
      - - -0.10804
        - 7.2628
      - - -0.10268
        - 7.26238
      - - -0.09732
        - 7.26223
      - - -0.09196
        - 7.26212
      - - -0.08661
        - 7.26201
      - - -0.08125
        - 7.26196
      - - -0.07589
        - 7.26188
      - - -0.07054
        - 7.26194
      - - -0.06518
        - 7.26227
      - - -0.05982
        - 7.26276
      - - -0.05446
        - 7.2634
      - - -0.04911
        - 7.26412
      - - -0.04375
        - 7.26499
      - - -0.03839
        - 7.26583
      - - -0.03304
        - 7.26681
      - - -0.02768
        - 7.2676
      - - -0.02232
        - 7.26813
      - - -0.01696
        - 7.26854
      - - -0.01161
        - 7.26875
      - - -0.00625
        - 7.28418
      - - -0.00089
        - 7.30436
      - - 0.00446
        - 7.29345
      - - 0.00982
        - 7.26763
      - - 0.01518
        - 7.26671
      - - 0.02054
        - 7.26612
      - - 0.02589
        - 7.26569
      - - 0.03125
        - 7.26522
      - - 0.03661
        - 7.26476
      - - 0.04196
        - 7.2644
      - - 0.04732
        - 7.26415
      - - 0.05268
        - 7.26405
      - - 0.05804
        - 7.26399
      - - 0.06339
        - 7.26401
      - - 0.06875
        - 7.26408
      - - 0.07411
        - 7.26418
      - - 0.07946
        - 7.26413
      - - 0.08482
        - 7.26408
      - - 0.09018
        - 7.26405
      - - 0.09554
        - 7.26398
      - - 0.10089
        - 7.26402
      - - 0.10625
        - 7.26397
      - - 0.11161
        - 7.264
      - - 0.11696
        - 7.26395
      - - 0.12232
        - 7.26393
      - - 0.12768
        - 7.26378
      - - 0.13304
        - 7.26368
      - - 0.13839
        - 7.2636
      - - 0.14375
        - 7.26351
      - - 0.14911
        - 7.26345
      - - 0.15446
        - 7.26348
      - - 0.15982
        - 7.26354
      - - 0.16518
        - 7.2636
      - - 0.17054
        - 7.26361
      - - 0.17589
        - 7.26364
      - - 0.18125
        - 7.26374
      - - 0.18661
        - 7.26388
      - - 0.19196
        - 7.26393
      - - 0.19732
        - 7.26395
      - - 0.20268
        - 7.26401
      - - 0.20804
        - 7.26404
      - - 0.21339
        - 7.26402
      - - 0.21875
        - 7.26401
      - - 0.22411
        - 7.26405
      - - 0.22946
        - 7.26405
      - - 0.23482
        - 7.26408
      - - 0.24018
        - 7.26404
      - - 0.24554
        - 7.26423
      - - 0.25089
        - 7.26429
      - - 0.25625
        - 7.26444
      - - 0.26161
        - 7.26459
      - - 0.26696
        - 7.26452
      - - 0.27232
        - 7.2646
      - - 0.27768
        - 7.26462
      - - 0.28304
        - 7.26461
      - - 0.28839
        - 7.26447
      - - 0.29375
        - 7.26433
      - - 0.29911
        - 7.2642
      - - 0.30446
        - 7.26408
      - - 0.30982
        - 7.26398
      - - 0.31518
        - 7.26382
      - - 0.32054
        - 7.26376
      - - 0.32589
        - 7.26373
      - - 0.33125
        - 7.26375
      - - 0.33661
        - 7.2637
      - - 0.34196
        - 7.26372
      - - 0.34732
        - 7.26375
      - - 0.35268
        - 7.26381
      - - 0.35804
        - 7.2638
      - - 0.36339
        - 7.26388
      - - 0.36875
        - 7.26385
      - - 0.37411
        - 7.2638
      - - 0.37946
        - 7.26389
      - - 0.38482
        - 7.26395
      - - 0.39018
        - 7.264
      - - 0.39554
        - 7.26413
      - - 0.40089
        - 7.26424
      - - 0.40625
        - 7.26427
      - - 0.41161
        - 7.26433
      - - 0.41696
        - 7.26425
      - - 0.42232
        - 7.26424
      - - 0.42768
        - 7.26408
      - - 0.43304
        - 7.26405
      - - 0.43839
        - 7.26392
      - - 0.44375
        - 7.26388
      - - 0.44911
        - 7.26383
      - - 0.45446
        - 7.26377
      - - 0.45982
        - 7.26372
      - - 0.46518
        - 7.26375
      - - 0.47054
        - 7.26371
      - - 0.47589
        - 7.26371
      - - 0.48125
        - 7.26374
      - - 0.48661
        - 7.26384
      - - 0.49196
        - 7.26387
      - - 0.49732
        - 7.26394
      - - 0.50268
        - 7.26401
      - - 0.50804
        - 7.26405
      - - 0.51339
        - 7.26409
      - - 0.51875
        - 7.26408
      - - 0.52411
        - 7.26419
      - - 0.52946
        - 7.26417
      - - 0.53482
        - 7.26425
      - - 0.54018
        - 7.26427
      - - 0.54554
        - 7.26429
      - - 0.55089
        - 7.2643
      - - 0.55625
        - 7.26429
      - - 0.56161
        - 7.26416
      - - 0.56696
        - 7.26416
      - - 0.57232
        - 7.264
      - - 0.57768
        - 7.2639
      - - 0.58304
        - 7.26384
      - - 0.58839
        - 7.26377
      - - 0.59375
        - 7.26376
      - - 0.59911
        - 7.2638
      - - 0.60446
        - 7.26387
      - - 0.60982
        - 7.26388
      - - 0.61518
        - 7.26394
      - - 0.62054
        - 7.2639
      - - 0.62589
        - 7.26393
      - - 0.63125
        - 7.26398
      - - 0.63661
        - 7.26398
      - - 0.64196
        - 7.26399
      - - 0.64732
        - 7.264
      - - 0.65268
        - 7.26396
      - - 0.65804
        - 7.264
      - - 0.66339
        - 7.26401
      - - 0.66875
        - 7.264
      - - 0.67411
        - 7.26403
      - - 0.67946
        - 7.26412
      - - 0.68482
        - 7.26417
      - - 0.69018
        - 7.26427
      - - 0.69554
        - 7.26423
      - - 0.70089
        - 7.26426
      - - 0.70625
        - 7.2642
      - - 0.71161
        - 7.26414
      - - 0.71696
        - 7.26412
      - - 0.72232
        - 7.26407
      - - 0.72768
        - 7.26407
      - - 0.73304
        - 7.26404
      - - 0.73839
        - 7.26398
      - - 0.74375
        - 7.26399
      - - 0.74911
        - 7.26408
      - - 0.75446
        - 7.2641
      - - 0.75982
        - 7.26395
      - - 0.76518
        - 7.26374
      - - 0.77054
        - 7.26379
      - - 0.77589
        - 7.26377
      - - 0.78125
        - 7.2638
      - - 0.78661
        - 7.26379
      - - 0.79196
        - 7.26396
      - - 0.79732
        - 7.26389
      - - 0.80268
        - 7.26385
      - - 0.80804
        - 7.2639
      - - 0.81339
        - 7.26397
      - - 0.81875
        - 7.26402
      - - 0.82411
        - 7.26417
      - - 0.82946
        - 7.2643
      - - 0.83482
        - 7.26439
      - - 0.84018
        - 7.26441
      - - 0.84554
        - 7.26442
      - - 0.85089
        - 7.26429
      - - 0.85625
        - 7.26407
      - - 0.86161
        - 7.26385
      - - 0.86696
        - 7.26369
      - - 0.87232
        - 7.26357
      - - 0.87768
        - 7.26339
      - - 0.88304
        - 7.26314
      - - 0.88839
        - 7.26299
      - - 0.89375
        - 7.26272
      - - 0.89911
        - 7.26231
      - - 0.90446
        - 7.26218
      - - 0.90982
        - 7.26211
      - - 0.91518
        - 7.26199
      - - 0.92054
        - 7.26196
      - - 0.92589
        - 7.26188
      - - 0.93125
        - 7.26208
      - - 0.93661
        - 7.26242
      - - 0.94196
        - 7.26293
      - - 0.94732
        - 7.26365
      - - 0.95268
        - 7.26438
      - - 0.95804
        - 7.26528
      - - 0.96339
        - 7.26621
      - - 0.96875
        - 7.26707
      - - 0.97411
        - 7.26788
      - - 0.97946
        - 7.26828
      - - 0.98482
        - 7.26862
      - - 0.99018
        - 7.26918
      - - 0.99554
        - 7.29334
      - - 1.00089
        - 7.30437
      - - 1.00625
        - 7.28454
      - - 1.01161
        - 7.26714
      - - 1.01696
        - 7.2665
      - - 1.02232
        - 7.26589
      - - 1.02768
        - 7.26552
      - - 1.03304
        - 7.26503
      - - 1.03839
        - 7.26467
      - - 1.04375
        - 7.26425
      - - 1.04911
        - 7.26401
      - - 1.05446
        - 7.26405
      - - 1.05982
        - 7.26402
      - - 1.06518
        - 7.26402
      - - 1.07054
        - 7.26412
      - - 1.07589
        - 7.26416
      - - 1.08125
        - 7.26413
      - - 1.08661
        - 7.26408
      - - 1.09196
        - 7.26398
      - - 1.09732
        - 7.26401
      - - 1.10268
        - 7.264
      - - 1.10804
        - 7.26397
      - - 1.11339
        - 7.26398
      - - 1.11875
        - 7.26393
      - - 1.12411
        - 7.26386
      - - 1.12946
        - 7.26381
      - - 1.13482
        - 7.26364
      - - 1.14018
        - 7.26359
      - - 1.14554
        - 7.26347
      - - 1.15089
        - 7.26347
      - - 1.15625
        - 7.26345
      - - 1.16161
        - 7.26357
      - - 1.16696
        - 7.26361
      - - 1.17232
        - 7.26364
      - - 1.17768
        - 7.26369
      - - 1.18304
        - 7.2638
      - - 1.18839
        - 7.26388
      - - 1.19375
        - 7.26395
      - - 1.19911
        - 7.26398
      - - 1.20446
        - 7.26403
      - - 1.20982
        - 7.26403
      - - 1.21518
        - 7.26401
      - - 1.22054
        - 7.26398
      - - 1.22589
        - 7.26405
      - - 1.23125
        - 7.26405
      - - 1.23661
        - 7.26404
      - - 1.24196
        - 7.26415
      - - 1.24732
        - 7.26422
---

## Evidence

HD 34260 (TIC 5809203, HIP 24619, Gaia DR3 3413777828068633344) is a bright star in Taurus (V = 7.64, G = 7.54, Tmag = 7.26, d = 221.9 pc) identified in our TESS eclipsing-binary campaign (Lot 2). Across five TESS sectors (Sectors 43, 44, 45, 71, and 1751; 19,920 TESS-SPOC cadences), five clean QUALITY = 0 eclipses recur stably at P = 12.610358 +/- 0.000006 d, while the two unobserved cycles fall cleanly inside mid-sector data downlink gaps in Sectors 43 and 44.

- **Ephemeris and stability.** Weighted timing of the 5 primary minima (cycles 0, 5, 6, 61, 62) gives P = 12.610358 +/- 0.000006 d and Min I = BJD_TDB 2459474.28242 +/- 0.00034 (O-C RMS = 0.58 min). Odd and even eclipses have identical depths (ratio 1.00), excluding P/2 (alternation 2.8% vs 0.0%). Both TESS-SPOC (2.75-2.82% median, 3.5-3.8% minimum) and QLP (2.91-3.27%) agree across apertures including the bleed column.
- **Pixel localization.** Eight independent TESScut (11x11 and 31x31) difference-image measurements place the eclipse centroid within 0.36 px of HD 34260. No Gaia neighbor within 2' is bright enough to produce a 3.5% eclipse on a Tmag = 7.26 target.
- **Secondary limit.** A boxcar phase scan across phases 0.15-0.85 finds no secondary eclipse above 0.096% (scan scatter 0.035%). A subtle pre-eclipse brightening precedes ingress.
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX (36" cone), VizieR B/vsx, Gaia DR3 vari_eclipsing_binary, Prsa et al. (2022), IJspeert et al. (2021, 2024 EB table — listed only in the parent OBAF sample), Gao et al. (2025), ASAS-SN II/366, and Skydex upstream/main. The single NASA ADS mention (Wood 1976, 1976AJ.....81..855W) uses HD 34260 solely as a photometric comparison star for CD Tauri.

## Measured

- **Period:** P = 12.610358 +/- 0.000006 d (5 primary eclipses spanning 62 cycles, S43-S71).
- **Reference epoch (Min I):** BJD_TDB 2459474.28242 +/- 0.00034 (HJD_UTC 2459474.28160).
- **Eclipse depth and duration:** 3.5% relative to local continuum (3.8% / 0.042 mag at minimum), T14 = 0.22-0.24 d.
- **Photometry & Gaia DR3:** Tmag = 7.264, V = 7.64, G = 7.544, parallax = 4.506 +/- 0.031 mas (221.9 pc), RUWE = 1.171, Dup = 1, noisy Gaia RV (amplitude 115.6 km/s, GOF = 192.3 across 26 transits, typical of rapidly rotating A-type stars or SB2 blending).

## Inferred

- A circular Keplerian transit model constrained to the TIC primary parameters (M* = 1.73 Msun, R* = 4.24 Rsun -> a/R* ~ 6.6-7.7) produces eclipses wider than the observed T14 = 0.23 d, while a free fit drives a/R* ~ 12.2. Together with the subtle pre-eclipse rise and absent secondary, this favors either (a) an eccentric orbit eclipsing near periastron, or (b) an eclipsing binary hosted by a closer, fainter physical companion blended within Gaia's Dup = 1 source.

## Confidence

High for eclipsing-binary detection, ephemeris, on-target localization, and novelty. Low-to-moderate for physical component radii and companion nature until high-resolution spectroscopy and speckle/AO imaging resolve the Dup = 1 architecture.

## Left out

- High-resolution optical spectroscopy to measure the radial-velocity orbit and test for SB2 lines.
- Speckle or adaptive-optics imaging to check for a sub-arcsecond visual companion behind Dup = 1.

## Open questions

- Is the short 0.23 d eclipse duration caused by high orbital eccentricity (periastron passage) or by eclipses on a denser companion in a hierarchical triple?
- Does radial-velocity monitoring at V = 7.64 confirm a 12.6104 d orbital period on the primary star?

## Reproduce

1. Retrieve TESS-SPOC light curves (Sectors 43, 44, 45, 71, 1751) for TIC 5809203 from MAST and filter to QUALITY == 0.
2. Fold on P = 12.61035819 d, T0 = BJD_TDB 2459474.28242 to recover the 5 clean primary eclipses (~3.5% depth, 0.23 d duration).
3. Machine-readable parameters are stored in findings/code/hd-34260-eclipsing-binary/summary.json.

## Corrections

None yet.
