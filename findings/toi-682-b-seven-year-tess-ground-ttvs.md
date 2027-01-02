---
id: toi-682-b-seven-year-tess-ground-ttvs
name: TOI-682 b (TOI-682.01 / HD 97260 / TIC 429304876)
short_description: Seven-year NASA TESS (S9-S100) and ExoFOP ground transit timing anomaly (P_TTV = 838.61 d vs 641.89 d alias)
claim: "Confirmed 7-year transit timing variation (TTV) on the confirmed mini-Neptune TOI-682.01 (HD 97260, TIC 429304876, P_orb = 6.83928369 d) across 20 full-coverage NASA TESS 2-min SPOC transits (Sectors 9, 36, 63, 90, 100; 2019-2026) corroborated on a unified BJD_TDB clock by public ExoFOP ground light curves (NGTSx4 2020-02-28, LCO-CTIO-1m0 2020-02-29, LCO-CTIO-1m0 2022-04-05, and simultaneous S63 clock check LCO-CTIO-1m0 2023-03-13 agreeing within -1.55 min / -0.29 sigma). TESS PDCSAP fails a linear ephemeris at chi2_lin = 520.69 (dof = 18, chi2_red = 28.93, p = 4.6e-99) versus a calibrated 13-shift real-OOT zero-TTV null median chi2_red = 0.78 (SAP chi2_lin = 462.77, chi2_red = 25.71, PDCSAP vs SAP r = 0.9857), with a +38.82 min jump between S90 (-21.93 min) and S100 (+16.89 min) not covered by Naponiello et al. (2026, arXiv:2511.16504, N_tr = 16 through S90, TTVs = No). Adding the independent E=53 (-33.03 +/- 7.05 min) and E=165 (-18.50 +/- 5.89 min) ground epochs decisively kills the TESS-only 1497 d alias (Delta chi2 = +78.98) and favors P_TTV = 838.61 d (A = 21.59 min, chi2 = 13.82), while 641.89 d survives as a secondary alias at Delta chi2 = +8.54. Explicit limits: 16.05 d chopping is rejected as overfitting (Delta BIC = +3.15, look-elsewhere p = 0.778), the TTV period remains bounded across 838.61 d vs 641.89 d until the Oct 2027 18.6-min divergence window (E=459 on 2027-10-07, E=461 on 2027-10-20), and companion mass/resonance are not uniquely pinned without joint RV+TTV modeling."
claim_type: measurement
status: candidate
kind: exoplanet-ttv
moving: false
known_host: true
uat:
- Transit timing variation method
- Exoplanet dynamics
- Exoplanet systems
- Mini Neptunes
discoverer: "Project Aletheia (@0100001001101111)"
discovered_date: '2026-12-30'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/toi-682-b-seven-year-tess-ground-ttvs/figure.webp
  figure_caption: Seven-year NASA TESS (20 transits, S9-S100) and ExoFOP ground O-C curve showing 838.61 d vs 641.89 d surviving aliases, killed 1497 d alias (Delta chi2 = +78.98), binned ground transits, and calibrated real-OOT null.
coords:
  ra_deg: 167.88585476
  dec_deg: -22.07255058
  epoch_mjd: 58546.300052
identifiers:
- TOI-682.01
- TIC 429304876
- HD 97260
- Gaia DR3 3538925100535948416
summary_rows:
- label: Linear ephemeris failure (TESS PDCSAP / SAP)
  value: chi2_red = 28.93 (p = 4.6e-99)
  dim: 20 transits (S9, S36, S63, S90, S100); PDCSAP chi2_lin = 520.69, SAP chi2_lin = 462.77 (r = 0.9857); OOT null median chi2_red = 0.78
- label: S90 -> S100 timing swing
  value: +38.82 min (-21.93 to +16.89 min)
  dim: Pre-2025 S9+S36+S63 linear (chi2_red = 1.24); S100 arrives +34.67 +/- 1.71 min late vs pre-2025 ephemeris
- label: ExoFOP ground corroboration (BJD_TDB)
  value: E=53 -33.03 +/- 7.05 m; E=165 -18.50 +/- 5.89 m
  dim: NGTSx4 2020-02-28 (-28.82 +/- 10.06 m), LCO 2020-02-29 (-37.08 +/- 9.87 m), LCO 2022-04-05 (-18.50 +/- 5.89 m); simultaneous 2023-03-13 S63 clock check -1.55 m (-0.29 sigma)
- label: Joint TESS + Ground period bounds
  value: 838.61 d preferred (A = 21.59 m, chi2 = 13.82)
  dim: 1497 d TESS-only alias KILLED (Delta chi2 = +78.98); 641.89 d survives as runner-up alias (Delta chi2 = +8.54)
- label: Blend, chopping & 2027 test
  value: Oct 2027 E=459, 461 (Delta = 18.6 min)
  dim: Odd/even depth -0.64 sigma; centroid < 0.7 sigma; 16.05 d chopping rejected (Delta BIC = +3.15, p = 0.778); 2027-10-07 & 2027-10-20 break 838.61 vs 641.89 d
viewer_data:
  plot:
    mode: timeseries
    title: 'TOI-682 b (TIC 429304876): 7-Year TESS + Ground TTV Curve (P_TTV = 838.61 d vs 641.89 d)'
    x_label: Time (BTJD = BJD_TDB - 2457000, days)
    y_label: Timing Residual O - C (min)
    series:
    - label: Best TESS + Ground sinusoid (P = 838.61 d, A = 21.59 min)
      color: '#4df0c8'
      style: line
      points:
      - - 1477.91
        - 1.98
      - - 1512.75
        - 4.68
      - - 1547.6
        - 6.0
      - - 1582.44
        - 5.86
      - - 1617.28
        - 4.28
      - - 1652.13
        - 1.38
      - - 1686.97
        - -2.64
      - - 1721.82
        - -7.48
      - - 1756.66
        - -12.83
      - - 1791.51
        - -18.29
      - - 1826.35
        - -23.5
      - - 1861.2
        - -28.08
      - - 1896.04
        - -31.72
      - - 1930.88
        - -34.16
      - - 1965.73
        - -35.23
      - - 2000.57
        - -34.84
      - - 2035.42
        - -33.01
      - - 2070.26
        - -29.85
      - - 2105.11
        - -25.57
      - - 2139.95
        - -20.44
      - - 2174.79
        - -14.81
      - - 2209.64
        - -9.05
      - - 2244.48
        - -3.53
      - - 2279.33
        - 1.38
      - - 2314.17
        - 5.36
      - - 2349.02
        - 8.15
      - - 2383.86
        - 9.56
      - - 2418.7
        - 9.52
      - - 2453.55
        - 8.03
      - - 2488.39
        - 5.22
      - - 2523.24
        - 1.27
      - - 2558.08
        - -3.53
      - - 2592.93
        - -8.85
      - - 2627.77
        - -14.32
      - - 2662.62
        - -19.56
      - - 2697.46
        - -24.19
      - - 2732.3
        - -27.91
      - - 2767.15
        - -30.44
      - - 2801.99
        - -31.6
      - - 2836.84
        - -31.31
      - - 2871.68
        - -29.57
      - - 2906.53
        - -26.5
      - - 2941.37
        - -22.28
      - - 2976.21
        - -17.2
      - - 3011.06
        - -11.6
      - - 3045.9
        - -5.83
      - - 3080.75
        - -0.28
      - - 3115.59
        - 4.68
      - - 3150.44
        - 8.73
      - - 3185.28
        - 11.6
      - - 3220.12
        - 13.11
      - - 3254.97
        - 13.17
      - - 3289.81
        - 11.78
      - - 3324.66
        - 9.05
      - - 3359.5
        - 5.17
      - - 3394.35
        - 0.41
      - - 3429.19
        - -4.88
      - - 3464.04
        - -10.35
      - - 3498.88
        - -15.62
      - - 3533.72
        - -20.3
      - - 3568.57
        - -24.09
      - - 3603.41
        - -26.7
      - - 3638.26
        - -27.96
      - - 3673.1
        - -27.77
      - - 3707.95
        - -26.13
      - - 3742.79
        - -23.14
      - - 3777.63
        - -18.99
      - - 3812.48
        - -13.96
      - - 3847.32
        - -8.38
      - - 3882.17
        - -2.61
      - - 3917.01
        - 2.96
      - - 3951.86
        - 7.98
      - - 3986.7
        - 12.09
      - - 4021.54
        - 15.05
      - - 4056.39
        - 16.66
      - - 4091.23
        - 16.82
      - - 4126.08
        - 15.52
      - - 4160.92
        - 12.87
      - - 4195.77
        - 9.06
      - - 4230.61
        - 4.36
      - - 4265.46
        - -0.91
      - - 4300.3
        - -6.38
      - - 4335.14
        - -11.67
      - - 4369.99
        - -16.41
      - - 4404.83
        - -20.26
      - - 4439.68
        - -22.97
      - - 4474.52
        - -24.32
      - - 4509.37
        - -24.23
      - - 4544.21
        - -22.68
      - - 4579.05
        - -19.78
      - - 4613.9
        - -15.7
      - - 4648.74
        - -10.72
      - - 4683.59
        - -5.16
      - - 4718.43
        - 0.61
      - - 4753.28
        - 6.2
      - - 4788.12
        - 11.27
    - label: TESS PDCSAP (20 transits, S9-S100)
      color: '#38bdf8'
      style: scatter
      points:
      - - 1546.3
        - 6.75
      - - 1553.14
        - 7.56
      - - 1559.98
        - 5.89
      - - 1566.82
        - 5.06
      - - 2284.94
        - 0.07
      - - 2291.78
        - 0.36
      - - 2298.63
        - 8.41
      - - 2305.46
        - 0.98
      - - 3016.74
        - -8.21
      - - 3023.58
        - -6.97
      - - 3030.42
        - -10.58
      - - 3037.26
        - -6.84
      - - 3748.53
        - -25.15
      - - 3755.38
        - -18.58
      - - 3762.21
        - -22.15
      - - 3769.05
        - -20.55
      - - 4076.85
        - 19.81
      - - 4083.68
        - 14.11
      - - 4090.52
        - 16.19
      - - 4097.37
        - 18.14
    - label: ExoFOP Ground (NGTSx4 & LCO-CTIO-1m0)
      color: '#f43f5e'
      style: scatter
      points:
      - - 1908.76
        - -28.82
      - - 1908.76
        - -37.08
      - - 2674.77
        - -18.5
      - - 3016.74
        - -9.76
reproduce:
  command: python3 findings/code/toi-682-b-seven-year-tess-ground-ttvs/reproduce_metrics.py
  files:
  - path: findings/code/toi-682-b-seven-year-tess-ground-ttvs/reproduce_metrics.py
    label: Reproduces linear ephemeris chi2, joint 838.61 d vs 641.89 d vs 1497 d fits from archived timing tables
  - path: findings/code/toi-682-b-seven-year-tess-ground-ttvs/toi682_tess_timings.csv
    label: All 20 TESS SPOC PDCSAP and SAP transit mid-times (S9, S36, S63, S90, S100) with prayer-bead calibrated errors
  - path: findings/code/toi-682-b-seven-year-tess-ground-ttvs/toi682_ground_timings.csv
    label: All 7 audited ExoFOP ground transit fits on the unified BJD_TDB clock (including rejected and low-SNR runs)
  data_inputs: Public NASA TESS SPOC 2-minute light curves (TIC 429304876, Sectors 9, 36, 63, 90, 100) from MAST and 7 public ExoFOP-TESS ground light-curve datasets (NGTS, LCO-CTIO-1m0, PEST).
known_check:
  date: '2026-12-30'
  sources:
  - Naponiello et al. (2026, arXiv:2511.16504, N_tr = 16 through S90, TTVs = No, Delta BIC = 6.2)
  - Quinn et al. (2021, 2021tsc2.confE.162Q, unrefereed TSC2 RV poster, zero published TTVs)
  - NASA Exoplanet Archive pscomppars & ExoFOP-TESS (TOI-682.01, ttv_flag = False)
  - MAST CAOM post-S100 sector check (0 sectors after S100)
credit:
  observed_by: NASA TESS (SPOC), NGTS, LCOGT (LCO-CTIO-1m0), PEST
  measured_by: DISCO-EXO-05C V2 pipeline + Claude Opus blind audit (claude-opus-5-5)
  found_by: "Project Aletheia (@0100001001101111)"
---

## Summary

Re-analyzing all `20` full-coverage NASA TESS 2-minute SPOC transits of **TOI-682 b** (`TOI-682.01`, `TIC 429304876`, `HD 97260`, `Gaia DR3 3538925100535948416`, `Tmag = 9.2231`, `RUWE = 1.007`, `TIC contamination = 0.000714`) across Sectors `9, 36, 63, 90, 100` (`2019-2026`) reveals a highly significant, ground-corroborated transit timing variation (`TTV`) signal driven primarily by a **`+38.82 min` swing** between Sector 90 (`-21.93 +/- 1.41 min`) and Sector 100 (`+16.89 +/- 1.18 min`).

## Key Verified Results

1. **Independent TESS Confirmation (`PDCSAP` + `SAP` + Real-OOT Null):**
   - `PDCSAP` linear ephemeris (`T0 = 2458546.300052 BJD_TDB`, `P = 6.83928369 +/- 0.00000316 d`): `chi2_lin = 520.69` (`dof = 18`, `chi2_red = 28.93`, `p = 4.6e-99`).
   - `SAP` linear ephemeris: `chi2_lin = 462.77` (`chi2_red = 25.71`), tracking `PDCSAP` at `r = 0.9857`.
   - Calibrated 13-shift real-OOT zero-TTV injection null (`12` valid phases): median `chi2_red = 0.78` (`max = 1.84`) in `PDCSAP` and `1.18` in `SAP`.
   - Blend and geometry controls pass: odd/even depth `-0.64 sigma`, odd/even `T14` `+1.43 sigma`, post-sector-mean odd/even `O - C` `-0.73 sigma`, stacked centroid shift `-0.005 +/- 0.054 mpix` (`0.09 sigma`) column and `-0.032 +/- 0.047 mpix` (`0.69 sigma`) row.
2. **Unified `BJD_TDB` ExoFOP Ground Corroboration (All 7 Datasets Audited):**
   - Simultaneous clock check (`LCO-CTIO-1m0 2023-03-13`, `E=215`, `S63`): `2460016.73927 +/- 0.00325 BJD_TDB` (`O - C = -9.76 +/- 4.68 min`), matching simultaneous `TESS S63 E215` to `-1.55 min` (`-0.29 sigma`).
   - Independent `E=53` (`2020-02-28` / `2020-02-29`): `NGTSx4` (`-28.82 +/- 10.06 min`) + `LCO y'` (`-37.08 +/- 9.87 min`), inverse-variance combined `O - C = -33.03 +/- 7.05 min`.
   - Independent `E=165` (`LCO-CTIO-1m0 2022-04-05`, Collins `zs`, `PARTIAL_EGRESS`, `Delta chi2 = 152.1`): `O - C = -18.50 +/- 5.89 min`.
   - Non-usable runs transparently reported: `LCO 2021-03-18` (`E=109`) rejected for high-airmass `-3 ppt` end-of-night systematic with no post-egress baseline (while simultaneous `TESS S36 E109` is near linear); `NGTS 2019-05-17` (`E=11`) and `PEST 2020-05-14` (`E=64`) are non-constraining partial ingress runs (`sigma > 16 min`).
3. **Period Alias Resolution & Honest Scope:**
   - TESS-only timing cannot distinguish `1497.24 d` (`chi2 = 13.02`) from `829.89 d` (`chi2 = 13.35`, `Delta chi2 = +0.33`). Adding `E=53` and `E=165` decisively kills `1497 d` (`Delta chi2 = +78.98`), yielding **`P_TTV = 838.61 d`** (`A = 21.59 min`, `chi2 = 13.82`, `chi2_red = 0.77`) while **`641.89 d`** (`A = 21.3 min`) survives at `Delta chi2 = +8.54` (`< 9`).
   - The `16.05 d` chopping claim is formally dropped as overfitting (`Delta BIC = +3.15`, `Delta AICc = +8.97`, look-elsewhere `p = 0.778`).
   - `Quinn et al. (2021, 2021tsc2.confE.162Q)` reported an unrefereed `P_c = 16.1 d`, `m_c sin i = 9.6 M_E` RV companion; illustrative coplanar 3-body `REBOUND` fits (`7:3` at `59.29 M_E`, `MEGNO = 2.0017`; `5:2` at `3.61 M_E`, `MEGNO = 1.9997`) show companion mass and resonance are not uniquely determined without joint RV+TTV fitting.
4. **Falsifiable 2027 Observing Windows (`838.61 d` vs `641.89 d`):**
   - `E = 459` (`2027-10-07 00:43:52 UTC` linear): `838.61 d` predicts `2461685.52790 BJD_TDB` (`-4.8 min`) vs `641.89 d` at `2461685.54079 BJD_TDB` (`+13.7 min`, separation `18.6 min`).
   - `E = 461` (`2027-10-20 17:01:00 UTC` linear): `838.61 d` predicts `2461699.20804 BJD_TDB` (`-2.6 min`) vs `641.89 d` at `2461699.22095 BJD_TDB` (`+16.0 min`, separation `18.6 min`).

## Reproducibility

Run `python3 findings/code/toi-682-b-seven-year-tess-ground-ttvs/reproduce_metrics.py` to reproduce the TESS linear `chi2`, joint TESS+Ground `838.61 d` vs `641.89 d` vs `1497 d` fits directly from the CSV timing tables.
