---
parent: gaia-dr4-known-planet-hosts-census
id: toi-1416-deeg23-205rv-audit
title: 'Independent 205-RV test of TOI-1416 confirms Gaia DR4 12.5 d orbit is spurious (72/72 recovery)'
kind: follow-up
author: 'Kartik Hulmukh (@Kartik24Hulmukh)'
date: '2026-12-19'
summary: 'Across 205 Deeg+23 RVs (783 d), TOI-1416 recovers an injected 2,389.43 m/s Gaia DR4 signal 72/72 times while real |K_MLE| stays 2.60-3.16 m/s (M2 < 0.050 MJup, 3 sigma), confirming Atkinson (@RichardAtCT, dlnL=7.7) and Sozzetti+26 p. 14.'
repo: 'https://github.com/Kartik24Hulmukh/gaia-dr4-rv-vet/tree/v0.1.8'
reproduce:
  command: 'python3 findings/followups/gaia-dr4-known-planet-hosts-census/code/toi-1416-deeg23-205rv-audit/verify_toi1416_205rv.py'
  files:
    - path: findings/followups/gaia-dr4-known-planet-hosts-census/code/toi-1416-deeg23-205rv-audit/verify_toi1416_205rv.py
      label: 'Self-contained stdlib-only verifier recomputing all metrics in toi1416_rv_test_results.json (DR4 ephemeris fits, 72-phase MLE/WLS scans, circular sinusoid, TOI-1416 b subtraction, 5-sigma period window, M2 < 0.050 MJup 3-sigma bound, Roche e=0.925 test, and 72/72 injection recovery) from deeg2023_toi1416_205rv.csv'
    - path: findings/followups/gaia-dr4-known-planet-hosts-census/code/toi-1416-deeg23-205rv-audit/deeg2023_toi1416_205rv.csv
      label: '205 published multi-instrument RVs for TOI-1416 (Deeg+23, VizieR J/A+A/677/A12/allrv)'
    - path: findings/followups/gaia-dr4-known-planet-hosts-census/code/toi-1416-deeg23-205rv-audit/toi1416_rv_test_results.json
      label: 'Exact DR4 ephemeris fits, 72-phase MLE/WLS scans, Roche e=0.925 stress test, and 72/72 recovery'
  data_inputs: 'Gaia DR4 live TAP row (source_id 1491634483976350720); VizieR J/A+A/677/A12/allrv (Deeg et al. 2023, A&A 677, A12).'
plot:
  mode: timeseries
  title: 'TOI-1416 (205 Deeg+23 RVs) vs Gaia DR4 12.5 d +/-2,389 m/s floor'
  x_label: 'BJD - 2459000 (d)'
  y_label: 'RV minus instrument mean (m/s)'
  y_ref: 0
  series:
    - label: 'TOI-1416, HARPS-N (96)'
      color: '#1d4ed8'
      style: points
      points:
        - [-137.239, -3.26, 0.94]
        - [-136.297, -1.59, 0.91]
        - [-135.318, -0.17, 0.82]
        - [-135.209, -1.65, 1.05]
        - [-134.315, 0.84, 0.77]
        - [-134.204, -0.77, 0.62]
        - [-129.359, 3.31, 1.34]
        - [-129.338, 4.3, 1.12]
        - [-129.269, 6.21, 1.23]
        - [-104.406, 4.76, 1.21]
        - [-104.382, 3.98, 1.2]
        - [-104.341, 2.41, 1.3]
        - [-104.269, 2.94, 0.78]
        - [-104.245, 3.34, 0.91]
        - [-104.22, 2.87, 0.8]
        - [-103.402, 7.11, 0.72]
        - [-103.292, 7.06, 1.12]
        - [-103.216, 3.82, 0.92]
        - [-102.398, 8.96, 0.77]
        - [-102.214, 6.99, 1.07]
        - [-101.401, 7.71, 1.03]
        - [-101.379, 8.18, 1.05]
        - [-101.28, 8.5, 1.01]
        - [-101.211, 7.67, 1.22]
        - [-95.321, -3.04, 0.8]
        - [-95.232, 0.76, 0.92]
        - [-95.218, 0.42, 1.06]
        - [-94.443, -3.3, 1.38]
        - [-94.297, 0.06, 0.74]
        - [-94.219, -1.08, 0.98]
        - [-74.329, 3.58, 0.85]
        - [-73.377, 3.22, 1.0]
        - [-73.307, 3.45, 0.96]
        - [-73.228, 3.24, 1.04]
        - [-70.391, 6.64, 0.86]
        - [-70.323, 7.24, 0.68]
        - [-70.248, 6.93, 0.72]
        - [0.387, -2.01, 0.78]
        - [0.514, -4.72, 0.97]
        - [0.608, -3.03, 1.03]
        - [1.393, -1.03, 0.7]
        - [2.393, -5.6, 0.83]
        - [2.517, -6.11, 0.76]
        - [2.612, -7.47, 0.86]
        - [11.384, -0.58, 1.27]
        - [12.386, -1.05, 0.91]
        - [12.527, -0.67, 0.92]
        - [12.615, -2.65, 0.84]
        - [13.399, -2.5, 0.9]
        - [13.53, -4.61, 1.06]
        - [14.403, -2.04, 0.87]
        - [14.615, -4.12, 0.93]
        - [87.364, -6.71, 1.08]
        - [89.362, -9.9, 1.3]
        - [204.753, -2.32, 1.12]
        - [204.79, -4.19, 1.14]
        - [205.764, 0.03, 1.07]
        - [205.792, -0.95, 1.11]
        - [248.64, -6.37, 0.87]
        - [248.654, -4.82, 0.81]
        - [265.615, -0.86, 1.66]
        - [265.677, 3.28, 1.98]
        - [267.785, -8.52, 1.02]
        - [268.583, -10.13, 1.33]
        - [268.615, -11.53, 1.13]
        - [308.552, -0.34, 2.53]
        - [309.488, 7.49, 1.11]
        - [309.699, 7.42, 1.3]
        - [310.644, 1.46, 1.49]
        - [353.433, -5.19, 0.97]
        - [353.501, -5.98, 0.94]
        - [353.601, -7.74, 1.15]
        - [353.682, -9.74, 1.24]
        - [355.37, -1.89, 1.13]
        - [355.524, -3.04, 1.11]
        - [355.642, -4.34, 1.06]
        - [370.393, 2.28, 0.88]
        - [370.425, 2.25, 1.04]
        - [370.519, 1.21, 0.95]
        - [370.631, -0.31, 1.23]
        - [393.408, -3.33, 1.13]
        - [394.392, -5.41, 0.82]
        - [394.556, -3.16, 1.19]
        - [410.406, -2.55, 1.08]
        - [410.522, -3.78, 1.18]
        - [411.409, -3.46, 1.13]
        - [411.476, -2.22, 1.18]
        - [411.509, -3.58, 1.2]
        - [450.364, 5.49, 0.91]
        - [451.358, 4.74, 1.07]
        - [452.359, 4.91, 1.43]
        - [468.347, -1.22, 1.21]
        - [470.344, -1.8, 1.6]
        - [608.729, 8.36, 1.23]
        - [609.746, 7.65, 1.08]
        - [610.717, 5.13, 0.97]
    - label: 'TOI-1416, CARMENES (34)'
      color: '#0891b2'
      style: points
      points:
        - [-172.263, -8.22, 2.03]
        - [-171.252, -4.67, 2.12]
        - [-168.245, -5.33, 2.08]
        - [-167.259, -3.61, 1.95]
        - [-164.289, 1.86, 2.63]
        - [-155.273, 3.85, 3.28]
        - [-154.256, 2.28, 1.64]
        - [-153.24, 4.87, 2.26]
        - [-152.234, 1.44, 1.54]
        - [-151.244, 1.1, 1.52]
        - [-150.244, 2.34, 1.34]
        - [-149.244, 1.19, 1.5]
        - [-134.267, 0.19, 2.0]
        - [-118.278, 1.84, 1.24]
        - [-117.255, 0.28, 1.37]
        - [-116.274, 0.56, 1.58]
        - [-115.267, 3.4, 1.4]
        - [-114.274, 3.68, 1.72]
        - [-109.265, -3.6, 1.56]
        - [-108.268, -4.79, 1.62]
        - [-106.274, -3.47, 1.64]
        - [-105.285, 4.68, 1.83]
        - [-104.27, 2.63, 1.68]
        - [-103.295, 3.75, 1.47]
        - [-102.29, 2.6, 1.44]
        - [-101.256, 4.67, 2.51]
        - [-96.306, 1.06, 1.4]
        - [-95.297, -1.16, 2.22]
        - [-88.286, -1.98, 2.87]
        - [-87.278, -9.25, 4.18]
        - [-86.373, -2.38, 1.78]
        - [-85.335, -5.32, 3.15]
        - [-83.337, 0.69, 1.43]
        - [-82.337, 4.81, 2.59]
    - label: 'TOI-1416, APF (52)'
      color: '#7c3aed'
      style: points
      points:
        - [-128.05, 6.42, 5.23]
        - [-128.034, 3.1, 4.99]
        - [-118.929, -5.04, 4.66]
        - [-118.914, -3.54, 4.6]
        - [-118.067, 10.18, 5.71]
        - [-116.072, 11.91, 9.27]
        - [-115.184, -8.94, 9.05]
        - [-114.086, -5.45, 5.73]
        - [-113.092, -2.24, 5.69]
        - [-112.183, -13.74, 5.56]
        - [-111.057, -17.29, 20.04]
        - [-109.103, -4.69, 7.22]
        - [-108.072, 5.06, 4.49]
        - [-107.107, 7.46, 4.68]
        - [-106.032, -5.48, 4.46]
        - [-105.11, 3.78, 4.11]
        - [-104.198, -5.19, 10.89]
        - [-103.098, 13.58, 4.58]
        - [-101.111, 2.0, 4.6]
        - [-100.128, 9.4, 4.25]
        - [-99.098, 1.9, 5.07]
        - [-97.195, -6.13, 12.85]
        - [-96.225, 0.85, 6.82]
        - [-93.057, 1.54, 4.02]
        - [-89.109, -6.22, 6.46]
        - [-87.159, -8.32, 4.44]
        - [-85.257, -8.82, 8.69]
        - [-79.268, 8.44, 5.29]
        - [-78.18, -6.5, 5.0]
        - [-45.161, -1.36, 4.16]
        - [-38.247, 1.71, 4.85]
        - [-36.268, -2.72, 4.25]
        - [-35.088, -5.09, 3.8]
        - [-34.169, -13.78, 3.95]
        - [-33.293, -9.01, 5.18]
        - [-30.226, 5.58, 4.88]
        - [-29.189, -5.12, 5.92]
        - [-28.236, 0.12, 3.96]
        - [-26.228, 12.17, 4.14]
        - [-25.152, -7.42, 4.06]
        - [-23.164, 27.44, 5.86]
        - [-22.231, -1.79, 4.55]
        - [-20.991, 2.51, 4.58]
        - [-20.072, 9.26, 4.37]
        - [-19.059, -5.61, 6.01]
        - [-4.064, -6.2, 4.48]
        - [-3.157, -4.59, 3.91]
        - [30.913, 0.17, 5.38]
        - [31.876, 8.24, 5.05]
        - [33.887, -2.93, 4.59]
        - [34.832, 11.67, 4.07]
        - [35.85, 8.62, 4.28]
    - label: 'TOI-1416, HIRES-j (12)'
      color: '#059669'
      style: points
      points:
        - [-146.871, -4.44, 1.14]
        - [6.783, 1.14, 0.9]
        - [7.851, 6.77, 0.82]
        - [27.793, -0.43, 0.71]
        - [28.797, -1.58, 0.66]
        - [29.81, -3.1, 0.7]
        - [30.819, -0.16, 0.67]
        - [31.989, 3.63, 1.02]
        - [34.839, 1.03, 0.66]
        - [39.815, 1.68, 0.7]
        - [44.782, -1.89, 0.71]
        - [66.836, -2.6, 1.46]
    - label: 'TOI-1416, iSHELL (11)'
      color: '#d97706'
      style: points
      points:
        - [-102.842, -12.16, 3.14]
        - [-100.88, 8.34, 7.51]
        - [-99.849, -7.79, 4.0]
        - [-98.894, -5.84, 2.47]
        - [-91.858, -1.92, 3.96]
        - [-82.897, 0.14, 6.26]
        - [-79.954, 20.53, 1.95]
        - [-14.204, 10.36, 3.68]
        - [-13.192, 2.94, 2.88]
        - [2.76, -7.93, 2.89]
        - [4.725, -6.69, 6.04]
    - label: 'Gaia DR4 K1,3sigma lower bound (+2,389.4 m/s)'
      color: '#dc2626'
      style: line
      points:
        - [-175.0, 2389.43]
        - [615.0, 2389.43]
    - label: 'Gaia DR4 K1,3sigma lower bound (-2,389.4 m/s)'
      color: '#dc2626'
      style: line
      points:
        - [-175.0, -2389.43]
        - [615.0, -2389.43]
coords:
  ra_deg: 216.92342021465234
  dec_deg: 41.952929934907424
evidence:
  - label: Parent entry & ESA
    value: 'Atkinson (@RichardAtCT, commit 2164fae) dlnL = 7.7; Sozzetti+26 (arXiv:2612.15775) p. 14 spurious'
  - label: Data checked
    value: '205 published RVs (5 instruments, 783.0 d, max phase gap 0.029) from Deeg et al. (2023)'
  - label: Real vs predicted K
    value: '|K_MLE| = 2.60-3.16 m/s (K+3 sigma <= 4.45 m/s) vs K1,3sigma = 2,389.43 m/s (e=0.359)'
  - label: Injection-recovery
    value: '72/72 recovered within 0.13% (SNR 4,287-5,065); e=0.925 Roche test 864/864'
  - label: 3-sigma mass cap
    value: 'M2 < 0.050 MJup at P = 12.504 d (vs 32.4 MJup DR4 nominal)'
---

## Findings
- **Builds directly on this census entry:** Richard Atkinson (`@RichardAtCT`, `commit 2164fae`, `2026-12-15`) noted TOI-1416's 12.5 d Gaia DR4 `Orbital` solution (`1491634483976350720`, `Gaia-ASOI-01949`) is not recovered in DR4 epoch astrometry (`Delta lnL = 7.7`), agreeing with Sozzetti et al. (2026, `arXiv:2612.15775`, p. 14).
- **Gaia DR4 native covariance vs. ground RVs:** In our `gaia-dr4-rv-vet` `v0.1.8` correlated-covariance stress test (`d_M <= 3.0`, `r_p >= 2 R_*`), TOI-1416 dips to `Delta chi^2 <= 8.72` (`2.95 sigma`, optimizer upper bound), so Gaia's own epoch RVs alone leave a narrow covariance corner. Checking all `205` published multi-instrument RVs from Deeg et al. (2023, `A&A 677, A12`, VizieR `J/A+A/677/A12/allrv`: `96` HARPS-N, `52` APF, `34` CARMENES, `12` HIRES-j, `11` iSHELL; `783.0 d` span, `max_phase_gap = 0.0287`) closes that corner completely.
- **Exact ephemeris & 72-phase tests:** At the published DR4 ephemeris (`P = 12.503999 d`, `e = 0.3587`, `omega = 325.49 deg`), `K_MLE = -2.60 +/- 0.48 m/s` (`+2.60` at `omega + 180 deg`) versus `K1,3sigma = 2,389.43 m/s` (`3,315.8 m/s` nominal). Across 72 phase steps (`MLE` with per-instrument jitters), `max |K| = 3.16 m/s` (`max(|K|+3 sigma) = 4.45 m/s`; `4.75 m/s` freeing `omega` and `T0`; `4.43 m/s` after subtracting a circular fit at TOI-1416 b's `1.0698 d` period, `1.67 m/s`), setting `M2 < 0.0499 MJup` (`3 sigma`).
- **Controls & extreme-eccentricity check:** Injecting `2,389.43 m/s` across all 72 phases recovers `72/72` within `<= 0.132%` (`SNR 4,287-5,065`, worst profile `dlnL = 1,749.5`). Pushing eccentricity to the Roche boundary (`e = 0.925`, `K1 = 5,870.0 m/s`) recovers `864/864` injected trials (`min SNR 1,349`) vs real `max(|K|+3 sigma) = 20.78 m/s`.
- **Caveats & licensing:** Cross-checking published RVs does not rule out long-period companions beyond `783 d` or address the genuine `1.07 d` transiting super-Earth `TOI-1416 b` (`K = 2.52 m/s`, Deeg et al. 2023). Content licensed CC BY 4.0; code/derived JSON licensed MIT.
- **Concurrent audits, ESA closure & priority:** Independent Gaia-RV sweeps also touch this target set: Wentao Li (`macrogrants/skydex` PR `#3515`, merge `e29ab5ec68d61944c49072211b639d24a0b98573`, `2026-12-24`, no Zenodo DOI), Mitra & Cao (PR `#3766`, `10.5281/zenodo.25640099`, `2026-12-25`, `TOI-1416`), and Wentao Li (PR `#4512`, merge `8441ee9f12d4b1bd96180cba712842a34db3bbc5`, `2026-12-27T21:54:54Z`; omits `NssTwoBodyOrbitSupp` at `pipeline.py:31`). ESA Helpdesk `GAIASD-1346` closed `2026-12-21` under documented GDR4 caveats (non-Gaia observational evidence noted as outside DPAC remit). Initial priority for `gaia-dr4-rv-vet` rests with `v0.1.0` (`10.5281/zenodo.25400848`, `2026-12-19`, Concept DOI `10.5281/zenodo.25400847`; `v0.1.9` release prep pending tag/PyPI while the archived covariance replay stays pinned to `v0.1.8`).
- **AI disclosure:** Generative AI coding and writing assistants were used under direct author supervision for script drafting, copy-editing, and automated adversarial auditing; all VizieR/Gaia DR4 data checks, Keplerian fits, and injection-recovery tests ran deterministically on public archival data, and the author takes full responsibility for this follow-up.
