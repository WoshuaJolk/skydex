---
id: tyc-1716-599-1-eclipsing-binary
name: TYC 1716-599-1
batch_count: null
short_description: Detached circular eclipsing binary (P = 2.4456 d) matched to a Gaia DR3 SB2 orbit, found in TESS
subtitle: TESS-SPOC S56 & S83 | P = 2.445580 d | primary 11.5%, secondary 8.6% at phase 0.5001 | Gaia DR3 SB2
claim: Candidate first identification of TYC 1716-599-1 (TIC 243126121, Gaia DR3 2825104215999846144; Tmag = 9.97,
  V = 10.54) as a detached, circular eclipsing binary (EA) in TESS-SPOC photometry (Sectors 56 and 83). Primary
  eclipses of 11.5% depth (0.140 mag) and secondary eclipses of 8.6% depth (0.105 mag) at phase 0.50009 +/- 0.00005
  recur with P = 2.4455798 +/- 0.0000003 d, matching the Gaia DR3 SB2 spectroscopic binary (P_Gaia = 2.44592 d)
  which has no eclipsing classification in VSX, Gaia vari_eclipsing_binary, or published literature.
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
  cutout: findings/assets/tyc-1716-599-1-eclipsing-binary/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); TYC 1716-599-1 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/tyc-1716-599-1-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded TESS-SPOC light curve of TYC 1716-599-1 across Sectors 56 and 83 (left) and zoomed
    primary vs. secondary eclipse profiles (right), confirming equal-duration circular detached eclipses.
coords:
  ra_deg: 350.602274
  dec_deg: 19.388715
  epoch_mjd: null
identifiers:
- TYC 1716-599-1
- TIC 243126121
- Gaia DR3 2825104215999846144
- 2MASS J23222454+1923193
- GSC 01716-00599
summary_rows:
- label: period
  value: 2.4455798 d
  dim: +/- 0.0000003 d (19 primary minima; 20 q=0 primaries)
- label: epoch (Min I)
  value: BJD_TDB 2460119.04969
  dim: +/- 0.00004 d (HJD_UTC 2460119.04894)
- label: variability type
  value: EA
  dim: detached circular eclipsing binary; Gaia DR3 SB2
- label: TESS magnitude
  value: 9.96 - 10.11
  dim: Tmag = 9.97; V = 10.54 (Tycho-2)
- label: primary eclipse
  value: 11.5%
  dim: 0.140 mag; FWHM 1.90 h; T14 ~ 0.13-0.28 d
- label: secondary eclipse
  value: 8.6%
  dim: 0.105 mag at phase 0.50009 +/- 0.00005; FWHM 1.90 h
- label: localization
  value: 0.03 px offset
  dim: difference-image centroid on target (S56 & S83)
viewer_data:
  export_pill: "P = 2.445580 d \xB7 Min I BJD 2460119.0497 \xB7 TESS-SPOC S56 & S83"
  plot:
    mode: phase
    x_label: Orbital phase (P = 2.445580 d, Min I = BJD_TDB 2460119.0497)
    y_label: 'TESS magnitude (zero point: Tmag 9.969 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 9.9366
    y_max: 10.1331
    legend_pos: bottom-right
    annotations:
    - x: 0
      y: 10.122
      text: Min I (11.5%)
      align: center
    - x: 0.5001
      y: 10.095
      text: Min II (8.6%, phi=0.5001)
      align: center
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24712
        - 9.96373
      - - -0.24135
        - 9.96368
      - - -0.23558
        - 9.9635
      - - -0.22981
        - 9.96279
      - - -0.22404
        - 9.96257
      - - -0.21827
        - 9.9632
      - - -0.2125
        - 9.96335
      - - -0.20673
        - 9.96246
      - - -0.20096
        - 9.96311
      - - -0.19519
        - 9.96252
      - - -0.18942
        - 9.96278
      - - -0.18365
        - 9.963
      - - -0.17788
        - 9.96283
      - - -0.17212
        - 9.96284
      - - -0.16635
        - 9.96283
      - - -0.16058
        - 9.96369
      - - -0.15481
        - 9.96304
      - - -0.14904
        - 9.96342
      - - -0.14327
        - 9.96341
      - - -0.1375
        - 9.96434
      - - -0.13173
        - 9.9646
      - - -0.12596
        - 9.96377
      - - -0.12019
        - 9.96423
      - - -0.11442
        - 9.96432
      - - -0.10865
        - 9.96443
      - - -0.10288
        - 9.96528
      - - -0.09712
        - 9.96563
      - - -0.09135
        - 9.96609
      - - -0.08558
        - 9.96637
      - - -0.07981
        - 9.96685
      - - -0.07404
        - 9.96736
      - - -0.06827
        - 9.96772
      - - -0.0625
        - 9.96799
      - - -0.05673
        - 9.96868
      - - -0.05096
        - 9.9691
      - - -0.04519
        - 9.96985
      - - -0.03942
        - 9.97019
      - - -0.03365
        - 9.97041
      - - -0.02788
        - 9.97086
      - - -0.02212
        - 9.98727
      - - -0.01635
        - 10.02503
      - - -0.01058
        - 10.06569
      - - -0.00481
        - 10.09638
      - - 0.00096
        - 10.10705
      - - 0.00673
        - 10.09417
      - - 0.0125
        - 10.06299
      - - 0.01827
        - 10.02225
      - - 0.02404
        - 9.98579
      - - 0.02981
        - 9.97055
      - - 0.03558
        - 9.97005
      - - 0.04135
        - 9.97006
      - - 0.04712
        - 9.97
      - - 0.05288
        - 9.9698
      - - 0.05865
        - 9.97017
      - - 0.06442
        - 9.97018
      - - 0.07019
        - 9.96995
      - - 0.07596
        - 9.97009
      - - 0.08173
        - 9.96985
      - - 0.0875
        - 9.96979
      - - 0.09327
        - 9.96964
      - - 0.09904
        - 9.96955
      - - 0.10481
        - 9.96945
      - - 0.11058
        - 9.96958
      - - 0.11635
        - 9.96934
      - - 0.12212
        - 9.96908
      - - 0.12788
        - 9.96933
      - - 0.13365
        - 9.96915
      - - 0.13942
        - 9.96921
      - - 0.14519
        - 9.96924
      - - 0.15096
        - 9.96892
      - - 0.15673
        - 9.96897
      - - 0.1625
        - 9.96928
      - - 0.16827
        - 9.96934
      - - 0.17404
        - 9.9693
      - - 0.17981
        - 9.96919
      - - 0.18558
        - 9.96921
      - - 0.19135
        - 9.96919
      - - 0.19712
        - 9.96916
      - - 0.20288
        - 9.96888
      - - 0.20865
        - 9.96887
      - - 0.21442
        - 9.96889
      - - 0.22019
        - 9.96885
      - - 0.22596
        - 9.96881
      - - 0.23173
        - 9.96894
      - - 0.2375
        - 9.96851
      - - 0.24327
        - 9.96887
      - - 0.24904
        - 9.96874
      - - 0.25481
        - 9.9685
      - - 0.26058
        - 9.96886
      - - 0.26635
        - 9.96869
      - - 0.27212
        - 9.9688
      - - 0.27788
        - 9.96857
      - - 0.28365
        - 9.96906
      - - 0.28942
        - 9.96895
      - - 0.29519
        - 9.96895
      - - 0.30096
        - 9.96908
      - - 0.30673
        - 9.96864
      - - 0.3125
        - 9.96867
      - - 0.31827
        - 9.96917
      - - 0.32404
        - 9.96871
      - - 0.32981
        - 9.96949
      - - 0.33558
        - 9.96925
      - - 0.34135
        - 9.96964
      - - 0.34712
        - 9.96972
      - - 0.35288
        - 9.96989
      - - 0.35865
        - 9.97047
      - - 0.36442
        - 9.97044
      - - 0.37019
        - 9.97066
      - - 0.37596
        - 9.97069
      - - 0.38173
        - 9.9716
      - - 0.3875
        - 9.97142
      - - 0.39327
        - 9.97208
      - - 0.39904
        - 9.97193
      - - 0.40481
        - 9.9722
      - - 0.41058
        - 9.97216
      - - 0.41635
        - 9.97255
      - - 0.42212
        - 9.97224
      - - 0.42788
        - 9.97297
      - - 0.43365
        - 9.97305
      - - 0.43942
        - 9.97312
      - - 0.44519
        - 9.97278
      - - 0.45096
        - 9.97305
      - - 0.45673
        - 9.97323
      - - 0.4625
        - 9.97257
      - - 0.46827
        - 9.97321
      - - 0.47404
        - 9.97593
      - - 0.47981
        - 9.99514
      - - 0.48558
        - 10.0229
      - - 0.49135
        - 10.05019
      - - 0.49712
        - 10.06913
      - - 0.50288
        - 10.07096
      - - 0.50865
        - 10.05586
      - - 0.51442
        - 10.03035
      - - 0.52019
        - 10.00117
      - - 0.52596
        - 9.9776
      - - 0.53173
        - 9.97274
      - - 0.5375
        - 9.97219
      - - 0.54327
        - 9.97183
      - - 0.54904
        - 9.97156
      - - 0.55481
        - 9.9715
      - - 0.56058
        - 9.97159
      - - 0.56635
        - 9.97097
      - - 0.57212
        - 9.97086
      - - 0.57788
        - 9.97054
      - - 0.58365
        - 9.97043
      - - 0.58942
        - 9.97019
      - - 0.59519
        - 9.96999
      - - 0.60096
        - 9.96971
      - - 0.60673
        - 9.96925
      - - 0.6125
        - 9.96867
      - - 0.61827
        - 9.96882
      - - 0.62404
        - 9.96882
      - - 0.62981
        - 9.96839
      - - 0.63558
        - 9.96808
      - - 0.64135
        - 9.96807
      - - 0.64712
        - 9.96726
      - - 0.65288
        - 9.96734
      - - 0.65865
        - 9.96719
      - - 0.66442
        - 9.96666
      - - 0.67019
        - 9.9665
      - - 0.67596
        - 9.96621
      - - 0.68173
        - 9.96646
      - - 0.6875
        - 9.9662
      - - 0.69327
        - 9.96606
      - - 0.69904
        - 9.9655
      - - 0.70481
        - 9.96513
      - - 0.71058
        - 9.96488
      - - 0.71635
        - 9.96489
      - - 0.72212
        - 9.96457
      - - 0.72788
        - 9.96431
      - - 0.73365
        - 9.96401
      - - 0.73942
        - 9.96366
      - - 0.74519
        - 9.96358
      - - 0.75096
        - 9.96387
      - - 0.75673
        - 9.96357
      - - 0.7625
        - 9.96384
      - - 0.76827
        - 9.96319
      - - 0.77404
        - 9.96255
      - - 0.77981
        - 9.96334
      - - 0.78558
        - 9.96303
      - - 0.79135
        - 9.9626
      - - 0.79712
        - 9.9629
      - - 0.80288
        - 9.96303
      - - 0.80865
        - 9.96275
      - - 0.81442
        - 9.96269
      - - 0.82019
        - 9.96305
      - - 0.82596
        - 9.96278
      - - 0.83173
        - 9.96324
      - - 0.8375
        - 9.96301
      - - 0.84327
        - 9.96339
      - - 0.84904
        - 9.96316
      - - 0.85481
        - 9.96338
      - - 0.86058
        - 9.96389
      - - 0.86635
        - 9.9646
      - - 0.87212
        - 9.96407
      - - 0.87788
        - 9.96425
      - - 0.88365
        - 9.96424
      - - 0.88942
        - 9.96422
      - - 0.89519
        - 9.96541
      - - 0.90096
        - 9.96546
      - - 0.90673
        - 9.96601
      - - 0.9125
        - 9.96602
      - - 0.91827
        - 9.96654
      - - 0.92404
        - 9.96706
      - - 0.92981
        - 9.96753
      - - 0.93558
        - 9.96794
      - - 0.94135
        - 9.96849
      - - 0.94712
        - 9.96887
      - - 0.95288
        - 9.96964
      - - 0.95865
        - 9.9701
      - - 0.96442
        - 9.97034
      - - 0.97019
        - 9.97028
      - - 0.97596
        - 9.97868
      - - 0.98173
        - 10.01153
      - - 0.9875
        - 10.05332
      - - 0.99327
        - 10.08749
      - - 0.99904
        - 10.10551
      - - 1.00481
        - 10.10062
      - - 1.01058
        - 10.07528
      - - 1.01635
        - 10.03602
      - - 1.02212
        - 9.99662
      - - 1.02788
        - 9.9721
      - - 1.03365
        - 9.97004
      - - 1.03942
        - 9.97006
      - - 1.04519
        - 9.9698
      - - 1.05096
        - 9.96996
      - - 1.05673
        - 9.97012
      - - 1.0625
        - 9.97008
      - - 1.06827
        - 9.9702
      - - 1.07404
        - 9.96994
      - - 1.07981
        - 9.9699
      - - 1.08558
        - 9.96994
      - - 1.09135
        - 9.96977
      - - 1.09712
        - 9.96954
      - - 1.10288
        - 9.96952
      - - 1.10865
        - 9.9696
      - - 1.11442
        - 9.96944
      - - 1.12019
        - 9.96905
      - - 1.12596
        - 9.96928
      - - 1.13173
        - 9.96897
      - - 1.1375
        - 9.96924
      - - 1.14327
        - 9.96939
      - - 1.14904
        - 9.96896
      - - 1.15481
        - 9.96908
      - - 1.16058
        - 9.96901
      - - 1.16635
        - 9.96938
      - - 1.17212
        - 9.96945
      - - 1.17788
        - 9.96921
      - - 1.18365
        - 9.96915
      - - 1.18942
        - 9.96919
      - - 1.19519
        - 9.96926
      - - 1.20096
        - 9.96893
      - - 1.20673
        - 9.969
      - - 1.2125
        - 9.96896
      - - 1.21827
        - 9.96882
      - - 1.22404
        - 9.96887
      - - 1.22981
        - 9.969
      - - 1.23558
        - 9.96858
      - - 1.24135
        - 9.96871
      - - 1.24712
        - 9.96866
---

## Evidence

TYC 1716-599-1 (TIC 243126121, Gaia DR3 2825104215999846144) is a bright (Tmag = 9.97, V = 10.54) detached eclipsing binary identified by cross-matching Gaia DR3 non-single-star spectroscopic binaries against TESS-SPOC photometry. Across TESS Sectors 56 and 83 (19,117 normalized cadences), the system shows 20 quality-0 primary eclipses (11.5% median depth, 0.140 mag) and 16 quality-0 secondary eclipses (8.6% median depth, 0.105 mag) with a clean out-of-eclipse baseline.

- **Ephemeris and circularity.** Weighted linear timing of 19 primary minima yields P = 2.4455798 +/- 0.0000003 d and Min I = BJD_TDB 2460119.04969 +/- 0.00004 (O-C RMS = 0.31 min). Seventeen secondary minima fall at phase 0.50009 +/- 0.00005 (e cos omega = 0.00015 +/- 0.00008), with identical FWHM for primary (1.90 h) and secondary (1.90 h) eclipses, confirming a circular orbit.
- **Pixel localization.** In-eclipse minus out-of-eclipse difference images in Sector 56 yield a centroid offset of (0.008, 0.026) px (~0.03 px total) from the Gaia position of TYC 1716-599-1. Aperture photometry depth decreases monotonically from 10.7% (r = 0.8 px) to 8.3% (r = 4.0 px), ruling out nearby stars.
- **Artifact rejection.** P = 2.446 d is far from the 13.7 d TESS orbital period; all counted eclipses occur on QUALITY = 0 cadences away from momentum dumps and sector edges.
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX (36" cone), VizieR B/vsx, Gaia DR3 vari_eclipsing_binary, Prsa et al. (2022), IJspeert et al. (2021, 2024), Gao et al. (2025), ASAS-SN II/366, NASA ADS full-text (0 articles across all identifiers), and Skydex upstream/main. Gaia DR3 catalogues the star solely as an SB2 spectroscopic binary (I/357, P = 2.44592 d) with no eclipsing classification.

## Measured

- **Period:** P = 2.4455798 +/- 0.0000003 d (S56 alone: 2.445592 +/- 0.000013 d; S83 alone: 2.445496 +/- 0.000018 d).
- **Reference epoch (Min I):** BJD_TDB 2460119.04969 +/- 0.00004 (HJD_UTC 2460119.04894).
- **Eclipse depths (folded median):** primary 11.5% (12.1% at minimum, 0.140 mag); secondary 8.6% (9.2% at minimum, 0.105 mag).
- **Secondary phase:** 0.50009 +/- 0.00005; primary and secondary FWHM both 1.90 h.
- **Magnitude range:** Tmag 9.96 - 10.11 (V = 10.54 Tycho-2, 10.57 APASS).

## Inferred

- A rapid detached binary fit to the normalized TESS light curve yields r1/a ~ 0.133, radius ratio k = R2/R1 ~ 0.72 +/- 0.04, inclination i = 81.6 +/- 0.1 deg, and surface-brightness ratio J = 0.63 +/- 0.02, with low-level out-of-eclipse modulation (~0.2%) consistent with starspots or ellipsoidal/reflection effects.
- The TESS eclipsing period is physically identified with the Gaia DR3 SB2 binary orbit (offset 0.00034 d, reflecting the shorter Gaia RVS baseline and period precision).

## Confidence

High for eclipsing-binary detection, ephemeris, circularity, on-target localization, and novelty. Moderate for the photometric radius ratio k, which is partially degenerate in partial eclipses without joint SB2 radial-velocity modeling.

## Left out

- Joint dynamical mass-radius solution combining TESS photometry with ground-based high-resolution SB2 radial velocities.
- Long-term O-C eclipse timing variation monitoring beyond Sectors 56 and 83.

## Open questions

- Does the slight period difference between S56, S83, and Gaia DR3 SB2 reflect a real long-term eclipse timing variation (e.g., from a wide tertiary companion) or spot-induced timing jitter?
- What are the exact component masses and radii from a simultaneous SB2 radial-velocity and TESS light-curve fit?

## Reproduce

1. Retrieve TESS-SPOC light curves (Sectors 56 and 83) for TIC 243126121 from MAST and filter to QUALITY == 0.
2. Fold on P = 2.44557984 d, T0 = BTJD 3119.049686 (BJD_TDB 2460119.04969) to recover the 11.5% primary and 8.6% secondary eclipses.
3. Machine-readable parameters are stored in findings/code/tyc-1716-599-1-eclipsing-binary/summary.json.

## Corrections

None yet.
