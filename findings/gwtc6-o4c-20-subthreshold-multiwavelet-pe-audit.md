---
id: gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit
name: "Coherent Multi-Waveform PE, 2-Wavelet Chirplet Veto & Empirical Calibration of 20 Unvetted O4c (GWTC-6.0) Subthreshold Triggers"
short_description: "20-trigger O4c PE audit: 2-wavelet chirplet kills 1-SG blind-spot glitches; conservative ExpTail promotes 0/20 >=50%"
claim: "Independent coherent and single-detector Bayesian parameter estimation across four waveform families (IMRPhenomXAS, IMRPhenomXHM, IMRPhenomXPHM, IMRPhenomTPHM) plus an analytic 2-wavelet chirplet glitch model (zero sg_rw reweighting) on 20 previously unvetted multi-pipeline O4c (GWTC-6.0) subthreshold triggers (12 non-heavy M_c < 25 M_sun, 8 heavy M_c >= 25 M_sun), calibrated against 300 mass-matched real O4c time-slide controls and 150 real-strain cosmological BBH injections, promotes 0/20 triggers above p_astro = 50% under a conservative S_joint exponential-tail calibrator (lead GW250309_065637 = 23.1%, 90% bootstrap CI 5.5%-96.2%) while exposing a severe 1-SG glitch blind spot (killing GW250911_062748 at ln B_XAS/2W = -14.46 vs +0.82 under 1-SG, and GW250614_150714 at -0.31 vs +2.41) and a sharp ExpTail vs 2D-KDE divergence (98.7%-100.0% under quadratic-tail 2D Scott KDE on four clean non-heavy leads)."
claim_type: null-result
hunt: public-igwn-missed-bbh-mergers
kind: gravitational-wave-subthreshold-audit
status: confirmed
moving: false
identifiers:
  - "GW250309_065637"
  - "S250309bo"
  - "GW250810_074929"
  - "S250810bd"
  - "GW250801_162728"
  - "S250801cn"
  - "GW250728_060508"
  - "S250728ar"
  - "GW250911_062748"
  - "GW250614_150714"
discovered_date: "2026-12-30"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Gravitational waves"
  - "Gravitational wave astronomy"
  - "Stellar mass black holes"
  - "Gravitational wave detectors"
  - "Bayesian statistics"
reported_to: "not yet"
credit:
  observed_by: "LIGO-Virgo-KAGRA Collaboration (GWOSC O4c_4KHZ_R1 public 4 kHz strain & GWTC-6.0 SearchSummaryTable, Zenodo 24406545)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "LIGO-Virgo-KAGRA O4c (GWOSC O4c_4KHZ_R1)"
  release: "GWOSC O4c_4KHZ_R1 public 4 kHz strain (H1, L1, V1; 95 HDF5 frames across 18 matched epochs) and GWTC-6.0 SearchSummaryTable (Zenodo 24406545)"
  usage_rules: "Public IGWN/GWOSC archival strain and GWTC-6.0 summary products; frozen 22-target PE and 450-run calibration tables and pure-stdlib verification script attached."
viewer: figure
images:
  figure: "findings/assets/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/figure.webp"
  figure_caption: "O4c non-heavy/heavy PE planes vs 300 slides and 150 injections, 2-wavelet vs 1-SG glitch veto, and ExpTail vs 2D-KDE p_astro sensitivity."
summary_rows:
  - label: "Triggers audited (virgin O4c)"
    value: "20 subthreshold + 2 GWTC-6.0 ctrls"
    dim: "12 non-heavy (M_c < 25 M_sun) + 8 heavy · 95 HDF5 frames · 0/20 prior overlap"
  - label: "2-wavelet chirplet veto"
    value: "98.1%-100% inj survival; 10/10 glitches"
    dim: "Kills 1-SG blind spot: GW250911 (-14.46 vs +0.82) & GW250614 (-0.31 vs +2.41)"
  - label: "Promoted >= 50% (ExpTail)"
    value: "0 / 20 subthreshold (2/2 ctrls 97-100%)"
    dim: "Lead GW250309_065637: 23.1% [5.5-96.2%] vs 100.0% under 2D Scott KDE"
  - label: "Mass-matched O4c calibration"
    value: "300 real slides + 150 injections"
    dim: "Clean slide max S_j: +10.22 (NH) vs +18.28 (HV) across 18 epochs (0.527 yr)"
reproduce:
  command: "python3 -I findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/reproduce.py"
  files:
    - path: findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/reproduce.py
      label: Pure-stdlib offline verification and ExpTail p_astro recomputation script
    - path: findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/o4c_20_targets_and_controls_pe.csv
      label: Multi-waveform, 2-wavelet, PSD, and p_astro ledger for all 22 targets
    - path: findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/o4c_300_slides_and_150_injections.csv
      label: Frozen 300 real O4c time-slide controls and 150 cosmological BBH injections
    - path: findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/calibration_and_audit_summary.json
      label: Frozen rates, volumes, prior-art checks, spike forensics, and table digests
  repo: null
  data_inputs: "GWOSC O4c_4KHZ_R1 4 kHz HDF5 strain (H1, L1, V1) and GWTC-6.0 SearchSummaryTable.hdf5 (Zenodo 24406545)."
known_check:
  date: "2026-12-30"
  sources:
    - "All 16 prior Skydex public-igwn-missed-bbh-mergers findings (including O4a/O4b/O4c entries: gw240602-001317-imbh-candidate, gwtc-6-weak-triggers-four-pipelines, gwosc-o4c-gwtc6-bbh-completeness-null, gwosc-o4c-multiday-coherent-bbh-null, ligo-o4c-s251112cm-pbh-eccentric-survey, igwn-o4bc-113h-multiphysics-bbh-null-and-s240813d-audit, gwosc-o4a-competing-model-bbh-imbh-null, gwosc-o4b-competing-model-bbh-null, tyche-2026-o4b-june2024-5model-bbh-search-null)"
    - "GWTC-6.0 SearchSummaryTable (Zenodo 24406545; 1,423 rows = 101 GWTC-6.0 + 1,322 subthreshold) & GWOSC API v2 (772 event-versions)"
    - "Live Skydex index, GraceDB public API, live arXiv (0/12 hits), live INSPIRE-HEP (0/15 hits; OpenAlex rate-limited HTTP 429)"
  result: "0/20 collisions across all 16 prior Skydex public-igwn-missed-bbh-mergers entries (all 10 previously audited or named multi-pipeline O4c triggers were excluded prior to sample lock), GWTC-6.0, arXiv, and INSPIRE-HEP. The two blind positive controls (GW251108_103243, GW250827_012757) are known GWTC-6.0 events used strictly for end-to-end calibration."
---

## What is claimed

Roughly 29 real binary black hole mergers are expected among the 1,322 subthreshold triggers in LIGO-Virgo-KAGRA run O4c (GWTC-6.0), yet catalog tables alone cannot separate them from noise (`gwtc-6-weak-triggers-four-pipelines`), while the sole prior empirically calibrated reanalysis (`gw240602-001317-imbh-candidate`) relied on a single sine-Gaussian (1-SG) glitch test on a heavy trigger where short blips mimic mergers. We stream raw public 4 kHz O4c strain for 20 previously unvetted multi-pipeline triggers, analyze each with four waveform models plus an analytic **2-wavelet chirplet** glitch rival, and calibrate against 300 mass-matched real O4c time slides and 150 simulated cosmic mergers. The 2-wavelet rival kills heavy glitches that fool 1-SG tests and shows lighter inspirals (`M_c < 25 M_sun`) separate far more cleanly from O4c noise than heavy mergers—yet conservative `S_joint` exponential-tail calibration promotes **0/20** triggers above `p_astro = 50%`.

## Data and method

From 1,322 O4c subthreshold triggers in Zenodo 24406545 (`1,423` rows = `101` GWTC-6.0 + `1,322` subthreshold; `151` multi-pipeline; `67` `H1+L1[+V1]` with `p_astro` in `0.10-0.49`), we excluded all 10 multi-pipeline O4c triggers audited or named in prior hunt entries (`0/20` collisions across all 16 prior Skydex entries, GWTC-6.0, arXiv, and INSPIRE-HEP; OpenAlex HTTP 429). Streaming 95 `O4c_4KHZ_R1` HDF5 frames (stitching adjacent `4,096 s` frames on 8/22 targets) and enforcing raw 1-Hz `DATA & CBC_CAT1 & CBC_CAT2 & NO_CBC_HW_INJ` masks caught two heavy triggers (`GW250704_125303`, `GW250308_213206`) failing raw HDF5 DQ and locked **12 non-heavy** (`M_c = 8.6-22.1 M_sun`, 37-190 cycles from 20 Hz) and **8 heavy** (`M_c = 31.5-62.2 M_sun`) triggers plus **2 blind GWTC-6.0 controls**.

Each `8 s` (`1024 Hz`, `24-480 Hz`) segment used off-source `8 s` median Welch PSDs outside a `16 s` guard buffer plus an `8 s` mean-PSD check. Direct `dynesty` sampling on Bilby's time- and distance-marginalized likelihood ran coherent (`H1+L1`, plus `V1` where clean) and single-detector PE across `IMRPhenomXAS`, `IMRPhenomXHM`, `IMRPhenomXPHM` (`m1 <= 250 M_sun`, plus `m1 <= 180` wall checks on heavy triggers), and `IMRPhenomTPHM`, alongside closed-form **2-wavelet chirplet** (`sigma_rho = 8`, zero `sg_rw`) and 1-SG glitch rivals per detector. Across 18 clean GWTC-6.0-free O4c epochs (`18.48 h`, 250 slides = `0.527 yr`), we calibrated against **300 importance-weighted real-noise controls** (`150` NH ESS `87.5`, `R_bg = 35,791 yr^-1`; `150` HV ESS `69.3`, `R_bg = 5,702 yr^-1`) and **150 real-strain cosmological `IMRPhenomXPHM` injections** (Planck 2018, GWTC-6.0 `R_0 = 23.2 [20.7-25.7] Gpc^-3 yr^-1`; volumes `2.781` and `3.267 Gpc^3`), running both `IMRPhenomXAS` PE and the 2-wavelet veto inside the injection loop.

## Measurements and model comparison

Veto-in-the-loop calibration preserves **53/54 (98.1%)** non-heavy and **63/63 (100%)** heavy balanced-coherent injections while killing **9/10** loud real-noise glitches (`SNR 11.9-741`) directly by 2W (`-685` to `-4.55e6`, plus 3 moderate `SNR 7.7-8.2` slides at `-0.52` to `-11.91`) and **10/10** jointly with the `>=0.05` balance gate (catching H1-dominated `non_heavy #93`, `SNR 22.4`, `vs2W = +284.9`). It exposes a severe 1-SG blind spot: heavy `GW250911_062748` (LVK `43.1%`) and `GW250614_150714` (`44.0%`) both beat 1-SG (`+0.82`, `+2.41`) yet fail the 2-wavelet chirplet (`-14.46`, `-0.31`) and collapse in `XPHM` coherence (`-7.09`, `-0.39`). Clean glitch-vetoed slides stop at `max S_joint = +10.22` (`7/150`) for non-heavy versus `+18.28` (`10/150`) for heavy (`+8.1` log-units tighter noise rejection below `25 M_sun`).

| Event | Stratum | `lnB_XAS` (`coh`) | `vs2W` (`1SG`) | ExpTail `[90% CI]` | 2D KDE |
|---|:-:|:-:|:-:|:-:|:-:|
| **`GW250309_065637`** | NH | +14.56 (+6.62) | +20.52 (+17.38) | **23.1%** [5.5-96.2%] | 100.0% |
| **`GW250810_074929`** | NH | +12.23 (+6.26) | +16.72 (+13.90) | **8.4%** [2.3-75.9%] | 99.9% |
| **`GW250801_162728`** | NH | +11.77 (+5.95) | +14.28 (+14.35) | **6.1%** [1.8-60.1%] | 99.4% |
| **`GW250728_060508`** | HV | +17.03 (+4.22) | +20.15 (+17.41) | **5.2%** [2.9-17.5%] | 9.1% |
| `GW250911_062748` | HV | +21.37 (-1.03) | **-14.46** (+0.82) | **0.0%** (2W-killed) | 0.0% |
| `GW250614_150714` | HV | +17.75 (+1.09) | **-0.31** (+2.41) | **0.0%** (2W-killed) | 0.0% |
| `GW251108_103243` | ctrl | +47.09 (+11.41) | +51.77 (+48.74) | **100.0%** [99.96-100%] | 100.0% |
| `GW250827_012757` | ctrl | +48.67 (+7.17) | +33.88 (+35.15) | **97.0%** [78.6-100%] | 100.0% |

Three ungated mean-PSD drops (`GW250309_065637`, `GW250330_102632`, `GW250319_142936`) traced to isolated `26-389 sigma` off-source spikes `40-123 s` from merger and vanish under 3x-RMS gating. Heavy `GW250222_182347` shows elevated L1 `2W = +16.30`, `dt = +9.87 ms`, and a `+2.76` `m1` wall shift.

## Confidence and limitations

Both blind controls recover at `97.0%-100.0%`, and four clean non-heavy leads (`GW250309_065637`, `GW250810_074929`, `GW250801_162728`, `GW250818_010212`) beat `150/150` real slides by `+5.7` to `+11.0` log-units. Yet conservative `S_joint` exponential-tail calibration promotes **0/20** triggers above 50% (lead `GW250309_065637`: `23.1%`, `u_0` in `[5,7]` span `7.6%-35.3%`, `R_0` band `21.2%-25.0%`, 1D SN `20.5%`), whereas quadratic-tail 2D Scott KDE promotes **6/20** `>=50%` (`98.7%-100.0%` on the four NH leads, `79.8%` on `GW250319_142936`, and `90.4%` vs `6.1%` ExpTail on L1-2W-elevated `GW250222_182347`). This targeted 20-trigger audit makes no catalog-completeness claim against the `20.7-25.7 Gpc^-3 yr^-1` BBH rate; resolving top leads requires `>=10 yr` PE slides and LVK PEM checks.

## Reproduce

```bash
python3 -I findings/code/gwtc6-o4c-20-subthreshold-multiwavelet-pe-audit/reproduce.py
```

Runs strictly offline with Python 3 standard library only, verifying all sealed file digests, figure hygiene, Kish ESS, veto-in-the-loop injection survival, and exact `S_joint` ExpTail `p_astro` across all 22 targets and 450 calibration runs.

## Corrections

Initial submission (2026-12-30).
