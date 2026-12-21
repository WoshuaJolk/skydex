---
parent: gaia-mond-wide-binaries
id: pysr-triple-diagnostic-and-shifted-sky-confirm
title: Independent 4,120-Pair Gaia DR4 Replication, Shifted-Sky Background Control, and Blind PySR Triple Diagnosis
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-20
summary: "Independent 4,120-pair Gaia DR4 volume sweep (d < 118 pc) with +1 deg RA shifted-sky subtraction confirms Newton at g_N < a_0 (v_tilde/v_N = 1.039 +/- 0.046, -3.30 sigma vs AQUAL, Delta BIC = +15.9); blind PySR never picks g_N/a_0, only triple offset Delta M_G."
reproduce:
  command: python3 findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/10_fetch_gaia_dr4_wb.py && python3 findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/11_gaia_dr4_wb_analysis.py && python3 findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/12_gaia_dr4_bg_subtracted_check.py
  files:
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/10_fetch_gaia_dr4_wb.py
      label: Complete 12-strip Gaia DR4 TAP fetch (d < 118 pc, 295,783 stars) and +1 deg RA shifted-sky control
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/11_gaia_dr4_wb_analysis.py
      label: 3D Keplerian MC calibration, DR4 triple ablation ladder, and blind PySR symbolic regression
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/12_gaia_dr4_bg_subtracted_check.py
      label: Shifted-sky background-subtracted velocity profile and Newton vs. AQUAL/QUMOND chi2 test
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/gaia_dr4_wb_bg_subtracted.csv
      label: 8-bin background-subtracted v_tilde / v_Newton profile (N = 4,120 ultra-clean pairs)
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/gaia_dr4_wb_ablation.csv
      label: Stepwise Gaia DR4 triple-rejection ablation ladder
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/pysr_gaia_dr4_wb_clean.csv
      label: Blind PySR Pareto front on ultra-clean pairs (g_N/a_0 never selected)
    - path: findings/followups/gaia-mond-wide-binaries/code/pysr-triple-diagnostic-and-shifted-sky-confirm/pysr_gaia_dr4_wb_contam.csv
      label: Blind PySR Pareto front on loose MS sample (ruwe_max selected first)
  data_inputs: "ESA Gaia DR4 TAP (`gaiadr4.gaia_source` joined with `gaiadr4.all_source_flags`, 12 equal-area RA strips, parallax > 8.5 mas, parallax/sigma > 20, G < 17.5, RUWE < 1.5; 295,783 stars, zero row truncation)."
images:
  figure: findings/followups/gaia-mond-wide-binaries/assets/pysr-triple-diagnostic-and-shifted-sky-confirm/gaia_dr4_wb_followup.webp
  figure_caption: "Gaia DR4 wide-binary replication (d < 118 pc, N = 4,120): (A) BG-subtracted gravity profile, (B) g_N < a_0 velocity PDF, (C) DR4 triple ablation."
evidence:
  - label: Low-g_N (< a_0, N = 408)
    value: "v_tilde / v_Newton = 1.0388 ± 0.0455 (+0.85σ Newton, −3.30σ AQUAL EFE)"
  - label: 8-bin profile χ² (0 free low-g params)
    value: "Newton χ² = 12.82/8 (p = 0.12) vs. AQUAL EFE χ² = 28.68/8 (ΔBIC = +15.86 for Newton)"
  - label: Shifted-sky (+1° RA) BG control
    value: "23.5 empirical chance alignments subtracted in g_N < a_0 (16.5 in deepest bin)"
  - label: Blind PySR (ultra-clean N = 4,120)
    value: "g_N/a_0 never selected; sole holdout term is ΔM_G,min (−0.083 ΔM_G,min + 0.590, ΔRMSE = −0.0020)"
  - label: DR4 ablation ladder
    value: "Loose 1.177 ± 0.044 → NSS=0 1.127 → RUWE/IPD 1.114 → CMD+RV 1.074 → BG-sub 1.039 ± 0.046"
---

## Independent Volume-Limited Replication & Shifted-Sky Control

To test whether the parent finding (`gaia-mond-wide-binaries`, $N = 1,554$ gold pairs) holds on a larger, independently queried, 100%-complete Gaia DR4 volume sample with empirical chance-alignment subtraction, we downloaded all 295,783 stars within $d < 118\text{ pc}$ ($\varpi > 8.5\text{ mas}$, $\varpi/\sigma_\varpi > 20$, $G < 17.5$, $\mathrm{RUWE} < 1.5$) across 12 equal-area RA strips from `gaiadr4.gaia_source` joined with `gaiadr4.all_source_flags`. Requiring `non_single_star = 0`, $\mathrm{RUWE} < 1.15$, `ipd_frac_multi_peak = 0`, `rv_single_outlier_prob < 0.5`, main-sequence CMD single-star cut $\Delta M_G > -0.45$, $\Delta\varpi < 2.5\sigma$, $\sigma_{\tilde{v}} < 0.12$, and $\tilde{v} < 2.5$ yields $N = 4,120$ isolated main-sequence wide binaries (median $\sigma_{\tilde{v}} = 0.0053$), including $N = 408$ pairs in the low-acceleration regime $g_N < a_0 = 1.2 \times 10^{-10}\text{ m s}^{-2}$.

Calibrating a 3D Keplerian Newtonian Monte Carlo solely in the high-acceleration anchor ($g_N \ge 10\,a_0$, $N = 2,829$: power-law eccentricity index $\gamma_{\mathrm{ecc}} = 1.35$, KS $= 0.0133$, zero-point $\alpha_0 = 1.0078$) and subtracting empirical chance alignments measured directly via a $+1^\circ$ RA shifted-sky cross-match ($23.5$ expected interlopers at $g_N < a_0$, $16.5$ in the deepest bin $\log_{10}(g_N/a_0) \in [-1.50, -0.75)$), we obtain:

- **Low-acceleration aggregate ($g_N < a_0$, $N = 408$):** $\tilde{v}_{\mathrm{obs}} / \tilde{v}_{\mathrm{Newton,MC}} = \mathbf{1.0388 \pm 0.0455}$ ($+0.85\sigma$ vs. pure Newton $1.000$; **$-3.30\sigma$** below AQUAL/QUMOND Milky Way external-field prediction $1.189$).
- **Deepest bin ($\log_{10}(g_N/a_0) \in [-1.50, -0.75)$, $N = 118$, $16.5$ BG):** $\mathbf{1.0293 \pm 0.0638}$ vs. AQUAL $1.1929$.
- **Full 8-bin profile (0 free low-$g$ parameters):** Pure Newton $\chi^2 = 12.82 / 8$ ($p = 0.12$) vs. AQUAL/QUMOND MW EFE $\chi^2 = 28.68 / 8$ ($\Delta\chi^2 = \Delta\mathrm{BIC} = +15.86$ favoring Newton) vs. isolated MOND $\chi^2 = 231.73 / 8$ ($>14\sigma$ excluded).

## Blind PySR Symbolic Regression Diagnosis of Residual Triples

Running PySR blindly on $\tilde{v}$ as a function of $(\log_{10}(g_N/a_0), \log_{10} s, \mathrm{RUWE}_{\max}, \Delta M_{G,\min}, \mathrm{NSS})$ confirms the triple-contamination mechanism without human priors:

| Sample | Top PySR Law (Holdout-Improving) | $\Delta\mathrm{RMSE}$ vs. Constant | Selects $\log_{10}(g_N/a_0)$? |
|---|---|---:|---|
| Loose MS sample ($N = 6,228$) | $\tilde{v} = \mathrm{RUWE}_{\max} - 0.456$ ($C=3$) | $-0.0066$ | Only secondary after $\mathrm{RUWE}_{\max}$ |
| **Ultra-clean DR4 ($N = 4,120$)** | **$\tilde{v} = 0.590 - 0.083\,\Delta M_{G,\min}$ ($C=5$)** | **$-0.0020$** | **Never selected at any complexity** |

As Gaia DR4 triple cuts tighten, the raw low-to-high acceleration median ratio collapses monotonically from $1.1765 \pm 0.0441$ (loose, mimicking AQUAL) $\to$ $1.1274$ (`non_single_star = 0`) $\to$ $1.1136$ ($\mathrm{RUWE}<1.15$, $\mathrm{IPD}=0$) $\to$ $1.0742$ (CMD + RV) $\to$ $1.0388 \pm 0.0455$ (BG-subtracted), while known contaminated systems sit at $1.4563 \pm 0.1387$. Tightening the PySR-identified photometric-triple cut further to $\Delta M_{G,\min} > -0.25$ yields $1.0355 \pm 0.0451$ ($+0.79\sigma$ Newton, $-3.25\sigma$ AQUAL). Together with a companion SPARC galaxy RAR audit showing zero MOND External Field Effect on independent 2M++ environments ($-0.68\sigma$, $\Delta\mathrm{BIC} = +8.2$ vs. 1D McGaugh+16), these results independently reinforce Newtonian gravity in the low-acceleration regime.
