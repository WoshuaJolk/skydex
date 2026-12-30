---
id: borra-trottier-modulations-recheck-2026
name: "Independent Recheck of Borra & Trottier (2016) Periodic Spectral Modulations in LAMOST, DESI & SDSS"
short_description: "No significant excess at the Borra & Trottier (2016) delay in independent LAMOST, DESI, or repeat SDSS spectra"
claim: "A pre-registered independent recheck of 105 of the 228 F-K stars listed by Borra & Trottier (2016) against matched controls of the same spectral type and survey finds no significant Fourier excess at their ~1.6465e-12 s delay in LAMOST DR10 (58 stars, mean rank 0.381, one-sided p = 0.999), DESI DR1 (26 stars, mean rank 0.473, p = 0.68), or other SDSS exposures of the same stars (52 stars, mean rank 0.549, p = 0.13), whereas the original SDSS selection exposures yield mean rank 0.861 (p < 1e-5). In SDSS repeat exposures, median window SNR drops from 3.99 to 2.87 (matching the control median of 2.76), indicating an exposure-dependent effect rather than a persistent intrinsic stellar modulation."
claim_type: null-result
kind: technosignature-replication-null
uat:
  - "Technosignatures"
  - "Search for extraterrestrial intelligence"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-14"
identifiers:
  - "doi:10.5281/zenodo.25212044"
summary_rows:
  - label: LAMOST DR10 (pre-registered)
    value: "58 stars · mean rank 0.381 · p = 0.999"
    dim: "Matched like-for-like controls; no excess at 1.6465e-12 s delay"
  - label: DESI DR1 (Amendment A4)
    value: "26 stars · mean rank 0.473 · p = 0.68"
    dim: "Independent instrument and pipeline via NOIRLab SPARCL"
  - label: SDSS repeat exposures (A5)
    value: "52 stars · mean rank 0.549 · p = 0.13"
    dim: "Median SNR drops from 3.99 (selection) to 2.87 (repeat) vs 2.76 controls"
  - label: SDSS selection exposures
    value: "54 stars · mean rank 0.861 · p < 1e-5"
    dim: "Excess appears only in the exposures on which stars were originally selected"
reproduce:
  command: "Run scripts/fetch_*.py, scripts/run_snr.py, scripts/primary.py, scripts/desi_run.py, scripts/sdss_repeats.py"
  files: []
  repo: "https://github.com/rpinho/borra-trottier-modulations-recheck-2026"
  data_inputs: "LAMOST DR10 v2.0, SDSS DR17, DESI DR1 via NOIRLab SPARCL"
credit:
  observed_by: "LAMOST (Guoshoujing Telescope), SDSS, DESI"
  measured_by: "Ricardo Pinho (@rpinho), with Claude AI agents and 3-round blind clean-room AI refereeing"
  found_by: "Original claim by Borra & Trottier (2016, PASP 128, 114201); independent replication check by Ricardo Pinho (@rpinho)"
data:
  survey: "LAMOST DR10, DESI DR1, SDSS DR17"
  release: "Public spectroscopic archives"
  usage_rules: "Public astronomical archives"
known_check:
  date: "2026-12-14"
  sources:
    - "Borra & Trottier (2016, PASP 128, 114201); Isaacson et al. (2019); Hippke (2019)"
    - "Skydex findings index"
  result: "First matched-control multi-survey recheck of the Borra & Trottier (2016) star list across LAMOST DR10, DESI DR1, and SDSS repeat exposures."
reported_to: "Zenodo, DOI 10.5281/zenodo.25212044"
---

## Evidence
- `FREEZE.md` fixed the Fourier delay statistic, threshold, and matched-control protocol before any spectrum of a listed star was opened; amendments A4 (DESI) and A5 (SDSS repeat epochs) were frozen before opening their respective spectra.
- Matched controls of the same spectral type and survey are required because ordinary stellar absorption-line spacing places power near this delay (Hippke 2019); in 24,000 ordinary LAMOST F-K and A dwarfs, zero pass the threshold and F-K stars show more delay power than A stars.
- Three rounds of blind clean-room AI refereeing (Claude) concluded with MINOR REVISION and no fatal issues.

## Measured
- Across 105 unique listed stars with independent spectra: LAMOST DR10 (58 stars) gives mean rank 0.381 (one-sided p = 0.999); DESI DR1 (26 stars) gives 0.473 (p = 0.68); SDSS repeat exposures with same-plate/same-night controls (52 stars) give 0.549 (p = 0.13).
- By contrast, the original SDSS selection exposures (54 stars) give mean rank 0.861 (p < 1e-5), with median window SNR dropping from 3.99 in selection exposures to 2.87 in repeat exposures (control median 2.76).
- Injection power: a 0.5% continuum modulation on every star is detected in LAMOST at p = 6e-5; a 1% modulation on 20% of stars is detected 86% of the time in repeat SDSS exposures.

## Limitations
- Our implementation yields lower median SNR (3.9) than Borra & Trottier's published 5.2 on their own SDSS spectra (a literal-reading variant reaches 4.7 and gives the same LAMOST null), so this is a null for our statistic rather than an exact reproduction of theirs.
- 123 of the 228 listed stars lack usable independent spectra here, and weaker signals or small persistent subsets (~20% at ~0.5%) are not excluded. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/borra-trottier-modulations-recheck-2026` and run the fetch and analysis scripts listed in `README.md` (with `data/fetch_manifest.csv` checksums). Zenodo DOI: `10.5281/zenodo.25212044`.
