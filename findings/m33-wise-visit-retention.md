---
id: m33-wise-visit-retention
name: "W2 catalog retention at high and low W1 brightness toward M33"
short_description: "WISE kept more visits when known variables looked brighter in a second band."
claim: "In 73 matched pairs lacking a W1 reference toward M33, the high-minus-low difference in strict W2 retention by observed W1 rank was 29.8 percentage points larger for published variables than for unflagged controls (95% sky-cell interval +22.6 to +37.8). The contrast arose mainly at high rank. Only aggregate arithmetic is reproducible from the attachments."
claim_type: archival audit
kind: archival-audit
moving: false
uat:
  - Time domain astronomy
  - Stellar photometry
  - Variable stars
discoverer: "Will Strinz (@wstrinz)"
discovered_date: "2026-12-27"
summary_rows:
  - label: "Matched sample"
    value: "73 pairs"
    dim: "No qualifying W1 reference"
  - label: "High W1 rank"
    value: "47.6% vs 16.8%"
    dim: "139 vs 49 of 292"
  - label: "Low W1 rank"
    value: "17.5% vs 16.4%"
    dim: "51 vs 48 of 292"
  - label: "Paired contrast"
    value: "+29.8 points"
    dim: "87/292"
reproduce:
  command: "python3 findings/code/m33-wise-visit-retention/audit.py"
  files:
    - path: findings/code/m33-wise-visit-retention/w1-rank.csv
      label: The numbers in the chart
    - path: findings/code/m33-wise-visit-retention/audit.py
      label: "Check the aggregate arithmetic with Python 3.11+"
    - path: findings/code/m33-wise-visit-retention/retention.csv
      label: "Two rank groups and four retained-visit totals"
    - path: findings/code/m33-wise-visit-retention/reported.json
      label: "Reported interval and sensitivity endpoints, supplied as inputs"
    - path: findings/code/m33-wise-visit-retention/plot.py
      label: "Rebuild the archived figure from the totals and reported endpoints"
    - path: findings/code/m33-wise-visit-retention/README.md
      label: "Public archive routes, measurement recipe and limits of verification"
  repo: "https://github.com/wstrinz/m33-wise-visit-retention/tree/v1.0.0"
  data_inputs: "The group totals and reported endpoints are archived at https://doi.org/10.5281/zenodo.25803388 (v1.0.0). The observations come from McQuinn et al. (10.1086/519068), unTimely (10.26131/IRSA580) and time-resolved unWISE (10.3847/1538-3881/aacbcd)."
credit:
  observed_by: "Spitzer IRAC GTO program 5 (PI R. D. Gehrz) and the NASA WISE and NEOWISE survey teams"
  measured_by: "McQuinn et al. supplied the Spitzer flags. Meisner et al. supplied the time-resolved coadds and unTimely catalog. Will Strinz led the secondary analysis with OpenAI Codex assistance in code, analysis checks, plotting and drafting."
  found_by: "Will Strinz (@wstrinz)"
data:
  survey: "Spitzer/IRAC and WISE/NEOWISE toward M33"
  release: "McQuinn et al. (2007) via CDS/VizieR, unTimely archived at NASA/IPAC IRSA (IRSA580) and time-resolved unWISE via WiseView, epochs 0–16"
  usage_rules: "Only original analysis code, text, group statistics and chart data are included. Survey files and source catalogs remain with their providers."
known_check:
  date: "2026-12-30"
  sources:
    - "https://doi.org/10.1086/519068"
    - "https://doi.org/10.3847/1538-3881/aca2ab"
    - "https://skydex.org/gaia-dr4-multisurvey-audit"
  result: "Retrospective catalog-selection diagnostic on previously published positions. Boutin tested same-transit Gaia screening. This comparison ranks WISE dates across bands. No object discovery or priority claim."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/m33-wise-visit-retention/w1-rank.csv", "x": "rank_group", "y": ["variable_retained", "unflagged_retained"]}
    mode: "scatter"
    x_label: "W1 rank group (1 low, 2 high)"
    y_label: "W2 visits retained out of 292"
    series:
      - label: "Published variables"
        style: points
        points:
          [[1, 51], [2, 139]]
      - label: "Unflagged controls"
        style: points
        points:
          [[1, 48], [2, 49]]
---

## Plain-language summary

A telescope can photograph a star many times and still leave gaps in its catalog record. Toward the Triangulum Galaxy, known variables were more likely than comparison sources to keep a WISE catalog measurement on dates when they looked bright in a second infrared band.

## Introduction

Do those gaps depend on measured brightness? We started with [Spitzer observations by McQuinn et al.](https://doi.org/10.1086/519068) so we could identify variables independently of the WISE search.

## Methods

Of 408 red Spitzer variables and 302 red entries without a variability flag, 266 and 206 lacked a unique W1 reference within 1.5 arcsec. Within those groups we matched 73 pairs without replacement on Spitzer brightness, color, crowding and projected radius. For each position and scan direction we ranked dates with both images usable by W1 flux, then checked the two highest and two lowest against strict [unTimely](https://doi.org/10.3847/1538-3881/aca2ab) W2 position, signal and quality cuts.

## Results

Of 292 visits per group per rank, variables and controls retained 139 and 49 at high rank, versus 51 and 48 at low rank. The difference between these gaps is (90 − 3)/292, or +29.8 percentage points (95% interval +22.6 to +37.8 from 6,000 resamples of 38 sky cells). On the observed graph of eligible pairs, the contrast ranged from +5.5 to +58.9 points across all maximum-size matches and from +24.0 to +35.6 within 1% of minimum matching cost.

## Discussion

The high-rank gap drives the result, while shared pointing, blends and correlated errors limit its interpretation. Unflagged sources can vary, and W1 rank cannot establish physical phase or explain a missing reference. Across alternative matches, allowing missing measurements to vary while preserving observed bands permits zero contrast, and discarding the measured partner on incomplete dates can reverse the sign.

The attachments reproduce the rates and contrast. [Zenodo v1.0.0](https://doi.org/10.5281/zenodo.25803388) includes the original figure. The spatial interval and assignment ranges are reported results. Checking them independently requires the cell assignments and matching inputs described in the methods guide.
