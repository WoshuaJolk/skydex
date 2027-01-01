---
superseded_by: elg-1-j155337
id: elghamry-1-j155337
name: ELG-1 (Gaia DR4 1382999264817481088)
short_description: Isolated 172 pc UV-dead red dwarf with a co-moving 547 K mid-IR excess oscillating 49% over 16
  years
claim: Candidate isolated, high-velocity (55.4 km/s), UV-quiet M2V dwarf at 171.8 pc hosting an unpublished co-moving
  547 K extreme mid-IR excess (f_IR = 4.59%, W3 = 25.5 sigma) exhibiting 49% 4.6 um oscillation across AllWISE,
  NEOWISE-R, and 2026 NASA SPHEREx DR1 while optical ZTF stays flat.
claim_type: new discovery
kind: debris-disk
moving: false
known_host: true
discoverer: '@pharaouk'
discovered_date: '2026-12-10'
viewer: data-plot
coords:
  ra_deg: 238.40762
  dec_deg: 40.47922
  epoch_mjd: 61057.0
identifiers:
- ELG-1
- Gaia DR4 1382999264817481088
- Gaia DR3 1382999264817481088
- WISEA J155337.86+402844.9
images:
  cutouts:
  - src: findings/assets/elghamry-1-j155337/cutout.webp
    label: DECam Legacy DR10 Color (36" · N up, E left · 0 background galaxies)
  - src: findings/assets/elghamry-1-j155337/allwise_w3.webp
    label: AllWISE W3 12 μm (54" · 25.5σ point-source excess)
  fov_arcsec: 36.0
  scale_label: 10" (~1,718 AU)
summary_rows:
- label: ir excess
  value: 547 K · f_IR = 4.59%
  dim: W3 25.5σ · W4 6.1σ · P_chance 1 in 820k
- label: variability
  value: ΔW2 = 0.488m (10.4 yr)
  dim: 8.8× > 22 red controls · ZTF zr MAD 0.016m
- label: co-motion
  value: κ = 0.978 (>21σ locked)
  dim: CatWISE (-70.2,+46.4) vs Gaia (-54.8,+40.3) mas/yr
- label: spherex dr1
  value: 104 ch · F(W2)/F(W1)=0.831
  dim: Live 2026.07 excess above 3,481 K photosphere
- label: host star
  value: M2V · d = 171.8 pc
  dim: v_tan 55.4 km/s · RUWE 1.012 · NUV 2.61σ
viewer_data:
  export_pill: 4.6 μm flux swings 49% (2010–2026) · optical star flat
  plot:
    mode: timeseries
    x_label: Observation Year (2010–2026)
    y_label: Relative Flux (% of Median)
    y_suffix: '%'
    x_min: 2009.8
    x_max: 2026.8
    y_min: 78
    y_max: 134
    y_ref: 100
    legend_pos: bottom-left
    series:
    - label: Mid-IR 4.6 μm (AllWISE + 22 NEOWISE + SPHEREx)
      color: '#f59e0b'
      style: line+points
      points:
      - - 2010.4
        - 113.68
      - - 2014.089
        - 106.59
      - - 2014.575
        - 115.43
      - - 2015.081
        - 123.28
      - - 2015.563
        - 128.85
      - - 2016.077
        - 98.61
      - - 2016.548
        - 91.47
      - - 2017.082
        - 102.35
      - - 2017.535
        - 102.45
      - - 2018.079
        - 83.27
      - - 2018.522
        - 97.75
      - - 2019.084
        - 108.42
      - - 2019.521
        - 98.56
      - - 2020.081
        - 97.66
      - - 2020.524
        - 102.12
      - - 2021.078
        - 98.51
      - - 2021.521
        - 101.41
      - - 2022.083
        - 82.21
      - - 2022.526
        - 91.43
      - - 2023.08
        - 105.51
      - - 2023.523
        - 112.95
      - - 2024.077
        - 88.41
      - - 2024.52
        - 88.57
      - - 2026.07
        - 107.08
    - label: Optical ZTF r-band (seasonal medians)
      color: '#38bdf8'
      style: line+points
      points:
      - - 2018.475
        - 96.44
      - - 2019.299
        - 99.89
      - - 2019.526
        - 100.6
      - - 2020.342
        - 99.73
      - - 2020.506
        - 99.77
      - - 2021.481
        - 98.24
      - - 2024.29
        - 99.74
reproduce:
  command: python3 findings/code/elghamry-1-j155337/verify_elg1.py
  files:
  - path: findings/code/elghamry-1-j155337/verify_elg1.py
    label: 100% offline verification & figure script
  - path: findings/code/elghamry-1-j155337/neowise_visits.csv
    label: 22 NEOWISE-R semi-annual visit medians (2014-2024)
  - path: findings/code/elghamry-1-j155337/spherex_dr1_spectrum.csv
    label: 104-channel 2025-2026 NASA SPHEREx DR1 spectrum
  - path: findings/code/elghamry-1-j155337/ztf_seasonal.csv
    label: ZTF DR24 optical seasonal medians
  - path: findings/code/elghamry-1-j155337/summary.json
    label: Frozen archive metadata & literature audit
  - path: findings/code/elghamry-1-j155337/allwise_red_controls_neowise.csv
    label: 22 all-sky red point-source control stars
  repo: https://github.com/pharaouk/elg-discoveries
  data_inputs: Public ESA Gaia DR4, NASA AllWISE, NEOWISE-R, CatWISE2020, ZTF DR24, DECam Legacy DR10, and NASA
    SPHEREx DR1.
credit:
  observed_by: ESA Gaia, NASA WISE/NEOWISE-R, ZTF, DECam Legacy Surveys DR10, NASA SPHEREx, GALEX, NVSS
  measured_by: Farouk Elghamry
  found_by: Farouk Elghamry (@pharaouk)
data:
  survey: Gaia DR4 + AllWISE + NEOWISE-R + CatWISE2020 + ZTF DR24 + DECam DR10 + NASA SPHEREx DR1
  release: Gaia DR4 / AllWISE / NEOWISE-R / CatWISE2020 / ZTF DR24 / SPHEREx DR1
  usage_rules: Public archive data; verification code MIT licensed.
known_check:
  date: '2026-12-10'
  sources:
  - SIMBAD
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - Gaia DR4 BH
  - Gaia DR3/DR4 NSS
  - Gaia DR4 Exoplanets
  - NASA Exoplanet Archive
  - OpenAlex
  - arXiv
  - Zenodo
  - Skydex
  - Cotten & Song 2016
  - McDonald et al. 2012
  - Patel et al. 2014
  - Suazo et al. 2024
  result: 0 matches in SIMBAD (30"), AAVSO VSX (20"), ALeRCE/ZTF (15"), Gaia DR4 BH/NSS/Exoplanets, NASA Exoplanet
    Archive, OpenAlex, arXiv, Zenodo, Skydex, and VizieR IR-excess catalogs (verified with Beta Pic and VSX positive
    controls on 2026-12-10). NED lists only the bare WISEA catalog entry (*) without characterization.
reported_to: not yet
---

## Evidence
Multi-observatory astrometry, 16-year mid-IR light curves, 22 red photometric controls, deep DECam DR10 imaging, and 104-channel 2025–2026 NASA SPHEREx DR1 spectroscopy independently confirm a bound, variable warm mid-IR excess around the isolated M2V dwarf `Gaia DR4 1382999264817481088` (`WISEA J155337.86+402844.9`):
- **Mid-IR Proper-Motion Co-Motion (>21σ):** Independent CatWISE2020 measures `pm = (-70.24 ± 3.80, +46.42 ± 3.90) mas/yr`, and 22 semi-annual NEOWISE-R visits (2014.09–2024.52, 529 epochs) measure `(-53.56, +39.40) mas/yr`, tracking Gaia DR4 `(-54.80, +40.28) mas/yr` with projection factor `κ = 0.978`. This rules out a stationary background dusty galaxy supplying the `4.6 μm` excess.
- **Red-Control Falsification (8.8×–9.6× excess variability):** Across 22 NEOWISE-R visits, `W2` oscillates coherently by `ΔW2 = 0.488 mag` (`σ_W2 = 0.1248 mag`) and `ΔW1 = 0.300 mag`, whereas 22 all-sky red point-source controls (`W1 - W2 ∈ [0.18, 0.55]`) exhibit median `σ_W2 = 0.0141 mag` (`8.8×` smaller) and median `ΔW2 = 0.051 mag` (`9.6×` smaller).
- **2025–2026 NASA SPHEREx DR1 & Optical Invariance:** 104 calibrated SPHEREx channels (`0.75–5.01 μm`, median epoch `2026.07`) match a `3,481 K` M2V photosphere across `0.8–2.5 μm` before bending sharply upward at `3.5–5.01 μm` (`F(W1) = 4.642 mJy`, `F(W2) = 3.857 mJy`, `F(W2)/F(W1) = 0.831`, synthetic `W2 = 11.622 mag`), confirming the warm excess remains active in 2026 while 89 ZTF DR24 optical epochs remain flat (`zr MAD = 0.0160 mag`).
- **Zero Background Galaxies & Non-Young Host:** DECam Legacy DR10 shows an isolated, unsaturated point source with `0` neighbors inside `7.5"`; GALEX NUV is quiet (`2.61σ`), NVSS 1.4 GHz is radio-dead (`-1.24σ`), and the tangential velocity (`55.4 km/s`) indicates a kinematically mature field star.

## Measured
- **Gaia DR4 (`1382999264817481088`):** `ra = 238.40762°`, `dec = +40.47922°`, `parallax = 5.821 mas` (`d = 171.79 pc`), `pm = (-54.80, +40.28) mas/yr`, `G = 16.10`, `BP - RP = 2.59`, `RUWE = 1.012`, `Teff = 3,481 K`, `log g = 4.79`.
- **2MASS & AllWISE (`WISEA J155337.86+402844.9`):** `J = 13.311`, `H = 12.669`, `Ks = 12.348`, `W1 = 12.007 ± 0.023`, `W2 = 11.557 ± 0.021`, `W3 = 10.083 ± 0.043` (`25.5σ`), `W4 = 8.338 ± 0.178` (`6.1σ`), `cc_flags = 0000`, `ext_flg = 0`, `nb = 1`.
- **CatWISE2020:** `pmRA = -70.24 ± 3.80 mas/yr`, `pmDec = +46.42 ± 3.90 mas/yr`, `W1 = 12.043`, `W2 = 11.626`.
- **NEOWISE-R (2014.09–2024.52):** `529` clean exposures across `22` visits; `W1` median `12.069` (`ΔW1 = 0.300`), `W2` median `11.688` (`ΔW2 = 0.488`, `σ_W2 = 0.1248`).
- **NASA SPHEREx DR1 (MJD `60851–61264`):** `104` channels; median `F(3.1–3.6 μm) = 4.642 mJy`, `F(4.25–4.95 μm) = 3.857 mJy` (`W2_syn = 11.622`).
- **ZTF DR24 & Ancillary:** `zr` median `16.449` (`MAD = 0.0160 mag`, `40` pts); `zi` median `15.120` (`MAD = 0.0185`, `13` pts); `GALEX NUV = 2.61σ`; `NVSS 1.4 GHz = -1.24σ`.

## Inferred
- **Two-Blackbody SED Fit:** Anchoring the stellar photosphere at `T_* = 3,481 K` yields a warm thermal component at `T_dust = 547 K` with fractional bolometric luminosity `f_IR = L_IR / L_* = 4.59%` (note `W4` sits slightly above the single-temperature `547 K` curve, suggesting either an additional cooler belt component or non-blackbody emissivity).
- **Chance Alignment Probability:** An empirical 1-degree AllWISE cone contains `63` sources with `W3 ≤ 10.13` and `W1 - W3 ≥ 1.2`, yielding `P_chance = 1.22 × 10⁻⁶` (`1 in 820,000`) within `0.5"`—independent of the `>21σ` CatWISE2020 co-motion proof.
- **Physical Interpretation:** Leading natural explanation is a violent rocky planetesimal collision / extreme variable warm debris disk around a mature M2V dwarf; anomalous bound thermal emission models (including technosignature waste-heat hypotheses) cannot be distinguished from warm silicate dust without `8–13 μm` spectroscopy.

## Confidence
High (computed): `>21σ` CatWISE2020 co-motion, `κ = 0.978` NEOWISE-R co-motion, `8.8×` excess `W2` dispersion over 22 red controls, `25.5σ` AllWISE `W3` detection, and 104-channel 2026 NASA SPHEREx confirmation make the existence of a bound, time-variable warm mid-IR source robust. The physical origin (collisional dust vs. alternative compact warm emitter) remains open pending mid-IR spectroscopy.

## Left out
NEOWISE-R frames with `qual_frame = 0`, `qi_fact = 0`, or `saa_sep ≤ 5` were excluded, as were SPHEREx pixels with bad/transient/saturated quality flags.

## Open questions
1. **JWST MIRI LRS (`5–14 μm`):** Decisively tests for a `10 μm` amorphous/crystalline silicate emission feature (collisional rocky debris vapor) versus a featureless thermal continuum.
2. **Optical Spectroscopy (`Hα`, `Li I 6708 Å`, RV):** Measures radial velocity for full 3D `(U, V, W)` Galactic kinematics and tests for chromospheric accretion or hidden close binarity.

## Reproduce
Run `python3 findings/code/elghamry-1-j155337/verify_elg1.py` offline against the attached frozen archive CSVs (no network access required). Full repository: `https://github.com/pharaouk/elg-discoveries`.

## Corrections
- 2026-12-10: Initial entry prepared by Farouk Elghamry.
- 2026-12-10: Updated display designation to `ELG-1`, discoverer handle formatting (`@pharaouk`), and companion repository URL (`https://github.com/pharaouk/elg-discoveries`).
