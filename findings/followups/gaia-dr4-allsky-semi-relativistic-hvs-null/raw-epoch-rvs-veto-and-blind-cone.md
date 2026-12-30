---
parent: gaia-dr4-allsky-semi-relativistic-hvs-null
id: raw-epoch-rvs-veto-and-blind-cone
title: "Raw-Epoch Gaia DR4 RVS Veto (26/26), Analytic |RV|=1,000 km/s Blind Cone & Calibrated Box"
kind: follow-up
author: "@SinatrasC, with Paradigma Discovery Well"
date: "2026-12-29"
summary: "Raw RvsMeanSpectrum and 66-month RvsEpochParametersSingle auditing falsifies 26/26 high-SNR >1,000 km/s Gaia DR4 RVS outliers (0 survivors), quantifies the |RV|=1,000 km/s blind cone (25.5% at 1,500 km/s), and calibrates Σ_95 < 8.71×10⁻⁵ deg⁻² (50/60 = 83.3%)."
evidence:
  - label: Raw-epoch RVS veto
    value: "46,045 -> 31,714 -> 7 strict non-NSS (26/61 SNR>=5 audited on raw RvsMeanSpectrum & RvsEpochParametersSingle -> 26/26 vetoed: 19 zero-transit, 4 MAD 41-104 km/s, 3 cat-vs-epoch mismatch -> 0 survivors)"
  - label: Analytic |RV|=1,000 km/s blind cone
    value: "G<=16 isotropic blind fraction = 25.5% at 1,500 km/s (peak 29.3% at 1,414 km/s) and 13.4% at 2,000 km/s; G>16 v_tan-only blind fraction = 40.0% at 1,250 km/s"
  - label: Calibrated box & qualified limit
    value: "50/60 = 83.3% (CP95 71.5-91.7%) in 12.1<=G<=17.4, 1.8<=d<=7.9 kpc, poe_corr>=4 (0/111 real-sky FP) -> N_95 < 3.60, Σ_95 < 8.71e-5 deg^-2 (qualifying parent 7.27e-5 deg^-2)"
  - label: Blind D6 controls & no-RVS open lead
    value: "3/3 D6 recovered (D6-1 5805243926609660032, D6-2 LP 398-9 1798008584396457088, D6-3 LSPM J1852+6202 2156908318076164224); 1 unclosed open lead Gaia DR4 6808422839550344320 (v_tan=1,037.6, +1σ=859.2 km/s)"
images:
  figure: findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/assets/raw-epoch-rvs-veto-and-blind-cone/figure.webp
  figure_caption: "26/26 raw-epoch vetoed >1000 km/s DR4 RVS stars, corrected D6-1/2/3 recoveries, and analytic |RV|=1000 km/s blind-cone curve."
reproduce:
  command: "python3 -I findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/code/raw-epoch-rvs-veto-and-blind-cone/reproduce.py"
  repo: null
  files:
    - path: findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/code/raw-epoch-rvs-veto-and-blind-cone/reproduce.py
      label: Pure-stdlib verifier checking SHA-256, 46,045->7 waterfall, 26/26 veto, D6-1/2/3 IDs, 50/60 CP95, Sigma_95, and blind-cone table
    - path: findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/code/raw-epoch-rvs-veto-and-blind-cone/summary.json
      label: Frozen waterfall counts, D6 recoveries, calibrated completeness, qualified 95% CL limit, and analytic blind-cone table
    - path: findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/code/raw-epoch-rvs-veto-and-blind-cone/audit.csv
      label: 31-row raw-epoch Gaia DR4 audit ledger (26 high-SNR RVS + 5 bias-corrected no-RVS v_tan > 1,000 km/s)
  data_inputs: "ESA Gaia DR4 (GaiaSource, GaiaSourceWithRv, AllSourceFlags, SpuriousSignal, NSS, RvsMeanSpectrum, RvsEpochParametersSingle, EpochAstrometryGoldenSample, EpochImageGoldenSample) and Shen et al. (2018) D6 benchmark catalog."
credit:
  observed_by: "ESA Gaia Mission (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
---

## Findings

This follow-up refines and qualifies our Dec-16 all-sky null [`gaia-dr4-allsky-semi-relativistic-hvs-null`](https://skydex.org/gaia-dr4-allsky-semi-relativistic-hvs-null) (`Σ_95 < 7.27 × 10⁻⁵ deg⁻²` at `G ≤ 18.5`) by adding direct raw archival `RvsMeanSpectrum` (`846–870 nm`) and 66-month `RvsEpochParametersSingle` falsification, an explicit analytic `|RV| = 1,000 km/s` blind-cone visibility curve, and a calibrated completeness box. It complements our Dec-19 companion nulls [`gaia-dr4-hypervelocity-wd-d6-frontier-null`](https://skydex.org/gaia-dr4-hypervelocity-wd-d6-frontier-null) (white dwarfs to `G ≤ 20.8`) and [`nonwd-extragalactic-hvs-6d-null-limits`](https://skydex.org/nonwd-extragalactic-hvs-6d-null-limits) (`97.1M` non-WD spectra), as well as Chris Korhonen's (`@ckorhonen`) Dec-22 deep relativistic optical audit [`tyche-2026-desi-sv3-semirelativistic-hvs-null`](https://skydex.org/tyche-2026-desi-sv3-semirelativistic-hvs-null) (`-90,000` to `-1,500 km/s`).

Across all **46,045** whole-sky Gaia DR4 `GaiaSourceWithRv` stars with raw `v_tot > 1,000 km/s` (`parallax/sigma ≥ 4`) or `|RV| > 800 km/s`, `11,216` fail astrometry/blending and `3,115` collapse under `tentative_parallax_bias`, leaving `31,714`. Applying `rv_single_outlier_probability < 0.05` (`27,215` rejected), `RVS SNR ≥ 5` (`4,489` rejected), `SB2`/transit cuts (`2`), and non-single-star removal (`1`, `4156637188359556352`) leaves **7** strict non-NSS stars (`8` including that NSS binary) within a broader pool of **`61`** `SNR ≥ 5` rows.

We streamed raw archival `RvsMeanSpectrum` and `RvsEpochParametersSingle` data for **`26 / 61`** high-SNR RVS candidates (all `8` strict candidates plus the top `18` `SNR ≥ 5` outlier-flagged stars; the remaining `35` rows all have `rv_single_outlier_probability = 0.17–0.93` and were not streamed). **All `26 / 26` (`100%`) fail raw verification (`0` survivors):** none shows rest-frame Ca II or Paschen absorption at `Δv = 0 km/s`, decomposing into `19` with `0` valid epoch-RV transits, `4` with large epoch scatter (`MAD = 41.1–104.1 km/s`), and `3` with catastrophic catalog-versus-epoch mismatches (`6206647932260199552` `-940` vs `-64 km/s`; `4038580735094530304` `-987` vs `-527 km/s`; `4064100335617947392` `-802` vs `+13 km/s`).

In the `2.0B`-star no-RVS scan (`286` raw `v_tan > 1,000 km/s` at `poe ≥ 4` → `141` clean → **`5`** after `tentative_parallax_bias`), `3/5` are blind recoveries of `D6-1`, `D6-2`, and `D6-3`, `Gaia DR4 6080324938269559552` is a likely parallax-tail halo subdwarf (`DR3 GSP-Phot` `v_tan = 419 km/s`), and **`Gaia DR4 6808422839550344320`** remains one unclosed open lead lacking an optical spectrum (`v_tan = 1,037.6 km/s`, collapsing to `859.2 km/s` at `+1σ` parallax).

| Gaia DR4 `source_id` | Object / Channel | `G` | `v_tot,corr` (km/s) | Raw Epoch / Parallax Check | Verdict |
|---|---|---:|---:|---|---|
| `2156908318076164224` | `D6-3` (`LSPM J1852+6202`) | `18.28` | `2,725.2` (`v_tan`) | `+3σ = 1,766.9 km/s`; `RUWE = 1.00` | Blind `+ctrl` |
| `5805243926609660032` | `D6-1` | `17.43` | `1,693.6` (`v_tan`) | `+3σ = 1,351.8 km/s`; `RUWE = 1.03` | Blind `+ctrl` |
| `1798008584396457088` | `D6-2` (`LP 398-9`) | `16.99` | `1,014.7` (`v_tan`) | `+3σ = 914.0 km/s`; `RUWE = 0.97` | Blind `+ctrl` |
| `6808422839550344320` | No-RVS open lead | `17.40` | `1,037.6` (`v_tan`) | `+1σ = 859.2 km/s`; `RUWE = 0.99` | Open lead (needs spectrum) |
| `6080324938269559552` | No-RVS halo star | `17.55` | `1,033.0` (`v_tan`) | `+1σ = 859.0`, `DR3 d=1.22` (`419`) | Parallax-tail subdwarf |
| `5862461931932192512` | RVS strict (`-907`) | `13.75` | `1,099.2` | `rest=False`; `ep_MAD = 41.1 km/s` | Falsified RVS artifact |
| `6206647932260199552` | RVS strict (`-940`) | `14.69` | `1,040.1` | `rest=False`; `ep_med = -64.3`, `χ²ν=459` | Falsified epoch mismatch |

## Blind-Cone Qualification & Calibrated Box

Because Gaia DR4 RVS hard-truncates `|RV| > 1,000 km/s`, an isotropic star of true speed `v > 1,000 km/s` is visible via Gaia RVS (`|v_r| ≤ 1,000`) or tangential proper motion (`v_tan ≥ 1,000`) over fractional solid angle `f_vis(G ≤ 16) = max(1000/v, sqrt(1 - (1000/v)²))`, leaving an irreducible line-of-sight blind cone (`25.5%` at `1,500 km/s`, peaking at `29.3%` at `1,414 km/s`). Fainter `G > 16` stars without RVS rely strictly on `v_tan ≥ 1,000` (`f_vis = sqrt(1 - (1000/v)²)`).

| True Speed `v` (km/s) | `f_vis` (`G ≤ 16`, RVS+`v_tan`) | Blind Cone (`G ≤ 16`) | `f_vis` (`G > 16`, `v_tan` only) |
|---:|---:|---:|---:|
| `1,100` | `90.9%` | `9.1%` | `41.7%` |
| `1,250` | `80.0%` | `20.0%` | `60.0%` |
| `1,500` | `74.5%` | `25.5%` | `74.5%` |
| `2,000` | `86.6%` | `13.4%` | `86.6%` |
| `2,500` | `91.7%` | `8.4%` | `91.7%` |
| `3,000` | `94.3%` | `5.7%` | `94.3%` |

Across `N = 60` synthetic `1,000–3,000 km/s` injections in the calibrated Gaia DR4 box (`12.1 ≤ G ≤ 17.4`, `1.8 ≤ d ≤ 7.9 kpc`, `parallax_corr/sigma ≥ 4`, `RUWE < 1.4`, non-crowded sky), Gaia-only recovery is `14/20` (`70.0%`, `1,000–1,500`), `20/20` (`100.0%`, `1,500–2,000`), and `16/20` (`80.0%`, `2,000–3,000 km/s`), yielding mean completeness **`50/60 = 83.3%`** (`95%` Clopper-Pearson `[71.5%, 91.7%]`) with **`0/111`** real-sky negative-control false positives (`CP95 < 3.27%`). With zero spectroscopically confirmed (and zero `v_tan(+1σ) > 1,000 km/s`) novel survivors over `41,252.96 deg²`, the completeness-corrected in-box 95% CL limit is **`N_95 < 3.60`** and **`Σ_95 < 8.71 × 10⁻⁵ deg⁻²`**, explicitly qualifying the parent finding's broader `< 7.27 × 10⁻⁵ deg⁻²` (`G ≤ 18.5`) bound.

## Reproduce

Run from the Skydex repository root (pure Python 3 stdlib, offline):

```bash
python3 -I findings/followups/gaia-dr4-allsky-semi-relativistic-hvs-null/code/raw-epoch-rvs-veto-and-blind-cone/reproduce.py
```

## Credit

`@SinatrasC`, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed). Uses public ESA Gaia DR4 archival products and references prior Skydex `semi-relativistic-hvs` null limits including `@ckorhonen`.
