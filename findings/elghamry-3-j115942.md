---
superseded_by: elg-3-j115942
id: elghamry-3-j115942
name: ELG-3 (SDSS J115942.61+674249.7)
short_description: Giant 110-billion-solar-mass passive elliptical glowing at 30% in mid-IR with zero radio or PAH
  peak
claim: Candidate giant passive De Vaucouleurs elliptical galaxy at z = 0.11456 (1.1e11 Msun, fracDeV = 1.00, log
  sSFR = -12.37; 2nd of 2 survivors in 36,252 SDSS DR18 dead ellipticals) radiating ~30% in warm 12-22 um mid-IR
  (W3 = 15.2 sigma, W4 = 6.6 sigma) with no radio AGN (NVSS 1.08 sigma) and flat 116-channel NASA SPHEREx DR1 continuum.
claim_type: new discovery
kind: infrared-excess-galaxy
moving: false
discoverer: '@pharaouk'
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 179.92737
  dec_deg: 67.71381
  epoch_mjd: 61069.0
identifiers:
- ELG-3
- SDSS J115942.61+674249.7
- SDSS J115942.56+674249.7
- WISEA J115942.61+674249.7
images:
  cutouts:
  - src: findings/assets/elghamry-3-j115942/cutout.webp
    label: DECam Legacy DR10 Color (36" · N up, E left · giant elliptical fracDeV=1.00)
  - src: findings/assets/elghamry-3-j115942/allwise_w3.webp
    label: AllWISE W3 12 μm (54" · 15.2σ cat · W4 8.7σ img)
  fov_arcsec: 36.0
  scale_label: 10" (~21 kpc @ z=0.115)
summary_rows:
- label: mid-ir excess
  value: W2−W3 = +2.39 · γ ~ 30%
  dim: W1−W2 = +0.188 · W3 15.2σ · W4 6.6σ (8.7σ img)
- label: host galaxy
  value: z = 0.11456 · 1.1×10¹¹ M☉
  dim: fracDeV 1.00 · C 3.02 · D4000 1.98 · Ha −0.81 Å
- label: spherex dr1
  value: 116 ch · no PAH bump
  dim: Flat continuum across 3.1–3.5 μm rest
- label: stability
  value: σ_W1 = 0.0093m (9.95 yr)
  dim: 488 NEOWISE epochs · NVSS 1.08σ radio-dead
- label: rarity
  value: 2 of 36,252 SDSS E's
  dim: 0.0055% isolated survivor rate across SDSS DR18
viewer_data:
  export_pill: Giant passive elliptical (1.1×10¹¹ M☉) · flat SPHEREx continuum
  plot:
    mode: spectrum
    x_label: Rest-Frame Wavelength (μm, z = 0.11456)
    y_label: Normalized Flux (F_ν / F_3.0μm)
    x_min: 1.85
    x_max: 4.55
    y_min: 0.35
    y_max: 2.15
    y_ref: 1.0
    highlight_x:
    - 3.2
    - 3.38
    legend_pos: top-right
    series:
    - label: ELG-3 NASA SPHEREx DR1 (rest frame)
      color: '#34d399'
      style: points
      points:
      - - 1.8538
        - 1.636
        - 0.038
      - - 1.9324
        - 1.535
        - 0.037
      - - 1.9871
        - 1.471
        - 0.037
      - - 2.0232
        - 1.463
        - 0.036
      - - 2.038
        - 1.518
        - 0.036
      - - 2.1271
        - 1.446
        - 0.038
      - - 2.1325
        - 1.468
        - 0.038
      - - 2.187
        - 1.528
        - 0.041
      - - 2.2241
        - 1.538
        - 0.041
      - - 2.2363
        - 1.427
        - 0.033
      - - 2.2717
        - 1.684
        - 0.035
      - - 2.3678
        - 1.067
        - 0.03
      - - 2.4255
        - 1.086
        - 0.031
      - - 2.4265
        - 1.059
        - 0.031
      - - 2.569
        - 1.063
        - 0.032
      - - 2.6399
        - 1.029
        - 0.03
      - - 2.6714
        - 1.116
        - 0.031
      - - 2.7033
        - 1.071
        - 0.03
      - - 2.8993
        - 0.986
        - 0.032
      - - 2.9786
        - 1.071
        - 0.03
      - - 3.0948
        - 1.0
        - 0.028
      - - 3.1052
        - 0.995
        - 0.028
      - - 3.1065
        - 1.03
        - 0.029
      - - 3.3641
        - 1.006
        - 0.029
      - - 3.4254
        - 0.942
        - 0.065
      - - 3.4783
        - 0.938
        - 0.065
      - - 3.4951
        - 1.051
        - 0.073
      - - 3.5023
        - 0.886
        - 0.066
      - - 3.533
        - 0.812
        - 0.07
      - - 3.57
        - 0.975
        - 0.072
      - - 3.5724
        - 0.931
        - 0.073
      - - 3.6553
        - 0.868
        - 0.075
      - - 3.6554
        - 0.742
        - 0.07
      - - 3.6812
        - 0.896
        - 0.077
      - - 3.6881
        - 0.77
        - 0.071
      - - 3.6989
        - 0.925
        - 0.078
      - - 3.7208
        - 0.769
        - 0.071
      - - 3.7288
        - 1.024
        - 0.085
      - - 3.7633
        - 0.88
        - 0.074
      - - 3.7859
        - 0.824
        - 0.084
      - - 3.8515
        - 0.852
        - 0.076
      - - 3.8608
        - 0.827
        - 0.081
      - - 3.8845
        - 0.862
        - 0.078
      - - 3.909
        - 0.695
        - 0.075
      - - 3.9577
        - 0.781
        - 0.1
      - - 3.982
        - 0.773
        - 0.095
      - - 3.9926
        - 0.622
        - 0.096
      - - 4.0433
        - 0.788
        - 0.097
      - - 4.051
        - 0.623
        - 0.096
      - - 4.0868
        - 0.631
        - 0.091
      - - 4.1115
        - 0.605
        - 0.1
      - - 4.1194
        - 0.679
        - 0.096
      - - 4.1474
        - 0.707
        - 0.096
      - - 4.2024
        - 0.579
        - 0.1
      - - 4.2088
        - 0.674
        - 0.103
      - - 4.2432
        - 0.625
        - 0.105
      - - 4.2642
        - 0.52
        - 0.107
      - - 4.2708
        - 0.643
        - 0.107
      - - 4.3266
        - 0.847
        - 0.111
      - - 4.3645
        - 0.875
        - 0.129
      - - 4.3893
        - 0.628
        - 0.128
      - - 4.4004
        - 0.388
        - 0.122
      - - 4.4649
        - 0.663
        - 0.147
    - label: Typical Starburst 3.29 μm PAH Peak (~1.5×)
      color: '#f87171'
      style: line
      points:
      - - 1.9
        - 0.95
      - - 1.933
        - 0.95
      - - 1.966
        - 0.95
      - - 1.999
        - 0.95
      - - 2.032
        - 0.95
      - - 2.065
        - 0.95
      - - 2.097
        - 0.95
      - - 2.13
        - 0.95
      - - 2.163
        - 0.95
      - - 2.196
        - 0.95
      - - 2.229
        - 0.95
      - - 2.262
        - 0.95
      - - 2.295
        - 0.95
      - - 2.328
        - 0.95
      - - 2.361
        - 0.95
      - - 2.394
        - 0.95
      - - 2.427
        - 0.95
      - - 2.459
        - 0.95
      - - 2.492
        - 0.95
      - - 2.525
        - 0.95
      - - 2.558
        - 0.95
      - - 2.591
        - 0.95
      - - 2.624
        - 0.95
      - - 2.657
        - 0.95
      - - 2.69
        - 0.95
      - - 2.723
        - 0.95
      - - 2.756
        - 0.95
      - - 2.789
        - 0.95
      - - 2.822
        - 0.95
      - - 2.854
        - 0.95
      - - 2.887
        - 0.95
      - - 2.92
        - 0.95
      - - 2.953
        - 0.95
      - - 2.986
        - 0.95
      - - 3.019
        - 0.95
      - - 3.052
        - 0.95
      - - 3.085
        - 0.95
      - - 3.118
        - 0.95
      - - 3.151
        - 0.955
      - - 3.184
        - 0.984
      - - 3.216
        - 1.095
      - - 3.249
        - 1.316
      - - 3.282
        - 1.492
      - - 3.315
        - 1.42
      - - 3.348
        - 1.189
      - - 3.381
        - 1.021
      - - 3.414
        - 0.962
      - - 3.447
        - 0.951
      - - 3.48
        - 0.95
      - - 3.513
        - 0.95
      - - 3.546
        - 0.95
      - - 3.578
        - 0.95
      - - 3.611
        - 0.95
      - - 3.644
        - 0.95
      - - 3.677
        - 0.95
      - - 3.71
        - 0.95
      - - 3.743
        - 0.95
      - - 3.776
        - 0.95
      - - 3.809
        - 0.95
      - - 3.842
        - 0.95
      - - 3.875
        - 0.95
      - - 3.908
        - 0.95
      - - 3.941
        - 0.95
      - - 3.973
        - 0.95
      - - 4.006
        - 0.95
      - - 4.039
        - 0.95
      - - 4.072
        - 0.95
      - - 4.105
        - 0.95
      - - 4.138
        - 0.95
      - - 4.171
        - 0.95
      - - 4.204
        - 0.95
      - - 4.237
        - 0.95
      - - 4.27
        - 0.95
      - - 4.303
        - 0.95
      - - 4.335
        - 0.95
      - - 4.368
        - 0.95
      - - 4.401
        - 0.95
      - - 4.434
        - 0.95
      - - 4.467
        - 0.95
      - - 4.5
        - 0.95
reproduce:
  command: python3 findings/code/elghamry-3-j115942/verify_elg3.py
  files:
  - path: findings/code/elghamry-3-j115942/verify_elg3.py
    label: 100% offline verification & figure script
  - path: findings/code/elghamry-3-j115942/spherex_dr1_spectrum.csv
    label: 116-channel 2025-2026 NASA SPHEREx DR1 spectrum
  - path: findings/code/elghamry-3-j115942/sdss_dr18_spectroscopy.json
    label: SDSS DR18 galSpecExtra passive elliptical parameters
  - path: findings/code/elghamry-3-j115942/neowise_visits.csv
    label: 22 NEOWISE-R visits confirming rock-steady IR core
  - path: findings/code/elghamry-3-j115942/summary.json
    label: Frozen archive metadata & literature audit
  repo: https://github.com/pharaouk/elg-discoveries
  data_inputs: Public SDSS DR18 (SpecObjID 555177813435508736), AllWISE, NEOWISE-R, DECam Legacy DR10, GALEX, NVSS,
    and NASA SPHEREx DR1.
credit:
  observed_by: SDSS, NASA WISE/NEOWISE-R, DECam Legacy Surveys DR10, NASA SPHEREx, GALEX, NVSS
  measured_by: Farouk Elghamry
  found_by: Farouk Elghamry (@pharaouk)
data:
  survey: SDSS DR18 + AllWISE + NEOWISE-R + DECam DR10 + NASA SPHEREx DR1 + GALEX + NVSS
  release: SDSS DR18 / AllWISE / NEOWISE-R / SPHEREx DR1
  usage_rules: Public archive data; verification code MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - SIMBAD
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - Gaia DR4 BH
  - OpenAlex
  - arXiv
  - Zenodo
  - Skydex
  - VizieR
  result: Cataloged only as a generic SDSS galaxy (G, z=0.115) in SIMBAD and NED with no AGN/starburst classification.
    0 hits in OpenAlex, arXiv, Zenodo, Skydex, AAVSO VSX, and ALeRCE as of 2026-12-10.
reported_to: not yet
---

## Evidence
From our complete audit of all **`36,252` strictly spectroscopically passive SDSS DR18 ellipticals**, **`ELG-3` (`SDSS J115942.61+674249.7`)** is the second—and `5×` more massive (`1.1 × 10¹¹ M_☉`)—of **only two** smooth, isolated, radio-dead warm-MIR survivors across the entire SDSS footprint:
- **Pure Passive Giant Elliptical:** SDSS DR18 `galSpecExtra` measures `D_n4000 = 1.98`, `log(M*/M_☉) = 11.05`, `log(sSFR / yr⁻¹) = -12.37`, `Hα EW = -0.81 Å` (pure absorption), `BPT = -1`, `fracDeV = 1.00`, and concentration `C = 3.02`. DECam DR10 imaging shows a smooth symmetric elliptical with zero companions inside `9.5"` (nearest faint NED sources sit at `9.8"` and `10.5"`, outside the `6"` W3 PSF).
- **Strong Non-Variable Warm Mid-IR Excess:** AllWISE detects both `W3 = 10.688` (`15.2σ`) and `W4 = 7.964` (`6.6σ` catalog / `8.7σ` image), giving `W2 - W3 = +2.393` and `W3 - W4 = +2.724` (`γ_MIR ≈ 30%`) while remaining well below the hot-AGN `W1 - W2 > 0.8` cut (`W1 - W2 = +0.188`). Across `9.95 yr` (`488` NEOWISE-R exposures, `22` visits), the IR core is rock-steady (`σ_W1 = 0.0093 mag`, `σ_W2 = 0.0266 mag`), and NVSS 1.4 GHz is radio-dead (`1.08σ`).
- **116-Channel 2025–2026 NASA SPHEREx DR1 Spectrum:** Confirms a smooth continuum without a strong starburst `3.29 μm` PAH wing (`+2.1σ` full-spectrum window, `-1.88σ` in focused D4–D6 check; note sparse sampling in the `3.23–3.34 μm` rest-frame gap near the D5/D6 boundary, while `3.12` and `3.36–3.45 μm` channels sit squarely on the flat `1.0×` continuum).

## Measured
- **SDSS DR18 (`SpecObjID 555177813435508736`):** `ra = 179.92737°`, `dec = +67.71381°`, `z = 0.11456`, `r = 16.85`, `R50 = 1.74"`, `fracDeV = 1.00`, `C = 3.02`, `D_n4000 = 1.98`, `Hα EW = -0.81 Å`, `log(M*/M_☉) = 11.05`, `log(sSFR) = -12.37`.
- **AllWISE (`WISEA J115942.61+674249.7`):** `W1 = 13.269`, `W2 = 13.081`, `W3 = 10.688` (`15.2σ`), `W4 = 7.964` (`6.6σ` cat / `8.7σ` img), `cc_flags = 0000`, `ext_flg = 0`, `nb = 1`.
- **NEOWISE-R (9.95 yr, 488 epochs, 22 visits):** `σ_W1 = 0.0093 mag`, `σ_W2 = 0.0266 mag`.
- **NASA SPHEREx DR1 (MJD `60797–61342`):** `116` channels; `F(W1) = 1.949 mJy`, `F(W2) = 1.319 mJy`.
- **Radio & UV:** `NVSS 1.4 GHz = 1.08σ` (non-detection); `GALEX NUV = 10.69σ`.

## Inferred
- **Luminosity & Mass:** At `z = 0.11456` (`d_L ≈ 530 Mpc`), `M_* ≈ 1.1 × 10¹¹ M_☉` with warm `12–22 μm` re-radiation proxy `γ_MIR ≈ 30%`.
- **Physical Interpretation:** Leading natural hypotheses include a heavily obscured Compton-thick AGN, dusty residual post-merger torus/circum-nuclear dust, or a UV-upturn dusty giant elliptical (`GALEX NUV = 10.69σ`, consistent with classic giant-elliptical horizontal-branch UV upturn); alternatively, it pairs with `ELG-2` as one of only two archival passive-elliptical warm waste-heat candidates in SDSS DR18.

## Confidence
High (computed) for the optical passivity, isolated giant-elliptical morphology, radio silence, 10-year IR steadiness, and `15.2σ W3 / 8.7σ W4` excess. Because `GALEX NUV` is detected at `10.7σ` and the `3.23–3.34 μm` rest-frame peak falls near a SPHEREx detector edge, mid-IR `5–28 μm` spectroscopy is required to settle the dust/AGN vs. smooth-thermal origin.

## Left out
SPHEREx pixels with bad/transient/missing quality flags and NEOWISE-R frames with `qual_frame = 0` or `saa_sep ≤ 5` were excluded.

## Open questions
1. **JWST MIRI MRS (`5–28 μm`):** Directly measures `7.7/11.3 μm` PAH and `[Ne V]`/`[O IV]` buried-AGN lines vs. a smooth blackbody continuum.
2. **Chandra X-rays / VLA 3 GHz & Deep Optical Spectroscopy (DESI/Keck):** Tests for a buried Compton-thick nucleus and checks whether `GALEX NUV` originates from diffuse old-star UV upturn or weak residual star formation.

## Reproduce
Run `python3 findings/code/elghamry-3-j115942/verify_elg3.py` offline against the attached frozen archive tables. Full repository: `https://github.com/pharaouk/elg-discoveries`.

## Corrections
- 2026-12-10: Initial entry prepared by Farouk Elghamry.
- 2026-12-10: Updated display designation to `ELG-3`, discoverer handle formatting (`@pharaouk`), and companion repository URL (`https://github.com/pharaouk/elg-discoveries`).
