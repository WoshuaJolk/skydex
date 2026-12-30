---
id: bd-42-3880-eccentric-heartbeat-eb
name: BD+42 3880
batch_count: null
short_description: Eccentric eclipsing heartbeat binary (P = 14.3509 d, e = 0.47, secondary at phase 0.758) in TESS
subtitle: TESS S41, 55-56, 75-76, 82-83 | P = 14.350940 d | e = 0.47 | primary 5.8%, secondary 1.35% (phi=0.758)
  + heartbeat
claim: Candidate first identification of BD+42 3880 (TIC 353453805, Gaia DR3 2066657521752860544; Tmag = 9.48) as
  an eccentric detached eclipsing heartbeat binary (EA+HB) in seven TESS sectors (S41, 55, 56, 75, 76, 82, 83; 63,080
  cadences). Primary eclipses (5.8% depth, FWHM = 5.04 h) recur with P = 14.350940 +/- 0.000011 d, with secondary
  eclipses (1.35% depth, FWHM = 4.20 h) displaced to phase 0.75797 +/- 0.00004 (e cos omega = 0.402, e = 0.469)
  and a +0.47% periastron heartbeat brightening near phase -0.107. While TESS confirms the Gaia DR3 SB2 eccentricity
  (e = 0.475), the photometric flux ratio (2-5%) and omega = 329 deg disagree with the Gaia SB2 solution (omega
  = 24 deg, K1 = 86.6, K2 = 75.6 km/s), pointing to a mis-assigned Gaia SB2 secondary or a hierarchical triple.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- Eclipsing binary stars
- Detached binary stars
- Heartbeat stars
- Spectroscopic binary stars
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-11-15'
viewer: data-plot
images:
  cutout: findings/assets/bd-42-3880-eccentric-heartbeat-eb/cutout.webp
  cutout_label: DSS2 red, 4' x 4' (N up, E left); BD+42 3880 at centre
  fov_arcsec: 240
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  scale_label: null
  figure: findings/assets/bd-42-3880-eccentric-heartbeat-eb/lightcurve.webp
  figure_caption: Phase-folded TESS light curve of BD+42 3880 across 7 sectors (left) and zoomed primary vs. secondary
    eclipse profiles (right), highlighting the strongly displaced secondary eclipse at phase 0.758 (e = 0.47) and
    the +0.47% periastron heartbeat brightening near phase -0.107.
coords:
  ra_deg: 312.474658
  dec_deg: 42.837166
  epoch_mjd: null
identifiers:
- BD+42 3880
- TIC 353453805
- Gaia DR3 2066657521752860544
- 2MASS J20495391+4250137
summary_rows:
- label: period
  value: 14.350940 d
  dim: +/- 0.000011 d (11 primary, 14 secondary minima)
- label: epoch (Min I)
  value: BJD_TDB 2460237.26931
  dim: +/- 0.00023 d (7 TESS sectors, S41-S83)
- label: variability type
  value: EA+HB
  dim: eccentric detached EB (e = 0.47) + periastron heartbeat
- label: primary eclipse
  value: 5.8%
  dim: 5.58-5.71% per sector; FWHM = 5.04 h
- label: secondary eclipse
  value: 1.35% at phi=0.758
  dim: phase 0.75797 +/- 0.00004; FWHM = 4.20 h
- label: eccentricity
  value: e = 0.469
  dim: e cos w = +0.402, e sin w = -0.243; heartbeat +0.47%
- label: localization
  value: < 0.23 px offset
  dim: 0.09 px (S82), 0.23 px (S83); contamination = 0.002
viewer_data:
  export_pill: "P = 14.350940 d \xB7 e = 0.47 \xB7 Min II phi = 0.758 \xB7 TESS S41-S83"
  plot:
    mode: phase
    x_label: Orbital phase (P = 14.350940 d, Min I = BJD_TDB 2460237.2693)
    y_label: 'TESS magnitude (zero point: Tmag 9.480 at median flux)'
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 9.4627
    y_max: 9.5539
    legend_pos: bottom-right
    annotations:
    - x: 0
      y: 9.546
      text: Min I (5.8%)
      align: center
    - x: 0.758
      y: 9.505
      text: Min II (1.35%, phi=0.758)
      align: center
    - x: -0.107
      y: 9.471
      text: Heartbeat (+0.47%)
      align: center
    series:
    - label: TESS photometry, phase-binned median
      color: '#111827'
      style: points
      points:
      - - -0.24732
        - 9.49093
      - - -0.24196
        - 9.49434
      - - -0.23661
        - 9.48791
      - - -0.23125
        - 9.47979
      - - -0.22589
        - 9.47926
      - - -0.22054
        - 9.47916
      - - -0.21518
        - 9.47946
      - - -0.20982
        - 9.47915
      - - -0.20446
        - 9.47963
      - - -0.19911
        - 9.47979
      - - -0.19375
        - 9.47971
      - - -0.18839
        - 9.48001
      - - -0.18304
        - 9.4798
      - - -0.17768
        - 9.4797
      - - -0.17232
        - 9.47971
      - - -0.16696
        - 9.47926
      - - -0.16161
        - 9.47907
      - - -0.15625
        - 9.47866
      - - -0.15089
        - 9.47807
      - - -0.14554
        - 9.4776
      - - -0.14018
        - 9.47695
      - - -0.13482
        - 9.47626
      - - -0.12946
        - 9.47586
      - - -0.12411
        - 9.47534
      - - -0.11875
        - 9.47499
      - - -0.11339
        - 9.47474
      - - -0.10804
        - 9.47465
      - - -0.10268
        - 9.4749
      - - -0.09732
        - 9.47521
      - - -0.09196
        - 9.47566
      - - -0.08661
        - 9.47656
      - - -0.08125
        - 9.47698
      - - -0.07589
        - 9.47777
      - - -0.07054
        - 9.47847
      - - -0.06518
        - 9.47907
      - - -0.05982
        - 9.47951
      - - -0.05446
        - 9.47984
      - - -0.04911
        - 9.47977
      - - -0.04375
        - 9.48015
      - - -0.03839
        - 9.48032
      - - -0.03304
        - 9.4803
      - - -0.02768
        - 9.48003
      - - -0.02232
        - 9.47974
      - - -0.01696
        - 9.47962
      - - -0.01161
        - 9.48485
      - - -0.00625
        - 9.51911
      - - -0.00089
        - 9.54152
      - - 0.00446
        - 9.53144
      - - 0.00982
        - 9.49687
      - - 0.01518
        - 9.47881
      - - 0.02054
        - 9.47858
      - - 0.02589
        - 9.47864
      - - 0.03125
        - 9.47895
      - - 0.03661
        - 9.47928
      - - 0.04196
        - 9.47968
      - - 0.04732
        - 9.4793
      - - 0.05268
        - 9.47958
      - - 0.05804
        - 9.47991
      - - 0.06339
        - 9.47973
      - - 0.06875
        - 9.48052
      - - 0.07411
        - 9.48068
      - - 0.07946
        - 9.48013
      - - 0.08482
        - 9.48038
      - - 0.09018
        - 9.48048
      - - 0.09554
        - 9.48038
      - - 0.10089
        - 9.48053
      - - 0.10625
        - 9.48033
      - - 0.11161
        - 9.48009
      - - 0.11696
        - 9.47976
      - - 0.12232
        - 9.47964
      - - 0.12768
        - 9.47964
      - - 0.13304
        - 9.47941
      - - 0.13839
        - 9.47957
      - - 0.14375
        - 9.47963
      - - 0.14911
        - 9.4794
      - - 0.15446
        - 9.47958
      - - 0.15982
        - 9.47986
      - - 0.16518
        - 9.47966
      - - 0.17054
        - 9.48003
      - - 0.17589
        - 9.47975
      - - 0.18125
        - 9.47988
      - - 0.18661
        - 9.48016
      - - 0.19196
        - 9.48009
      - - 0.19732
        - 9.48002
      - - 0.20268
        - 9.48015
      - - 0.20804
        - 9.47994
      - - 0.21339
        - 9.48001
      - - 0.21875
        - 9.47979
      - - 0.22411
        - 9.47974
      - - 0.22946
        - 9.48006
      - - 0.23482
        - 9.47997
      - - 0.24018
        - 9.47943
      - - 0.24554
        - 9.47947
      - - 0.25089
        - 9.47922
      - - 0.25625
        - 9.47927
      - - 0.26161
        - 9.47927
      - - 0.26696
        - 9.47926
      - - 0.27232
        - 9.47941
      - - 0.27768
        - 9.47912
      - - 0.28304
        - 9.47973
      - - 0.28839
        - 9.48011
      - - 0.29375
        - 9.47998
      - - 0.29911
        - 9.48048
      - - 0.30446
        - 9.48088
      - - 0.30982
        - 9.48098
      - - 0.31518
        - 9.48141
      - - 0.32054
        - 9.48141
      - - 0.32589
        - 9.48142
      - - 0.33125
        - 9.48137
      - - 0.33661
        - 9.48136
      - - 0.34196
        - 9.48133
      - - 0.34732
        - 9.4813
      - - 0.35268
        - 9.48075
      - - 0.35804
        - 9.4807
      - - 0.36339
        - 9.4801
      - - 0.36875
        - 9.48002
      - - 0.37411
        - 9.48008
      - - 0.37946
        - 9.47989
      - - 0.38482
        - 9.47991
      - - 0.39018
        - 9.47987
      - - 0.39554
        - 9.47997
      - - 0.40089
        - 9.48012
      - - 0.40625
        - 9.48009
      - - 0.41161
        - 9.48006
      - - 0.41696
        - 9.48076
      - - 0.42232
        - 9.48065
      - - 0.42768
        - 9.48113
      - - 0.43304
        - 9.4812
      - - 0.43839
        - 9.48116
      - - 0.44375
        - 9.48163
      - - 0.44911
        - 9.48156
      - - 0.45446
        - 9.48135
      - - 0.45982
        - 9.48149
      - - 0.46518
        - 9.48111
      - - 0.47054
        - 9.48081
      - - 0.47589
        - 9.48075
      - - 0.48125
        - 9.48058
      - - 0.48661
        - 9.48024
      - - 0.49196
        - 9.47997
      - - 0.49732
        - 9.47972
      - - 0.50268
        - 9.47969
      - - 0.50804
        - 9.47944
      - - 0.51339
        - 9.47971
      - - 0.51875
        - 9.47993
      - - 0.52411
        - 9.47983
      - - 0.52946
        - 9.48019
      - - 0.53482
        - 9.47997
      - - 0.54018
        - 9.48012
      - - 0.54554
        - 9.48056
      - - 0.55089
        - 9.48059
      - - 0.55625
        - 9.48064
      - - 0.56161
        - 9.48078
      - - 0.56696
        - 9.48082
      - - 0.57232
        - 9.4811
      - - 0.57768
        - 9.48101
      - - 0.58304
        - 9.48111
      - - 0.58839
        - 9.48101
      - - 0.59375
        - 9.48064
      - - 0.59911
        - 9.48064
      - - 0.60446
        - 9.48093
      - - 0.60982
        - 9.48041
      - - 0.61518
        - 9.48031
      - - 0.62054
        - 9.48005
      - - 0.62589
        - 9.47999
      - - 0.63125
        - 9.48006
      - - 0.63661
        - 9.48001
      - - 0.64196
        - 9.48001
      - - 0.64732
        - 9.47984
      - - 0.65268
        - 9.47959
      - - 0.65804
        - 9.47999
      - - 0.66339
        - 9.47988
      - - 0.66875
        - 9.47987
      - - 0.67411
        - 9.48037
      - - 0.67946
        - 9.48025
      - - 0.68482
        - 9.4804
      - - 0.69018
        - 9.48079
      - - 0.69554
        - 9.48067
      - - 0.70089
        - 9.48057
      - - 0.70625
        - 9.48087
      - - 0.71161
        - 9.48069
      - - 0.71696
        - 9.48069
      - - 0.72232
        - 9.48055
      - - 0.72768
        - 9.48034
      - - 0.73304
        - 9.48027
      - - 0.73839
        - 9.47997
      - - 0.74375
        - 9.47997
      - - 0.74911
        - 9.48478
      - - 0.75446
        - 9.49326
      - - 0.75982
        - 9.49326
      - - 0.76518
        - 9.48366
      - - 0.77054
        - 9.4791
      - - 0.77589
        - 9.47929
      - - 0.78125
        - 9.4792
      - - 0.78661
        - 9.47919
      - - 0.79196
        - 9.47935
      - - 0.79732
        - 9.47977
      - - 0.80268
        - 9.48
      - - 0.80804
        - 9.47974
      - - 0.81339
        - 9.47975
      - - 0.81875
        - 9.47983
      - - 0.82411
        - 9.47962
      - - 0.82946
        - 9.47955
      - - 0.83482
        - 9.47955
      - - 0.84018
        - 9.47875
      - - 0.84554
        - 9.47837
      - - 0.85089
        - 9.47796
      - - 0.85625
        - 9.47746
      - - 0.86161
        - 9.47685
      - - 0.86696
        - 9.47616
      - - 0.87232
        - 9.47576
      - - 0.87768
        - 9.47508
      - - 0.88304
        - 9.47477
      - - 0.88839
        - 9.47495
      - - 0.89375
        - 9.47472
      - - 0.89911
        - 9.47492
      - - 0.90446
        - 9.47539
      - - 0.90982
        - 9.47587
      - - 0.91518
        - 9.47658
      - - 0.92054
        - 9.47756
      - - 0.92589
        - 9.47802
      - - 0.93125
        - 9.47853
      - - 0.93661
        - 9.47927
      - - 0.94196
        - 9.47943
      - - 0.94732
        - 9.47993
      - - 0.95268
        - 9.47981
      - - 0.95804
        - 9.48014
      - - 0.96339
        - 9.48049
      - - 0.96875
        - 9.47986
      - - 0.97411
        - 9.48011
      - - 0.97946
        - 9.47971
      - - 0.98482
        - 9.47969
      - - 0.99018
        - 9.4959
      - - 0.99554
        - 9.5308
      - - 1.00089
        - 9.54185
      - - 1.00625
        - 9.52117
      - - 1.01161
        - 9.4857
      - - 1.01696
        - 9.47847
      - - 1.02232
        - 9.47864
      - - 1.02768
        - 9.47878
      - - 1.03304
        - 9.47915
      - - 1.03839
        - 9.47935
      - - 1.04375
        - 9.4792
      - - 1.04911
        - 9.47961
      - - 1.05446
        - 9.47962
      - - 1.05982
        - 9.48001
      - - 1.06518
        - 9.48006
      - - 1.07054
        - 9.48042
      - - 1.07589
        - 9.4806
      - - 1.08125
        - 9.48022
      - - 1.08661
        - 9.48039
      - - 1.09196
        - 9.48068
      - - 1.09732
        - 9.48026
      - - 1.10268
        - 9.48034
      - - 1.10804
        - 9.48
      - - 1.11339
        - 9.47997
      - - 1.11875
        - 9.47989
      - - 1.12411
        - 9.47955
      - - 1.12946
        - 9.47945
      - - 1.13482
        - 9.47948
      - - 1.14018
        - 9.47956
      - - 1.14554
        - 9.47965
      - - 1.15089
        - 9.47985
      - - 1.15625
        - 9.47964
      - - 1.16161
        - 9.47965
      - - 1.16696
        - 9.4798
      - - 1.17232
        - 9.4799
      - - 1.17768
        - 9.47992
      - - 1.18304
        - 9.47984
      - - 1.18839
        - 9.48019
      - - 1.19375
        - 9.47994
      - - 1.19911
        - 9.47998
      - - 1.20446
        - 9.48016
      - - 1.20982
        - 9.48022
      - - 1.21518
        - 9.47963
      - - 1.22054
        - 9.47991
      - - 1.22589
        - 9.4798
      - - 1.23125
        - 9.47997
      - - 1.23661
        - 9.47986
      - - 1.24196
        - 9.47939
      - - 1.24732
        - 9.47944
---

## Evidence

BD+42 3880 (TIC 353453805, Gaia DR3 2066657521752860544; Tmag = 9.48) is a detached, strongly eccentric eclipsing binary with a periastron heartbeat brightening discovered across seven TESS sectors (Sectors 41, 55, 56, 75, 76, 82, and 83; 63,080 normalized cadences). Eleven primary minima and fourteen secondary minima establish an eccentric eclipsing orbit with e = 0.47 and a phase-locked +0.47% tidal brightening before primary eclipse.

- **Ephemeris and eccentric geometry.** Weighted linear timing of 11 primary minima yields P = 14.350940 +/- 0.000011 d and Min I = BJD_TDB 2460237.26931 +/- 0.00023 (O-C RMS = 0.99 min). Fourteen secondary eclipses occur at phase 0.75797 +/- 0.00004 with shorter duration than primary (FWHM 4.20 h vs. 5.04 h). A global light-curve model over the 200 s sectors (S56, 75, 76, 82, 83) yields e cos omega = +0.402 +/- 0.004, e sin omega = -0.243 +/- 0.036, e = 0.469, omega = 329 deg, and inclination i = 84.7 +/- 0.4 deg.
- **Periastron heartbeat brightening.** A coherent +0.47% brightening wave peaks near phase -0.107, immediately ahead of primary ingress, matching the expected tidal distortion around periastron passage.
- **Pixel localization.** Difference-image centroids sit at (-0.06, +0.06) px in S82 (total 0.09 px) and (+0.10, +0.21) px in S83 (total 0.23 px). Aperture depth remains constant (5.67% at r = 0.8 px to 5.37% at r = 4.0 px), and the field has negligible contamination (0.002; all 54 Gaia neighbors within 63" combined could contribute at most 1.6%, ruling them out for the 5.8% primary eclipse).
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX (36" cone), VizieR B/vsx, Gaia DR3 vari_eclipsing_binary, Prsa et al. (2022), IJspeert et al. (2021, 2024 EB table — present only in the parent OBAF sample), Gao et al. (2025), ASAS-SN II/366, NASA ADS full-text (0 articles), and Skydex upstream/main.

## Measured

- **Period:** P = 14.350940 +/- 0.000011 d (11 primary, 14 secondary minima across S41-S83).
- **Reference epoch (Min I):** BJD_TDB 2460237.26931 +/- 0.00023.
- **Eclipse depths:** primary 5.8% (5.58-5.71% per sector, FWHM 5.04 h); secondary 1.35% (1.25-1.43% per sector, FWHM 4.20 h) at phase 0.75797 +/- 0.00004.
- **Periastron heartbeat:** +0.47% brightening centered near phase -0.107.

## Inferred

- Photometric modeling confirms the Gaia DR3 SB2 eccentricity (e_TESS = 0.469 vs. e_Gaia = 0.4754 +/- 0.0084) and orbital period (P_Gaia = 14.35212 +/- 0.00046 d, 2.6 sigma), but reveals a major physical tension: the deep/shallow eclipse depth ratio (5.8% vs. 1.35%) requires a low surface-brightness/flux ratio companion (J ~ 0.06, 2-5% of TESS flux) and omega = 329 deg, whereas the Gaia DR3 SB2 solution reports nearly equal velocity semi-amplitudes (K1 = 86.6, K2 = 75.6 km/s), omega = 24 deg, and a high goodness-of-fit (17.1). This strongly suggests either an erroneous secondary line identification in Gaia RVS or a hierarchical triple system.

## Confidence

High for eclipsing-binary detection, eccentric geometry (secondary at phase 0.758, e = 0.47), periastron heartbeat signal, on-target localization, and novelty. Low for the Gaia DR3 SB2 dynamical masses until ground-based spectroscopy resolves the omega and flux-ratio discrepancy.

## Left out

- Joint tidal heartbeat + eccentric eclipse model (PHOEBE) to account for non-spherical distortion near periastron.
- Ground-based high-resolution spectroscopy to resolve the Gaia SB2 tension.

## Open questions

- Is the Gaia DR3 SB2 secondary velocity (K2 = 75.6 km/s, GOF = 17.1) a spurious RVS fit, or is BD+42 3880 a hierarchical triple where a bright third star dilutes the eclipses?
- Does apsidal motion shift the secondary phase over multi-year TESS and ground-based baselines?

## Reproduce

1. Retrieve TESS-SPOC light curves (Sectors 41, 55, 56, 75, 76, 82, 83) for TIC 353453805 from MAST (QUALITY == 0).
2. Fold on P = 14.3509403 d, T0 = BJD_TDB 2460237.26931 to recover the 5.8% primary eclipse, 1.35% secondary eclipse at phase 0.7580, and +0.47% periastron heartbeat peak near phase -0.107.
3. Machine-readable parameters are stored in findings/code/bd-42-3880-eccentric-heartbeat-eb/summary.json.

## Corrections

None yet.
