---
id: jwst-free-time-eclipses-toi849b-toi1075b
name: "Thermal eclipses of TOI-849 b and TOI-1075 b recovered from public JWST observations with free eclipse timing"
short_description: "JWST dayside eclipses of TOI-849 b and TOI-1075 b shifted by ephemeris drift, with no new eccentric orbit in 55 planets"
subtitle: "TOI-849 b: 286 ± 20 ppm (2275 ± 101 K) · TOI-1075 b: 224 ± 40 ppm (1581 ± 170 K) · both circular under refitted TESS transits"
claim: "A free-time search across 77 public JWST secondary-eclipse series (55 planets, 100 usable visits) recovers two unpublished dayside thermal eclipses shifted by ephemeris drift: TOI-849 b at 286 +/- 20 ppm (2.9-5.2 um, 3 NIRSpec G395M visits, 2275 +/- 101 K, -9.0 +/- 0.6 min) and TOI-1075 b at 224 +/- 40 ppm (5-12 um, 1 MIRI LRS visit, 1581 +/- 170 K, +18.9 +/- 1.9 min). Separate refits of 164 and 266 TESS transits place both eclipses within 1 sigma of circular orbits, and no new eccentric orbit is detected across the 55-planet sample."
claim_type: discovery
status: reported
kind: exoplanet-atmosphere
batch_count: 2
uat:
  - Exoplanet atmospheres
  - Hot Neptunes
  - Super Earths
  - Elliptical orbits
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-29"
viewer: figure
images:
  figure: findings/assets/jwst-free-time-eclipses-toi849b-toi1075b/figure.webp
  figure_caption: "JWST eclipse light curves and free-time depth scans for TOI-849 b (top) and TOI-1075 b (bottom), with TESS circular-orbit times"
  crosshair: false
coords: null
identifiers:
  - "TOI-849 b"
  - "TIC 33595516"
  - "TOI-1075 b"
  - "TIC 351601843"
summary_rows:
  - label: "TOI-849 b (2.9–5.2 µm)"
    value: "286 ± 20 ppm (2275 ± 101 K)"
    dim: "3 NIRSpec G395M visits (GO 5967); raw 2D check gives 277 ± 21 ppm; measured −9.0 ± 0.6 min vs TESS circular −9.7 ± 0.7 min"
  - label: "TOI-1075 b (5–12 µm)"
    value: "224 ± 40 ppm (1581 ± 170 K)"
    dim: "1 MIRI LRS visit (GO 4818); narrow/wide apertures give 220 ± 36 and 214 ± 41 ppm; +18.9 ± 1.9 min vs TESS circular +18.7 ± 0.3 min"
  - label: "New eccentric orbits"
    value: "0 of 55 planets"
    dim: "77 planet-band series searched within ±90 min; GJ 3929 b (3 visits) sits −12.6 ± 6.4 min from circular, not −54 min"
  - label: "Rocky-planet limits"
    value: "0 rule out bare rock"
    dim: "47 search-sample planet-band series; leaving eclipse time free relaxes 3-sigma upper limits above a zero-albedo bare rock"
  - label: "Calibration checks"
    value: "42/44 published · 223/237 injected · 4/571 null"
    dim: "4 false alarms (0.70%, 95% CI 0.19–1.78%) across 418 overlapping null windows, all in faint NIRSpec PRISM data"
reproduce:
  command: "python3 findings/code/jwst-free-time-eclipses-toi849b-toi1075b/verify.py"
  files:
    - path: findings/code/jwst-free-time-eclipses-toi849b-toi1075b/verify.py
      label: "Recomputes and verifies every quoted number from the attached tables (standard library only)"
    - path: findings/code/jwst-free-time-eclipses-toi849b-toi1075b/new_eclipses.csv
      label: "TOI-849 b and TOI-1075 b eclipse depths, temperatures, TESS ephemeris refits, and extraction checks"
    - path: findings/code/jwst-free-time-eclipses-toi849b-toi1075b/ecosw_timing_census.csv
      label: "Measured timing offsets and e cos omega for all 63 detected JWST eclipses"
    - path: findings/code/jwst-free-time-eclipses-toi849b-toi1075b/rocky_free_time_limits.csv
      label: "Free-time 3-sigma upper limits and dark bare-rock predictions for rocky planets"
    - path: findings/code/jwst-free-time-eclipses-toi849b-toi1075b/calibration_gates.csv
      label: "Benchmark depth recovery, injection recovery, and null false-alarm counts"
  repo: null
  data_inputs: "Public MAST JWST secondary-eclipse time series (including GO 5967, PI P.-A. Roy; GO 4818, PI M. Weiner Mansfield) and public TESS SPOC light curves"
credit:
  observed_by: "NASA/ESA/CSA JWST (GO 5967, PI P.-A. Roy; GO 4818, PI M. Weiner Mansfield; public archival eclipse programs); NASA TESS"
  prior_work: "Armstrong et al. (2020) for TOI-849 b; Essack et al. (2023) for TOI-1075 b; Xue et al. (2026) for GJ 3929 b"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "JWST (NIRSpec, MIRI, NIRISS, NIRCam) and TESS"
  release: "Public MAST archive as of 2026-12-29"
  usage_rules: "All inputs are public MAST archive products."
known_check:
  date: "2026-12-29"
  sources:
    - "arXiv API (export.arxiv.org) queries for TOI-849, TOI-1075, GO 5967, GO 4818, and Lava Lamps"
    - "OpenAlex API queries for TOI-849, TOI-1075, Pierre-Alexis Roy, and Megan Weiner Mansfield"
    - "Zenodo API and MAST CAOM metadata (GO 5967 public Aug-Sep 2026; GO 4818 public Jun 2026)"
    - "SIMBAD IDIA mirror (simbad.idia.ac.za) and local SkyDex catalog"
  result: "No published paper, preprint, or SkyDex entry was found for JWST eclipses of TOI-849 b or TOI-1075 b. A June 2026 conference abstract (Smith et al.) describes a 10-eclipse trend from GO 4818 without naming targets, so the observing teams may have papers in preparation. NASA Exoplanet Archive TAP timed out during live re-check; orbital baselines used the local 2026-12-29 archive table. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

When a short-period exoplanet passes behind its host star, the tiny drop in infrared light reveals the planet's dayside temperature and orbital timing. Searching 55 planets in public JWST observations with the eclipse time left free, I found no new eccentric orbits, but I recovered two unpublished thermal eclipses—the ultra-dense Neptune TOI-849 b and the super-Earth TOI-1075 b—that had been missed at outdated transit predictions.

**Read this first.**

- **Neither offset is orbital eccentricity.** Refitting 164 and 266 TESS transits moves the circular-orbit predictions directly onto the measured eclipse times, placing both planets within 1σ of circular orbits.
- **This search was not blind.** An earlier pass had already opened these visits, and the noise model was tuned before freezing the final code.
- **Single-visit and priority caveats apply.** TOI-1075 b rests on one MIRI LRS eclipse (though its time matches TESS to 0.2 ± 2.0 min), and the observing teams for GO 5967 and GO 4818 hold these public data and may have papers in preparation.

## Introduction

Fixed-time eclipse fits lose signal when catalog transit ephemerides drift by 10 to 20 minutes or when an orbit is mildly eccentric. Freeing the eclipse midpoint recovers both genuine eccentricities and drifted circular eclipses, while also testing whether rocky-planet dayside upper limits remain below a dark bare rock once timing uncertainty is marginalized.

## Methods

I analyzed 77 planet-band series across 55 planets (100 usable public JWST visits; 69 planets including the calibration set), scanning mid-eclipse offsets across ±90 minutes with a linear ramp, dual exponential ramps, detector covariates, and correlated-noise error inflation. Calibration tests on the frozen code recovered 42 of 44 published eclipse depths within 2σ (missing TOI-431 b and WASP-17 b in NIRISS), 9 of 9 known shifted or eccentric depths (7 of 9 times), and 223 of 237 testable injected eclipses (≥6σ; 248 of 571 overall), with 4 false alarms in 571 null series across 418 overlapping windows (0.70%, 95% CI 0.19–1.78%, all in faint NIRSpec PRISM data).

## Results

No planet in the 55-planet sample yields a reliable new eccentric orbit within ±90 minutes. Two unpublished dayside eclipses are cleanly recovered and confirmed by independent extractions and TESS transit refits:

| Planet | Band (µm) | Visits | Depth (ppm) | T_b (K) | Measured offset (min) | TESS circular (min) | e cos ω |
|---|---|---:|---:|---:|---:|---:|---:|
| TOI-849 b | 2.9–5.2 | 3 | 286 ± 20 | 2275 ± 101 | −9.0 ± 0.6 | −9.7 ± 0.7 | +0.0010 ± 0.0013 |
| TOI-1075 b | 5–12 | 1 | 224 ± 40 | 1581 ± 170 | +18.9 ± 1.9 | +18.7 ± 0.3 | +0.0003 ± 0.0035 |

For TOI-849 b (GO 5967), all three NIRSpec G395M visits agree (−10.4 ± 1.6, −8.3 ± 0.9, and −9.4 ± 0.8 min), and an independent raw 2D extraction gives 277 ± 21 ppm at −9.3 ± 0.8 min. For TOI-1075 b (GO 4818), narrower and wider apertures give 220 ± 36 and 214 ± 41 ppm, consistent with a zero-albedo bare rock (253 ± 21 ppm, 1712 K). Neither emission spectrum shows a significant molecular feature. In three MIRI 15 µm visits of GJ 3929 b, I measure 135 ± 27 ppm at −12.6 ± 6.4 min from the TESS circular time (e cos ω = −0.0053 ± 0.0027) and 30 ± 33 ppm at the published 54-minute-early time (which included a fourth gap-split eclipse omitted here).

## Discussion

Once mid-eclipse time is allowed to vary across the usable window, no reliable rocky-planet limit in the search sample rules out a dark bare rock (TOI-431 b has a formal 83 ppm limit below bare rock, but fails the published-depth calibration test and covers only part of the eclipse). Two apparent >2.5σ timing outliers are artifacts: TRAPPIST-1 c at −13 min is a double eclipse blended with planet b, and TOI-2109 b at −5 min vanishes in single visits and the companion detector. Eclipses shifted by more than 90 minutes remain unsearched; for TOI-1075 b, a second MIRI eclipse will directly verify the single-visit depth.
