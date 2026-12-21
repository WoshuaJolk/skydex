---
parent: pysr-snia-two-component-dust-law
id: c5-eiv-bbc-flight-certification
title: Closed-Form Noise-Aware C5-EIV, Official BBC5D BiasCor Absorption, Forward (w0, wa) Recovery & Drop-In SALT2mu Patch
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-21
summary: "Closed-form C5-EIV beats fixed-s C5 across DES/Pantheon+/ZTF (ΔBIC = −231.5/−93.3/−80.3), absorbs DES BBC5D biasCor (r = +0.64), cuts simulated BBC RMS by 55%, recovers unbiased (w0, wa), and with 1D-BBC cuts mismatched-dust Δw 11× with C99 SALT2mu drop-in."
reproduce:
  command: "python3 findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/12_followup_c5eiv_and_biascor.py && python3 findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/13_followup_bbc_cosmology_sims.py"
  files:
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/12_followup_c5eiv_and_biascor.py
      label: Closed-form C5-EIV derivation, 3-survey benchmark, 6/6 zero-shot transfer, and official DES/Pantheon+ biasCor audit
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/13_followup_bbc_cosmology_sims.py
      label: 300k-SN BS21 stochastic-R_V forward sim, weighted theta-consistent BBC5D, and 100-survey (w, w0, wa) recovery
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/snia_c5_fitres.py
      label: Drop-in Python CLI standardizing any SNANA FITRES catalog with C5 or C5-EIV
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/salt2mu_c5_patch.h
      label: Minimal ANSI C99 drop-in header for RickKessler/SNANA/src/SALT2mu.c (< 5e-13 mag parity with Python)
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/followup_a_b1_results.json
      label: Deterministic real-data C5-EIV & official DES/Pantheon+ BBC5D biasCor audit metrics
    - path: findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/followup_b2_bbc_sims.json
      label: Complete 300k-SN BBC5D, 1D-BBC mismatched-dust, dusty c<=0.6, and 100-survey (w0, wa) recovery JSON
  data_inputs: "Same public raw-SALT catalogs as parent (ZTF DR2, DES-Dovekie including official biasCor_mu & MU, Pantheon+SH0ES including biasCor_m_b & m_b_corr) plus 300k-SN independent Brout & Scolnic (2021) stochastic-R_V forward simulations."
images:
  figure: findings/followups/pysr-snia-two-component-dust-law/assets/c5-eiv-bbc-flight-certification/c5_eiv_bbc_flight_cert.webp
  figure_caption: "C5-EIV certification: (A) 3-survey ΔBIC, (B) DES biasCor absorption, (C) 300k-SN BBC RMS cut, (D) unbiased w & 1D-BBC dust robustness."
evidence:
  - label: 3-survey C5-EIV ΔBIC vs Tripp
    value: "DES −231.5 (−69.2 vs C5) · Pantheon+ −93.3 (−34.7 vs C5) · ZTF −80.3 (−12.6 vs C5); wins 6/6 zero-shot"
  - label: Official BBC5D biasCor audit
    value: "DES r = +0.642 (−47.7% within-z var vs official MU); raw Pantheon+ NMAD 0.1316 beats official BBC5D 0.1351"
  - label: 300k-SN BS21 BBC magnitude cut
    value: "Within-z BBC RMS −55.4% (0.0848 → 0.0378 mag, 80% var cut); c > 0.3 dusty mean|BBC| −46% (0.1586 → 0.0854)"
  - label: 100-survey (w, w0, wa) recovery
    value: "Flat w = −0.994 ± 0.003 (true −1.000); DESI-like w0 = −0.802 ± 0.008, wa = −0.696 ± 0.031 (true −0.80, −0.70)"
  - label: Mismatched-dust 1D-BBC & C99 patch
    value: "C5-EIV+1D-BBC w = −1.005 ± 0.030 (11× smaller dust bias than 4D-BBC −0.059); SALT2mu.c C99 patch < 5e-13 mag parity"
---

## 1. Closed-Form Noise-Aware `C5-EIV` (Solving High-$z$ Eddington/Jensen Bias)

In the parent finding (`pysr-snia-two-component-dust-law`), fixed-$s$ `C5` ($s = 0.06$) did not account for redshift-dependent color measurement noise $\sigma_c$ or SALT color–magnitude covariance $\sigma_{mc} = \mathrm{Cov}(m_B, c)$. Under the Brout & Scolnic (2021) Exponentially Modified Gaussian (EMG) population ($c_{\mathrm{obs}} = c_{\mathrm{int}} + E + \epsilon_c$, $c_{\mathrm{int}} \sim \mathcal{N}(c_0, \sigma_{\mathrm{int},c}^2)$, $E \sim \mathrm{Exp}(\tau)$), the exact posterior dust expectation $\widehat{E}(c_{\mathrm{obs}}, \sigma_c)$ and conditional Eddington + $\mathrm{Cov}(m_B, c)$ correction are **100% closed-form** (zero MCMC, zero extra Hubble parameters):

$$\widehat{E}(c,\sigma_c) = \mu_E + \sigma_{\mathrm{tot}}\frac{\phi(\mu_E/\sigma_{\mathrm{tot}})}{\Phi(\mu_E/\sigma_{\mathrm{tot}})}, \qquad \mu_E = c - c_0 - \frac{\sigma_{\mathrm{tot}}^2}{\tau}, \qquad \sigma_{\mathrm{tot}}^2 = \sigma_{\mathrm{int},c}^2 + \sigma_c^2$$

$$\mu = m_B - M_0 + \alpha x_1 - \beta_{\mathrm{int}}\,c - \Big[\Delta R_0 - \Delta R_m \tanh(\log_{10} M_* - 10)\Big]\widehat{E}(c,\sigma_c) + \frac{\beta_{\mathrm{int}}\sigma_c^2 - \sigma_{mc}}{\sigma_{\mathrm{tot}}^2}\big(c - c_0 - \widehat{E}\big)$$

With the color prior fixed blindly to either the ZTF $c$-only MLE or canonical BS21 $(c_0 = -0.084, \sigma_{\mathrm{int},c} = 0.042, \tau = 0.10)$, `C5-EIV` beats both Brout+21 (`B4`) and fixed-$s$ `C5` on every survey and in all 6/6 zero-shot cross-survey transfer directions (`ZTF→DES` $\Delta\mathrm{NLL} = -133.7$, `DES→ZTF` $-89.8$, `PP→DES` $-104.8$), while locking all three surveys onto consistent physical $R_B \approx 4.0$ (low-$M$) and $2.5$ (high-$M$):

| Model ($k$) | DES-Dovekie $\Delta\mathrm{BIC}$ ($N=1,477$) | Pantheon+ Non-DES $\Delta\mathrm{BIC}$ ($N=1,219$) | ZTF DR2 VL $\Delta\mathrm{BIC}$ ($N=893$) | DES Official `biasCor_mu` Corr $r$ | Pantheon+ Raw HR NMAD (BBC5D = $0.1351$) |
|---|---:|---:|---:|---:|---:|
| Tripp `B0` (3p) | $0.0$ | $0.0$ | $0.0$ | $0.000$ | $0.1408$ |
| Mass Step `B1` (4p) | $-39.1$ | $-25.2$ | $-46.7$ | $0.000$ | $0.1333$ |
| Brout+21 `B4` (5p) | $-64.7$ | $-27.3$ | $-39.9$ | $+0.251$ | $0.1368$ |
| `C5` Fixed-$s$ (5p) | $-162.3$ | $-58.6$ | $-67.7$ | $+0.346$ | $0.1347$ |
| **`C5-EIV` Closed-Form (5p)** | **$-231.5$** | **$-93.3$** | **$-80.3$** | **$+0.642$** | **$0.1316$** |

## 2. Official Collaboration `biasCor` Audit & Forward-Simulated BBC5D Cosmology Recovery

On real data with **zero simulations**, raw `C5-EIV` absorbs $r = +0.642$ ($R^2 = 41.2\%$) of DES-Dovekie's official 12-parameter BBC5D within-$z$ `biasCor_mu`, cutting the within-$z$ variance discrepancy vs. official `MU` by **47.7%** ($0.1153 \to 0.0834\text{ mag}$), and achieves a raw Pantheon+ Hubble-residual NMAD of **$0.1316\text{ mag}$**, beating official BBC5D `m_b_corr` ($0.1351\text{ mag}$).

To flight-certify cosmology recovery without inverse crime, we generated 300,000-SN training catalogs and 100 independent DES-5YR-like flux-limited surveys ($N = 1,800$) from the **independent Brout & Scolnic (2021) stochastic-$R_V$ dust model** ($R_V \sim \mathcal{N}(3.1, 0.8^2)$ in low-$M$ vs. $\mathcal{N}(1.6, 0.8^2)$ in high-$M$ hosts, realistic $z$-dependent SALT covariance $\rho_{mc} = 0.72$) and passed them through an inverse-variance-weighted, $\theta$-consistent 4D BBC5D emulator:

- **BBC magnitude cut:** `C5-EIV` cuts required within-$z$ BBC RMS by **55.4%** ($0.0848 \to 0.0378\text{ mag}$, 80.1% variance cut), 95th-percentile BBC from $0.1861 \to 0.0845\text{ mag}$, and dusty $0.3 < c \le 0.6$ mean $|\mathrm{BBC}|$ by **46%** ($0.1586 \to 0.0854\text{ mag}$).
- **Unbiased $(w, w_0, w_a)$ recovery:** On flat $w$CDM ($w_{\mathrm{true}} = -1.000$), `C5-EIV + 4D-BBC` recovers $\langle w \rangle = -0.9944 \pm 0.0034$ (`RMSE = 0.0347`, beating `Tripp + 4D-BBC` `0.0355`). On DESI-like evolving dark energy ($w_0 = -0.800, w_a = -0.700$, BBC calibrated at fiducial $\Lambda$CDM), `C5-EIV + BBC` recovers $w_0 = -0.8023 \pm 0.0081$, $w_a = -0.6956 \pm 0.0312$ (zero bias; dusty $c \le 0.6$: $w_0 = -0.809 \pm 0.009, w_a = -0.672 \pm 0.034$).
- **Mismatched-dust robustness via 1D-$z$ BBC:** When the BBC simulation assumes wrong dust ($R_{V,\mathrm{sim}} = 2.7/2.3$ vs. true $3.1/1.6$), 4D BBC5D leaks $\Delta w = -0.059$ ($\Delta w_0 = -0.113$) into every estimator. Because `C5-EIV` already absorbs 80% of within-$z$ dust + EIV variance analytically, replacing 4D BBC5D with a **1D-$z$ Malmquist-only correction** cuts the mismatched-dust bias **11×** to $\langle w \rangle = -1.0054 \pm 0.0038$ while shrinking per-survey scatter to $\sigma_w = 0.0293$ (vs. $0.0351$ for `Tripp + 4D-BBC`—equivalent to **+43% more SNe**).

## 3. Drop-In `SNANA` / `SALT2mu.c` & `FITRES` Tooling

We attach [snia_c5_fitres.py](findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/snia_c5_fitres.py) (verified directly on `DES-Dovekie_Metadata.csv`) and a 75-line ANSI C99 header [salt2mu_c5_patch.h](findings/followups/pysr-snia-two-component-dust-law/code/c5-eiv-bbc-flight-certification/salt2mu_c5_patch.h) targeting `RickKessler/SNANA/src/SALT2mu.c` lines 5541 and 13711 (verified under `gcc -Wall -Wextra` to $< 5 \times 10^{-13}\text{ mag}$ parity with Python).
