---
superseded_by: elg-2-j141627
id: elghamry-2-j141627
name: ELG-2 (SDSS J141627.18+355511.0)
short_description: Spectroscopically dead elliptical radiating ~50% in mid-IR with zero DESI emission and no 3.3
  μm PAH
claim: Candidate spectroscopically passive, radio-dead, UV-quiet isolated elliptical galaxy at z = 0.06701 (1 of
  2 survivors in 36,252 SDSS DR18 dead ellipticals) with W2 - W3 = +2.85 (gamma_MIR ~ 46-52%), pure DESI DR1 H-alpha
  (-9.6 sigma) and H-beta (-8.0 sigma) absorption, and no 3.29 um PAH starburst peak in NASA SPHEREx DR1.
claim_type: new discovery
kind: infrared-excess-galaxy
moving: false
discoverer: '@pharaouk'
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 214.11333
  dec_deg: 35.91965
  epoch_mjd: 61027.0
identifiers:
- ELG-2
- SDSS J141627.18+355511.0
- SDSS J141627.19+355510.7
- WISEA J141627.18+355511.0
- DESI J214.1133+35.9196
images:
  cutouts:
  - src: findings/assets/elghamry-2-j141627/cutout.webp
    label: DECam Legacy DR10 Color (36" · N up, E left · smooth isolated elliptical)
  - src: findings/assets/elghamry-2-j141627/allwise_w3.webp
    label: AllWISE W3 12 μm (54" · 11.8σ cat / 17.3σ img)
  fov_arcsec: 36.0
  scale_label: 10" (~13 kpc @ z=0.067)
summary_rows:
- label: mid-ir excess
  value: W2−W3 = +2.85 · γ ~ 46–52%
  dim: W1−W2 = +0.266 · W3 11.8σ · W4 4.0σ
- label: desi dr1
  value: 2,114 s · Hα −9.6σ abs
  dim: Hβ −8.0σ abs · weak Hδ · 0 [OII]/[OIII]/[NII]
- label: spherex dr1
  value: 110 ch · 0 PAH wing
  dim: Flat continuum across 3.15–3.45 μm rest
- label: vetoes
  value: NVSS −0.53σ · NUV 2.73σ
  dim: Radio-dead · UV-quiet · 10-yr NEOWISE steady
- label: host galaxy
  value: z = 0.06701 · 2.3×10¹⁰ M☉
  dim: fracDeV 0.966 · D4000 1.80 · 1 of 2 / 36,252
viewer_data:
  export_pill: Dead elliptical in 2,114 s DESI · zero 3.29 μm PAH in SPHEREx
  plot:
    mode: spectrum
    x_label: Rest-Frame Wavelength (μm, z = 0.06701)
    y_label: Normalized Flux (F_ν / F_3.0μm)
    x_min: 1.95
    x_max: 4.7
    y_min: 0.35
    y_max: 2.15
    y_ref: 1.0
    highlight_x:
    - 3.2
    - 3.38
    legend_pos: top-right
    series:
    - label: ELG-2 NASA SPHEREx DR1 (rest frame)
      color: '#34d399'
      style: points
      points:
      - - 1.9804
        - 1.72
        - 0.065
      - - 2.0545
        - 1.747
        - 0.063
      - - 2.1245
        - 1.607
        - 0.061
      - - 2.1993
        - 1.932
        - 0.067
      - - 2.2008
        - 1.657
        - 0.065
      - - 2.2236
        - 1.479
        - 0.064
      - - 2.3767
        - 1.17
        - 0.053
      - - 2.4099
        - 1.166
        - 0.055
      - - 2.4136
        - 1.407
        - 0.055
      - - 2.4734
        - 1.107
        - 0.054
      - - 2.5768
        - 1.095
        - 0.052
      - - 2.619
        - 1.016
        - 0.051
      - - 2.6611
        - 1.153
        - 0.059
      - - 2.7671
        - 0.973
        - 0.047
      - - 2.8077
        - 1.0
        - 0.049
      - - 2.926
        - 1.01
        - 0.046
      - - 3.1149
        - 1.04
        - 0.052
      - - 3.1283
        - 0.905
        - 0.049
      - - 3.1732
        - 0.902
        - 0.05
      - - 3.3491
        - 0.93
        - 0.05
      - - 3.3749
        - 0.281
        - 0.08
      - - 3.3885
        - 0.925
        - 0.049
      - - 3.4787
        - 0.914
        - 0.051
      - - 3.5732
        - 0.8
        - 0.121
      - - 3.5753
        - 0.867
        - 0.12
      - - 3.668
        - 0.742
        - 0.14
      - - 3.6697
        - 1.043
        - 0.119
      - - 3.6847
        - 1.123
        - 0.117
      - - 3.75
        - 0.696
        - 0.12
      - - 3.7582
        - 0.698
        - 0.112
      - - 3.7654
        - 0.531
        - 0.129
      - - 3.7758
        - 1.273
        - 0.139
      - - 3.8589
        - 0.855
        - 0.125
      - - 3.8665
        - 0.798
        - 0.147
      - - 3.8757
        - 0.706
        - 0.124
      - - 3.9767
        - 0.893
        - 0.128
      - - 3.9785
        - 0.691
        - 0.142
      - - 3.9944
        - 0.749
        - 0.121
      - - 4.0286
        - 0.577
        - 0.142
      - - 4.0818
        - 1.0
        - 0.14
      - - 4.0824
        - 0.774
        - 0.163
      - - 4.1329
        - 0.875
        - 0.155
      - - 4.1395
        - 0.684
        - 0.162
      - - 4.1459
        - 0.461
        - 0.177
      - - 4.1534
        - 0.738
        - 0.168
      - - 4.2057
        - 0.818
        - 0.18
      - - 4.2298
        - 0.845
        - 0.174
      - - 4.2451
        - 0.861
        - 0.172
      - - 4.2995
        - 0.655
        - 0.203
      - - 4.3337
        - 0.843
        - 0.174
      - - 4.3392
        - 0.551
        - 0.177
      - - 4.3508
        - 0.914
        - 0.195
      - - 4.3955
        - 0.982
        - 0.219
      - - 4.398
        - 0.377
        - 0.21
      - - 4.4301
        - 0.476
        - 0.18
      - - 4.447
        - 0.487
        - 0.203
      - - 4.4927
        - 0.857
        - 0.228
      - - 4.5264
        - 0.373
        - 0.199
      - - 4.5273
        - 1.034
        - 0.246
      - - 4.5444
        - 0.766
        - 0.206
      - - 4.6273
        - 0.889
        - 0.217
      - - 4.6791
        - 0.445
        - 0.249
    - label: Typical Starburst 3.29 μm PAH Peak (~1.5×)
      color: '#f87171'
      style: line
      points:
      - - 2.0
        - 0.95
      - - 2.034
        - 0.95
      - - 2.067
        - 0.95
      - - 2.101
        - 0.95
      - - 2.134
        - 0.95
      - - 2.168
        - 0.95
      - - 2.201
        - 0.95
      - - 2.235
        - 0.95
      - - 2.268
        - 0.95
      - - 2.302
        - 0.95
      - - 2.335
        - 0.95
      - - 2.369
        - 0.95
      - - 2.403
        - 0.95
      - - 2.436
        - 0.95
      - - 2.47
        - 0.95
      - - 2.503
        - 0.95
      - - 2.537
        - 0.95
      - - 2.57
        - 0.95
      - - 2.604
        - 0.95
      - - 2.637
        - 0.95
      - - 2.671
        - 0.95
      - - 2.704
        - 0.95
      - - 2.738
        - 0.95
      - - 2.772
        - 0.95
      - - 2.805
        - 0.95
      - - 2.839
        - 0.95
      - - 2.872
        - 0.95
      - - 2.906
        - 0.95
      - - 2.939
        - 0.95
      - - 2.973
        - 0.95
      - - 3.006
        - 0.95
      - - 3.04
        - 0.95
      - - 3.073
        - 0.95
      - - 3.107
        - 0.95
      - - 3.141
        - 0.952
      - - 3.174
        - 0.97
      - - 3.208
        - 1.053
      - - 3.241
        - 1.255
      - - 3.275
        - 1.469
      - - 3.308
        - 1.457
      - - 3.342
        - 1.234
      - - 3.375
        - 1.041
      - - 3.409
        - 0.967
      - - 3.442
        - 0.952
      - - 3.476
        - 0.95
      - - 3.509
        - 0.95
      - - 3.543
        - 0.95
      - - 3.577
        - 0.95
      - - 3.61
        - 0.95
      - - 3.644
        - 0.95
      - - 3.677
        - 0.95
      - - 3.711
        - 0.95
      - - 3.744
        - 0.95
      - - 3.778
        - 0.95
      - - 3.811
        - 0.95
      - - 3.845
        - 0.95
      - - 3.878
        - 0.95
      - - 3.912
        - 0.95
      - - 3.946
        - 0.95
      - - 3.979
        - 0.95
      - - 4.013
        - 0.95
      - - 4.046
        - 0.95
      - - 4.08
        - 0.95
      - - 4.113
        - 0.95
      - - 4.147
        - 0.95
      - - 4.18
        - 0.95
      - - 4.214
        - 0.95
      - - 4.247
        - 0.95
      - - 4.281
        - 0.95
      - - 4.315
        - 0.95
      - - 4.348
        - 0.95
      - - 4.382
        - 0.95
      - - 4.415
        - 0.95
      - - 4.449
        - 0.95
      - - 4.482
        - 0.95
      - - 4.516
        - 0.95
      - - 4.549
        - 0.95
      - - 4.583
        - 0.95
      - - 4.616
        - 0.95
      - - 4.65
        - 0.95
reproduce:
  command: python3 findings/code/elghamry-2-j141627/verify_elg2.py
  files:
  - path: findings/code/elghamry-2-j141627/verify_elg2.py
    label: 100% offline verification & figure script
  - path: findings/code/elghamry-2-j141627/spherex_dr1_spectrum.csv
    label: 110-channel 2025-2026 NASA SPHEREx DR1 spectrum
  - path: findings/code/elghamry-2-j141627/desi_dr1_spectroscopy.json
    label: 2,114 s DESI DR1 optical line EWs & SDSS DR18 parameters
  - path: findings/code/elghamry-2-j141627/neowise_visits.csv
    label: 22 NEOWISE-R visits confirming non-variable IR core
  - path: findings/code/elghamry-2-j141627/summary.json
    label: Frozen archive metadata & literature audit
  repo: https://github.com/pharaouk/elg-discoveries
  data_inputs: Public SDSS DR18, DESI DR1 (SPARCL targetid 39633001025375132), AllWISE, NEOWISE-R, DECam Legacy
    DR10, GALEX, NVSS, and NASA SPHEREx DR1.
credit:
  observed_by: SDSS, DESI, NASA WISE/NEOWISE-R, DECam Legacy Surveys DR10, NASA SPHEREx, GALEX, NVSS
  measured_by: Farouk Elghamry
  found_by: Farouk Elghamry (@pharaouk)
data:
  survey: SDSS DR18 + DESI DR1 + AllWISE + NEOWISE-R + DECam DR10 + NASA SPHEREx DR1 + GALEX + NVSS
  release: SDSS DR18 / DESI DR1 / AllWISE / SPHEREx DR1
  usage_rules: Public archive data; verification code MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - SIMBAD
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - OpenAlex
  - arXiv
  - Zenodo
  - Skydex
  - VizieR
  result: Cataloged only as a generic SDSS galaxy (G, z=0.067) in SIMBAD and NED with no AGN/starburst classification.
    0 hits in OpenAlex, arXiv, Zenodo, Skydex, AAVSO VSX, and ALeRCE as of 2026-12-10.
reported_to: not yet
---

## Evidence
Whereas traditional mid-IR galaxy-wide waste-heat searches (e.g., G-HAT) select dusty starbursts whose `3.3 μm` PAH emission resolves them in NASA SPHEREx DR1, inverting the selection to audit all **`36,252` strictly spectroscopically passive SDSS DR18 ellipticals** (`fracDeV ≥ 0.85`, `C ≥ 2.55`, `BPT = -1`, `log sSFR < -11.3`, `D_n4000 ≥ 1.75`) isolates **only 2 (`0.0055%`)** smooth, isolated, radio-dead warm-MIR ellipticals—led by **`ELG-2` (`SDSS J141627.18+355511.0`)**:
- **Deep `2,114 s` DESI DR1 Optical Spectrum (`DESI J214.1133+35.9196`, `sep = 0.06"`):** Confirms a textbook dead stellar population with pure **`Hα = -1.17 ± 0.12 Å` (`-9.6σ` absorption)**, **`Hβ = -1.73 ± 0.22 Å` (`-8.0σ` absorption)**, weak **`Hδ = -1.05 ± 0.72 Å`** (ruling out a post-starburst E+A galaxy), and **zero `[O II] 3727`, `[O III] 5007`, `[N II] 6584`, or `[S II] 6716` emission**.
- **110-Channel 2025–2026 NASA SPHEREx DR1 Spectrum:** Shows a flat rest-frame continuum across `3.10–3.50 μm` with **no `3.29 μm` starburst PAH feature** (`F_PAH = 0.612` vs. continuum `0.923 mJy`, `-5.1σ`, with sampling at `3.15–3.19`, `3.28`, and `3.36–3.40 μm` rest frame ruling out the broad `~1.5×` starburst PAH wing seen across star-forming G-HAT galaxies).
- **Multi-Wavelength Cleanliness:** Smooth isolated De Vaucouleurs elliptical in DECam DR10 (`fracDeV = 0.966`, `C = 2.79`, `R50 = 1.45"`, nearest NED galaxy `12.2"` away); radio-dead in NVSS (`-0.53σ`), UV-quiet in GALEX NUV (`2.73σ`), non-variable across `22` NEOWISE-R visits (`10.43 yr`, `σ_W1 = 0.0194 mag`), and below the hot-AGN `W1 - W2 > 0.8` box (`W1 - W2 = +0.266`).

## Measured
- **SDSS DR18 / DESI DR1:** `ra = 214.11333°`, `dec = +35.91965°`, `z = 0.06701 ± 0.00001`, `r = 17.17`, `fracDeV = 0.966`, `C = 2.79`, `D_n4000 = 1.80`, `log(M*/M_☉) = 10.36`, `log(sSFR / yr⁻¹) = -12.04`. DESI DR1 EWs: `Hα = -1.172 ± 0.122 Å`, `Hβ = -1.725 ± 0.215 Å`, `Hδ = -1.046 ± 0.719 Å`, `[O III] 5007 = -0.900 ± 0.223 Å`, `[N II] 6584 = -0.119 ± 0.126 Å`.
- **2MASS & AllWISE:** `W1 = 14.052 ± 0.027`, `W2 = 13.786 ± 0.036`, `W3 = 10.936 ± 0.092` (`11.8σ` cat / `17.3σ` img), `W4 = 8.695 ± 0.273` (`4.0σ` cat / `5.0σ` img), `cc_flags = 0000`, `ext_flg = 0`, `nb = 1`.
- **NASA SPHEREx DR1 (MJD `60826–61230`):** `110` channels; `F(W1) = 0.940 mJy`, `F(W2) = 0.778 mJy`.
- **Radio / UV / NEOWISE:** `NVSS = -0.53σ`; `GALEX NUV = 2.73σ`; `376` NEOWISE-R exposures (`σ_W1 = 0.0194m`, `σ_W2 = 0.0513m`).

## Inferred
- **Mid-IR Luminosity Proxy:** `W2 - W3 = +2.850` and `W3 - W4 = +2.241` correspond to a warm mid-IR energy fraction `γ_MIR ≈ 46%–52%` of optical/NIR stellar output (`d_L ≈ 300 Mpc`, `M_* ≈ 2.3 × 10¹⁰ M_☉`).
- **Physical Interpretation:** The leading natural rival that must be tested first is a **heavily dust-enshrouded (`A_V > 5`) Compton-thick Type-2 Seyfert nucleus or ultra-compact nuclear starburst** whose optical emission lines and NUV light are completely extinguished while `12–22 μm` emission escapes; alternatively, it satisfies archival photometric/spectroscopic criteria for a warm galaxy-scale waste-heat / Kardashev Type III candidate.

## Confidence
High (computed) that `ELG-2` is an exceptionally rare (`1 of 2` in `36,252` SDSS dead ellipticals), optically passive, radio/UV-quiet, `3.3 μm`-PAH-poor warm-MIR elliptical. Distinguishing a Compton-thick buried AGN from an anomalous smooth thermal emitter requires `5–28 μm` spectroscopy and X-ray/deep-radio imaging.

## Left out
SPHEREx pixels with bad/transient/missing quality flags and NEOWISE-R frames with `qual_frame = 0` or `saa_sep ≤ 5` were excluded.

## Open questions
1. **JWST MIRI MRS (`5–28 μm`):** Cleanly separates `7.7/11.3 μm` PAH features and high-ionization `[Ne V] 14.3 μm` / `[O IV] 25.9 μm` buried-AGN lines from a smooth `~250–350 K` blackbody continuum.
2. **Chandra / NuSTAR Hard X-rays or VLA 3 GHz (`< 0.1 mJy`):** Directly tests for a Compton-thick AGN core hidden below NVSS's `2.5 mJy` limit.

## Reproduce
Run `python3 findings/code/elghamry-2-j141627/verify_elg2.py` offline against the attached frozen archive tables. Full repository: `https://github.com/pharaouk/elg-discoveries`.

## Corrections
- 2026-12-10: Initial entry prepared by Farouk Elghamry.
- 2026-12-10: Updated display designation to `ELG-2`, discoverer handle formatting (`@pharaouk`), and companion repository URL (`https://github.com/pharaouk/elg-discoveries`).
