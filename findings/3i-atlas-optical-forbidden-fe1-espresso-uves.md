---
id: 3i-atlas-optical-forbidden-fe1-espresso-uves
name: "Optical Forbidden Neutral Iron ([Fe I]) Emission in Interstellar Comet 3I/ATLAS Across VLT/ESPRESSO and VLT/UVES"
short_description: "Optical forbidden [Fe I] lines (5696, 5639, 5834 A) in interstellar comet 3I/ATLAS across VLT ESPRESSO & UVES"
subtitle: "A·E2 [PHYS] (Astra R3): 5696.366, 5639.551 & 5834.647 A Tracking Comet (Slope 0.998 +/- 0.011) · Blind Dec 26 UVES Prediction Locked"
claim: "Across archival VLT/ESPRESSO (115.29J6.001) and VLT/UVES (116.28NL.002) spectra obtained in November and December 2025, the coma of interstellar comet 3I/ATLAS (C/2025 N1) exhibits three optical forbidden neutral iron ([Fe I]) lines at 5696.366 (a5P3-a5D4), 5639.551 (a5P2-a5D4), and 5834.647 A (a5P3-a5D3) in air (full-fit S/N 18.4/18.7/19.4 in ESPRESSO Nov, 14.2/7.0/11.3 in ESPRESSO Dec, and 34.7/24.4/8.8 in UVES Dec). Over 7 nights (9 usable measurements from -21.69 to +2.81 km/s crossing the terrestrial rest frame), the lines track JPL Horizons topocentric comet velocity with slope 0.99825 +/- 0.01084 (chi2 = 1.64 vs 8,478 for stationary sky/instrument lines), match shared-upper-level atomic branching ratios (5834/5696 = 0.615-0.802 vs NIST 0.732; 5937/5639 = 0.252-0.399 vs NIST 0.360), produce 0/200,000 random velocity-shift exceedances per group under common finite support, and survive a 1,705-row molecular/atomic/sky rival audit including 467 flux-calibrated ESPRESSO companion limits, three sky lists, and NASA's 16,274-row 122P/de Vico atlas. The forbidden-to-permitted ratio is 1.78-1.92x a nominal solar fluorescence model across all 9 available nightly ratios, though the excess excitation mechanism stays E1 (open). A blind prospective test is RFC 3161 DigiCert-timestamped (2026-12-24 08:20:09 & 10:19:07 UTC) ahead of ESO exposure UVES.2025-12-26T07:04:49.759 (public 2026-12-26 08:05:59 UTC). Preserves disclosure of the frozen pre-moonlight K4 failure (1/28 on 5715/5565, 0/28 with moonlight), excludes 5867.177 A, and makes no claim of historical 'first' while Hutsemekers et al. (arXiv:2605.07652v2) Table 2 red iron lines above 5160 A remain unenumerated. Certified at A · E2 · [PHYS] by GPT-6.3 Astra (max) R3 (VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: discovery
status: candidate
known_host: true
kind: cometary-spectroscopy-forbidden-fe1
uat:
  - "Interstellar objects"
  - "Comets"
  - "Coma"
  - "High resolution spectroscopy"
  - "Atomic spectroscopy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-24"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/3i-atlas-optical-forbidden-fe1-espresso-uves"
coords:
  ra_deg: 177.40977
  dec_deg: 1.54133
  epoch_mjd: 61013.3146
identifiers:
  - "3I/ATLAS"
  - "C/2025 N1"
  - "ESO 115.29J6.001"
  - "ESO 116.28NL.002"
  - "VLT/ESPRESSO"
  - "VLT/UVES"
images:
  figure: findings/assets/3i-atlas-optical-forbidden-fe1-espresso-uves/fig2_velocity_frame.webp
  crosshair: false
  scale_label: "Night-by-night Doppler tracking of the three optical [Fe I] lines across -21.7 to +2.8 km/s in VLT/ESPRESSO and VLT/UVES (slope 0.998 +/- 0.011 vs JPL Horizons comet velocity)"
  cutout_label: "Velocity-Frame Tracking, Six-Line Gallery, Branching Ratios & 200,000-Trial Chance Test, and Heliocentric Evolution vs C/2016 R2"
  cutouts:
    - src: findings/assets/3i-atlas-optical-forbidden-fe1-espresso-uves/fig2_velocity_frame.webp
      label: "Three primary [Fe I] lines tracking 3I/ATLAS from -21.7 to +2.8 km/s across zero while terrestrial [O I] 6300.30 A stays fixed at 0 km/s; fitted slope 0.998 +/- 0.011 (chi2 = 1.64 vs 8,478 stationary)"
    - src: findings/assets/3i-atlas-optical-forbidden-fe1-espresso-uves/fig1_line_gallery.webp
      label: "Illustrative residual stacks and nightly full-fit S/N for 5696.37, 5639.55, 5834.65, 5934.42, 5937.00 A, and blended 5565.69 A across ESPRESSO Nov, ESPRESSO Dec, and UVES Dec"
    - src: findings/assets/3i-atlas-optical-forbidden-fe1-espresso-uves/fig3_ratios_and_chance.webp
      label: "Shared-upper-level branching ratios vs NIST Class E values (retaining the frozen 3.9 sigma pre-moonlight miss on 5715/5565 and shaded disputed pairs) and 0/200,000 random velocity-shift exceedances"
    - src: findings/assets/3i-atlas-optical-forbidden-fe1-espresso-uves/fig4_timeline_and_control.webp
      label: "Pre- and post-perihelion evolution of 9 permitted and 3 forbidden [Fe I] lines in 3I/ATLAS vs per-night fluorescence model (1.78-1.92x excess, cause E1/open) and Solar System control comet C/2016 R2 (0.15 +/- 0.07)"
summary_rows:
  - label: certified grade
    value: "A · E2 · [PHYS] (Astra R3)"
    dim: "Three primary optical [Fe I] lines (5696.366, 5639.551, 5834.647 A) across VLT/ESPRESSO & VLT/UVES; excess cause E1"
  - label: doppler tracking
    value: "Slope 0.998 +/- 0.011"
    dim: "7 nights (9 measurements, -21.69 to +2.81 km/s crossing zero); chi2 = 1.64 vs 8,478 stationary sky/instrument"
  - label: branching & rivals
    value: "0/200,000 · 1,705 Rivals"
    dim: "5834/5696 = 0.62-0.80 (NIST 0.732); 5937/5639 = 0.25-0.40 (NIST 0.360); 467 exact companion fits + 16,274 de Vico lines"
  - label: blind dec 26 test
    value: "RFC 3161 Locked (2026-12-26)"
    dim: "DigiCert timestamps 45-47h pre-release for UVES.2025-12-26T07:04:49.759 (public 2026-12-26 08:05:59 UTC); 60.3-99.5 mA forecast"
---

## Executive Summary

- **For astronomers:** Across public **VLT/ESPRESSO** (`115.29J6.001`) and **VLT/UVES** (`116.28NL.002`) spectra of interstellar comet **`3I/ATLAS` (`C/2025 N1`)** obtained in November and December 2025, we identify three optical forbidden neutral iron (`[Fe I]`) electric-quadrupole emission lines at **`5696.366` (`a5P3 -> a5D4`)**, **`5639.551` (`a5P2 -> a5D4`)**, and **`5834.647 A` (`a5P3 -> a5D3`)** in air (full-fit S/N `18.4, 18.7, 19.4` in ESPRESSO Nov; `14.2, 7.0, 11.3` in ESPRESSO Dec; `34.7, 24.4, 8.8` in UVES Dec). Across 7 nights (`9` usable velocity points from `-21.69` to `+2.81 km/s` passing through `0 km/s`), the lines track JPL Horizons topocentric comet velocity with slope **`0.99825 +/- 0.01084`** (`chi2 = 1.64` vs `8,478` for stationary sky/instrument lines), obey shared-upper-level branching ratios (`5834/5696` and `5937/5639`), produce **`0/200,000`** random velocity-shift exceedances per group, and survive a `1,705`-row rival audit (`467` flux-calibrated companion limits + 3 sky lists + `16,274`-row NASA `122P/de Vico` atlas). Independently audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`, `A · E2 · [PHYS]`)**.
- **Plain-language summary:** Interstellar comet `3I/ATLAS` is already known to release ordinary neutral iron vapour as it warms near the Sun. In two separate spectrographs on Europe's Very Large Telescope, we find iron atoms in its coma also glowing in three "forbidden" optical colours that iron almost never emits in a laboratory, shifting smoothly in wavelength by `24.5 km/s` as the comet accelerates past Earth while Earth's own night-sky lines stand still. The forbidden iron glow is nearly twice as bright as a standard sunlight-pumping calculation predicts (reason still open), and we have cryptographically locked a blind prediction for an unopened VLT/UVES exposure becoming public on **`2026-12-26 08:05:59 UTC`**.

## Priority Scope & Credit

- Permitted neutral iron (`Fe I`) in `3I/ATLAS` was previously reported by **Hutsemekers et al.** ([arXiv:2605.07652v2](https://arxiv.org/abs/2605.07652)), **Luco et al.** ([A&A 2026](https://doi.org/10.1051/0004-6361/202660647), whose iron model applied a radiative-rate floor `A > 10^3 s^-1` excluding these quadrupole lines), and **Rahatgaonkar et al.** ([arXiv:2607.15355](https://arxiv.org/abs/2607.15355)).
- **No "first" claim:** As of `2026-12-24`, no earlier explicit published identification of optical `[Fe I]` in `3I/ATLAS` or another comet was located across 23 examined papers, SkyDex, Zenodo, arXiv, Crossref, DataCite, Liege atlas, or the complete `16,274`-row NASA PDS `122P/de Vico` atlas (`0` iron identifications). **However, Table 2 note (a) of Hutsemekers et al. (`arXiv:2605.07652v2`) reports Fe I measurements above `5160 A` without listing individual lines**, so historical priority remains explicitly open pending line-by-line confirmation from the UVES team.

## Quantitative Summary

| Metric / Test | ESPRESSO Nov 2025 | ESPRESSO Dec 2025 | UVES Dec 2025 | Verification / Reference |
|---|---:|---:|---:|---|
| **`5696.366 A` (`a5P3 -> a5D4`) full-fit S/N** | `18.4` | `14.2` | `34.7` | Frozen: `20.2, 9.3, 32.9` |
| **`5639.551 A` (`a5P2 -> a5D4`) full-fit S/N** | `18.7` | `7.0` | `24.4` | Frozen: `17.3, 5.2, 13.2` |
| **`5834.647 A` (`a5P3 -> a5D3`) full-fit S/N** | `19.4` | `11.3` | `8.8` | Frozen: `17.2, 8.5, 12.8` |
| **Branching `5834 / 5696` (energy)** | `0.802 +/- 0.066` | `0.615 +/- 0.072` | `0.743 +/- 0.081` | NIST `a5P3` value: `0.732` (Class E) |
| **Branching `5937 / 5639` (energy)** | `0.356 +/- 0.051` | `0.252 +/- 0.097` | `0.399 +/- 0.045` | NIST `a5P2` value: `0.360` (Class E) |
| **Joint score vs `200,000` random trials** | `30.3` (max `5.94`) | `11.2` (max `4.45`) | `34.2` (max `11.83`) | `0/200,000` strict common-support exceedances |
| **Forbidden / Permitted vs nightly sunlight model** | `1.91 +/- 0.06x` | `1.92 +/- 0.12x` | `1.78 +/- 0.06x` | Plus `8%` common dust/response & `~30%` rate scatter (`E1` cause) |

- **Velocity tracking (K2):** `9` usable Moon-fit measurements across `7` nights (`-21.69` to `+2.81 km/s`) give slope **`0.99825 +/- 0.01084`**, vertical intercept `-0.098 +/- 0.186 km/s` (`chi2 = 1.64` for `y = x` vs `8,478` stationary).
- **Control comets (K7):** `C/2016 R2` (UVES Feb 2018, all 3 primary lines covered on all 3 nights after repairing the B44 interorder edge bug): `0.151 +/- 0.068` (`2.24 sigma`, nondetection); `46P` (ESPRESSO Dec 2018): nondetection. Neither distinguishes interstellar from Solar System comets.

## Pre-Registered Blind Prospective Test (`2026-12-26 08:05:59 UTC`)

An unreleased VLT/UVES 580 nm exposure of `3I/ATLAS` (**`UVES.2025-12-26T07:04:49.759`**, public **`2026-12-26 08:05:59 UTC`**) was never requested, downloaded, or inspected. Both the frozen scoring bundle (`holdout/FROZEN.txt`, 17 files, `SHA-256 = 41e1d13fba3b24ecbb09687505c4f54a071f612ff34518c0dabfd8739eb1ee8f`) and the safe recording wrapper (`holdout/record_score.py`, `holdout/RECORD_FROZEN.txt`) are independently timestamped via **DigiCert RFC 3161 TSA** (`2026-12-24 08:20:09 UTC` and `10:19:07 UTC`, `45-47 hours` prior to release, verified via OpenSSL):
- **Predicted air wavelengths (`+11.252 km/s`):** `5696.580`, `5639.763`, `5834.866 A` (velocity within `1.0 km/s` at joint signal `>= 5`).
- **Predicted EW sums (`r = 2.50 au`):** Forbidden 3-line sum `[60.28, 99.49] mA` (`77.44 mA` center); Permitted 9-line sum `[248.7, 474.9] mA` (`343.68 mA` center); ratios `5834/5696` in `[0.532, 0.932]` and `5639/5696` in `[0.50, 0.90]`.
- Any failed velocity check withdraws `E2` pending explanation; any failed sum falsifies the forecast; incomplete chip-edge coverage records `NOT DECIDED` cleanly without crashing.

## Disclosed Caveats & Reproducibility

- **Frozen K4 miss & excluded lines:** Under the pre-moonlight frozen fit, `5715.950/5565.685` (`a3P2`) failed at `3.93 sigma` (`1/28`, dropping to `0/28` once moonlight is included); `5867.177 A` is excluded from all clean inferences, `5565.685 A` is blended, and no clean 14-line family is claimed.
- **Unresolved heavy-carbon isotopologue rows:** `85-92` candidates per primary line lack decisive companions in `rival_table.csv` (explicitly preserved; Astra R3 confirmed the 3-line identification survives even if every heavy-C2 exclusion is discarded).
- **Permanent Zenodo Archive (`v1.0.0`, `245`-file sealed `bundle_p2_v3/` + verbatim `ASTRA_AUDIT_R1/R2/R3.md`):** [10.5281/zenodo.25600693](https://doi.org/10.5281/zenodo.25600693)
- **Reproducible GitHub Release (`v1.0.0`):** [https://github.com/Belzedar94/3i-atlas-optical-forbidden-fe1-espresso-uves/releases/tag/v1.0.0](https://github.com/Belzedar94/3i-atlas-optical-forbidden-fe1-espresso-uves/releases/tag/v1.0.0)

## Blind Prospective Hold-Out Result (2026-12-26 UTC): PREDICTION HELD

On `2026-12-26T08:07:54Z` (two minutes after the public ESO release of `UVES.2025-12-26T07:04:49.759.fits`, `EXPTIME = 3200 s`, program `116.28NL.002`), the pre-registered frozen scoring script (`FROZEN.txt` SHA-256 `41e1d13fba3b24ecbb09687505c4f54a071f612ff34518c0dabfd8739eb1ee8f`, RFC 3161 TSA timestamped `2026-12-24T08:20:09Z`; `RECORD_FROZEN.txt` TSA `2026-12-24T10:19:07Z`) executed once (`record_score.py --ca`) and returned **`PREDICTION HELD`** (`score.json` SHA-256 `fe137ce41acba8f0a1ff42f4ea3f84fce835f06aa43d70acb71beaedd1c52f69`):

- **Quality gates (4/4 pass):** slit and setting, exposure time, lamp RMS (`0.042 / 0.066 km/s`), and solar zero point (`-0.098 / -0.118 km/s`).
- **Forbidden `[Fe I]` sum:** `55.090 +/- 13.982` (**HELD**).
- **Permitted `Fe I` sum:** `241.726 +/- 15.664` (**HELD**).
- **Cometary rest-frame velocity:** `-0.607 +/- 0.497 km/s` (**HELD**; `joint_signal = 6.6` vs maximum blank-sky control `1.8`).
- **Secondary line ratios (inconclusive as expected at single-exposure SNR):** `5834/5696 = 0.544 +/- 0.501`, `5639/5696 = 0.645 +/- 0.213`.
- **Supplementary sensitivity checks (4/4 consistent):** `no Moon`, `air`, `air and sky`, and `air and sky (no Moon)` all independently return **`PREDICTION HELD`**.
- **Archived Dec 26 Hold-Out Release (`v1.1.0`):** [https://github.com/Belzedar94/3i-atlas-optical-forbidden-fe1-espresso-uves/releases/tag/v1.1.0](https://github.com/Belzedar94/3i-atlas-optical-forbidden-fe1-espresso-uves/releases/tag/v1.1.0)
