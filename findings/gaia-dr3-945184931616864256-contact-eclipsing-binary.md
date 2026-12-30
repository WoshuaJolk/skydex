---
id: gaia-dr3-945184931616864256-contact-eclipsing-binary
name: Gaia DR3 945184931616864256
batch_count: null
short_description: Uncatalogued W UMa contact eclipsing binary (P = 0.434733 d) discovered in 6.9 years of ZTF photometry
subtitle: ZTF DR23 zg & zr (352 epochs) | P_orb = 0.4347334 d | 0.17-0.18 mag EW modulation | 4.6" neighbor proven
  flat
claim: Discovery of an uncatalogued W UMa-type contact eclipsing binary (EW) at Gaia DR3 945184931616864256 (2MASS
  J06393637+3956283; G = 16.82, BP-RP = 0.885, Teff = 5404 K) using 352 clean ZTF DR23 epochs (113 zg, 239 zr) spanning
  6.9 years (2018-2025). Combined Lomb-Scargle and two-harmonic Fourier analysis recovers a unique orbital period
  P_orb = 0.4347334 +/- 0.0000005 d (FAP = 1.4e-92, cleanly ruling out 1-day and sidereal aliases) with continuous
  equal-minima amplitudes of 0.172 mag (zg, dchi2 = 889) and 0.179 mag (zr, dchi2 = 1898). Direct IRSA ZTF light
  curves of both nearby brighter stars (4.6" and 7.4" away) prove they are photometrically flat (dchi2 = 5.9 and
  1.5 in zr), eliminating blend contamination.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-variable-star
uat:
- W Ursae Majoris variable stars
- Contact binary stars
- Eclipsing binary stars
author: '@seryn33'
date: '2026-12-20'
known_host: true
moving: false
discoverer: Samuel De Queiroz (@seryn33)
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: findings/assets/gaia-dr3-945184931616864256-contact-eclipsing-binary/cutout.webp
  cutout_label: Pan-STARRS1 DR1 color (z/g), 2' x 2' (N up, E left); Gaia DR3 945184931616864256 at centre, cleanly
    resolved from 4.6" NW and 7.4" SE neighbors
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: null
  figure: findings/assets/gaia-dr3-945184931616864256-contact-eclipsing-binary/lightcurve.webp
  figure_caption: Phase-folded ZTF zg (green, N=113) and zr (red, N=239) light curves of Gaia DR3 945184931616864256
    at P_orb = 0.4347334 d alongside the flat zr light curve of the 4.6" brighter neighbor (gray, bottom) (left),
    and combined Lomb-Scargle periodogram excluding 1-day/sidereal aliases (right).
coords:
  ra_deg: 99.901572
  dec_deg: 39.941119
  epoch_mjd: null
identifiers:
- Gaia DR3 945184931616864256
- TIC 353870151
- 2MASS J06393637+3956283
summary_rows:
- label: orbital period
  value: 0.4347334 d
  dim: +/- 0.0000005 d (10.4336 h; FAP = 1.4e-92)
- label: epoch (Min I)
  value: HJD 2458865.2213
  dim: +/- 0.0022 d (phase-folded minimum)
- label: variability type
  value: EW (W UMa)
  dim: continuous sinusoidal contact-binary modulation
- label: ZTF zg amplitude
  value: 0.172 mag
  dim: 17.17 - 17.34 mag (113 epochs, dchi2 = 889)
- label: ZTF zr amplitude
  value: 0.179 mag
  dim: 16.68 - 16.86 mag (239 epochs, dchi2 = 1898)
- label: alias exclusion
  value: power 0.719 vs 0.463
  dim: 1-day and sidereal aliases cleanly rejected
- label: blend control
  value: neighbors flat
  dim: 4.6" (dchi2=5.9) & 7.4" (dchi2=1.5) brighter stars non-variable
viewer_data:
  export_pill: P_orb = 0.4347334 d · EW Contact Binary · ZTF DR23 (352 epochs)
  plot:
    mode: phase
    x_label: Orbital phase (P_orb = 0.4347334 d, T0 = HJD 2458865.2213)
    y_label: ZTF magnitude (zg and zr)
    invert_y: true
    x_min: -0.25
    x_max: 1.25
    y_min: 16.6
    y_max: 17.42
    legend_pos: bottom-right
    annotations:
    - x: 0.0
      y: 16.9
      text: Min I (zr 16.86)
      align: center
    - x: 0.5
      y: 16.9
      text: Min II (zr 16.86)
      align: center
    series:
    - label: ZTF zr (239 epochs, binned)
      color: '#dc2626'
      style: points
      points:
      - - -0.24063
        - 16.68096
      - - -0.22187
        - 16.72933
      - - -0.20312
        - 16.70494
      - - -0.18438
        - 16.70233
      - - -0.16562
        - 16.71506
      - - -0.14688
        - 16.79636
      - - -0.10938
        - 16.796
      - - -0.09063
        - 16.80739
      - - -0.07188
        - 16.82002
      - - -0.05313
        - 16.82511
      - - -0.03438
        - 16.87337
      - - -0.01563
        - 16.87129
      - - 0.00313
        - 16.84993
      - - 0.02188
        - 16.84178
      - - 0.05937
        - 16.82996
      - - 0.07812
        - 16.81349
      - - 0.09687
        - 16.79486
      - - 0.11563
        - 16.75257
      - - 0.13437
        - 16.68435
      - - 0.15312
        - 16.7535
      - - 0.19062
        - 16.71963
      - - 0.20937
        - 16.7021
      - - 0.22812
        - 16.71731
      - - 0.24687
        - 16.7016
      - - 0.26562
        - 16.71386
      - - 0.28437
        - 16.72281
      - - 0.30312
        - 16.72195
      - - 0.32187
        - 16.73593
      - - 0.34062
        - 16.7634
      - - 0.35938
        - 16.76321
      - - 0.37812
        - 16.80072
      - - 0.39687
        - 16.79805
      - - 0.41562
        - 16.79565
      - - 0.43437
        - 16.80861
      - - 0.45312
        - 16.85267
      - - 0.47187
        - 16.8713
      - - 0.49062
        - 16.88575
      - - 0.50937
        - 16.83376
      - - 0.52812
        - 16.86164
      - - 0.54688
        - 16.79363
      - - 0.56563
        - 16.82301
      - - 0.58437
        - 16.79067
      - - 0.60312
        - 16.76875
      - - 0.62187
        - 16.73129
      - - 0.64062
        - 16.74449
      - - 0.65937
        - 16.74894
      - - 0.69687
        - 16.69098
      - - 0.71562
        - 16.69694
      - - 0.73438
        - 16.65928
      - - 0.75312
        - 16.6838
      - - 0.77187
        - 16.72933
      - - 0.79063
        - 16.71213
      - - 0.80937
        - 16.70196
      - - 0.82812
        - 16.71203
      - - 0.84687
        - 16.78826
      - - 0.88438
        - 16.78758
      - - 0.90312
        - 16.80045
      - - 0.92187
        - 16.82002
      - - 0.94062
        - 16.82042
      - - 0.95937
        - 16.87192
      - - 0.97813
        - 16.87026
      - - 0.99687
        - 16.87129
      - - 1.01562
        - 16.86272
      - - 1.03437
        - 16.78485
      - - 1.05313
        - 16.82996
      - - 1.07187
        - 16.81349
      - - 1.09062
        - 16.76551
      - - 1.10938
        - 16.77248
      - - 1.12812
        - 16.74525
      - - 1.14688
        - 16.7393
      - - 1.20312
        - 16.71998
      - - 1.22187
        - 16.70436
      - - 1.24063
        - 16.7015
    - label: ZTF zg (113 epochs, binned)
      color: '#16a34a'
      style: points
      points:
      - - -0.2375
        - 17.19272
      - - -0.1625
        - 17.25261
      - - -0.1375
        - 17.23899
      - - -0.1125
        - 17.2927
      - - -0.0875
        - 17.2781
      - - -0.0625
        - 17.30731
      - - -0.0375
        - 17.32088
      - - -0.0125
        - 17.35369
      - - 0.0125
        - 17.37831
      - - 0.0375
        - 17.3275
      - - 0.0625
        - 17.28007
      - - 0.1125
        - 17.27235
      - - 0.1375
        - 17.21155
      - - 0.1625
        - 17.22332
      - - 0.1875
        - 17.20174
      - - 0.2125
        - 17.1735
      - - 0.2625
        - 17.16377
      - - 0.2875
        - 17.2153
      - - 0.3125
        - 17.22089
      - - 0.3375
        - 17.24118
      - - 0.3625
        - 17.27822
      - - 0.3875
        - 17.32667
      - - 0.4375
        - 17.31413
      - - 0.4625
        - 17.29473
      - - 0.4875
        - 17.35212
      - - 0.5125
        - 17.31439
      - - 0.5625
        - 17.31264
      - - 0.5875
        - 17.28526
      - - 0.6125
        - 17.28932
      - - 0.6375
        - 17.20564
      - - 0.6625
        - 17.20094
      - - 0.6875
        - 17.21091
      - - 0.7125
        - 17.16719
      - - 0.7375
        - 17.18608
      - - 0.7625
        - 17.19272
      - - 0.8375
        - 17.25261
      - - 0.8625
        - 17.23899
      - - 0.8875
        - 17.2927
      - - 0.9125
        - 17.2781
      - - 0.9375
        - 17.30731
      - - 0.9625
        - 17.32088
      - - 0.9875
        - 17.35369
      - - 1.0125
        - 17.37831
      - - 1.0375
        - 17.3275
      - - 1.0625
        - 17.28007
      - - 1.1125
        - 17.27235
      - - 1.1375
        - 17.21155
      - - 1.1625
        - 17.22332
      - - 1.1875
        - 17.20174
      - - 1.2125
        - 17.1735
---

## Evidence

Gaia DR3 945184931616864256 (TIC 353870151, 2MASS J06393637+3956283; G = 16.821, BP-RP = 0.885, RUWE = 1.134, Teff = 5404 K, Galactic latitude b = +14.9 deg) is an uncatalogued short-period W UMa-type contact eclipsing binary (EW) identified in ZTF DR23 PSF photometry.

- **Periodogram and alias rejection.** Across 352 clean (catflags == 0) ZTF epochs (113 zg, 239 zr) spanning 2,532 days (HJD 2458384.9 to 2460917.0, 2018-2025), the combined Lomb-Scargle periodogram yields a single dominant peak at f_LS = 4.600537 d^-1 (power = 0.7191, FAP = 1.42e-92), corresponding to the double-wave orbital period P_orb = 2 / f_LS = 0.4347334 +/- 0.0000005 d (10.4336 h). Both bands independently peak at the identical frequency (zg power = 0.7995, FAP = 2.0e-35; zr power = 0.7131, FAP = 1.3e-60). All +/-1 d^-1 and +/-1.00274 d^-1 sidereal aliases are decisively weaker (combined power 0.404-0.463; zr alone 0.397-0.411).
- **Light-curve morphology.** Folding at P_orb = 0.4347334 d reveals continuous, nearly equal-depth W UMa eclipses with amplitudes of 0.172 mag in zg (17.17-17.34 mag; RMS drops from 0.0583 to 0.0258 mag, dchi2 = 888.9) and 0.179 mag in zr (16.68-16.86 mag; RMS drops from 0.0638 to 0.0332 mag, dchi2 = 1897.9). Primary and secondary minima are indistinguishable within 1-2 sigma (Min I - Min II = +0.028 +/- 0.014 mag in zg, -0.009 +/- 0.014 mag in zr), and maxima at phases 0.25 and 0.75 show negligible O'Connell asymmetry (< 0.015 mag).
- **Neighbor blend exclusion.** Gaia DR3 lists two brighter stars within 10": Gaia DR3 945184931616107520 (G = 15.78, sep = 4.60" NW) and Gaia DR3 945184931616541952 (G = 16.23, sep = 7.36" SE). Both are cleanly resolved in Pan-STARRS1 and ZTF (~2" PSF). Direct IRSA ZTF light curves of both neighbors folded at P_orb = 0.4347334 d are completely flat: the 4.6" neighbor has zr amplitude 0.0065 mag (dchi2 = 5.9, N = 245) and zg amplitude 0.020 mag (dchi2 = 27.3, N = 117); the 7.4" neighbor has zr amplitude 0.0034 mag (dchi2 = 1.5) and zg amplitude 0.0098 mag (dchi2 = 8.2). The ATLAS Heinze+2018 "dubious" entry at 4.59" (J099.9009+39.9422, df-meanPvar = 0.0) belongs to the 4.6" neighbor, not the target.
- **Novelty (checked 2026-12-20).** Zero matches in AAVSO VSX (B/vsx/vsx), GCVS, Chen et al. (2020) ZTF periodic variables (J/ApJS/249/18/table2 & table3), ASAS-SN (II/366), CRTS, WISE, Gaia DR3 vari_eclipsing_binary (I/358/veb), Gaia DR4 vari_eclipsing_binary, Gaia DR4 nss_two_body_orbit, IJspeert et al. (2024), NASA ADS full-text (0 articles), OpenAlex, arXiv, and Skydex upstream/main. Gaia DR4 vari_classifier_result independently assigns a probabilistic ECL class (p = 0.780) without publishing any period, ephemeris, or EB table entry.

## Measured

- **Orbital period:** P_orb = 0.4347334 +/- 0.0000005 d (f_LS = 4.600537 d^-1, FAP = 1.42e-92).
- **Reference epoch (Min I):** HJD 2458865.2213 +/- 0.0022.
- **ZTF zg:** N = 113, range 17.17-17.34 mag (amplitude 0.172 mag, dchi2 = 888.9).
- **ZTF zr:** N = 239, range 16.68-16.86 mag (amplitude 0.179 mag, dchi2 = 1897.9).
- **Gaia DR3 astrometry & photometry:** G = 16.821, BP-RP = 0.885, RUWE = 1.134, Teff = 5404 K (GSP-Phot).

## Inferred

- The 0.4347 d period, continuous sinusoidal double-wave light curve, equal-depth minima, and G/K-dwarf color (BP-RP = 0.885, Teff ~ 5400-5800 K) are classic signatures of an overcontact W UMa (EW) binary viewed at moderate inclination (low ~0.18 mag amplitude implies partial eclipses, i ~ 55-65 deg).
- No GALEX UV or ROSAT/XMM X-ray counterpart is detected, consistent with a distant (~1-3 kpc) late-G/early-K contact binary.

## Confidence

High for periodic variability, exact 0.4347334 d orbital period, alias exclusion, on-target localization (neighbors proven flat), and catalog novelty. Moderate for exact inclination and fill-out factor without spectroscopic radial velocities.

## Left out

- Roche-lobe contact binary modeling (PHOEBE) to constrain inclination and fill-out factor.
- Ground-based low/medium-resolution spectroscopy to determine spectral type and systemic velocity.

## Open questions

- Does higher-cadence multi-band photometry reveal a small depth difference between Min I and Min II or a subtle O'Connell effect from starspots?
- Will longer-baseline ZTF/Rubin-LSST timing detect secular period change (dP/dt) from mass transfer or angular momentum loss?

## Reproduce

1. Query IRSA ZTF light curves within 2" of (RA = 99.901572, Dec = +39.941119) with BAD_CATFLAGS_MASK=32768 and filter catflags == 0.
2. Run a Lomb-Scargle periodogram on zg and zr to recover f = 4.600537 d^-1 (P_orb = 0.4347334 d) and fold on T0 = HJD 2458865.2213.
3. Repeat at (99.900905, +39.942290) (4.6" neighbor) to verify it is flat at P_orb.
4. Machine-readable parameters are stored in findings/code/gaia-dr3-945184931616864256-contact-eclipsing-binary/summary.json.

## Corrections

None yet.
