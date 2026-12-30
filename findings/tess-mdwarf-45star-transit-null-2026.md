---
id: tess-mdwarf-45star-transit-null-2026
name: "Blind TESS 2-Minute Transit Search of 45 Nearby M Dwarfs (Null Result)"
short_description: "Blind TESS 2-min BLS search of 45 nearby M dwarfs (313 sectors): 21 crossings, 0 surviving planet candidates"
claim: "A blind Box Least Squares transit search (0.3-15 d) of 45 nearby (3.6-14.5 pc, Tmag 7.1-11.9) M dwarfs without prior TOIs/CTOIs across 313 TESS SPOC 2-minute sector light curves yields 21 threshold crossings on 8 stars, all rejected by vetting (versus 55 crossings on 17 stars in the sign-inverted light-curve control). Injection-recovery across 1,350 synthetic transits (impact parameter 0-0.8) recovers 96-100% of 1.5 Re planets and 84-100% of 1.0 Re planets across 0.5-15 d, excluding most non-grazing >= 1.0 Re transiting planets in this period range for the 45 searched stars."
claim_type: null-result
kind: exoplanet-transit-null
uat:
  - "M dwarf stars"
  - "Exoplanets"
  - "Transit photometry"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-23"
identifiers:
  - "rpinho/space/studies/2026-12-23_tess_mdwarf_null_v2"
summary_rows:
  - label: sample searched
    value: "45 M dwarfs · 313 TESS 2-min sectors"
    dim: "d = 3.6-14.5 pc, Tmag = 7.1-11.9, top-45 expected SNR for 1.5 Re among 1,215 multi-sector stars without TOIs/CTOIs"
  - label: crossings vs control
    value: "21 real (8 stars) vs 55 inverted (17 stars)"
    dim: "All 8 real stars rejected (rotation residuals, single-event dominance, PDCSAP ramp, inverted-curve parity)"
  - label: 1.0 Re injection recovery
    value: "100% (0.5-2 d) · 98% (2-6 d) · 84% (6-15 d)"
    dim: "1,350 raw-flux injections; blind end-to-end test recovers 28/28 (25 exact period, 3 half-period)"
  - label: 1.5 Re injection recovery
    value: "100% (0.5-6 d) · 96% (6-15 d)"
    dim: "0.75 Re recovery: 99% (0.5-2 d), 88% (2-6 d), 59% (6-15 d)"
reproduce:
  command: "Run scripts/01 through scripts/09 in order with .venv/bin/python"
  files: []
  repo: "https://github.com/rpinho/space/tree/main/studies/2026-12-23_tess_mdwarf_null_v2"
  data_inputs: "MAST TESS SPOC 2-min PDCSAP/SAP light curves, TIC v8.2, ExoFOP-TESS, NASA Exoplanet Archive, ESA Gaia DR3"
credit:
  observed_by: "NASA TESS / SPOC pipeline"
  measured_by: "Ricardo Pinho (@rpinho)"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "TESS SPOC 2-minute"
  release: "MAST public sectors through 2026-12-23"
  usage_rules: "Public MAST / TESS archive"
known_check:
  date: "2026-12-23"
  sources:
    - "ExoFOP-TESS TOI and CTOI lists (all 45 stars checked individually)"
    - "NASA Exoplanet Archive confirmed transiting planets table"
    - "ESA Gaia DR3 RUWE and neighbor checks"
  result: "None of the 45 searched stars hosts a TOI, CTOI, or known transiting planet (5 host known non-transiting RV planets and were retained)."
reported_to: "GitHub rpinho/space/studies/2026-12-23_tess_mdwarf_null_v2"
---

## Evidence
- From 2,279 TIC stars (`d < 25 pc`, `Tmag < 12`, `2400 < Teff < 4000 K`), removing known TOIs/CTOIs/transiting hosts left 1,215 stars with >= 3 SPOC 2-minute sectors; the top 45 ranked by expected 1.5 Re transit SNR were searched before opening any light curve.
- Light curves were flare-clipped, 6-minute binned, biweight-detrended (with Fourier harmonic removal for 13 fast rotators < 2 d), and searched via BLS (0.3-15 d; white-noise SNR >= 7, red-noise SNR >= 6, >= 3 transits), alongside an identical search on sign-inverted light curves.

## Measured
- **Null crossings:** Real light curves produced 21 threshold crossings on 8 stars (`TIC 75160399`, `247463344`, `352617553`, `391039604`, `419692115`, `58998044`, `370955883`, `190138951`), all rejected by specific diagnostics (inverted-curve parity, rotation residuals, single-event dominance, or PDCSAP ramp absent in SAP), compared to 55 crossings on 17 stars in the inverted control.
- **Injection-recovery (1,350 injections, b = 0-0.8):** Recovery fractions across 0.5-2 / 2-6 / 6-15 d are 0.87 / 0.42 / 0.17 (0.50 Re), 0.99 / 0.88 / 0.59 (0.75 Re), 1.00 / 0.98 / 0.84 (1.00 Re), 1.00 / 1.00 / 0.96 (1.50 Re), and 1.00 / 1.00 / 1.00 (2.00 Re). An end-to-end blind test of 28 1.0 Re injections recovered 25 at the exact period and 3 at half-period harmonics.

## Limitations
- SNR ranking favors small, late M dwarfs rather than a representative population, and no occurrence rate is derived.
- Injections did not cover periods < 0.5 d; the fast-rotator harmonic model and SNR thresholds were tuned after a 3-star smoke test. SIMBAD returned HTTP 404 during catalog checks (moot given zero surviving candidates). No independent referee has checked this study.

## Reproduce
Clone `https://github.com/rpinho/space` (`studies/2026-12-23_tess_mdwarf_null_v2/`) and run `scripts/01` through `scripts/09` in sequence.
