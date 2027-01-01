---
id: prismsn-v1-slitless-supernova-foundation-model
name: 'PrismSN v1: 2D Slitless Spectroscopy and Optical-to-NIR Supernova Foundation Model Audited on Real Roman WFI Data'
short_description: '2D cross-dispersion encoding cuts slitless SN blend RMSE 2.2x and rejects 7/7 real Roman WFI artifacts.'
claim: 'Encoding the 2D cross-dispersion spatial profile of slitless spectroscopy alongside continuous optical-to-NIR photometry (0.37-2.13 um) raises spectrum-only off-axis artifact specificity from 74.8% (122/163, matched 1D v1-nano-1D) to 98.2% (160/163, 2D v1-nano) and 100.0% (163/163, 501k-parameter PyTorch SupernovaFMv1) across 1,600 held-out synthetic cubes, cuts 1.50x high-contrast blended-SN target-flux RMSE by 2.2x (1.350 raw 1D to 0.609), and achieves 100% (7/7; including 4/4 blind Wave-2 controls) zero-shot artifact rejection on 15 calibrated NASA Roman WFI PRISM and GRISM stacks while retaining 80% (4/5) of unsubtracted Type Ia supernovae and reaching |dz|/(1+z) = 0.0020 on SN 2026anne and 0.0027 on SN 2026anng.'
claim_type: methodology
status: published
kind: methodology-benchmark
discoverer: '@pmcao'
discovered_date: '2027-01-01'
viewer: figure
images:
  figure: findings/assets/prismsn-v1-slitless-supernova-foundation-model/figure.webp
  figure_caption: 'PrismSN v1 architecture benchmark across 1,600 held-out synthetic 2D slitless cubes, 600 controlled target-plus-contaminant blends, and 15 calibrated NASA Roman WFI PRISM/GRISM commissioning stacks.'
coords:
  ra_deg: 267.981000
  dec_deg: 64.552000
identifiers:
- 'PrismSN v1'
- 'SupernovaFMv1'
related_findings:
- sn-2026aphl-roman-prism-snia
- sn-2026appe-roman-grism-snia
- roman-prism-type-ia-depth
summary_rows:
- label: 'Synthetic Class 8 specificity (N=163)'
  value: '74.8% (1D) -> 98.2% (2D nano) -> 100.0% (SupernovaFMv1)'
  dim: 'Matched 128.8k 1D vs 2D architectures and 500.9k PyTorch Conv-Transformer'
- label: 'Real Roman WFI artifact rejection'
  value: '100.0% (7/7; 4/4 blind Wave-2 controls at p_clean = 0.002)'
  dim: 'vs. 57.1% (4/7) for v1-nano and 28.6% (2/7) for v1-nano-1D; Wilson 95% CI 64.6%-100%'
- label: 'High-contrast (1.50x) blend flux RMSE'
  value: '1.350 (raw 1D) -> 0.990 (1D NN) -> 0.609 (SupernovaFMv1)'
  dim: '2.2x RMSE reduction across N=600 controlled blends; 0/150 loss on unblended SNe'
- label: 'Multimodal Ia/CC ROC-AUC & photo-z'
  value: 'AUC 0.973 (v1-nano) / 0.956 (SupernovaFMv1), sigma = 0.0334-0.0386'
  dim: 'Real Roman WFI |dz|/(1+z) reaches 0.0020 (SN 2026anne) and 0.0027 (SN 2026anng) under E1H1'
uat:
- Supernovae
- Type Ia supernovae
- Spectroscopy
- Near infrared astronomy
- Time domain astronomy
---

## Summary

Slitless grism and prism surveys such as NASA's Nancy Grace Roman Space Telescope Wide Field Instrument (WFI) suffer from overlapping dispersed traces and off-axis contaminating spectra that collapse into degenerate features under standard one-dimensional (1D) optimal-PSF extraction. **PrismSN v1 (`SupernovaFMv1`)** is a multimodal optical-to-NIR light-curve (`0.37-2.13 um`, Roman + Rubin + ZTF continuous time-wavelength tokens) and 2D cross-dispersion slitless-spectroscopy (`PRISM` $R pprox 82$, `GRISM` $R pprox 536$, STScI `ctx0001` dispersion physics) foundation prototype evaluated on synthetic validation cubes, controlled blending stress tests, and 15 real calibrated Roman WFI commissioning stacks.

## Key Ablation & Zero-Shot Roman WFI Results

| Model | Params | Modality | Synth Class 8 Spec. (N=163) | Synth Ia/CC AUC | 1.50x Blend RMSE | Real Roman Artifact Rej. | Real Roman SN Ia Ret. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Raw optimal-PSF 1D | -- | 1D extraction | -- | -- | `1.350` | -- | -- |
| `v1-nano-1D` | 128,755 | 1D spectrum + LC | `74.8%` (`122/163`) | `0.961` | `0.990` | `28.6%` (`2/7`) | `80.0%` (`4/5`) |
| `v1-nano` | 128,755 | 2D pooled + LC | `98.2%` (`160/163`) | `0.973` | `0.726` | `57.1%` (`4/7`) | `100.0%` (`5/5`) |
| `SupernovaFMv1` | 500,940 | 2D Conv-Transformer + LC | `100.0%` (`163/163`) | `0.956` | `0.609` | `100.0%` (`7/7`; `4/4` blind) | `80.0%` (`4/5`) |

- **Blind Wave-2 Roman WFI controls (`4/4` rejected at `p_clean = 0.002`):** `AT 2026ansp`, `AT 2026annf`, `AT 2026aphx` (PRISM), and `AT 2026annq` (GRISM) are all cleanly rejected zero-shot by frozen `SupernovaFMv1`.
- **Host-subtraction trade-off and caveat:** On the 5 real unsubtracted Type Ia supernovae (6 total stacks), `SupernovaFMv1` retains `4/5` (`SN 2026anne`, `SN 2026anng`, `SN 2026appe`, `SN 2026atew`), conservatively rejecting `0.4 arcsec` host-embedded `SN 2026aphl`. Similarly, on synthetic neighbor-blended supernovae (`N = 600`), strict `p_clean` gating trades `73.3%-94.2%` positive-target completeness on blended SNe (`0.0%` loss on unblended SNe) for zero off-axis contamination — motivating template-subtracted 2D inputs in Stage 2.
- **Conditional $2\times 2$ preprocessing factorial:** Adding host continuum subtraction (`E0H1`) lowers frozen `SupernovaFMv1` $|\Delta z|/(1+z)$ from `0.0401 -> 0.0157` on `SN 2026anne` and `0.0890 -> 0.0237` on `SN 2026anng`, reaching `0.0020` (`z_pred = 0.487 +/- 0.083` vs. `0.490`) and `0.0027` (`0.573 +/- 0.126` vs. `0.577`) under `E1H1`.

## Reproducibility

Benchmark metrics are summarized in `findings/code/prismsn-v1-slitless-supernova-foundation-model/benchmark_summary.csv` and visualized in `findings/assets/prismsn-v1-slitless-supernova-foundation-model/figure.webp`.
