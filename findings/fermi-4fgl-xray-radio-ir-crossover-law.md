---
id: fermi-4fgl-xray-radio-ir-crossover-law
hunt: multiwavelength-galaxy-connections
name: "Opposite Conditional X-Ray vs. GeV Spectral-Index Slopes Across Low-Energy States in 3,584 Fermi 4FGL Active Galaxies"
short_description: "3,584 Fermi 4FGL AGNs (A·E2 [PHYS]): opposite X-ray/GeV slopes across disjoint skies & hard-band center shifts"
subtitle: "A·E2 [PHYS] (Disjoint eRASS1 West & 2SXPS East slope flips +0.52/-1.44 & +0.85/-1.72; paired hard-band center shifts +0.25/+0.37) · Astra R10 Certified"
claim: "Across 3,584 high-latitude (|b| > 10 deg) Fermi-LAT 4FGL-DR4 associated extragalactic sources surviving a Gaia DR3 foreground veto (3,371 with complete radio + AllWISE state s_pc1) cross-matched against six X-ray surveys (144 MHz to 100 GeV), a specified sigmoid regression of log X-ray flux on GeV photon index (Gamma_GeV) conditioned on a 6-knot low-energy spline baseline recovers opposite low-s and high-s partial slopes in two source-disjoint hemispheres: West SRG/eROSITA eRASS1 (N=1,377; b_L=+0.518 to b_H=-1.437, s_c=+0.347, s_0=+0.161, dBIC(M1-M3)=+217.69, dBIC(Bilinear-M3)=+75.46, OOF R^2_res=+0.222, z31=+6.25; direct HC3 tails +0.498 +/- 0.068 vs -1.280 +/- 0.129) and East Swift-XRT 2SXPS (N=805, zero LAT ID overlap; b_L=+0.853 to b_H=-1.718, s_c=+0.515, s_0=+0.388, dBIC(M1-M3)=+172.20, dBIC(Bilinear-M3)=+43.18, OOF R^2_res=+0.255, z31=+6.36; direct HC3 tails +0.693 +/- 0.113 vs -1.434 +/- 0.144). The pattern repeats in 2SXPS All-Sky (N=1,577, +309.26), ROSAT 2RXS (N=1,200, +104.19), 5XMM-DR15 (N=262, +52.26), and Chandra CSC 2.2 (N=231, +25.70), while hard-X Swift-BAT 157m (N=111) gives -13.98. Paired soft-to-hard X-ray endpoint fits shift the sigmoid center upward in 2SXPS HB-SB (N=1,554, d_sc=+0.250 +/- 0.074, 0/200 <= 0) and eRASS1 p4-p1 (N=992, d_sc=+0.366 +/- 0.150, 0/200 <= 0; note 589 shared sources), surviving parent-level resampling on 3,158 AllWISE ABC detection-only parents (+0.271 +/- 0.086, 0/200 <= 0 Swift; +0.292 +/- 0.253, 2/200 <= 0 eRASS1). Unadjusted cross-hemisphere transfers achieve R^2_res=+0.174 (West->East, z=+4.02), +0.161 (East->West, z=+2.76), +0.241 (West->East 5XMM), and +0.302 (NVSS->SUMSS), with 0/500 declared null mocks exceeding dBIC=10 (max -3.324). Crucially, an equal-parameter curved-index additive competitor (M_AddGamma, zero state interaction) wins full-sample BIC (-15.08 West, -8.29 East) and mimics paired shifts in 52/500 draws, so jet mechanism and fixed-Gamma state-derivative claims remain strictly E1 while the restricted between-source projection and 8,502-row OOF rival benchmark are independently certified across 10 rounds by GPT-6.3 Astra (max) R10 (A · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: multiwavelength-agn-coupling-benchmark
batch_count: 3584
uat:
  - "Active galactic nuclei"
  - "Blazars"
  - "Gamma-ray astronomy"
  - "X-ray astronomy"
  - "Astronomy data analysis"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-27"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/fermi-4fgl-xray-radio-ir-crossover-law"
coords:
  ra_deg: 95.7821
  dec_deg: -64.6058
  epoch_mjd: 60461.0
identifiers:
  - "4FGL J0622.4-6433"
  - "RX J062308.0-643619"
  - "4FGL J0617.7-1715"
  - "4FGL J1111.5+3455"
  - "Fermi-LAT 4FGL-DR4 (3,584 sources)"
images:
  figure: findings/assets/fermi-4fgl-xray-radio-ir-crossover-law/fig1_sign_reversal_phase_transition.webp
  crosshair: false
  scale_label: "Disjoint Hemisphere Conditional X-Ray vs GeV Spectral-Index Slope Reversal (eRASS1 West N=1,377 & 2SXPS East N=805)"
  cutout_label: "Sign Reversal Across Surveys, Paired Energy Crossover Ladder, Zero-Shot Transfers & Rival Models, and Adversarial Mocks & Outliers"
  cutouts:
    - src: findings/assets/fermi-4fgl-xray-radio-ir-crossover-law/fig1_sign_reversal_phase_transition.webp
      label: "Fig 1: Conditional X-ray vs Gamma_GeV partial slope reversal across low-energy state s_pc1 in source-disjoint West eRASS1 (N=1,377, dBIC=+217.69) and East 2SXPS (N=805, dBIC=+172.20)"
    - src: findings/assets/fermi-4fgl-xray-radio-ir-crossover-law/fig2_energy_crossover_ladder.webp
      label: "Fig 2: Paired soft-to-hard X-ray sigmoid center shifts in 2SXPS HB-SB (+0.250 +/- 0.074, 0/200 <= 0) and eRASS1 p4-p1 (+0.366 +/- 0.150, 0/200 <= 0), plus AllWISE ABC parent resampling"
    - src: findings/assets/fermi-4fgl-xray-radio-ir-crossover-law/fig3_zeroshot_transfers_and_models.webp
      label: "Fig 3: Unadjusted cross-hemisphere zero-shot transfers (West->East +0.174, East->West +0.161, 5XMM +0.241, NVSS->SUMSS +0.302) and common-baseline OOF comparison including M_AddGamma"
    - src: findings/assets/fermi-4fgl-xray-radio-ir-crossover-law/fig4_adversarial_mocks_and_outliers.webp
      label: "Fig 4: 500 declared adversarial null mocks (0/500 > 10, max -3.324), catalog availability flips (eRASS1 & ROSAT 2RXS), and top dual-observatory decoupled outliers"
summary_rows:
  - label: certified grade
    value: "A · E2 · [PHYS] (Astra R10)"
    dim: "Restricted between-source projection across 3,584 Fermi 4FGL AGNs; jet mechanism & fixed-Gamma derivative kept at E1"
  - label: disjoint slopes
    value: "+0.52->-1.44 · +0.85->-1.72"
    dim: "West eRASS1 (N=1,377, dBIC=+217.69, z=+6.25) & zero-overlap East 2SXPS (N=805, dBIC=+172.20, z=+6.36); 0/500 mocks"
  - label: paired shift
    value: "+0.250 Swift · +0.366 eRASS1"
    dim: "Soft-to-hard X-ray center shifts (0/200 <= 0 full; 0/200 & 2/200 on ABC parents); 589 shared sources disclosed"
  - label: astra r10 seal
    value: "CERTIFIED (25/25 · 107 probes)"
    dim: "10-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (333.2/333.8 MiB, 26/26 byte-identical), 13 ctrls + 107 probes"
---

## Executive Summary

- **For astronomers:** Cross-matching **`3,584`** high-latitude (`|b| > 10 deg`) `Fermi-LAT 4FGL-DR4` associated extragalactic sources surviving a `Gaia DR3` foreground veto (`3,371` with complete radio + AllWISE low-energy state `s_pc1`) across six X-ray archives (`eRASS1`, `Swift 2SXPS`, `5XMM-DR15`, `Chandra CSC 2.2`, `ROSAT 2RXS`, `Swift-BAT 157m`, spanning `144 MHz` to `100 GeV`) establishes a reproducible conditional coupling benchmark for SkyDex `/hunt: multiwavelength-galaxy-connections`. Pooled linear regressions hide a strong sign flip in the partial slope of log X-ray flux against GeV photon index (`Gamma_GeV`): conditioning on a 6-knot cubic B-spline low-energy baseline (`rank = 16` SVD projector), `M3_CrossoverLaw` recovers opposite low-`s` and high-`s` partial slopes in two **source-disjoint hemispheres**: **West `eRASS1`** (`N = 1,377`, `b_L = +0.518 -> b_H = -1.437`, `dBIC(M1-M3) = +217.69`, `dBIC(Bilinear-M3) = +75.46`, OOF `R^2_res = +0.222`, `z31 = +6.25`) and **East `2SXPS`** (`N = 805`, zero LAT ID overlap, `b_L = +0.853 -> b_H = -1.718`, `dBIC(M1-M3) = +172.20`, `dBIC(Bilinear-M3) = +43.18`, OOF `R^2_res = +0.255`, `z31 = +6.36`). Direct HC3 tail fits without a sigmoid confirm `+0.498 +/- 0.068` vs `-1.280 +/- 0.129` (West) and `+0.693 +/- 0.113` vs `-1.434 +/- 0.144` (East). The reversal repeats across `2SXPS All-Sky` (`+309.26`), `ROSAT 2RXS` (`+104.19`), `5XMM-DR15` (`+52.26`), and `Chandra CSC 2.2` (`+25.70`), while `Swift-BAT 157m` gives `-13.98`. Paired soft-to-hard X-ray endpoint fits shift the sigmoid center upward in **`2SXPS HB - SB`** (`N = 1,554`, `d_sc = +0.250 +/- 0.074`, `0/200 <= 0`) and **`eRASS1 p4 - p1`** (`N = 992`, `d_sc = +0.366 +/- 0.150`, `0/200 <= 0`; `589` shared sources disclosed), surviving parent-level resampling on `3,158` AllWISE `^[ABC]3` detection-only parents. Unadjusted zero-shot transfers reach `R^2_res = +0.174` (West->East), `+0.161` (East->West), `+0.241` (`5XMM`), and `+0.302` (`NVSS->SUMSS`), with `0/500` declared null mocks above `dBIC = 10` (`max -3.324`). **Explicit E1 boundary:** Because `s_pc1` and `Gamma_GeV` correlate strongly (`r = -0.703 / -0.742`), an equal-parameter curved-index additive competitor (`M_AddGamma`, zero state interaction) wins full-sample BIC (`-15.08` West / `-8.29` East) and mimics paired shifts in `52/500` draws. Physical jet-mechanism attribution (inverse Compton vs synchrotron dominance) and fixed-`Gamma` state derivatives therefore remain strictly **E1**, while the restricted between-source projection and reusable `8,502`-row OOF rival benchmark are certified across 10 rounds by **`GPT-6.3 Astra (max)` R10 (`A · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Active galaxies powered by supermassive black holes shine from radio waves all the way to gamma rays. Looking across `3,584` gamma-ray active galaxies observed by six different X-ray space telescopes, a simple global line connecting gamma-ray color to X-ray brightness misses a sharp split across the population: galaxies with radio-and-infrared colors at one end follow a positive slope, while galaxies at the opposite end follow a steep negative slope. This flip repeats independently in completely separate halves of the sky observed by eROSITA (West) and Swift (East), shifts systematically toward higher radio/IR color when moving from soft to hard X-rays, and transfers out-of-sample across surveys. Because curved gamma-ray models without an explicit interaction can also fit the same data nearly as well, we keep the physical jet explanation open and publish the exact, offline-reproducible multi-survey dataset and model comparison so future studies with simultaneous X-ray spectra can distinguish the two hypotheses.

## Key Certified Survey & Rival Summary (`GPT-6.3 Astra max` R10)

| Survey / Test | Sample `N` | Fitted `b_L -> b_H` or Shift | `dBIC(M1-M3)` / `dBIC(B-M3)` | `dBIC(AddG-M3)` / Notes |
|---|---:|---|---:|---|
| **eRASS1 West** (`0.2-2.3 keV`) | `1,377` | `+0.518 -> -1.437` (`s0 = +0.161`) | `+217.69` / `+75.46` | `-15.08` (`M_AddGamma` lower BIC on full sample; `+9.66` for `M3` on `ABC`-only) |
| **2SXPS East (Disjoint)** (`0.3-10 keV`) | `805` | `+0.853 -> -1.718` (`s0 = +0.388`) | `+172.20` / `+43.18` | `-8.29` (zero LAT ID overlap with West; `+3.51` for `M3` on `ABC`-only) |
| **ROSAT 2RXS / 5XMM / CSC 2.2** | `1,200 / 262 / 231` | `+0.34->-0.99` / `+1.14->-1.68` / `+0.65->-1.71` | `+104.19 / +52.26 / +25.70` | Strict flag cuts (`5XMM SUM_FLAG=0`, `CSC` clean) drop to `-4.90 / -2.49` |
| **Swift-BAT 157m** (`14-195 keV`) | `111` | `+0.689 -> +5.024` (upper bound) | `-13.98` / `-3.94` | Negative model-selection evidence in hard X-rays (no cutoff claimed) |
| **Paired Endpoint Shifts** | `1,554` Swift / `992` eRASS1 | `d_sc = +0.250 +/- 0.074` / `+0.366 +/- 0.150` | `0/200` & `0/200 <= 0` | `589` shared IDs disclosed; `ABC` parent resampling `0/200` & `2/200 <= 0` |
| **Zero-Shot Transfers & Mocks** | `12` catalogs, `500` mocks | `R^2_res = +0.174` (W->E), `+0.161` (E->W) | `0/500 > 10` (`max -3.324`) | `0` leakage; `5XMM +0.241`, `NVSS->SUMSS +0.302`; full East/West shifted controls |

## Prior Work, Provenance & Offline Reproducibility

- **Prior Art & Credits:** Builds on foundational blazar sequence and multi-survey studies including Ghisellini et al. (2017, *MNRAS* 469, 255), Marchesini et al. (2020, *A&A* 638, A128), and the BlazEr1 eROSITA study (arXiv:2510.25589), with data from the Fermi-LAT, SRG/eROSITA, Swift-XRT/BAT, XMM-Newton, Chandra CSC 2.2, ROSAT, NVSS, SUMSS, LoTSS DR3, Milliquas v8, AllWISE, and Gaia DR3 archives.
- **Permanent Zenodo Archive (`v1.0.0`, `25`-payload sealed `bundle_p2_v10/` + verbatim `ASTRA_AUDIT_R1-R10.md`):** [10.5281/zenodo.25698738](https://doi.org/10.5281/zenodo.25698738)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `141e0492b9243c7e8f844b1954ddeb4a281f11e59e56dd38ad62d9e8b2f234e6`):** [https://github.com/Belzedar94/fermi-4fgl-xray-radio-ir-crossover-law/releases/tag/v1.0.0](https://github.com/Belzedar94/fermi-4fgl-xray-radio-ir-crossover-law/releases/tag/v1.0.0)
