---
id: ham-radio-flare-blackouts-2026
name: "Solar-Flare Shortwave Radio Blackout Thresholds from WSPR and Reverse Beacon Network (2008-2026)"
short_description: "Flare-by-flare census of 3,599 GOES solar flares in WSPR/RBN: per-band F50 blackout thresholds (C6 to X1.9)"
claim: "A pre-registered flare-by-flare census of 5,270 GOES X-ray events (3,599 measurable on dayside paths, 2008-2026) across the WSPR amateur-radio beacon archive and Reverse Beacon Network measures empirical F50 blackout thresholds (X-ray peak flux wiping out >= 50% of expected dayside reports in half of flares) of 6.3e-6 W/m^2 (~C6) on 80 m, 3.9e-5 (M4) on 40 m, 9.0e-5 (M9) on 20 m, and 1.9e-4 (X1.9) on 10 m. Thresholds scale more slowly with frequency than NOAA's D-RAP rule implies, nightside controls show no change, quiet-time and C-class false-alarm rates on 20 m both equal 1.3%, and RBN agrees with WSPR (rho = 0.73 across 79 X-class flares). Eight of nine pre-registered predictions pass."
claim_type: archival survey
kind: solar-space-weather-census
uat:
  - "Solar flares"
  - "Space weather"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
identifiers:
  - "doi:10.5281/zenodo.25127488"
  - "doi:10.5281/zenodo.25127487"
summary_rows:
  - label: census size
    value: "5,270 events · 3,599 measurable dayside flares"
    dim: "Primary GOES XRS M/X flares + sampled C/B/quiet controls, 2008-2026, from ~13B WSPR reports"
  - label: F50 thresholds (80 / 40 / 20 / 10 m)
    value: "C6 · M4 · M9 · X1.9"
    dim: "6.3e-6, 3.9e-5, 9.0e-5, 1.9e-4 W/m^2; slower frequency scaling than NOAA D-RAP"
  - label: controls & cross-check
    value: "Nightside D = +0.02 (20m) · RBN rho = 0.73 (79 X-flares)"
    dim: "20 m false-alarm rate 1.3% in both random quiet times and C-class flares"
  - label: recovery & predictions
    value: "Median 42 min (20 m) · 8 / 9 pre-registered pass"
    dim: "Recovery tracks flare decay duration, not peak X-ray brightness (the 1 failed prediction)"
reproduce:
  command: "python src/analyze.py"
  files: []
  repo: "https://github.com/rpinho/ham-radio-flare-blackouts"
  data_inputs: "WSPRnet / wspr.live aggregates (360 MB on Zenodo, no callsigns), Reverse Beacon Network, NOAA/NCEI GOES XRS flare summaries"
credit:
  observed_by: "WSPRnet and Reverse Beacon Network amateur-radio operators; NOAA/NCEI GOES XRS"
  measured_by: "Ricardo Pinho (@rpinho), with Claude AI agents and blind clean-room AI refereeing (ACCEPT_WITH_EDITS)"
  found_by: "Builds on HamSCI single-flare studies (Frissell et al. 2014, 2019; Squibb 2015); full 2008-2026 census by Ricardo Pinho (@rpinho)"
data:
  survey: "WSPR, Reverse Beacon Network, GOES XRS"
  release: "2008-2026 public archives"
  usage_rules: "CC-BY-4.0 (aggregates only; no callsigns)"
known_check:
  date: "2026-12-12"
  sources:
    - "Frissell et al. (2014, 2019, HamSCI); Squibb (2015, RBN poster)"
    - "Skydex findings index"
  result: "First multi-solar-cycle flare-by-flare quantitative census of HF blackout thresholds, false-alarm rates, and recovery times across both WSPR and RBN."
reported_to: "Zenodo, DOI 10.5281/zenodo.25127488"
---

## Evidence
- Analysis definitions and 9 predictions were frozen in `FREEZE.txt` (commit `ca11318`) prior to running census queries; 8 of 9 passed.
- A blind clean-room AI referee independently re-measured 7 events directly on the live `wspr.live` database and reproduced the reported metrics (verdict `ACCEPT_WITH_EDITS`, edits applied).

## Measured
- **Per-band F50 thresholds:** 80 m: 6.3e-6 W/m^2 (~C6); 40 m: 3.9e-5 (M4); 20 m: 9.0e-5 (M9); 10 m: 1.9e-4 (X1.9). Exploratory power-law scaling goes as f^1.55 (with 80 m) or f^1.11 (without 80 m), flatter than NOAA's D-RAP rule.
- **Solar zenith angle (M5+, 20 m):** High-Sun paths (< 45 deg zenith) lose a median 60% of reports vs 31% for low-Sun paths (60-75 deg).
- **Controls & cross-network agreement:** Nightside paths show no drop during X-class flares (median D = +0.02 on 20 m, -0.02 on 40 m). Random quiet times yield 1.3% false alarms on 20 m (0.2% on 40 m, ~7% on 15 m/10 m), matching C-class flares (1.3%). RBN agrees with WSPR at Spearman rho = 0.73 across 79 X-class flares.
- **Recovery:** Median 20 m recovery is 42 minutes and lengthens with slower flare decay, but not with higher peak flux (the sole failed prediction).

## Limitations
- Measures lost beacon reports rather than physical D-region absorption in dB; geomagnetic storms were not tested as a confound, and ~2% of M+ flares fell in primary GOES data gaps.
- Only aggregate counts (zero callsigns) are published. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/ham-radio-flare-blackouts` and run `src/analyze.py` on `results/metrics_wspr.csv.gz` (full 360 MB server aggregates on Zenodo `10.5281/zenodo.25127488`, concept `10.5281/zenodo.25127487`).
