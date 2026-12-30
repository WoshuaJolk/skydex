---
id: gaia-dr4-south-eq-seven-young-cluster-escapers
name: "Gaia DR4 5308602873761727360"
batch_count: 7
short_description: "Seven zero-prior-art Equatorial & non-GALAH Southern young-cluster escapers in Gaia DR4 x TESS x eRASS1"
claim: "A bidirectional five-model 9D chemodynamical traceback of 1,869,765 clean, single, non-GALAH Equatorial and Southern (Dec <= +10 deg, d <= 850 pc) ESA Gaia DR4 FGK dwarfs (zero hits across all 15 NSS + _supp tables, >1 arcsec crowded-field deduplicated, rv_nb_transits >= 15) across 50 young open clusters (15–200 Myr, FGK-dwarf-only DR4 RVS centroids avoiding a 0.66 km/s median / 6.25 km/s max non-FGK RV bias) isolates seven strictly uncatalogued far-flung escapers 73.1–233.7 pc (9.6–25.8x r_J) from ASCC 58, Collinder 140, Alessi 24, Alessi 5, and Theia 172 (zero prior-art hits across live Harvard SIMBAD TAP, live AAVSO VSX, 27 CfA VizieR catalogs, OpenAlex, arXiv, Zenodo, GALAH DR4, and all 3,541 live Skydex findings). Past (-t) 6D hits show 5.65x more concealed fast-rotator + Ca II IRT young dwarfs than symmetric +t nulls (96/702 vs. 17/270; Forward Fisher p = 5.74e-4, Reverse Binomial p = 7.36e-15), rising to 7.00x (91/648 vs. 13/222; p = 4.72e-4 / 7.01e-16) for clusters <= 130 Myr, with 8/8 exact +9999.0 sentinel leakage invariance (max_abs_delta = 0.0). All seven converge to 1.1–15.8 pc across MWPotential2014, McMillan2017, and RotatingBar+LMC, beat four continuous rivals (min dlnL = +6.02 to +9.53), and are independently confirmed as young stars by multi-sector TESS rotation (2.16–7.81 d, 7/7), SRG/eROSITA eRASS1 X-rays (3/7, log L_X = 29.52–30.08 erg/s), and GALEX NUV (2/7), alongside 12/15 blind published tail/corona controls (7 Kos 2024 plus Tarricq et al. 2022 ASCC 58 member 5405609559179237120), 0/17 causal +t nulls, and 0/102 real 15-NSS/EB binary false positives."
claim_type: new discovery
status: candidate
kind: dissolved-cluster-escaper
moving: false
hunt: gaia-stellar-common-origins
uat:
  - "Open star clusters"
  - "Young star clusters"
  - "Stellar kinematics"
  - "Stellar rotation"
  - "X-ray stars"

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-30"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-south-eq-seven-young-cluster-escapers/figure.webp"
  figure_caption: "3-potential traceback, TESS gyrochronology with eRASS1 X-ray and GALEX NUV, blind 5D-RV check, and 5-model margins."

coords:
  ra_deg: 147.637026
  dec_deg: -53.232140
  epoch_mjd: 57936.0

identifiers:
  - "Gaia DR4 5308602873761727360"
  - "TIC 446296284"
  - "1eRASS J095032.5-531354"
  - "Gaia DR4 5613012155506070016"
  - "TIC 107002581"
  - "Gaia DR4 6633443299227800064"
  - "TIC 446549813"
  - "1eRASS J190657.4-584739"
  - "Gaia DR4 5259872935040173312"
  - "TIC 462357603"
  - "1eRASS J100415.8-555356"
  - "Gaia DR4 3127461254988676352"
  - "TIC 234219230"
  - "Gaia DR4 5237910774400845184"
  - "TIC 400191154"
  - "Gaia DR4 3156211525547526400"
  - "TIC 262596291"

summary_rows:
  - label: "escapers audited"
    value: "7 zero-prior-art"
    dim: "73.1–233.7 pc -> 1.1–15.8 pc @ -22.6 to -69.6 Myr (5 clusters)"
  - label: "bidirectional transfer"
    value: "96 vs 17 (5.65x; 7.00x <=130 Myr)"
    dim: "Fwd Fisher p = 5.74e-4 · Rev Binom p = 7.36e-15 · +9999 delta = 0.0"
  - label: "independent youth"
    value: "7/7 TESS · 3/7 eRASS1 · 2/7 GALEX"
    dim: "TESS 2.16–7.81 d · eRASS1 log L_X = 29.52–30.08 · Ca II 0.026–0.074"
  - label: "controls & vetoes"
    value: "12/15 pub (7 Kos24 + Tarricq+22) · 0/102 NSS"
    dim: "0/17 +t causal (16/17 time-blind) · AUC 1.000 sim / 0.898 real · 1 EB vetoed"

reproduce:
  command: "python3 -I findings/code/gaia-dr4-south-eq-seven-young-cluster-escapers/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-south-eq-seven-young-cluster-escapers/catalog_south_eq_escapers_and_controls.csv"
      label: "Frozen Gaia DR4 6D, 3-potential traceback, 2000-MC, perturbations, 5D-RV, TESS, eRASS1, GALEX, and 5-model table"
    - path: "findings/code/gaia-dr4-south-eq-seven-young-cluster-escapers/verification_summary.json"
      label: "Bidirectional transfer counts, +9999.0 leakage locks, non-FGK RV bias audit, N=60 blinded challenge, real-sky controls, and FGK cluster centroids"
    - path: "findings/code/gaia-dr4-south-eq-seven-young-cluster-escapers/reproduce.py"
      label: "Pure Python 3 stdlib offline verifier checking sealed digests and re-integrating all 7 escapers across MWPotential2014, McMillan2017, and RotatingBar+LMC"
  repo: null
  data_inputs: "ESA Gaia DR4 (GaiaSourceWithRv, all 15 Non-single_stars + _Supp tables, VariRotationModulation, VariEclipsingBinary, VariCompactCompanion, ApRvs, ApChem, ApEmission, AllSourceMatch, Dr3Neighbourhood); Hunt & Reffert (2024); GALAH DR4 (exclusion); MAST TESS QLP/SPOC; SRG/eROSITA eRASS1 Main v1.2; GALEX AIS; live Harvard SIMBAD TAP; AAVSO VSX; 27 CfA VizieR catalogs; OpenAlex; arXiv; Zenodo."

credit:
  observed_by: "ESA Gaia (DR4), NASA TESS (QLP/SPOC), SRG/eROSITA (eRASS1), and NASA GALEX (AIS)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"

data:
  survey: "ESA Gaia DR4, NASA TESS, SRG/eROSITA eRASS1, and NASA GALEX AIS"
  release: "Gaia DR4, TESS QLP/SPOC, eRASS1 Main v1.2, GALEX GR6+7 AIS"
  usage_rules: "All archival astrometric, spectroscopic, rotational, X-ray, and UV datasets are public open-access products."

known_check:
  date: "2026-12-30"
  sources:
    - "Live Harvard SIMBAD TAP (20 arcsec cone + exact Gaia DR3/DR2/TIC ident lookup, 2026-12-30) and live AAVSO VSX (20 arcsec)"
    - "27 CfA VizieR catalogs (Tarricq+22 table2, Hunt & Reffert 2024/2023, Kos 2024, Meingast+21, Kounkel+19/20, Cantat-Gaudin+20, Pang+21/22, Moranta+22, Gagne+18, Kerr+21/23, He+22, El-Badry+21, Prisinzano+22, Zari+18, Bouma+19, Castro-Ginard+22, Dias+21, Jaehnig+22, Tarricq+21, Carrera+19)"
    - "OpenAlex API, live arXiv API, Zenodo, and all 3,541 live Skydex findings (plus exclusion of 894,667 GALAH DR4 Dec<=+15 deg IDs)"
  result: "All 7/7 claimed escapers have 0 prior cluster/tail/corona/binary/VSX hits across live Harvard SIMBAD TAP, live AAVSO VSX, all 27 CfA VizieR catalogs, OpenAlex, arXiv, Zenodo, GALAH DR4, and all 3,541 live Skydex findings. An eighth blind candidate, Gaia DR4 5405609559179237120 (ASCC 58, 46.4 pc, 5.5 r_J), matched published ASCC_58 member Tarricq et al. (2022, A&A 659, A59, VizieR J/A+A/659/A59/table2, recno=3981, Proba=0.68) and is reclassified to blind published positive controls (lifting published recovery to 12/15). Near lead star 5308602873761727360, live SIMBAD lists two distinct non-conflicting objects within 20 arcsec: ROSAT X-ray counterpart 1RXS J095032.2-531402 (8.8 arcsec, matching 1eRASS J095032.5-531354; 2009MNRAS.394.1791S) and unrelated background star Gaia DR3 5308602873766138624 (5.1 arcsec, plx=2.403 mas vs 3.330 mas)."

reported_to: "not yet"
---

## Evidence

- **Bidirectional transfer (`1,869,765` clean non-GALAH Equatorial & Southern FGK dwarfs × `50` clusters):** From `5,804,882` Gaia DR4 stars (`Dec <= +10 deg`, `d <= 850 pc`, `plx/e_plx >= 15`, `RUWE < 1.25`, `rv_nb_transits >= 15`, `|rv_renormalised_gof| <= 3.0` when present, `rv_assumed_sb2 = false`, `0/15` `Non-single_stars` + `_Supp` hits, `> 1"` deduplicated, `M_G0 > 3.5`, excluding `359,904` GALAH DR4 stars and prior Skydex IDs), FGK-dwarf-only centroids (`N_DR4_RVS_FGK >= 10`) eliminate a `0.66 km/s` median (`6.25 km/s` max) non-FGK vs. FGK RV bias. Pure 6D convergence (`d_now = 40–250 pc`, `> 5 r_J`, `d_min <= 15 pc`, `dv <= 6.5 km/s`) yields **`96/702` (`13.68%`)** concealed fast-rotator + Ca II IRT young dwarfs in `-t` orbits versus **`17/270` (`6.30%`)** in `+t` nulls (**`5.65x`**, Forward Fisher `p = 5.74e-4`, Reverse Binomial `p = 7.36e-15`), rising to **`91/648` vs. `13/222` (`7.00x`, `p = 4.72e-4` / `7.01e-16`)** for clusters `<= 130 Myr`. Corrupting hidden features with `+9999.0` leaves `8/8` integrity digests identical (`max_abs_delta = 0.0`).
- **3-potential, 5-model, and multi-messenger verification:** All seven zero-prior-art finalists sit `73.1–233.7 pc` (`9.6–25.8x r_J`) from their parent cores, converge to `1.1–15.8 pc` across `MWPotential2014`, `McMillan2017`, and `RotatingBar+LMC` (with Milky Way reflex), beat four continuous rivals (`H2` `+t` flyby, `H3` stream, `H4` RS CVn/binary, `H5` old field; `min dlnL = +6.02 to +9.53`), match blind 5D-astrometry RV predictions within `0.03–0.54 km/s` (`5/7`), and show multi-sector TESS `SAP/PDCSAP` rotation (`2.16–7.81 d`, `7/7`; resolving `3/7` Gaia `P/2–P/4` harmonic aliases), **`eRASS1` X-rays (`3/7`, `log L_X = 29.52–30.08`, `3.4–7.6"`)**, and `GALEX NUV` (`2/7`).
- **Controls:** A sealed `N = 60` independent epicyclic challenge scores `AUC = 1.0000` (`30/30` TPR, `0/30` FPR); real-sky controls score `AUC = 0.8975` (`12/15` published tails/coronae including `7` `Kos 2024` and blind-recovered `Tarricq et al. 2022` `ASCC 58` member `5405609559179237120`, `0/17` causal `+t` FPs, `0/102` `15-NSS/EB` FPs, `16/17` time-blind `+t` coincidences).

## Measured

| `Gaia DR4 ID` | Parent (`Age`) | `Dec` / `G` / `d_now` (`r/r_J`) | `d_min` MW14/McM17/BarLMC (`t_min`) | `5D RV` (`MC`) | Gaia/**TESS `P_rot`** (`Ca II`) | `eRASS1 log L_X` / `NUV-G` | `min dlnL` |
| --- | --- | :---: | :---: | :---: | :---: | :---: | ---: |
| **5308602873761727360** | ASCC 58 (`57.0 Myr`) | `-53.2°`/`12.50`/`175.2 pc` (`20.9x`) | `13.7/12.7/10.2 pc` (`-46.2`) | `-0.36` (`25.2`) | `3.36`/**`3.67 d`** (`0.036`) | **`29.52`** (`3.4"`) / `—` | **`+9.53`** |
| **5613012155506070016** | Cr 140 (`17.3 Myr`) | `-26.9°`/`13.44`/`152.3 pc` (`21.3x`) | `12.4/10.4/10.1 pc` (`-23.7`) | `-4.30` (`12.3`) | `1.60`/**`2.71 d`** (`0.063`) | `—` / `—` | **`+8.70`** |
| **6633443299227800064** | Alessi 24 (`99.7 Myr`) | `-58.8°`/`13.14`/`233.7 pc` (`25.8x`) | `6.6/14.0/15.4 pc` (`-55.6`) | `-0.03` (`45.0`) | `1.72`/**`6.92 d`** (`0.074`) | **`29.93`** (`7.6"`) / `7.13` | **`+8.20`** |
| **5259872935040173312** | Alessi 5 (`56.4 Myr`) | `-55.9°`/`13.52`/`214.7 pc` (`17.8x`) | `11.9/11.7/15.8 pc` (`-45.9`) | `-1.58` (`18.5`) | `1.04`/**`2.16 d`** (`0.036`) | **`30.08`** (`3.4"`) / `—` | **`+8.67`** |
| **3127461254988676352** | Theia 172 (`121.5 Myr`) | `+4.0°`/`12.69`/`73.1 pc` (`9.6x`) | `9.3/9.9/10.3 pc` (`-30.8`) | `+0.27` (`25.1`) | `1.49`/**`3.32 d`** (`0.026`) | `—` / `—` | **`+6.45`** |
| **5237910774400845184** | Alessi 5 (`56.4 Myr`) | `-68.0°`/`13.34`/`115.8 pc` (`9.6x`) | `7.5/10.9/11.0 pc` (`-22.6`) | `+0.54` (`22.6`) | `3.13`/**`3.21 d`** (`0.029`) | `—` / `—` | **`+6.02`** |
| **3156211525547526400** | Theia 172 (`121.5 Myr`) | `+9.5°`/`13.98`/`113.3 pc` (`14.8x`) | `5.4/1.1/2.3 pc` (`-69.6`) | `-0.12` (`45.3`) | `7.27`/**`7.81 d`** (`0.039`) | `—` / `7.01` | **`+7.63`** |

## Inferred

- **Unbound siblings:** All seven sit `9.6–25.8x` outside parent Jacobi radii (`RUWE = 0.96–1.04`, `25–62` RV transits, `0/15` NSS flags; the `4.03"` neighbor of `5259872935040173312` is a `1.27 kpc` background alignment).
- **Attribution & parameter caveats:** `ASCC 58` and `Alessi 5` passed within `23.6 pc` at `-39.0 Myr`; `5259872935040173312` converges to `Alessi 5` (`11.9/11.7/15.8 pc`) and `ASCC 58` (`13.0–17.6 pc`). `Cr 140` `5613012155506070016` (`t_min = -23.7 Myr`) sits within HR24's `9.5–29.9 Myr` `1sigma` age range. `Alessi 5` `5237910774400845184` shows broadened Gaia `ApRvs` `[M/H] = -0.73, [a/Fe] = +0.62` (`lnL_H1 = -7.28`, `min dlnL = +6.02`), needing optical spectroscopy to separate rotational broadening from chemical mismatch.

## Confidence

- **High for `5308602873761727360`, `5613012155506070016` (`MC = 12.3 pc`, `P<20 = 76.5%`), `5259872935040173312` (`MC = 18.5 pc`, `eRASS1 log L_X = 30.08`), and Equatorial `3127461254988676352`; moderate-to-high for the remaining three stars pending `<0.3 km/s` RV and `Li I` spectroscopy.** DR4 RV errors (`0.89–2.18 km/s`) widen MC medians to `22.6–45.3 pc`.
- **Left out:** `1` uncatalogued TESS eclipsing binary (`2952593929274428544` / `1eRASS J064637.2-123502`, `P = 0.6513 d`, `273–302 ppt`, `down/up = 8.2–10.6` despite `0/15` NSS), `1` crowded TESS star (`2920260281597834240`, `82.7%` 42" contamination), `41` catalogued tails/coronae (`15` positive controls including `Tarricq et al. 2022` `ASCC 58` member `5405609559179237120`), `17` `+t` nulls, and `102` `15-NSS/EB` binaries.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-south-eq-seven-young-cluster-escapers/reproduce.py` (pure Python 3 stdlib, offline) against `catalog_south_eq_escapers_and_controls.csv` and `verification_summary.json`.

## Corrections

- 2026-12-30: Initial canonical 7-escaper package (`5405609559179237120` reclassified to blind published controls after live SIMBAD/VizieR match to Tarricq et al. 2022).
