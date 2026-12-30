---
id: gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion
name: "TYC 3375-50-1 / Gaia DR4 962429023448069888 (TIC 307518576)"
short_description: "Bright (G=9.91, 280 pc) ellipsoidal CP1 Am turnoff binary hosting a 1.18-1.28 Msun massive white-dwarf candidate"
claim: "TYC 3375-50-1 (Gaia DR4 962429023448069888, TIC 307518576, G = 9.91, d = 280 pc) is a non-stripped CP1 metallic-line Am turnoff star (concordant unflagged Gaia FLAME Teff = 7170 K, M1 = 1.602 Msun, R1 = 1.721-1.747 Rsun; GSP-Phot 7233 K; LAMOST DR7 7208 K, logg = 3.974; DD-Payne 7079 K, logg = 4.143) in a P = 1.539157 d, K1 = 105.11 +/- 0.67 km/s, f(M) = 0.1851 Msun SB1 orbit exhibiting a zero-free-timing phase-locked ellipsoidal wave in TESS (A2 = -10,244 ppm, SNR = 102.8, |Delta phi_2| = 0.0053, TESScut on-target 0.15-0.21 px; Doppler beaming B1 = -839 ppm vs -947 ppm predicted) and OBMT-masked Gaia DR4 EpochPhotometry (WLS A2,G = -12,037 ppm, OLS -11,144 ppm, A2,BP/A2,RP = 1.31) with zero eclipses (UL_3sigma < 1.6-2.1 ppt), zero H-alpha emission, zero GALEX UV excess (Delta UV = -0.38 mag), and narrow single-lined RVS broadening (vbroad = 50.6 +/- 3.9 km/s, r = +0.263, p = 0.160). Radiative Roche modeling with the concordant ~7200 K parameters yields M2 = 1.18-1.28 Msun (sub-Chandrasekhar massive white-dwarf candidate, ruling out single luminous F/A MS companions), while flagged ApRvs 6796 K (flags=199999...) gives a 1.79 Msun sensitivity bound."
claim_type: candidate
status: candidate
hunt: ellipsoidal-compact-companions
kind: binary/dark-companion
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
uat:
  - "Compact objects"
  - "Ellipsoidal variable stars"
  - "Spectroscopic binary stars"
  - "White dwarf stars"
  - "Am stars"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/figure.webp"
  figure_caption: "TYC 3375-50-1: TESS/Gaia phase-locked ellipsoidal & beaming folds, 30-transit RVS orbit, and M2 = 1.18-1.28 Msun WD model."
coords:
  ra_deg: 93.915437
  dec_deg: 45.131195
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 962429023448069888"
  - "TYC 3375-50-1"
  - "TIC 307518576"
  - "LAMOST J061539.70+450752.7"
summary_rows:
  - label: "spectroscopic orbit"
    value: "P = 1.539157 d, f(M) = 0.1851 Msun"
    dim: "K1 = 105.11 +/- 0.67 km/s (30 RVS transits, RMS = 1.85 km/s); CP1 Am star"
  - label: "zero-free-timing lock"
    value: "A2 = -10,244 ppm · B1 = -839 ppm"
    dim: "TESS |Delta phi_2| = 0.0053; Gaia EP A2,BP/A2,RP = 1.31; pred beaming -947 ppm"
  - label: "companion mass M2"
    value: "1.18 - 1.28 Msun (massive WD)"
    dim: "Unflagged Gaia FLAME (7170 K) / GSP-Phot / LAMOST (7208 K); flagged ApRvs 1.79 Msun"
  - label: "SB2 & control veto"
    value: "vbroad r = +0.263 (p = 0.160)"
    dim: "Single F5V excluded (|A2,max| = 8.0-8.7 ppt); 0/84 ctrl FPR (CP95 <= 4.30%)"
known_check:
  date: "2026-12-29"
  result: "Live CfA Sesame SIMBAD identifies Gaia DR4 962429023448069888 as TYC 3375-50-1 (otype Pe*, SpType kA5hA4mA9Si), matching Shang et al. (2022, ApJS 259, 63, VizieR J/ApJS/259/63) CP1 non-magnetic metallic-line Am star (Teff = 7052 +/- 230 K, logg = 4.07 +/- 0.22); LAMOST DR5 DD-Payne (Xiang et al. 2019, J/ApJS/245/34) gives Teff = 7079 K, logg = 4.143, and LAMOST DR7 ObsID 191901246 gives Teff = 7208 K, logg = 3.974, RV = -80.78 km/s. AAVSO VSX lists only an automated Gaia DR3 classifier import (DSCT|GDOR|SXPHE). Zero prior binary, ellipsoidal, or compact-companion claims exist across SB9, Gaia DR3 NSS (I/357), VizieR binary catalogs, Zenodo, arXiv, or Skydex."
credit:
  observed_by: "ESA Gaia Mission (DR4 NssTwoBodyOrbit, RvsEpochParametersSingle, EpochPhotometry, FLAME, GSP-Phot), NASA TESS Mission, LAMOST DR7, and GALEX/2MASS/WISE"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
reproduce:
  command: "python3 -I findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/reproduce.py"
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/data/gaia_dr4_962429023448069888_rvs_epochs.csv"
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/data/gaia_dr4_962429023448069888_phase_photometry.csv"
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/data/ellipsoidal_population_audit.csv"
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/data/calibration_and_physics.json"
    - path: "findings/code/gaia-dr4-962429023448069888-bright-ellipsoidal-compact-companion/data/checksums.json"
---

## Summary

From a whole-sky Gaia DR4 harvest of `6,224` `VariCompactCompanion` sources and `16,789` short-period (`P in [0.15, 25] d`) high-mass-function `SB1` orbits (`45` top novel non-EB systems deep-vetted in TESS, raw Gaia DR4 `EpochPhotometry`, `RvsEpochParametersSingle`, `ApXp`, and GALEX/2MASS/WISE), we identify **`TYC 3375-50-1` (`Gaia DR4 962429023448069888`, `TIC 307518576`, `G = 9.91`, `d = 280 pc`)**—a non-magnetic `CP1` metallic-line Am turnoff star (Shang et al. 2022)—as a bright ellipsoidal binary hosting a **`1.18–1.28 Msun` sub-Chandrasekhar massive white-dwarf candidate**. Our blind pipeline recovers the published dormant neutron-star candidate `2MASS J12555656+5658463` (Mazeh et al. 2022) and achieves `0/84` false positives (`CP95 <= 4.30%`) across `42` EB and `42` low-`f(M)` controls.

## Zero-Free-Timing Ellipsoidal & Doppler Beaming Lock

Fixing the Gaia DR4 spectroscopic orbit (`P = 1.539157 d`, `t_periastron = -0.008863 d` from `J2017.5`, `e = 0.0088`, `omega_1 = 239.33 deg`, `K1 = 105.11 +/- 0.67 km/s`, `f(M) = 0.1851 Msun`) with zero free timing parameters, `TESS-SPOC` Sectors 60 and 73 (`CROWDSAP = 0.947`) display a stable ellipsoidal double wave (`S60 A2 = -10,498 ppm`, `S73 A2 = -9,642 ppm`; combined `A2 = -10,244 ppm`, `SNR = 102.8`, `|Delta phi_2| = 0.0053` cycles) plus relativistic Doppler beaming matching theory in sign and amplitude (`60`-bin WLS `B1 = -839 ppm`, OLS `-824 ppm` vs predicted `-947 ppm`). `TESScut` 9x9 difference images localize the wave strictly on-target (`0.214 px` in S60, `SNR = 11.2`; `0.149 px` in S73, `SNR = 20.9`). Independently, OBMT `2228–2243` bit-12-masked Gaia DR4 `EpochPhotometry` (`82` clean transits) locks at `A2,G = -12,037 ppm` (`|Delta phi_2,G| = 0.00007`, WLS; `-11,144 ppm`, `0.0028`, OLS), `A2,BP = -13,413 ppm`, and `A2,RP = -10,273 ppm` (`A2,BP/A2,RP = 1.31`). Joint harmonic-plus-dip fits exclude grazing eclipses (`phi = 0.0`: `UL_3sigma = 1,585 ppm`, `Delta BIC = -8.51`; `phi = 0.5`: `UL = 2,147–2,671 ppm`, `Delta BIC = -1.34`).

## Stellar Parameters, Chromatic Veto & Concordant Masses

All `30` raw Gaia DR4 `RvsEpochParametersSingle` transits match the `SB1` orbit (`RMS = 1.85 km/s`, `0` SB2 flags) with tightly clustered line widths (`vbroad = 50.59 +/- 3.91 km/s`, `Pearson r = +0.263, p = 0.160`, `+3.15 km/s` slope consistent with tidal elongation). Gaia DR4 `ApXp` confirms zero H-alpha emission (`ew_espels_halpha_probability = 0.0`), while the `CP1` Am classification (`kA5hA4mA9Si`) supports tidal synchronization, rules out magnetic `alpha^2 CVn` starspot impostors, and explains the Ca-depletion artifact (`[alpha/Fe] = -0.374`) in Gaia DR4 `ApRvs` (`teff_gspspec_calib = 6796 K`, heavily flagged `flags_gspspec = 199999...` at `vbroad = 50.6 km/s`). Four independent unflagged measurements—Gaia `FLAME` (`7170 +/- 81 K, M1 = 1.602 Msun, R1 = 1.747 Rsun` raw / `1.721` plx-corr), Gaia `GSP-Phot` (`7233 K, 1.556 Msun, 1.748 Rsun`), LAMOST DR7 (`7208 K, logg = 3.974`), and DD-Payne/Shang+2022 (`7052–7079 K, logg = 4.07–4.14`)—converge on a radiative (`beta_GD = 0.25`) primary:

| Stellar Model (`Teff`, `M1`, `R1`, `beta_GD`) | `i` (deg) | **`M2` (`Msun`)** | `f_RL` | `v_sync sin i` | `|A2_max|` F5V (`F2/F1=0.35`) |
|---|---:|---:|---:|---:|---:|
| **Gaia `FLAME` raw (`7170 K, 1.602, 1.747, 0.25`)** | `67.0` | **`1.243`** | `0.548` | `52.9 km/s` | `8,375 ppm` *(excluded)* |
| **Gaia `FLAME` plx-corr (`7170 K, 1.602, 1.721, 0.25`)** | `73.2` | **`1.177`** | `0.538` | `54.2 km/s` | `7,994 ppm` *(excluded)* |
| **Gaia `GSP-Phot` (`7233 K, 1.556, 1.748, 0.25`)** | `63.1` | **`1.281`** | `0.556` | `51.2 km/s` | `8,704 ppm` *(excluded)* |
| **LAMOST DR7 (`7208 K, 1.500, 1.721, 0.25`)** | `63.0` | **`1.258`** | `0.555` | `50.4 km/s` | `8,710 ppm` *(excluded)* |
| *Flagged `ApRvs` sensitivity (`6796 K, 1.33, 1.936, 0.12`)* | *`42.8`* | *`1.792`* | *`0.668`* | *`43.2 km/s`* | *(flagged `199999...`)* |

Under all four concordant models, a single luminous `~1.25 Msun` F5V companion (`F2/F1 ~ 0.35`) caps the diluted ellipsoidal amplitude at `7,994–8,710 ppm` even at `i = 90 deg` (below the observed `10,244 ppm`) and would eclipse for `i > 67.5 deg`; GALEX (`Delta UV = -0.38 mag`) and `A2,BP/A2,RP = 1.31` likewise rule out hotter A-star or stripped-Algol companions (`24/45` sample binaries killed as Algols).

## Confidence & Limitations

Concordant unflagged parameters robustly place the unseen companion at **`M2 = 1.18–1.28 Msun`** (a sub-Chandrasekhar massive white-dwarf candidate rather than a `1.8–2.0 Msun` neutron star; the flagged `ApRvs` `6796 K` value is retained only as a sensitivity check). While single luminous MS companions are excluded, a **hierarchical inner binary of two `0.60–0.63 Msun` K7V/M0V dwarfs** (`R ~ 0.58–0.61 Rsun`) has a **`0.090–0.099 d` (`2.16–2.38 hr`) detached Mardling & Aarseth stability window** (`P_in = 0.200–0.301 d`) and contributes **only `1.9–2.3%` of `L1`** (`~1%` per star), remaining invisible in SED, GALEX, `BP-RP`, and Gaia RVS. At `G = 9.91`, high-SNR optical/NIR echelle spectroscopy (`R >= 40,000`) and precision `Teff`/`v sin i` fitting are needed to test for faint K/M inner-binary lines.

## Reproduce

Run `python3 -I reproduce.py` (Python 3 stdlib only, offline) to verify all 5 frozen proof files, refit the 30-transit Gaia DR4 RVS orbit and flat `vbroad` correlation, verify OLS/WLS ellipsoidal `A2` and TESS Doppler beaming `B1`, recompute the concordant `M2 = 1.18–1.28 Msun` masses, and check the `0/84` control bound.

## Corrections

- 2026-12-29: Initial submission.
