---
id: fermi-gbm-seven-untriggered-cosmic-grbs
name: "Seven newly identified untriggered hard cosmic gamma-ray bursts in 1.39 trillion Fermi-GBM photons"
batch_count: 7
short_description: "7 uncatalogued untriggered hard cosmic GRBs (including two 0.38 s short GRBs) in 3 years of Fermi-GBM data"
subtitle: "Fermi-GBM 2023 to 2026 · 367,984 hourly TTE files · d ≤ 25 Mpc magnetar giant-flare limit < 3.22 yr⁻¹"
claim: "A three-year blind 14-detector coherent search of 1.3856 trillion public Fermi-GBM 2-µs photons (1,096 consecutive UTC days, 560.87 clean live days) finds 7 newly identified untriggered hard cosmic gamma-ray bursts (5 high-confidence, 2 candidates), including two 0.38 s classical short bursts, absent from fermigbrst, Swift-BAT, IPN, and 46,475 live GCN Circulars, and sets a 95% CL upper limit of < 3.22 yr⁻¹ on untriggered extragalactic magnetar giant flares within 25 Mpc."
claim_type: "new untriggered gamma-ray burst catalog and magnetar giant-flare rate limit"
status: candidate
kind: gamma-ray-bursts
uat:
  - Gamma-ray bursts
  - Magnetars
  - High energy astrophysics
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/fermi-gbm-seven-untriggered-cosmic-grbs/figure.webp
  figure_caption: "Left: duration vs. hardness ratio of the 7 newly identified untriggered GRBs. Right: calibrated 3-year all-sky rates."
  crosshair: false
coords: null
identifiers:
  - "Fermi-GBM UGRB-01 (2026-09-19)"
  - "Fermi-GBM UGRB-02 (2026-03-14)"
  - "Fermi-GBM UGRB-03 (2026-07-24)"
  - "Fermi-GBM UGRB-04 (2026-07-04)"
  - "Fermi-GBM UGRB-05 (2024-08-09)"
  - "Fermi-GBM UGRB-06 (2025-11-28)"
  - "Fermi-GBM UGRB-07 (2025-12-17)"
summary_rows:
  - label: new GRBs
    value: "7 (5 high-confidence, 2 candidates)"
    dim: "2 classical 0.38 s short bursts, 2 borderline 3.07 s, 3 longer bursts (4.1–60 s)"
  - label: archive searched
    value: "1.3856 trillion photons (1,096 days)"
    dim: "367,984 hourly TTE files; 560.87 clean live days; 0.93 calibrated all-sky-yr"
  - label: blind recoveries
    value: "8 triggers (7 reported bursts)"
    dim: "includes GRB 240324A and both peaks of GRB 240619C; 45/53 known sGRBs pass gate"
  - label: O4b GW check
    value: "UGRB-05 in L1+V1 live time (null)"
    dim: "12 s coherent check null; L1 BNS SenseMon range 166.4 Mpc (376.8 Mpc face-on)"
  - label: magnetar giant flares
    value: "0 within 25 Mpc (< 3.22 yr⁻¹, 95% CL)"
    dim: "checked against 280 star-forming galaxies, 32 McGill magnetars, 83 CHIME repeaters"
  - label: novelty check
    value: "0 matches in 46,475 GCN Circulars"
    dim: "positive control GRB 240825A matched 54 circulars; also absent from fermigbrst, Swift, IPN"
viewer_data:
  export_pill: "7 untriggered Fermi-GBM hard cosmic GRBs · 2023 to 2026"
  plot:
    mode: scatter
    title: "Pulse duration versus spectral hardness ratio"
    x_label: "Measured active pulse duration (s)"
    y_label: "Hardness ratio (50–885 keV / 8–50 keV)"
    legend_pos: top-right
    series:
    - label: "High-confidence untriggered GRBs (5)"
      color: "#257de0"
      style: points
      points:
      - [60.0, 1.46]
      - [10.50, 1.72]
      - [3.07, 0.92]
      - [0.38, 1.54]
      - [4.10, 2.09]
    - label: "Candidate untriggered GRBs (2)"
      color: "#f47230"
      style: points
      points:
      - [3.07, 2.08]
      - [0.38, 2.40]
reproduce:
  command: "python3 findings/code/fermi-gbm-seven-untriggered-cosmic-grbs/verify_finding.py"
  files:
    - path: findings/code/fermi-gbm-seven-untriggered-cosmic-grbs/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against the released CSVs (standard library only)"
    - path: findings/code/fermi-gbm-seven-untriggered-cosmic-grbs/fermi_gbm_untriggered_grbs.csv
      label: "All 7 newly identified untriggered cosmic GRBs with UTC/MET times, localizations, LLR, durations, and hardness ratios"
    - path: findings/code/fermi-gbm-seven-untriggered-cosmic-grbs/fermi_gbm_3yr_rates_and_limits.csv
      label: "Calibrated 3-year all-sky untriggered GRB rates and d <= 25 Mpc magnetar giant-flare upper limit"
  repo: null
  data_inputs: "Full note and tables: https://doi.org/10.5281/zenodo.25773390. Derived from public NASA HEASARC Fermi-GBM TTE files. The script checks the released tables; it does not re-process raw photon streams."
credit:
  observed_by: "NASA Fermi-GBM"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Fermi Gamma-ray Burst Monitor (GBM)"
  release: "HEASARC public TTE archive (2023-12-24 to 2026-12-23)"
  usage_rules: "Public data. Please credit NASA Fermi-GBM and HEASARC."
known_check:
  date: "2026-12-26"
  sources:
    - "Fermi-GBM burst (fermigbrst), trigger (fermigtrig), and Subthreshold Targeted Search catalogs"
    - "Swift-BAT, IPN, INTEGRAL, MAXI, and arXiv"
    - "All 46,475 live NASA GCN Circulars (positive control GRB 240825A matched 54 circulars)"
    - "Skydex existing findings"
  result: "None of the 7 bursts appears in fermigbrst, Swift-BAT, IPN, fermi_subthresh, or 46,475 GCN Circulars. UGRB-01 was preceded 193 s earlier by an unclassified onboard GBM trigger (UNCERT) with no catalogued GRB."
reported_to: "Zenodo (doi:10.5281/zenodo.25773390). Not peer reviewed."
---

## Plain-language summary

Fermi-GBM sometimes misses genuine cosmic gamma-ray bursts when its onboard trigger is locked out after a solar flare or when a brief burst falls just below its two-detector threshold. Searching 1.39 trillion archived photons across three full years uncovers 7 uncatalogued hard cosmic bursts, including two 0.38-second short bursts.

## Methods

We ran a frozen 14-detector spacecraft-frame directional Poisson maximum-likelihood search across 1,096 consecutive days (2023-12-24 to 2026-12-23) on five timescales (16 ms to 2.048 s), paired with inline Earth-occulted and 10x detector-permuted physical nulls. Pre-unblinding gates verified 90.6% veto pass on 53 real short GRBs, 100% rejection of 25 catalogued TGFs, 91.0% recovery of 200 sub-threshold injections (95.0% on 64-ms magnetar spikes), and pure Poisson null behavior (α = 0.5019).

## Results

| Event ID | Class | UTC Time | RA (deg) | Dec (deg) | r68 (deg) | LLR (SNR) | Dur. (s) | HR | χ²/dof |
|---|---|---|---:|---:|---:|---|---:|---:|---:|
| UGRB-01 | high_confidence | 2026-09-19 23:52:24.704 | 17.61 | -12.71 | 10.13 | 96.03 (13.9σ) | 60.0 | 1.46 | 1.16 |
| UGRB-02 | high_confidence | 2026-03-14 10:33:02.976 | 273.68 | 8.01 | 14.32 | 55.11 (10.5σ) | 10.50 | 1.72 | 0.75 |
| UGRB-03 | high_confidence | 2026-07-24 23:31:20.576 | 78.92 | 12.56 | 18.95 | 38.12 (8.7σ) | 3.07 | 0.92 | 0.96 |
| UGRB-04 | candidate | 2026-07-04 06:04:13.440 | 351.01 | 4.56 | 17.05 | 30.52 (7.8σ) | 3.07 | 2.08 | 1.48 |
| UGRB-05 | high_confidence | 2024-08-09 07:32:51.712 | 217.54 | 36.52 | 15.47 | 61.91 (11.1σ) | 0.38 | 1.54 | 1.42 |
| UGRB-06 | high_confidence | 2025-11-28 01:51:44.256 | 189.39 | -27.53 | 14.91 | 43.56 (9.3σ) | 4.10 | 2.09 | 1.50 |
| UGRB-07 | candidate | 2025-12-17 10:01:19.872 | 276.61 | 16.41 | 16.54 | 30.12 (7.8σ) | 0.38 | 2.40 | 2.17 |

Two bursts (UGRB-05 and UGRB-07) are 0.38 s classical short hard GRBs. UGRB-05 fell during LIGO–Virgo O4b `L1+V1` coincident live time; a 12 s coherent gravitational-wave check returned a clean null (L1 BNS range 166.4 Mpc). Across 0.93 calibrated all-sky-years, the newly identified untriggered hard GRB rate is 7.6 (+4.1/−2.8) yr⁻¹ (14.0 yr⁻¹ including 6 blind recoveries), and the 95% CL limit on untriggered `d <= 25 Mpc` magnetar giant flares is < 3.22 yr⁻¹.

## Discussion

- **Localization radii:** GBM 68% statistical circles span 10–19 deg (plus ~4 deg systematic error), so host galaxies cannot be uniquely identified.
- **Unclassified precursor trigger:** UGRB-01 occurred 193 s after an unclassified `UNCERT` onboard trigger; all other six bursts are completely unassociated with any catalogued trigger.
- **Sub-threshold archives:** Konus-Wind, INTEGRAL/SPI-ACS, and Swift-BAT GUANO sub-threshold lists should be re-checked prior to journal submission.

AI tools assisted with the code, analysis, and writing. The full note and tables are at [doi:10.5281/zenodo.25773390](https://doi.org/10.5281/zenodo.25773390).
