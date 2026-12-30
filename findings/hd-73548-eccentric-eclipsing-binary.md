---
id: hd-73548-eccentric-eclipsing-binary
name: HD 73548
batch_count: null
short_description: Bright F2V eccentric eclipsing binary (P = 21.6155 d) with +1.1% periastron heartbeat brightening
  in TESS
subtitle: TESS S8, 34-35, 61-62, 88-89 | P = 21.615456 d | 4.5% primary eclipse + +1.1% periastron heartbeat
claim: Candidate first identification of HD 73548 (TIC 196463168, TYC 6582-407-1, Gaia DR3 5645264954711409536;
  Tmag = 9.22, V = 9.64, F2V) as an eccentric detached eclipsing binary with a prominent periastron heartbeat brightening
  (candidate EA+HB) across seven TESS sectors (S8, 34, 35, 61, 62, 88, 89). Narrow primary eclipses of 4.53% depth
  (0.050 mag, FWHM = 0.21 d) recur every 21.615456 +/- 0.000009 d, preceded by a -0.3% trough and followed ~1.2
  d later by a +1.1% periastron brightening peak. No secondary eclipse is detected.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- Eclipsing binary stars
- Detached binary stars
- Heartbeat stars
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-11-20'
viewer: data-plot
images:
  cutout: findings/assets/hd-73548-eccentric-eclipsing-binary/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); HD 73548 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/hd-73548-eccentric-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded TESS light curve of HD 73548 across 7 sectors (left) and zoomed eclipse + periastron
    heartbeat profile (right), showing the narrow 4.5% primary eclipse immediately followed by a +1.1% tidal brightening
    peak ~1.2 d later.
coords:
  ra_deg: 129.491799
  dec_deg: -29.845082
  epoch_mjd: null
identifiers:
- HD 73548
- TIC 196463168
- Gaia DR3 5645264954711409536
- TYC 6582-407-1
- CD-29 6500
- SAO 176197
- 2MASS J08375803-2950423
summary_rows:
- label: period
  value: 21.615456 d
  dim: +/- 0.000009 d (7 TESS sectors, S8-S89)
- label: epoch (Min I)
  value: BJD_TDB 2459985.78699
  dim: +/- 0.00029 d (HJD_UTC 2459985.78616)
- label: variability type
  value: EA (cand. EA+HB)
  dim: eccentric detached EB + periastron heartbeat
- label: TESS magnitude
  value: 9.205 - 9.266
  dim: Tmag = 9.216; V = 9.64 (Tycho-2)
- label: primary eclipse
  value: 4.53%
  dim: 0.050 mag; narrow FWHM = 0.21 d (T14 ~ 0.65 d)
- label: periastron signal
  value: +1.1% peak
  dim: ~1.2 d after Min I; -0.3% pre-eclipse dip
- label: primary star
  value: F2V
  dim: G = 9.49; plx = 1.42 mas (d ~ 703 pc); Gaia Dup=True
viewer_data:
  export_pill: "P = 21.615456 d \xB7 Min I BJD 2459985.7870 \xB7 TESS S8-S89 (7 sectors)"
  plot:
    mode: phase
    x_label: Orbital phase (P = 21.615456 d, Min I = BJD_TDB 2459985.7870)
    y_label: 'TESS magnitude (zero point: Tmag 9.216 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 9.1982
    y_max: 9.2737
    legend_pos: bottom-right
    annotations:
    - x: 0
      y: 9.271
      text: Min I (4.5%)
      align: center
    - x: 0.055
      y: 9.203
      text: Periastron (+1.1%)
      align: left
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24732
        - 9.21612
      - - -0.24196
        - 9.21584
      - - -0.23661
        - 9.21547
      - - -0.23125
        - 9.21527
      - - -0.22589
        - 9.215
      - - -0.22054
        - 9.21516
      - - -0.21518
        - 9.21536
      - - -0.20982
        - 9.21545
      - - -0.20446
        - 9.21581
      - - -0.19911
        - 9.21597
      - - -0.19375
        - 9.21615
      - - -0.18839
        - 9.2161
      - - -0.18304
        - 9.21599
      - - -0.17768
        - 9.21574
      - - -0.17232
        - 9.21521
      - - -0.16696
        - 9.21509
      - - -0.16161
        - 9.21513
      - - -0.15625
        - 9.21506
      - - -0.15089
        - 9.21497
      - - -0.14554
        - 9.2152
      - - -0.14018
        - 9.2155
      - - -0.13482
        - 9.21565
      - - -0.12946
        - 9.21599
      - - -0.12411
        - 9.21613
      - - -0.11875
        - 9.21605
      - - -0.11339
        - 9.21615
      - - -0.10804
        - 9.21586
      - - -0.10268
        - 9.21562
      - - -0.09732
        - 9.21561
      - - -0.09196
        - 9.21556
      - - -0.08661
        - 9.21553
      - - -0.08125
        - 9.21532
      - - -0.07589
        - 9.21525
      - - -0.07054
        - 9.21538
      - - -0.06518
        - 9.21531
      - - -0.05982
        - 9.21526
      - - -0.05446
        - 9.21533
      - - -0.04911
        - 9.21535
      - - -0.04375
        - 9.21548
      - - -0.03839
        - 9.21546
      - - -0.03304
        - 9.21512
      - - -0.02768
        - 9.21534
      - - -0.02232
        - 9.21555
      - - -0.01696
        - 9.21606
      - - -0.01161
        - 9.21657
      - - -0.00625
        - 9.22653
      - - -0.00089
        - 9.26371
      - - 0.00446
        - 9.24535
      - - 0.00982
        - 9.22253
      - - 0.01518
        - 9.22311
      - - 0.02054
        - 9.22285
      - - 0.02589
        - 9.22152
      - - 0.03125
        - 9.2184
      - - 0.03661
        - 9.2148
      - - 0.04196
        - 9.21108
      - - 0.04732
        - 9.20833
      - - 0.05268
        - 9.20753
      - - 0.05804
        - 9.20841
      - - 0.06339
        - 9.21071
      - - 0.06875
        - 9.21323
      - - 0.07411
        - 9.21505
      - - 0.07946
        - 9.21601
      - - 0.08482
        - 9.21616
      - - 0.09018
        - 9.21593
      - - 0.09554
        - 9.21563
      - - 0.10089
        - 9.21473
      - - 0.10625
        - 9.21462
      - - 0.11161
        - 9.2151
      - - 0.11696
        - 9.21606
      - - 0.12232
        - 9.21675
      - - 0.12768
        - 9.21704
      - - 0.13304
        - 9.21749
      - - 0.13839
        - 9.21754
      - - 0.14375
        - 9.21678
      - - 0.14911
        - 9.21613
      - - 0.15446
        - 9.21584
      - - 0.15982
        - 9.21542
      - - 0.16518
        - 9.21524
      - - 0.17054
        - 9.21491
      - - 0.17589
        - 9.21536
      - - 0.18125
        - 9.21573
      - - 0.18661
        - 9.21584
      - - 0.19196
        - 9.21596
      - - 0.19732
        - 9.21611
      - - 0.20268
        - 9.21598
      - - 0.20804
        - 9.21613
      - - 0.21339
        - 9.21589
      - - 0.21875
        - 9.21558
      - - 0.22411
        - 9.2153
      - - 0.22946
        - 9.21517
      - - 0.23482
        - 9.21506
      - - 0.24018
        - 9.21519
      - - 0.24554
        - 9.215
      - - 0.25089
        - 9.21516
      - - 0.25625
        - 9.21498
      - - 0.26161
        - 9.215
      - - 0.26696
        - 9.21524
      - - 0.27232
        - 9.21526
      - - 0.27768
        - 9.21552
      - - 0.28304
        - 9.21547
      - - 0.28839
        - 9.21568
      - - 0.29375
        - 9.21572
      - - 0.29911
        - 9.21576
      - - 0.30446
        - 9.21607
      - - 0.30982
        - 9.21633
      - - 0.31518
        - 9.21588
      - - 0.32054
        - 9.21583
      - - 0.32589
        - 9.21562
      - - 0.33125
        - 9.21551
      - - 0.33661
        - 9.21535
      - - 0.34196
        - 9.2154
      - - 0.34732
        - 9.21551
      - - 0.35268
        - 9.21573
      - - 0.35804
        - 9.21578
      - - 0.36339
        - 9.21574
      - - 0.36875
        - 9.21592
      - - 0.37411
        - 9.21584
      - - 0.37946
        - 9.21556
      - - 0.38482
        - 9.21541
      - - 0.39018
        - 9.21534
      - - 0.39554
        - 9.21524
      - - 0.40089
        - 9.21509
      - - 0.40625
        - 9.21498
      - - 0.41161
        - 9.21497
      - - 0.41696
        - 9.21531
      - - 0.42232
        - 9.21568
      - - 0.42768
        - 9.21562
      - - 0.43304
        - 9.21535
      - - 0.43839
        - 9.21563
      - - 0.44375
        - 9.2155
      - - 0.44911
        - 9.21592
      - - 0.45446
        - 9.21585
      - - 0.45982
        - 9.2159
      - - 0.46518
        - 9.21584
      - - 0.47054
        - 9.21584
      - - 0.47589
        - 9.21586
      - - 0.48125
        - 9.21558
      - - 0.48661
        - 9.21565
      - - 0.49196
        - 9.21563
      - - 0.49732
        - 9.21528
      - - 0.50268
        - 9.21533
      - - 0.50804
        - 9.21539
      - - 0.51339
        - 9.21536
      - - 0.51875
        - 9.21487
      - - 0.52411
        - 9.21558
      - - 0.52946
        - 9.21564
      - - 0.53482
        - 9.21592
      - - 0.54018
        - 9.21583
      - - 0.54554
        - 9.21547
      - - 0.55089
        - 9.21552
      - - 0.55625
        - 9.21525
      - - 0.56161
        - 9.21535
      - - 0.56696
        - 9.21535
      - - 0.57232
        - 9.2155
      - - 0.57768
        - 9.21541
      - - 0.58304
        - 9.21538
      - - 0.58839
        - 9.21563
      - - 0.59375
        - 9.2154
      - - 0.59911
        - 9.21572
      - - 0.60446
        - 9.21587
      - - 0.60982
        - 9.21594
      - - 0.61518
        - 9.21587
      - - 0.62054
        - 9.21589
      - - 0.62589
        - 9.21592
      - - 0.63125
        - 9.21593
      - - 0.63661
        - 9.21556
      - - 0.64196
        - 9.21547
      - - 0.64732
        - 9.21548
      - - 0.65268
        - 9.21559
      - - 0.65804
        - 9.21508
      - - 0.66339
        - 9.21514
      - - 0.66875
        - 9.21532
      - - 0.67411
        - 9.21539
      - - 0.67946
        - 9.21539
      - - 0.68482
        - 9.21534
      - - 0.69018
        - 9.2154
      - - 0.69554
        - 9.21587
      - - 0.70089
        - 9.21554
      - - 0.70625
        - 9.21547
      - - 0.71161
        - 9.21515
      - - 0.71696
        - 9.21477
      - - 0.72232
        - 9.21543
      - - 0.72768
        - 9.21586
      - - 0.73304
        - 9.2161
      - - 0.73839
        - 9.21607
      - - 0.74375
        - 9.21559
      - - 0.74911
        - 9.21613
      - - 0.75446
        - 9.21588
      - - 0.75982
        - 9.21571
      - - 0.76518
        - 9.21551
      - - 0.77054
        - 9.21504
      - - 0.77589
        - 9.21518
      - - 0.78125
        - 9.21512
      - - 0.78661
        - 9.21536
      - - 0.79196
        - 9.21567
      - - 0.79732
        - 9.21581
      - - 0.80268
        - 9.21611
      - - 0.80804
        - 9.2161
      - - 0.81339
        - 9.2161
      - - 0.81875
        - 9.2159
      - - 0.82411
        - 9.21547
      - - 0.82946
        - 9.21513
      - - 0.83482
        - 9.21517
      - - 0.84018
        - 9.21496
      - - 0.84554
        - 9.21507
      - - 0.85089
        - 9.21506
      - - 0.85625
        - 9.21532
      - - 0.86161
        - 9.21554
      - - 0.86696
        - 9.21584
      - - 0.87232
        - 9.21612
      - - 0.87768
        - 9.21608
      - - 0.88304
        - 9.21614
      - - 0.88839
        - 9.21599
      - - 0.89375
        - 9.21578
      - - 0.89911
        - 9.2156
      - - 0.90446
        - 9.21563
      - - 0.90982
        - 9.21544
      - - 0.91518
        - 9.2155
      - - 0.92054
        - 9.21523
      - - 0.92589
        - 9.21534
      - - 0.93125
        - 9.2152
      - - 0.93661
        - 9.21524
      - - 0.94196
        - 9.21534
      - - 0.94732
        - 9.21525
      - - 0.95268
        - 9.21543
      - - 0.95804
        - 9.21544
      - - 0.96339
        - 9.21548
      - - 0.96875
        - 9.21508
      - - 0.97411
        - 9.21539
      - - 0.97946
        - 9.21587
      - - 0.98482
        - 9.21631
      - - 0.99018
        - 9.21676
      - - 0.99554
        - 9.24039
      - - 1.00089
        - 9.26363
      - - 1.00625
        - 9.23289
      - - 1.01161
        - 9.22273
      - - 1.01696
        - 9.22328
      - - 1.02232
        - 9.22242
      - - 1.02768
        - 9.22043
      - - 1.03304
        - 9.21733
      - - 1.03839
        - 9.2134
      - - 1.04375
        - 9.2099
      - - 1.04911
        - 9.20783
      - - 1.05446
        - 9.20772
      - - 1.05982
        - 9.20919
      - - 1.06518
        - 9.21161
      - - 1.07054
        - 9.21397
      - - 1.07589
        - 9.21556
      - - 1.08125
        - 9.21608
      - - 1.08661
        - 9.21611
      - - 1.09196
        - 9.21567
      - - 1.09732
        - 9.21527
      - - 1.10268
        - 9.21455
      - - 1.10804
        - 9.21461
      - - 1.11339
        - 9.21546
      - - 1.11875
        - 9.21627
      - - 1.12411
        - 9.21695
      - - 1.12946
        - 9.21713
      - - 1.13482
        - 9.21752
      - - 1.14018
        - 9.21736
      - - 1.14554
        - 9.21654
      - - 1.15089
        - 9.21607
      - - 1.15625
        - 9.21566
      - - 1.16161
        - 9.21536
      - - 1.16696
        - 9.21519
      - - 1.17232
        - 9.21494
      - - 1.17768
        - 9.21544
      - - 1.18304
        - 9.21573
      - - 1.18839
        - 9.21592
      - - 1.19375
        - 9.21602
      - - 1.19911
        - 9.21609
      - - 1.20446
        - 9.21601
      - - 1.20982
        - 9.21604
      - - 1.21518
        - 9.21582
      - - 1.22054
        - 9.21546
      - - 1.22589
        - 9.21527
      - - 1.23125
        - 9.21514
      - - 1.23661
        - 9.21505
      - - 1.24196
        - 9.21521
      - - 1.24732
        - 9.21499
---

## Evidence

HD 73548 (TIC 196463168, TYC 6582-407-1, Gaia DR3 5645264954711409536; F2V, Tmag = 9.22, V = 9.64) is a bright detached eclipsing binary discovered in our TESS eclipsing-binary campaign (Lot 3) across seven sectors: QLP Sectors 8, 34, 35, 88, 89 and TESS-SPOC Sectors 61, 62 (46,852 total points). Every primary eclipse is clean on QUALITY = 0 cadences, localized on target, and immediately followed by a textbook tidal periastron brightening (heartbeat) signature.

- **Ephemeris and eclipse shape.** Timing of primary minima across the 6-year TESS baseline yields P = 21.615456 +/- 0.000009 d and Min I = BJD_TDB 2459985.78699 +/- 0.00029. The primary eclipse reaches 4.53% depth relative to median light (0.050 mag, Tmag 9.216 to 9.266) with a narrow FWHM of 0.21 d (T14 = 0.65 d at 0.3% level), substantially shorter than the 0.8-1.1 d expected for a circular orbit around an R ~ 5.4 Rsun star, consistent with eclipse near periastron.
- **Periastron heartbeat signature.** The light curve exhibits a coherent, phase-locked asymmetric tidal wave around Min I: a gradual -0.3% dip preceding ingress, followed by a prominent +1.1% brightening peak ~1.2 d (phase +0.055) after primary minimum, while the rest of the 21.6 d orbit remains flat.
- **Pixel localization and Gaia context.** Aperture-radius and TESScut pixel checks confirm the eclipses originate on HD 73548. Gaia DR3 reports parallax 1.423 mas (d ~ 703 pc), RUWE = 0.99, Dup = True, and no NSS orbit or variability classification. A wide common-proper-motion companion (Gaia DR3 5645264950411355136, G = 18.93 at 53") is too faint and distant to contribute.
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX (36" cone), VizieR B/vsx, Gaia DR3 vari_eclipsing_binary, Prsa et al. (2022), IJspeert et al. (2021, 2024), Gao et al. (2025), ASAS-SN II/366, NASA ADS full-text (0 articles for HD 73548, TYC 6582-407-1, TIC 196463168), and Skydex upstream/main.

## Measured

- **Period:** P = 21.615456 +/- 0.000009 d (TESS S8, 34, 35, 61, 62, 88, 89).
- **Reference epoch (Min I):** BJD_TDB 2459985.78699 +/- 0.00029 (HJD_UTC 2459985.78616).
- **Primary eclipse:** depth 4.53% (0.050 mag), FWHM = 0.21 d, T14 = 0.65-0.85 d.
- **Periastron brightening:** +1.1% peak at phase ~+0.055 (~1.2 d post-Min I), preceded by a -0.3% dip.
- **Secondary eclipse:** none detected across the 21.6 d phase curve.

## Inferred

- The combination of a narrow primary eclipse, absence of a secondary eclipse, and a strong +1.1% asymmetric brightening peaking ~1.2 d after eclipse strongly points to an eccentric eclipsing heartbeat binary (candidate EA+HB) where primary eclipse occurs near periastron and apastron fails to eclipse.

## Confidence

High for eclipsing-binary detection, ephemeris, periastron brightening signal, on-target localization, and novelty. Moderate for the orbital eccentricity and exact heartbeat classification pending radial-velocity confirmation of periastron passage.

## Left out

- Spectroscopic radial-velocity curve to measure orbital eccentricity e, argument of periastron omega, and component masses.
- Full tidal-distortion (Kumar et al. 1995 / PHOEBE) model of the +1.1% periastron wave.

## Open questions

- What are the exact eccentricity e and periastron orientation omega from RV follow-up?
- Are tidally excited oscillations present in the out-of-eclipse residuals?

## Reproduce

1. Download TESS-SPOC (Sectors 61, 62) and QLP (Sectors 8, 34, 35, 88, 89) light curves for TIC 196463168 from MAST, retaining QUALITY == 0 cadences.
2. Fold on P = 21.6154564 d, T0 = BJD_TDB 2459985.78699 to recover the 4.53% primary eclipse and +1.1% periastron heartbeat peak.
3. Machine-readable parameters are stored in findings/code/hd-73548-eccentric-eclipsing-binary/summary.json.

## Corrections

None yet.
