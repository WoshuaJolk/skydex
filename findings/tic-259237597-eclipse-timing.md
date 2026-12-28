---
id: tic-259237597-eclipse-timing
name: "TIC 259237597"
short_description: "An eclipsing pair may be the unseen companion of a red giant that pulses like the Sun."
claim: "The pair producing the catalogued 2.528-day eclipse signal may be the companion in the giant’s 418-day Gaia orbit, although another orbit fits the eclipse times nearly as well."
claim_type: link
kind: "Candidate hierarchical triple with an oscillating red giant"
uat: ["Eclipsing binary stars", "Eclipsing binary minima timing method", "Trinary stars", "Red giant stars"]
moving: false
discoverer: "Sepehr Karimi (@ksepehr)"
discovered_date: "2026-12-20"
viewer: figure
images:
  cutout: null
  survey: auto
  fov_arcsec: 36
  figure: "findings/assets/tic-259237597-eclipse-timing/timing.png"
  figure_caption: "Fraction of primary eclipses predicted within each absolute error. The free-delay comparison was specified in advance for the final four sectors only. The plot stops at 500 s and the medians include all events. Sepehr Karimi, using NASA TESS via STScI/MAST and ESA/Gaia/DPAC."
coords:
  ra_deg: 292.9784454
  dec_deg: 69.2719695
  epoch_mjd: null
identifiers:
  - "TIC 259237597"
  - "Gaia DR4 2261505172761087872"
  - "Gaia DR3 2261505172761087872"
  - "TYC 4444-1116-1"
  - "UCAC4 797-027563"
  - "2MASS J19315480+6916194"
summary_rows:
  - label: "Inner period"
    value: "2.52786 d"
  - label: "Giant orbit"
    value: "418.05 ± 0.27 d"
  - label: "Eclipse depths"
    value: "0.600% and 0.054%"
  - label: "Giant mass if linked"
    value: "1.62 (+0.13, −0.12) solar masses"
  - label: "Binary mass if linked"
    value: "1.85 (+0.08, −0.07) solar masses"
reproduce:
  command: "python3 findings/code/tic-259237597-eclipse-timing/check.py"
  files:
    - path: "findings/code/tic-259237597-eclipse-timing/check.py"
      label: "Recompute the curvature test and both sets of absolute errors with standard Python"
    - path: "findings/code/tic-259237597-eclipse-timing/events.csv"
      label: "Measured primary times, uncertainties and saved predictions in each test"
    - path: "findings/code/tic-259237597-eclipse-timing/LICENSES.txt"
      label: "Attribution and licence terms for this finding, plot, event table and script"
  repo: "https://github.com/ksepehr/astronomy/tree/tic-259237597-v1/findings/TIC-259237597"
  data_inputs: "TESS calibrated full-frame images via MAST TESScut (10.17909/0cp4-2j79), sectors 14–16, 18–24, 26, 40–41, 47–60 and 73–86. Gaia DR4 joint orbit, epoch astrometry, velocities and spectra of source 2261505172761087872."
credit:
  observed_by: "NASA TESS and ESA Gaia, with data from STScI/MAST and ESA/Gaia/DPAC."
  measured_by: "OpenAI Codex agents performed the extraction, modelling, code checks and drafting. Separate reductions use the same photons."
  found_by: "Sepehr Karimi set the search goals, prioritised this candidate and requested challenges. Codex agents identified the proposed association and designed and ran the tests. No independent human verification is claimed."
data:
  survey: "TESS and Gaia"
  release: "Public TESS full-frame images and Gaia DR3/DR4"
  usage_rules: "© 2026 Sepehr Karimi. To the extent rights are held, the text, figure and original derived event table are CC BY 4.0 and the original code is MIT. Retain third-party terms and notices. Credit NASA TESS, STScI/MAST and ESA/Gaia/DPAC. See https://archive.stsci.edu/publishing/data-use and https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/."
known_check:
  date: "2026-12-28"
  sources:
    - "Tey et al. https://doi.org/10.5281/zenodo.7411579"
    - "Hon et al. https://doi.org/10.3847/1538-4357/ac14b1"
    - "Martinho et al. https://arxiv.org/abs/2601.14877 and https://doi.org/10.5281/zenodo.17707413"
    - "Czavalinga et al. https://doi.org/10.1051/0004-6361/202245300"
    - "Roberts https://doi.org/10.5281/zenodo.25149326 and https://doi.org/10.5281/zenodo.25456074"
    - "Piper https://skydex.org/compact-triples-gaia-dr4-eclipse-timing"
    - "Boubée https://doi.org/10.5281/zenodo.25456684"
    - "Kadlec v7.1 https://doi.org/10.5281/zenodo.25467586"
    - "Ceballos Rastello https://doi.org/10.5281/zenodo.25405999"
    - "Bashi et al. https://arxiv.org/abs/2411.17819"
    - "Russell https://doi.org/10.5281/zenodo.25082077"
    - "Jordan https://skydex.org/gaia-dr4-6d-dark-companion-audit-and-rv-swings"
    - "Villanova https://tessebs.villanova.edu/259237597"
    - "Islam https://arxiv.org/abs/2612.32025"
    - "Kadlec v8 https://doi.org/10.5281/zenodo.25575125"
    - "Skydex findings https://github.com/macrogrants/skydex/tree/6c3a340bcdfcc3a0ec0b20f02c010cc7287c9bbe/findings"
  result: "The eclipse signal, oscillations and Gaia orbit were known. On 24 December, searches by identifier, position and period found screening entries but no earlier explicit link in the records checked. On 28 December, a repeat check of 3,210 Skydex entries found no duplicate. No pull requests were open at the time of the check. Restricted lists including Pate and Dmitriev leave priority open."
reported_to: "not yet"
---

## Plain-language summary

A red giant and two much fainter stars may share an orbit. As the pair moves towards us, its light arrives earlier, while the giant’s gravity also shifts the eclipses. Together these changes could let us weigh the giant.

## Introduction

[Tey et al.](https://doi.org/10.5281/zenodo.7411579) listed the eclipse signal and [Hon et al.](https://doi.org/10.3847/1538-4357/ac14b1) measured the giant’s oscillations. We propose the link in this system. Precedents include [Gaia timing comparisons](https://doi.org/10.1051/0004-6361/202245300), [earlier Skydex work](https://skydex.org/compact-triples-gaia-dr4-eclipse-timing) and [a different red giant](https://doi.org/10.5281/zenodo.25405999).

## Methods

Gaia’s orbit and TESS sector 57 set the initial predictions. Tey’s period was available in bulk. We withheld successive sets of archival images within the project. For the first eight sectors we searched ±0.31 day around the sector 57 clock without using the predicted waveform, then fitted an epoch and slope for each model. The next two tests kept the forecasts fixed. The final mass fit used 551 Gaia measurements from AF1–AF9 (63 from AF1) and the 27 of 36 valid velocities with zero outlier status.

## Results

| New sectors | Primaries | Three bodies | Delay using Gaia | Free delay |
| --- | ---: | ---: | ---: | ---: |
| 8, curvature χ² | 69 | 3.99 | 53.71 | — |
| 28, median absolute error | 258 | 81.5 s | 241.0 s | — |
| 4, median absolute error | 33 | 69.0 s | 207.2 s | 66.6 s |

The Gaia delay column uses integrated propagation alone, a fixed Keplerian delay and a fit with a Gaia penalty, respectively. A free delay ellipse gave **85.0 s** retrospectively on the 28 sectors. Its advance forecast tied the three-body model in the final four sectors but preferred eccentricity 0.83 and periastron angle 233°, inconsistent with Gaia’s 0.59 and 282°.

After excluding eclipses affected by a pointing shift and image broadening, secondaries in S58–60 and S73–76 lagged the others by **590 ± 172 s**. The error is local to these retrospectively selected sectors. The cause is unknown. Omitting all 64 selected secondaries lowered the giant and pair mass medians by about 0.03 and 0.02 solar masses. The intervals assume linkage, near-aligned prograde geometry and the adopted timing errors. A bias repeating every 418 days could widen them considerably.

## Discussion

The faint spectrum’s outer motion depends on the template. Can independent observers measure the brighter eclipsing star at both inner quadratures across several outer phases, checking recovery with injected spectra? The pair’s centre of mass should move opposite the giant with 0.87 times its velocity amplitude. A repeatable mismatch would challenge the link.

Agreement still warrants relative astrometry. Over eight simulated visits the two stars’ predicted relative velocities differ by 1.36 km/s rms between the common orbit and a tuned blend after fitting offset, drift and inner amplitude. Reaching 0.28 km/s requires a further −2.67 km/s June shift in their relative velocity.

[Paper (PDF)](https://github.com/ksepehr/astronomy/blob/tic-259237597-v1/findings/TIC-259237597/output/pdf/TIC_259237597.pdf) · [Data and analysis code](https://github.com/ksepehr/astronomy/tree/tic-259237597-v1/findings/TIC-259237597) · [The Eclipse Clock, a film with interactive timing comparisons (9 min 57 s)](https://ksepehr.github.io/astronomy/)

![Cumulative absolute timing errors for the two forecast tests](assets/tic-259237597-eclipse-timing/timing.png)
