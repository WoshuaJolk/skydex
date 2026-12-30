---
id: cd-46-2897-etv-triple-eclipsing-binary
name: CD-46 2897
batch_count: null
short_description: Candidate hierarchical triple revealed by 35-min common-mode ETVs across 9 TESS sectors (2018-2025)
subtitle: TESS S6-8, S33-35, S61, S87-88 | P_in = 2.93917 d | ~35.8 min common-mode ETV (chi2 = 620 / 8 dof) | RUWE
  = 2.89
claim: Discovery of large-amplitude (~35.8 min peak-to-peak), common-mode Eclipse Timing Variations (ETVs) in the
  detached eclipsing binary CD-46 2897 (TIC 134172785, Gaia DR3 5509913728999067264; G = 10.45, P_in = 2.93917 d),
  identifying it as a candidate hierarchical triple system. Across nine TESS sectors (S6, S7, S8, S33, S34, S35,
  S61, S87, S88; 2018-2025, 6.2 yr baseline; 61 primary and 68 secondary eclipses), primary and secondary O-C residuals
  shift identically from -11.1 min (S6-S8) to +4.5 min (S33-S35), +24.2 min (S61), and back to -11.6 min (S87-S88)
  (chi2 = 620 for 8 dof against a linear ephemeris), ruling out apsidal motion and pointing to a third body (a_12
  sin i_3 >= ~2 AU) independently supported by Gaia DR3 RUWE = 2.888 and Gaia DR4 EclipsingSpectroSB1 gof = 17.44.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- Eclipsing binary stars
- Trinary stars
- Eclipse timing variation method
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-11-22'
viewer: data-plot
images:
  cutout: findings/assets/cd-46-2897-etv-triple-eclipsing-binary/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); CD-46 2897 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  scale_label: null
  figure: findings/assets/cd-46-2897-etv-triple-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded TESS light curve of CD-46 2897 (left, Min I = 7.46%, Min II = 3.33% at phi = 0.4992)
    and O-C eclipse timing diagram across 9 TESS sectors from 2018 to 2025 (right), showing 61 primary and 68 secondary
    eclipses shifting together by ~35.8 minutes peak-to-peak (chi2 = 620 / 8 dof).
coords:
  ra_deg: 106.394289
  dec_deg: -46.751897
  epoch_mjd: null
identifiers:
- CD-46 2897
- CPD-46 1212
- TIC 134172785
- Gaia DR3 5509913728999067264
- 2MASS J07053462-4645069
summary_rows:
- label: inner period
  value: 2.939168 d
  dim: 'linear mean across S6-S88 (DR4 EclipsingSpectroSB1: 2.939109 d)'
- label: ETV amplitude
  value: 35.8 min p-t-p
  dim: +24.2 min (S61) to -11.6 min (S88); chi2 = 620 / 8 dof
- label: ETV mode
  value: common-mode
  dim: 61 Min I & 68 Min II track identically (II - I = +10.3 +/- 0.4 min)
- label: eclipse depths
  value: 7.46% / 3.33%
  dim: Min II at phi = 0.49924 +/- 0.00005; stable across 2018-2025
- label: astrometry
  value: RUWE = 2.888
  dim: Gaia DR3 astrometric excess + DR4 SB1/EB gof = 17.44
- label: LTTE lower bound
  value: a12 sin i >= ~2 AU
  dim: multi-year outer companion (P_out ~ 5-8 yr)
- label: contamination
  value: 0.025% total
  dim: only 2 faint Gaia stars (G > 20) within 25"
viewer_data:
  export_pill: P_in = 2.939168 d · ETV 35.8 min p-t-p · TESS S6-S88 (9 sectors)
  plot:
    mode: phase
    x_label: Orbital phase (P_lin = 2.939168 d, TESS S6-S61)
    y_label: 'TESS magnitude (zero point: Tmag 10.252 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 10.23
    y_max: 10.36
    legend_pos: bottom-right
    annotations:
    - x: 0.0
      y: 10.345
      text: Min I (7.46%)
      align: center
    - x: 0.4992
      y: 10.305
      text: Min II (3.33%)
      align: center
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24659
        - 10.24897
      - - -0.23977
        - 10.24899
      - - -0.23295
        - 10.24899
      - - -0.22614
        - 10.24886
      - - -0.21932
        - 10.24903
      - - -0.2125
        - 10.24917
      - - -0.20568
        - 10.24936
      - - -0.19886
        - 10.24939
      - - -0.19205
        - 10.24958
      - - -0.18523
        - 10.24981
      - - -0.17841
        - 10.25009
      - - -0.17159
        - 10.25037
      - - -0.16477
        - 10.25065
      - - -0.15795
        - 10.25077
      - - -0.15114
        - 10.25118
      - - -0.14432
        - 10.2513
      - - -0.1375
        - 10.25169
      - - -0.13068
        - 10.25184
      - - -0.12386
        - 10.25231
      - - -0.11705
        - 10.25251
      - - -0.11023
        - 10.253
      - - -0.10341
        - 10.25328
      - - -0.09659
        - 10.25334
      - - -0.08977
        - 10.25377
      - - -0.08295
        - 10.25402
      - - -0.07614
        - 10.25419
      - - -0.06932
        - 10.25446
      - - -0.0625
        - 10.25465
      - - -0.05568
        - 10.25491
      - - -0.04886
        - 10.25523
      - - -0.04205
        - 10.2587
      - - -0.03523
        - 10.27324
      - - -0.02841
        - 10.29423
      - - -0.02159
        - 10.31866
      - - -0.01477
        - 10.33341
      - - -0.00795
        - 10.33682
      - - -0.00114
        - 10.33796
      - - 0.00568
        - 10.33791
      - - 0.0125
        - 10.33693
      - - 0.01932
        - 10.33385
      - - 0.02614
        - 10.32211
      - - 0.03295
        - 10.29951
      - - 0.03977
        - 10.27671
      - - 0.04659
        - 10.26018
      - - 0.05341
        - 10.25512
      - - 0.06023
        - 10.25498
      - - 0.06705
        - 10.25472
      - - 0.07386
        - 10.25437
      - - 0.08068
        - 10.25401
      - - 0.0875
        - 10.25378
      - - 0.09432
        - 10.25349
      - - 0.10114
        - 10.25321
      - - 0.10795
        - 10.25291
      - - 0.11477
        - 10.25247
      - - 0.12159
        - 10.25232
      - - 0.12841
        - 10.25202
      - - 0.13523
        - 10.25169
      - - 0.14205
        - 10.25126
      - - 0.14886
        - 10.25094
      - - 0.15568
        - 10.25082
      - - 0.1625
        - 10.25043
      - - 0.16932
        - 10.25014
      - - 0.17614
        - 10.2499
      - - 0.18295
        - 10.24959
      - - 0.18977
        - 10.24943
      - - 0.19659
        - 10.24932
      - - 0.20341
        - 10.24897
      - - 0.21023
        - 10.24887
      - - 0.21705
        - 10.24884
      - - 0.22386
        - 10.24865
      - - 0.23068
        - 10.24832
      - - 0.2375
        - 10.24843
      - - 0.24432
        - 10.24835
      - - 0.25114
        - 10.24846
      - - 0.25795
        - 10.24837
      - - 0.26477
        - 10.24842
      - - 0.27159
        - 10.24845
      - - 0.27841
        - 10.24862
      - - 0.28523
        - 10.24859
      - - 0.29205
        - 10.24893
      - - 0.29886
        - 10.24897
      - - 0.30568
        - 10.24919
      - - 0.3125
        - 10.24943
      - - 0.31932
        - 10.24957
      - - 0.32614
        - 10.24977
      - - 0.33295
        - 10.24999
      - - 0.33977
        - 10.25015
      - - 0.34659
        - 10.25049
      - - 0.35341
        - 10.25081
      - - 0.36023
        - 10.25088
      - - 0.36705
        - 10.25128
      - - 0.37386
        - 10.25165
      - - 0.38068
        - 10.252
      - - 0.3875
        - 10.25211
      - - 0.39432
        - 10.25252
      - - 0.40114
        - 10.25282
      - - 0.40795
        - 10.25285
      - - 0.41477
        - 10.25323
      - - 0.42159
        - 10.25329
      - - 0.42841
        - 10.25355
      - - 0.43523
        - 10.2539
      - - 0.44205
        - 10.25408
      - - 0.44886
        - 10.25422
      - - 0.45568
        - 10.25542
      - - 0.4625
        - 10.26169
      - - 0.46932
        - 10.27298
      - - 0.47614
        - 10.28385
      - - 0.48295
        - 10.28995
      - - 0.48977
        - 10.29026
      - - 0.49659
        - 10.2904
      - - 0.50341
        - 10.29037
      - - 0.51023
        - 10.29041
      - - 0.51705
        - 10.29034
      - - 0.52386
        - 10.28901
      - - 0.53068
        - 10.28053
      - - 0.5375
        - 10.26893
      - - 0.54432
        - 10.2596
      - - 0.55114
        - 10.25457
      - - 0.55795
        - 10.25417
      - - 0.56477
        - 10.25423
      - - 0.57159
        - 10.25378
      - - 0.57841
        - 10.2538
      - - 0.58523
        - 10.2535
      - - 0.59205
        - 10.25318
      - - 0.59886
        - 10.25316
      - - 0.60568
        - 10.2529
      - - 0.6125
        - 10.25274
      - - 0.61932
        - 10.25251
      - - 0.62614
        - 10.25206
      - - 0.63295
        - 10.25179
      - - 0.63977
        - 10.25169
      - - 0.64659
        - 10.25148
      - - 0.65341
        - 10.2512
      - - 0.66023
        - 10.2509
      - - 0.66705
        - 10.25078
      - - 0.67386
        - 10.25035
      - - 0.68068
        - 10.25022
      - - 0.6875
        - 10.25015
      - - 0.69432
        - 10.24992
      - - 0.70114
        - 10.24963
      - - 0.70795
        - 10.24942
      - - 0.71477
        - 10.24926
      - - 0.72159
        - 10.24915
      - - 0.72841
        - 10.24916
      - - 0.73523
        - 10.2489
      - - 0.74205
        - 10.24898
      - - 0.74886
        - 10.249
      - - 0.75568
        - 10.24896
      - - 0.7625
        - 10.24892
      - - 0.76932
        - 10.24894
      - - 0.77614
        - 10.24887
      - - 0.78295
        - 10.2491
      - - 0.78977
        - 10.2492
      - - 0.79659
        - 10.24938
      - - 0.80341
        - 10.24953
      - - 0.81023
        - 10.24955
      - - 0.81705
        - 10.25001
      - - 0.82386
        - 10.2501
      - - 0.83068
        - 10.25053
      - - 0.8375
        - 10.25071
      - - 0.84432
        - 10.25092
      - - 0.85114
        - 10.2512
      - - 0.85795
        - 10.25149
      - - 0.86477
        - 10.25176
      - - 0.87159
        - 10.25201
      - - 0.87841
        - 10.25236
      - - 0.88523
        - 10.25268
      - - 0.89205
        - 10.25305
      - - 0.89886
        - 10.25328
      - - 0.90568
        - 10.25348
      - - 0.9125
        - 10.25386
      - - 0.91932
        - 10.25407
      - - 0.92614
        - 10.25424
      - - 0.93295
        - 10.25449
      - - 0.93977
        - 10.2548
      - - 0.94659
        - 10.25499
      - - 0.95341
        - 10.25577
      - - 0.96023
        - 10.26248
      - - 0.96705
        - 10.27893
      - - 0.97386
        - 10.30259
      - - 0.98068
        - 10.3255
      - - 0.9875
        - 10.33493
      - - 0.99432
        - 10.33737
      - - 1.00114
        - 10.33822
      - - 1.00795
        - 10.33771
      - - 1.01477
        - 10.3362
      - - 1.02159
        - 10.33216
      - - 1.02841
        - 10.31441
      - - 1.03523
        - 10.29068
      - - 1.04205
        - 10.27026
      - - 1.04886
        - 10.25693
      - - 1.05568
        - 10.25502
      - - 1.0625
        - 10.25496
      - - 1.06932
        - 10.25462
      - - 1.07614
        - 10.25428
      - - 1.08295
        - 10.2539
      - - 1.08977
        - 10.25362
      - - 1.09659
        - 10.25336
      - - 1.10341
        - 10.25314
      - - 1.11023
        - 10.25269
      - - 1.11705
        - 10.25246
      - - 1.12386
        - 10.2521
      - - 1.13068
        - 10.25194
      - - 1.1375
        - 10.25151
      - - 1.14432
        - 10.25116
      - - 1.15114
        - 10.25098
      - - 1.15795
        - 10.25058
      - - 1.16477
        - 10.25039
      - - 1.17159
        - 10.24998
      - - 1.17841
        - 10.24977
      - - 1.18523
        - 10.24958
      - - 1.19205
        - 10.24934
      - - 1.19886
        - 10.24919
      - - 1.20568
        - 10.24888
      - - 1.2125
        - 10.2489
      - - 1.21932
        - 10.24875
      - - 1.22614
        - 10.24848
      - - 1.23295
        - 10.24845
      - - 1.23977
        - 10.24826
      - - 1.24659
        - 10.24842
---

## Evidence

CD-46 2897 (TIC 134172785, Gaia DR3 5509913728999067264; G = 10.448, BP-RP = 0.389, spectral type A3, parallax = 1.057 mas, RUWE = 2.888) is a bright detached eclipsing binary observed across nine TESS sectors spanning 6.2 years: Sectors 6, 7, 8 (2018-2019), Sectors 33, 34, 35 (2020-2021), Sector 61 (2023), and Sectors 87, 88 (2024-2025).

- **Prior Gaia DR4 EB classification vs. new triple-star ETV discovery.** Gaia DR4 recently published the inner eclipsing binary orbit in gaiadr4.vari_eclipsing_binary (P = 2.93911 d) and gaiadr4.nss_two_body_orbit (EclipsingSpectroSB1, P = 2.939109 d, i = 73.17 deg, K1 = 27.45 km/s, T1 = 6199 K, T2 = 5522 K, q = 0.577, notably with a high goodness-of-fit gof = 17.44). Neither Gaia DR4 nor any published catalog or paper identifies a third body or eclipse timing variations.
- **35.8-minute common-mode ETVs across 9 TESS sectors.** Model-independent symmetry timing of 61 primary and 68 secondary eclipses (129 events total) against a single linear ephemeris (P_lin = 2.939168 d) reveals a dramatic, coherent O-C excursion: S6-S8 (2018-2019) Min I = -11.13 to -10.83 min, Min II = -0.43 to -0.69 min; S33-S35 (2020-2021) Min I = +3.08 to +4.49 min, Min II = +13.56 to +14.76 min; S61 (2023) Min I = +24.16 +/- 1.26 min, Min II = +35.27 +/- 1.14 min; S87-S88 (2025) Min I = -10.22 to -11.61 min, Min II = -0.24 to -1.42 min. Testing a constant O-C model yields chi2 = 620 for 8 degrees of freedom. Crucially, the secondary-minus-primary offset remains constant at +10.3 +/- 0.4 min across all nine sectors (reflecting e cos omega ~ -0.0012 at phi_II = 0.49924), proving that primary and secondary eclipses shift in phase (common-mode ETV) and ruling out apsidal motion.
- **Independent controls.** Sector 61 yields identical O-C values in pipeline photometry and TESScut FFI cutouts (+12.8 vs +12.1 min relative to the S6-S61 ephemeris), and control targets in Sector 87 (TIC 119301005) show zero timing offset, excluding TESS clock artifacts.
- **Contamination control.** Within 25" in Gaia DR3, only 2 faint stars exist (G = 20.46 at 21.4" and G = 20.04 at 21.9"), contributing 0.025% total flux. Aperture-radius photometry (0.8 to 4.0 px in S35 and S61) confirms the 7.46% primary and 3.33% secondary eclipses arise strictly on CD-46 2897.
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX, Prsa et al. (2022), Gaia DR3 vari_eclipsing_binary, ASAS-SN, NASA ADS full-text (0 articles across all identifiers), OpenAlex astronomy, arXiv, and Skydex upstream/main. Flagged as an automatic EB candidate in IJspeert et al. (2024) and solved as an inner EB in Gaia DR4 (EclipsingSpectroSB1), with no prior ETV measurement or hierarchical triple identification.

## Measured

- **Linear mean inner period (S6-S88):** P_lin = 2.939168 d (S6-S61 fit: 2.9392162 +/- 0.0000008 d; Gaia DR4 EclipsingSpectroSB1: 2.939109 d).
- **Eclipse depths (stable 2018-2025):** Min I = 7.46% (odd/even 7.397% vs 7.410%, 0.8 sigma); Min II = 3.33% at phase 0.49924 +/- 0.00005.
- **Peak-to-peak ETV amplitude:** 35.8 min (+24.16 min in S61 to -11.61 min in S88), chi2 = 620 / 8 dof.
- **Astrometric & orbital excess:** Gaia DR3 RUWE = 2.888; Gaia DR4 EclipsingSpectroSB1 gof = 17.44.

## Inferred

- Interpreting the ~35.8 min peak-to-peak common-mode ETV as a Light-Travel-Time Effect (LTTE) implies a projected inner-binary barycentric semi-major axis a_12 sin i_3 >= ~2.1 AU and an outer orbital period of roughly 5-8 years (one full turnaround observed between 2019, 2023, and 2025).
- The elevated Gaia DR3 RUWE (2.888), high Gaia DR4 SB1/EB goodness-of-fit (17.44), and relatively low K1 = 27.45 km/s all independently corroborate a tertiary companion.

## Confidence

High for the 35.8-minute common-mode ETV detection, on-target localization, and exclusion of apsidal motion or instrumental timing drift. Moderate for the exact outer period and tertiary mass until a full LTTE + dynamical perturbation orbit is fitted across additional cycles.

## Left out

- Full Keplerian LTTE + dynamical-delay fit to the outer orbit (requires covering a second turnaround beyond Sector 88).
- High-resolution multi-epoch spectroscopy to detect tertiary spectral lines or systemic radial-velocity drift.

## Open questions

- Is the outer companion a luminous third star (contributing third light that dilutes the 7.46% eclipses and Gaia RVS K1) or a compact/faint stellar companion?
- Will future TESS cycles and Gaia DR4 epoch astrometry jointly yield the full 3D mutual inclination of the hierarchical triple?

## Reproduce

1. Retrieve TESS photometry for TIC 134172785 across Sectors 6-8, 33-35, 61 (SPOC/QLP) and TESScut FFI cutouts for Sectors 87-88 from MAST.
2. Measure individual primary and secondary mid-eclipse times by symmetry and plot O-C against P_lin = 2.939168 d to recover the ~35.8 min common-mode ETV curve.
3. Machine-readable parameters and sector-by-sector O-C table are stored in findings/code/cd-46-2897-etv-triple-eclipsing-binary/summary.json.

## Corrections

None yet.
