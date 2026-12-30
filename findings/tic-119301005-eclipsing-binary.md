---
id: tic-119301005-eclipsing-binary
name: TIC 119301005
batch_count: null
short_description: G-giant eclipsing binary with flat-bottomed total eclipses (P = 8.2962 d) matched to Gaia DR3
  SB1
subtitle: TESS S6, S33, S87, S110 | P = 8.296196 d | flat-bottomed total eclipses (6.65% & 4.39%) | Gaia DR3 SB1
claim: Candidate first identification of TIC 119301005 (UCAC4 394-016428, Gaia DR3 2954081396710806400; Tmag = 9.88)
  as a detached eclipsing binary (EA) with flat-bottomed total eclipses in four TESS sectors (S6, S33, S87, S110).
  Homogeneous r = 1.5 px FFI aperture photometry yields P = 8.2961961 +/- 0.0000036 d, primary eclipse depth 6.65%
  (0.075 mag), and secondary eclipse depth 4.39% (0.049 mag) at phase 0.50005, matching the Gaia DR3 SB1 period
  (8.29593 +/- 0.00140 d, 0.2 sigma). Pixel-level localization cleanly separates an off-target 1.22 d background
  eclipsing contaminant (ASASSN-V J064203.10-111918.5).
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- Eclipsing binary stars
- Detached binary stars
- Spectroscopic binary stars
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-11-15'
viewer: data-plot
images:
  cutout: findings/assets/tic-119301005-eclipsing-binary/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); TIC 119301005 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/tic-119301005-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded TESS light curve of TIC 119301005 (left) and zoomed primary/secondary flat-bottomed
    total eclipses (right). Residual short dips in the raw scatter come from the off-target 1.22 d background eclipsing
    binary ASASSN-V J064203.10-111918.5, cleanly separated by difference imaging.
coords:
  ra_deg: 100.499625
  dec_deg: -11.331529
  epoch_mjd: null
identifiers:
- TIC 119301005
- UCAC4 394-016428
- Gaia DR3 2954081396710806400
- 2MASS J06415990-1119536
- WISE J064159.90-111953.5
summary_rows:
- label: period
  value: 8.2961961 d
  dim: +/- 0.0000036 d (8 primary minima, S6-S110)
- label: epoch (Min I)
  value: BJD_TDB 2460304.65969
  dim: +/- 0.00036 d (HJD_UTC 2460304.65889)
- label: variability type
  value: EA
  dim: flat-bottomed total occultation; Gaia DR3 SB1
- label: TESS magnitude
  value: 9.852 - 9.948
  dim: Tmag = 9.876 (TIC v8.2)
- label: primary eclipse
  value: 6.65%
  dim: 0.075 mag; flat bottom; T14 = 0.62 d (7.5% of P)
- label: secondary eclipse
  value: 4.39%
  dim: 0.049 mag at phase 0.50005; FWHM = 0.538 d
- label: Gaia DR3 SB1
  value: 8.29593 d
  dim: +/- 0.00140 d (0.2 sigma match); Teff = 5743 K
viewer_data:
  export_pill: "P = 8.296196 d \xB7 Min I BJD 2460304.6597 \xB7 TESS S6, S33, S87, S110"
  plot:
    mode: phase
    x_label: Orbital phase (P = 8.296196 d, Min I = BJD_TDB 2460304.6597)
    y_label: 'TESS magnitude (zero point: Tmag 9.876 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 9.8371
    y_max: 9.9794
    legend_pos: bottom-right
    annotations:
    - x: 0
      y: 9.968
      text: Min I (total, 6.65%)
      align: center
    - x: 0.50005
      y: 9.945
      text: Min II (4.39%)
      align: center
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24712
        - 9.85602
      - - -0.24135
        - 9.85624
      - - -0.23558
        - 9.85624
      - - -0.22981
        - 9.85728
      - - -0.22404
        - 9.86462
      - - -0.21827
        - 9.86835
      - - -0.2125
        - 9.86806
      - - -0.20673
        - 9.86519
      - - -0.20096
        - 9.86077
      - - -0.19519
        - 9.86456
      - - -0.18942
        - 9.86939
      - - -0.18365
        - 9.86002
      - - -0.17788
        - 9.86079
      - - -0.17212
        - 9.86119
      - - -0.16635
        - 9.86319
      - - -0.16058
        - 9.8694
      - - -0.15481
        - 9.87191
      - - -0.14904
        - 9.87222
      - - -0.14327
        - 9.86535
      - - -0.1375
        - 9.86511
      - - -0.13173
        - 9.8651
      - - -0.12596
        - 9.8667
      - - -0.12019
        - 9.86775
      - - -0.11442
        - 9.86819
      - - -0.10865
        - 9.86909
      - - -0.10288
        - 9.87025
      - - -0.09712
        - 9.87069
      - - -0.09135
        - 9.87178
      - - -0.08558
        - 9.8727
      - - -0.07981
        - 9.87413
      - - -0.07404
        - 9.87481
      - - -0.06827
        - 9.87535
      - - -0.0625
        - 9.87457
      - - -0.05673
        - 9.87493
      - - -0.05096
        - 9.87684
      - - -0.04519
        - 9.87863
      - - -0.03942
        - 9.89313
      - - -0.03365
        - 9.92041
      - - -0.02788
        - 9.94365
      - - -0.02212
        - 9.94546
      - - -0.01635
        - 9.94895
      - - -0.01058
        - 9.95815
      - - -0.00481
        - 9.96054
      - - 0.00096
        - 9.9544
      - - 0.00673
        - 9.94653
      - - 0.0125
        - 9.94609
      - - 0.01827
        - 9.946
      - - 0.02404
        - 9.94464
      - - 0.02981
        - 9.93504
      - - 0.03558
        - 9.90728
      - - 0.04135
        - 9.8836
      - - 0.04712
        - 9.8781
      - - 0.05288
        - 9.87762
      - - 0.05865
        - 9.87789
      - - 0.06442
        - 9.87907
      - - 0.07019
        - 9.8791
      - - 0.07596
        - 9.88001
      - - 0.08173
        - 9.87947
      - - 0.0875
        - 9.87825
      - - 0.09327
        - 9.8788
      - - 0.09904
        - 9.87859
      - - 0.10481
        - 9.8781
      - - 0.11058
        - 9.87871
      - - 0.11635
        - 9.87769
      - - 0.12212
        - 9.87749
      - - 0.12788
        - 9.87707
      - - 0.13365
        - 9.87793
      - - 0.13942
        - 9.87792
      - - 0.14519
        - 9.87645
      - - 0.15096
        - 9.87705
      - - 0.15673
        - 9.87581
      - - 0.1625
        - 9.87495
      - - 0.16827
        - 9.87459
      - - 0.17404
        - 9.87442
      - - 0.17981
        - 9.87402
      - - 0.18558
        - 9.87363
      - - 0.19135
        - 9.87315
      - - 0.19712
        - 9.87356
      - - 0.20288
        - 9.87402
      - - 0.20865
        - 9.87358
      - - 0.21442
        - 9.87335
      - - 0.22019
        - 9.8732
      - - 0.22596
        - 9.87266
      - - 0.23173
        - 9.87268
      - - 0.2375
        - 9.87286
      - - 0.24327
        - 9.87302
      - - 0.24904
        - 9.87273
      - - 0.25481
        - 9.87243
      - - 0.26058
        - 9.87269
      - - 0.26635
        - 9.87353
      - - 0.27212
        - 9.87436
      - - 0.27788
        - 9.87415
      - - 0.28365
        - 9.87443
      - - 0.28942
        - 9.87453
      - - 0.29519
        - 9.8748
      - - 0.30096
        - 9.87544
      - - 0.30673
        - 9.87533
      - - 0.3125
        - 9.87613
      - - 0.31827
        - 9.8766
      - - 0.32404
        - 9.87749
      - - 0.32981
        - 9.87822
      - - 0.33558
        - 9.87906
      - - 0.34135
        - 9.87993
      - - 0.34712
        - 9.88033
      - - 0.35288
        - 9.8816
      - - 0.35865
        - 9.8821
      - - 0.36442
        - 9.88182
      - - 0.37019
        - 9.88252
      - - 0.37596
        - 9.88274
      - - 0.38173
        - 9.8838
      - - 0.3875
        - 9.88405
      - - 0.39327
        - 9.88467
      - - 0.39904
        - 9.88441
      - - 0.40481
        - 9.88512
      - - 0.41058
        - 9.88551
      - - 0.41635
        - 9.88565
      - - 0.42212
        - 9.88546
      - - 0.42788
        - 9.88621
      - - 0.43365
        - 9.88603
      - - 0.43942
        - 9.88576
      - - 0.44519
        - 9.88569
      - - 0.45096
        - 9.88552
      - - 0.45673
        - 9.88603
      - - 0.4625
        - 9.89346
      - - 0.46827
        - 9.90766
      - - 0.47404
        - 9.92192
      - - 0.47981
        - 9.92709
      - - 0.48558
        - 9.9278
      - - 0.49135
        - 9.92786
      - - 0.49712
        - 9.928
      - - 0.50288
        - 9.92807
      - - 0.50865
        - 9.92684
      - - 0.51442
        - 9.92553
      - - 0.52019
        - 9.92359
      - - 0.52596
        - 9.91969
      - - 0.53173
        - 9.90612
      - - 0.5375
        - 9.8915
      - - 0.54327
        - 9.88176
      - - 0.54904
        - 9.88056
      - - 0.55481
        - 9.88015
      - - 0.56058
        - 9.87917
      - - 0.56635
        - 9.8778
      - - 0.57212
        - 9.87636
      - - 0.57788
        - 9.87561
      - - 0.58365
        - 9.87455
      - - 0.58942
        - 9.87383
      - - 0.59519
        - 9.87308
      - - 0.60096
        - 9.87188
      - - 0.60673
        - 9.87083
      - - 0.6125
        - 9.87005
      - - 0.61827
        - 9.86898
      - - 0.62404
        - 9.86784
      - - 0.62981
        - 9.86817
      - - 0.63558
        - 9.86723
      - - 0.64135
        - 9.8655
      - - 0.64712
        - 9.86596
      - - 0.65288
        - 9.86446
      - - 0.65865
        - 9.86426
      - - 0.66442
        - 9.87205
      - - 0.67019
        - 9.87137
      - - 0.67596
        - 9.87056
      - - 0.68173
        - 9.86253
      - - 0.6875
        - 9.85976
      - - 0.69327
        - 9.86306
      - - 0.69904
        - 9.85957
      - - 0.70481
        - 9.85938
      - - 0.71058
        - 9.85842
      - - 0.71635
        - 9.85646
      - - 0.72212
        - 9.85601
      - - 0.72788
        - 9.85556
      - - 0.73365
        - 9.85601
      - - 0.73942
        - 9.85583
      - - 0.74519
        - 9.85576
      - - 0.75096
        - 9.85615
      - - 0.75673
        - 9.85604
      - - 0.7625
        - 9.85634
      - - 0.76827
        - 9.857
      - - 0.77404
        - 9.86109
      - - 0.77981
        - 9.86798
      - - 0.78558
        - 9.86823
      - - 0.79135
        - 9.86774
      - - 0.79712
        - 9.86139
      - - 0.80288
        - 9.8608
      - - 0.80865
        - 9.86937
      - - 0.81442
        - 9.86071
      - - 0.82019
        - 9.8603
      - - 0.82596
        - 9.86095
      - - 0.83173
        - 9.86189
      - - 0.8375
        - 9.86877
      - - 0.84327
        - 9.8718
      - - 0.84904
        - 9.87222
      - - 0.85481
        - 9.86705
      - - 0.86058
        - 9.86496
      - - 0.86635
        - 9.86546
      - - 0.87212
        - 9.86603
      - - 0.87788
        - 9.86747
      - - 0.88365
        - 9.86817
      - - 0.88942
        - 9.86853
      - - 0.89519
        - 9.87013
      - - 0.90096
        - 9.87034
      - - 0.90673
        - 9.87154
      - - 0.9125
        - 9.87227
      - - 0.91827
        - 9.87425
      - - 0.92404
        - 9.87465
      - - 0.92981
        - 9.87429
      - - 0.93558
        - 9.87461
      - - 0.94135
        - 9.87501
      - - 0.94712
        - 9.87611
      - - 0.95288
        - 9.87798
      - - 0.95865
        - 9.88597
      - - 0.96442
        - 9.90956
      - - 0.97019
        - 9.9367
      - - 0.97596
        - 9.94602
      - - 0.98173
        - 9.94614
      - - 0.9875
        - 9.95632
      - - 0.99327
        - 9.96004
      - - 0.99904
        - 9.95846
      - - 1.00481
        - 9.94737
      - - 1.01058
        - 9.94603
      - - 1.01635
        - 9.94612
      - - 1.02212
        - 9.94574
      - - 1.02788
        - 9.94175
      - - 1.03365
        - 9.91645
      - - 1.03942
        - 9.89029
      - - 1.04519
        - 9.87814
      - - 1.05096
        - 9.87813
      - - 1.05673
        - 9.87778
      - - 1.0625
        - 9.87827
      - - 1.06827
        - 9.88053
      - - 1.07404
        - 9.8802
      - - 1.07981
        - 9.87875
      - - 1.08558
        - 9.87904
      - - 1.09135
        - 9.87858
      - - 1.09712
        - 9.87862
      - - 1.10288
        - 9.87832
      - - 1.10865
        - 9.87811
      - - 1.11442
        - 9.87826
      - - 1.12019
        - 9.87738
      - - 1.12596
        - 9.87691
      - - 1.13173
        - 9.87779
      - - 1.1375
        - 9.87811
      - - 1.14327
        - 9.87655
      - - 1.14904
        - 9.87745
      - - 1.15481
        - 9.87618
      - - 1.16058
        - 9.87515
      - - 1.16635
        - 9.87473
      - - 1.17212
        - 9.87442
      - - 1.17788
        - 9.87418
      - - 1.18365
        - 9.87373
      - - 1.18942
        - 9.8729
      - - 1.19519
        - 9.87341
      - - 1.20096
        - 9.87402
      - - 1.20673
        - 9.87393
      - - 1.2125
        - 9.87335
      - - 1.21827
        - 9.87306
      - - 1.22404
        - 9.87296
      - - 1.22981
        - 9.87268
      - - 1.23558
        - 9.87294
      - - 1.24135
        - 9.87303
      - - 1.24712
        - 9.87272
---

## Evidence

TIC 119301005 (UCAC4 394-016428, Gaia DR3 2954081396710806400; Tmag = 9.88) is a G-giant eclipsing binary (Gaia GSP-Phot Teff = 5743 K) with flat-bottomed total eclipses detected across four TESS sectors (Sectors 6, 33, 87, and 110). The 8.296 d eclipsing signal matches the Gaia DR3 SB1 spectroscopic orbit (P_Gaia = 8.29593 +/- 0.00140 d, agreement 0.2 sigma) in both period and conjunction phase.

- **Homogeneous ephemeris and total eclipses.** Uniform r = 1.5 px FFI aperture photometry across Sectors 6, 33, 87, and 110 (8 primary minima) yields P = 8.2961961 +/- 0.0000036 d and Min I = BJD_TDB 2460304.65969 +/- 0.00036. Both primary (6.65 +/- 0.06%, 0.075 mag) and secondary (4.39 +/- 0.05%, 0.049 mag, phase 0.50005) eclipses show crisp flat bottoms lasting ~0.35 d inside a total duration T14 = 0.62 d (7.5% of P), demonstrating total occultation of a smaller, hotter companion.
- **Pixel-level separation of background contaminant.** TESS apertures also pick up a second 1.22 d eclipsing signal. Difference imaging localizes the 8.296 d eclipses squarely onto TIC 119301005 (depth monotonically decreasing from 6.59% at r = 0.8 px to 5.66% at r = 4.0 px, versus 3.74% centered on the 32.8" neighbor), whereas the 1.22 d signal originates off-target on the known background eclipsing binary ASASSN-V J064203.10-111918.5 (Gaia DR3 VEB).
- **Novelty (checked 2026-12-20).** Zero matches for TIC 119301005 in AAVSO VSX (36" cone), VizieR B/vsx, Gaia DR3 vari_eclipsing_binary, Prsa et al. (2022), IJspeert et al. (2021, 2024), Gao et al. (2025), ASAS-SN II/366, NASA ADS full-text (0 articles), and Skydex upstream/main.

## Measured

- **Period:** P = 8.2961961 +/- 0.0000036 d (8 homogeneous primary minima across S6-S110).
- **Reference epoch (Min I):** BJD_TDB 2460304.65969 +/- 0.00036 (HJD_UTC 2460304.65889).
- **Eclipse depths:** primary 6.65 +/- 0.06% (0.075 mag); secondary 4.39 +/- 0.05% (0.049 mag) at phase 0.50005.
- **Eclipse duration:** T14 = 0.62 d (7.5% of P), FWHM = 0.538 d, flat-bottomed totality.
- **Magnitude range:** Tmag 9.852 - 9.948 (TIC Tmag = 9.876 +/- 0.006); low-amplitude (~0.8%) out-of-eclipse modulation.

## Inferred

- Flat-bottomed eclipses of unequal depth at phase 0.0 and 0.50005 require a circular orbit in which a smaller, hotter companion passes completely behind (and across the face of) the larger G-type primary (Teff ~ 5743 K).
- The 3eRASS X-ray counterpart at the Gaia position and modest out-of-eclipse rotational/ellipsoidal modulation suggest chromospheric activity typical of close evolved binaries.

## Confidence

High for eclipsing-binary detection, flat-bottomed totality, ephemeris, on-target localization, separation of the 1.22 d background contaminant, and novelty.

## Left out

- De-blended multi-band SED and spectroscopic radial-velocity extraction of the fainter secondary component.
- Detailed spot modeling of the ~0.8% out-of-eclipse variation.

## Open questions

- Can high-resolution optical spectroscopy detect the hotter secondary lines (SB2) to measure dynamical masses of both stars directly?
- Does the ~0.8% out-of-eclipse modulation evolve in phase and amplitude across TESS sectors as expected for starspots on the G giant?

## Reproduce

1. Extract r = 1.5 px aperture photometry from TESS FFI cutouts in Sectors 6, 33, 87, and 110 centered on TIC 119301005 (masking or simultaneously fitting the off-target 1.22 d contaminant ASASSN-V J064203.10-111918.5).
2. Fold on P = 8.2961961 d, T0 = BJD_TDB 2460304.65969 to recover the flat-bottomed 6.65% primary and 4.39% secondary eclipses.
3. Machine-readable parameters are stored in findings/code/tic-119301005-eclipsing-binary/summary.json.

## Corrections

None yet.
