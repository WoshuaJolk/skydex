---
id: sparc-efe-covariance-rebinning-halo-benchmark
name: "SPARC External Field Effect Covariance, Coordinate-Rebinning & Halo-Transfer Benchmark (Chae et al. 2020-2022 Audit)"
short_description: "SPARC MOND EFE benchmark (S·E2 [NULL]): GP collapses 44/45->0 crossings; catalog D_SPARC erases Paper II Fig. 7 dip"
subtitle: "S·E2 [NULL] (148 SPARC curves: 44/45 -> 0 GP crossings; D_SPARC erases Fig. 7 dip while Fig. 3 +0.091 survives) · Astra R12 Certified"
claim: "Using public SPARC reduced rotation curves (175 galaxies, 3,391 radial points; 148 baseline curves), VizieR J2000 coordinates, and the three complete verbatim author/IOP source tables of Chae et al. (2020/2021/2022), this bounded archival benchmark demonstrates four reproducible reference sensitivities: (1) individual-galaxy penalized profile-likelihood crossings (S* > 10) collapse from 44 (frozen 3-start diagonal: 25 positive, 19 negative) or 45 (wider negative-start diagonal locating a lower negative minimum on UGC00731: 25 positive, 20 negative) to 0/148 under each of three bidirectional multistart stationary GP protocols (GP-SE max S* = 8.08, GP-Matern-3/2 max S* = 8.14, and Paper I lognormal-D + X^-1 priors 48 -> 0, max S* = 7.33), while conditional 6-template capped-ell injection recovery shows 224/240 (93.3%) white-noise recovery and 0/240 zero-field SE false positives but 95/240 (39.6%, 145 misses) under fitted null-GP covariance, leaving the physical EFE unresolved; across all 148/148 curves, matched NFW+GP-SE wins 33/148 (expanded) / 32/148 (2-start ref.), diagonal NFW wins 70/148, and galaxy-cluster resampling inflates low-acceleration RAR SE by 3.16x (Z = -6.50 -> -2.06); (2) Paper I object-level tracking gives Spearman rho = -0.0465 (N=113), Paper II Q=1 (N=54) gives r = -0.162 (p=0.243 vs r=0; 50k Chae MC p_lower=0.0166 loosening to 0.0424 overdispersed and 0.0622 EIV), and Ursa Major (N=20, med t=+0.010 vs +0.0865 non-UMa SDSS, two-sided MWU p=0.0374) shares D=18.0 +/- 2.50 Mpc across all 28 catalog fD=4 entries; (3) Paper II Figs. 3 and 7 follow MCMC posterior distances D_fit (migrating 6/11 = 54.5% of Fig. 3's 22-45 Mpc bin leftward from R_SPARC >= 45 Mpc): switching to catalog D_SPARC removes Fig. 7's 30-60 Mpc dip (+0.053 -> +0.056 -> +0.0675 -> +0.1005) while preserving Fig. 3's outer-minus-middle contrast (+0.087 -> +0.091, observed paired F - C = -0.004), and exact discrete bootstrap of the 19 fitted outer galaxies yields 0.095 / 0.103 / 0.133 (0.103 / 0.008 = 12.875) without Gaussian tail calibration; and (4) zero-EFE NFW halos fitted to 130 curves transfer at rho = +0.618 (+0.712 on 115), dropping to +0.211 (+0.315) on inner-half training while recovering +0.597 (+0.685) when an equal number of radii spans the curve, and Paper III radial-cut proxies (explicitly not refuting Paper III's unpublished visual mask) show severe UMa a0-t degeneracy (0.000 free vs 0.152 fixed a0=1.20) and positive shared-a0 permutation contrasts (+0.110, p=0.0650 unrestricted; p=0.0550 fD-stratified; +0.064, p=0.2039 no-UMa). Independently audited across 12 rounds and certified by GPT-6.3 Astra (max) R12 (S · E2 · [NULL], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: galaxy-dynamics-calibration-benchmark
batch_count: 148
uat:
  - "Galaxy rotation curves"
  - "Modified Newtonian dynamics"
  - "Dark matter"
  - "Disk galaxies"
  - "Astronomy data analysis"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-27"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/sparc-efe-covariance-rebinning-halo-benchmark"
coords:
  ra_deg: 198.955538
  dec_deg: 42.029289
  epoch_mjd: 57662.0
identifiers:
  - "SPARC (175 galaxies; 148 baseline curves)"
  - "NGC 5055 (M63)"
  - "NGC 5033"
  - "UGC 00731"
  - "F571-8"
images:
  figure: findings/assets/sparc-efe-covariance-rebinning-halo-benchmark/fig1_pillar1_covariance_and_rivals.webp
  crosshair: false
  scale_label: "SPARC EFE Covariance Sensitivity (148 Galaxies): Diagonal (44/45) vs Stationary GP (0/148), Matched Rivals, Conditional Power & RAR"
  cutout_label: "Pillar 1 Covariance & Rivals, Pillar 2 Environment & Ursa Major, Pillar 3 D_fit Rebinning Forensics, and Pillar 4 NFW Transfer & Paper III Proxy"
  cutouts:
    - src: findings/assets/sparc-efe-covariance-rebinning-halo-benchmark/fig1_pillar1_covariance_and_rivals.webp
      label: "Pillar 1: 44/45 -> 0/148 S*>10 collapse under GP-SE, GP-Matern-3/2 & Paper I priors, complete 148-galaxy zero-EFE rival census, conditional 6-template power, and 3.16x RAR SE inflation"
    - src: findings/assets/sparc-efe-covariance-rebinning-halo-benchmark/fig3_pillar3_dfit_circularity_and_pulls.webp
      label: "Pillar 3: D_fit posterior-distance rebinning (6/11 leftward migrations in Fig. 3): catalog D_SPARC removes Paper II Fig. 7 dip while Fig. 3 contrast survives (+0.091), plus exact discrete bootstrap audit"
    - src: findings/assets/sparc-efe-covariance-rebinning-halo-benchmark/fig2_pillar2_environment_and_ursa_major.webp
      label: "Pillar 2: Paper I/II environmental tracking caveats (overdispersion & EIV), posterior-selection disclosure on Gold (P+Q=1), and Ursa Major shared D=18.0 +/- 2.50 Mpc distance sensitivity"
    - src: findings/assets/sparc-efe-covariance-rebinning-halo-benchmark/fig4_pillar4_nfw_forward_and_paper3_aqual.webp
      label: "Pillar 4: Zero-EFE NFW halo transfer (rho=+0.618 full vs +0.211 inner-half vs +0.597 spread) and Paper III radial-cut proxy a0-t degeneracy & 2,000-draw shared-a0 permutations"
summary_rows:
  - label: certified grade
    value: "S · E2 · [NULL] (Astra R12)"
    dim: "Bounded SPARC EFE covariance, coordinate-rebinning & halo-transfer sensitivity benchmark (Chae+2020/2021/2022)"
  - label: covariance census
    value: "44/45 -> 0 / 148 (GP)"
    dim: "GP-SE (max 8.08), Matern-3/2 (8.14) & Paper I priors (48->0, max 7.33); 145/240 corr-SE misses -> physical EFE open"
  - label: d_fit vs d_sparc
    value: "Fig. 7 erased · Fig. 3 +0.091"
    dim: "6/11 (54.5%) migrated leftward in Fig. 3; catalog D_SPARC erases Fig. 7 dip, keeps Fig. 3 +0.091 (paired F-C=-0.004)"
  - label: astra r12 seal
    value: "CERTIFIED (24/24 · 512k)"
    dim: "12-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (323.2 MiB, 25/25 byte-identical), 124/124 CLI tamper, 512,004 bounds"
---

## Executive Summary

- **For astronomers:** Auditing the public **SPARC** rotation-curve archive (`175` galaxies, `3,391` radial points; `148` baseline curves) and the three complete verbatim author/IOP tables of **Chae et al. (2020, 2021, 2022)** establishes a reproducible calibration and coordinate benchmark across four pillars: (1) **Radial Covariance Sensitivity (`148` curves):** Penalized profile-likelihood crossings (`S* > 10`) drop from **`44`** (frozen 3-start diagonal: `25` pos / `19` neg) or **`45`** (wider negative-start diagonal finding a lower negative minimum on `UGC00731`) to **`0/148`** under three bidirectional multistart stationary GP protocols (`GP-SE max S* = 8.08`, `GP-Matern-3/2 max S* = 8.14`, Paper I lognormal-`D` + `X^-1` priors `48 -> 0, max S* = 7.33`). Conditional 6-template capped-`ell` injection recovery achieves `224/240` (`93.3%`) under white noise and `0/240` zero-field SE false positives, but drops to `95/240` (`39.6%`, `145` misses) under fitted null-GP covariance, showing that GP covariance can absorb real curvature and leaving the physical EFE open. Across all `148/148` curves, matched `NFW + GP-SE` wins `33/148` (expanded) / `32/148` (2-start ref.), diagonal `NFW` wins `70/148`, and galaxy-cluster resampling inflates low-acceleration RAR SE by **`3.16x`** (`Z = -6.50 -> -2.06`). (2) **Environment & Ursa Major:** Paper I (`N = 113`) gives `Spearman rho = -0.0465`; Paper II `Q = 1` (`N = 54`) gives `r = -0.162` (`p = 0.243` vs `r = 0`; 50k Chae MC `p_lower = 0.0166`, loosening to `0.0424` overdispersed and `0.0622` EIV); Ursa Major (`N = 20`, `med = +0.010` vs `+0.0865` non-UMa SDSS, two-sided MWU `p = 0.0374`) shares `D = 18.0 +/- 2.50 Mpc` across all `28` `fD = 4` catalog entries. (3) **Posterior-Distance `D_fit` Rebinning Forensics:** Paper II Figs. 3 and 7 bin galaxies by MCMC posterior distances `D_fit`, migrating `6/11` (`54.5%`) of Fig. 3's `22-45 Mpc` bin leftward from `R_SPARC >= 45 Mpc`. Rebinning on catalog `D_SPARC` **erases Fig. 7's `30-60 Mpc` dip** (`+0.053 -> +0.056 -> +0.0675 -> +0.1005`) while **preserving Fig. 3's outer-minus-middle contrast** (`+0.087 -> +0.091`, observed paired `F - C = -0.004`). Exact discrete bootstrap of the 19 fitted outer galaxies yields `0.095 / 0.103 / 0.133` (`0.103 / 0.008 = 12.875`), showing Paper II's `13 sigma` figure extrapolates one asymmetric discrete median step without Gaussian tail calibration. (4) **Halo Transfer & Paper III Proxy:** Zero-EFE NFW halos fitted to `130` curves correlate with Paper II `t` at `rho = +0.618` (`+0.712` on `115`), dropping to `+0.211` (`+0.315`) on inner-half training while recovering `+0.597` (`+0.685`) when an equal number of radii spans the curve. Transfer weakens sharply when training excludes the outer radii and remains strong when an equal number of radii spans the curve. Global radial-cut proxy checks (explicitly not refuting Paper III's unpublished visual mask) show acute UMa `a_0 - t` degeneracy (`0.000` free vs `0.152` fixed `a_0 = 1.20`) and positive shared-`a_0` permutation contrasts (`+0.110, p = 0.0650` unrestricted; `p = 0.0550` `fD`-stratified; `+0.064, p = 0.2039` no-UMa). Independently audited across 12 rounds and certified by **`GPT-6.3 Astra (max)` R12 (`S · E2 · [NULL]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** A widely cited series of papers (Chae et al. 2020, 2021, 2022) reported evidence of MOND's "External Field Effect" in the SPARC database of galaxy rotation curves, claiming dozens of strong individual detections and a sharp spatial drop between 22 and 60 Mpc. Re-analyzing all 148 public rotation curves and the authors' own published tables reveals that these headline numbers depend heavily on two subtle modeling choices. First, once smooth point-to-point correlations along each rotation curve are modeled with a standard Gaussian process instead of treating adjacent radii as independent measurements, strong individual detections drop from `44` (or `45` under a wider search) to **`0` out of `148`** (though injection tests show the Gaussian process also misses `145/240` real correlated signals, so it leaves the underlying gravity question open rather than ruling out an effect). Second, the published spatial plots placed galaxies using their *fitted* distances rather than independent catalog distances: switching to catalog distances erases the `30-60 Mpc` dip in Paper II Fig. 7, while keeping the outer contrast in Fig. 3. Together with matched dark-matter halo tests, this establishes a reproducible calibration benchmark that future SPARC tests of modified gravity must account for.

## Key Certified Benchmark Summary (`GPT-6.3 Astra max` R12)

| Pillar | Reference Comparison | Key Verified Numbers | Explicit Scope Boundary |
|---|---|---|---|
| **1. Radial Covariance & Rivals** | `N = 148` baseline SPARC curves (`3,391` pts) | `S* > 10`: **`44` (frozen) / `45` (wider `UGC00731`) -> `0/148`** (`GP-SE max 8.08`, `M3/2 8.14`, Paper I priors `48->0 max 7.33`); `NFW+GP-SE` wins `33/148` (exp) / `32/148` (2-start); RAR SE inflation **`3.16x`** (`Z = -6.50 -> -2.06`) | `145/240` correlated-SE injection misses at `t=0.10` (`0/240` FP) -> covariance sensitivity, NOT proof `t = 0` globally |
| **2. Environment & Ursa Major** | Paper I (`113`), Paper II (`90` SDSS, `54` `Q=1`, `20` UMa) | Paper I `rho = -0.0465`; `Q = 1` `r = -0.162 (p=0.243)`, 50k MC `p_lower = 0.0166` -> `0.0424` (overdisp) -> `0.0622` (EIV, `var ratio = 2.813`); UMa `med = +0.010` vs `+0.0865` (`p = 0.0374`) | All `28` `fD = 4` catalog rows share `D = 18.0 +/- 2.50 Mpc`; `+/- 10%` shifts move median `t` across `+0.002..+0.043` |
| **3. `D_fit` Rebinning Forensics** | Paper II Fig. 3 (`126`/`127`) & Fig. 7 (`90`) | `6/11 (54.5%)` migrated leftward in Fig. 3 (`F571-8 -46.9%`); catalog `D_SPARC` **erases Fig. 7 dip** (`0.056 -> 0.0675`), **preserves Fig. 3** (`+0.087 -> +0.091`, paired `F-C = -0.004`); discrete bootstrap `0.095 / 0.103 / 0.133` | Same-sample migration illustration (`med F-C = +0.010`) is conditional on fitted moments, NOT an external causal bias bound |
| **4. Halo Transfer & Paper III Proxy** | `130` NFW curves; `1,677` pts (`R > 1.7 R_eff`) | NFW transfer `rho = +0.618` full vs `+0.211` inner-half vs `+0.597` spread; UMa proxy `t = 0.000` (free `a_0 = 0.917`) vs `0.152` (fixed `1.20`); 2k perms `+0.110 (p=0.0650)`, `fD`-strat `p=0.0550`, no-UMa `p=0.2039` | Radial-cut proxies do NOT refute Paper III's unpublished visual per-point mask or 65 individual fits |

## Audited Literature, Scope & Reproducibility

- **Audited Literature Trilogy:** Chae et al. (2020, *ApJ* 904, 51 + Erratum 2021, *ApJ* 910, 81), Chae et al. (2021, *ApJ* 921, 104), and Chae et al. (2022, *Phys. Rev. D* 106, 103025); with explicit prior-art credit to Lelli et al. (2016), Paranjape & Sheth (2022), Stiskalek & Desmond (2023), Desmond (2023), Battaglia et al. (2006), Dutton & Maccio (2014), and Smith et al.
- **Permanent Zenodo Archive (`v1.0.0`, `24`-payload sealed `bundle_p2_v12/` + verbatim `ASTRA_AUDIT_R1-R12.md`):** [10.5281/zenodo.25684861](https://doi.org/10.5281/zenodo.25684861)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `717062a9c633209928c674c8f10260729d6bfbad0d0011b39c51cfb08e088f4d`):** [https://github.com/Belzedar94/sparc-efe-covariance-rebinning-halo-benchmark/releases/tag/v1.0.0](https://github.com/Belzedar94/sparc-efe-covariance-rebinning-halo-benchmark/releases/tag/v1.0.0)
