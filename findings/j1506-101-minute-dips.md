---
id: j1506-101-minute-dips
name: J1506−6503 dims every 101.84 minutes in Gaia and TESS
short_description: A TESS timing prediction matches all eight deep Gaia dips.
claim: TESS independently recovers a 101.843-minute brightness cycle in the known variable Gaia DR4 5872888635064556288. Its deepest Gaia visits agree with the TESS minimum. The source is an eclipsing cataclysmic variable candidate.
claim_type: recovery
kind: Photometric period measurement of a known variable
uat:
  - Eclipsing binary stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 226.5824609
  dec_deg: -65.0587154
identifiers:
  - Gaia DR4 5872888635064556288
  - Gaia DR3 5872888635064556288
  - TIC 1123223292
  - WDJ150619.86-650331.21
  - VSX 5472558
summary_rows:
  - label: Brightness cycle
    value: 101.843 min
    dim: Four-harmonic search in five TESS sectors
  - label: Deep Gaia dips
    value: 8 of 8
    dim: Within 0.026 cycle of the TESS minimum
  - label: Largest Gaia drop
    value: 1.05 mag
    dim: Relative to median G over 176 visits
viewer: figure
images:
  fov_arcsec: 65
  survey: auto
  figure: findings/assets/j1506-101-minute-dips/fold.webp
  figure_caption: Both series use the original Gaia trial period. The upper points are individual Gaia visits. The lower points are TESS means in 100 phase bins with standard errors. Up is brighter.
reproduce:
  command: python3 findings/code/j1506-101-minute-dips/verify.py
  files:
    - path: findings/code/j1506-101-minute-dips/README.md
      label: Data access, methods and caveats
    - path: findings/code/j1506-101-minute-dips/extract.py
      label: Retrieve TESS cutouts, extract flux and search periods
    - path: findings/code/j1506-101-minute-dips/verify.py
      label: Test the timing prediction and reproduce the plot
    - path: findings/code/j1506-101-minute-dips/gaia.csv
      label: Relative Gaia G photometry
    - path: findings/code/j1506-101-minute-dips/comparison.csv
      label: Target and ten nearby Gaia sources
    - path: findings/code/j1506-101-minute-dips/sectors.csv
      label: Independent searches and pixel checks
    - path: findings/code/j1506-101-minute-dips/timing.csv
      label: Three leading TESS timing solutions
    - path: findings/code/j1506-101-minute-dips/bins.csv
      label: TESS phase bin statistics
    - path: findings/code/j1506-101-minute-dips/days.csv
      label: Paired daily flux comparisons
  data_inputs: Derived Gaia G photometry and statistics from public TESS full-frame images
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS via MAST
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77), period measurement. Haden Wasserbaech previously listed this target in a Skydex sample.
data:
  survey: Gaia and TESS
  release: Gaia DR4 and TESS sectors 12, 38, 39, 65, 99, 100, 101 and 102
  usage_rules: Derived measurements with credit to ESA Gaia / DPAC, NASA TESS and MAST.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR3 and DR4 short-timescale catalogs and DR4 classifier features
    - VSX, TESS-EBs and the TESS Ten Thousand Catalog via VizieR
    - Skydex repository, pull requests and Zenodo searches
  result: Known variable. Wasserbaech listed this star in spike_stars.csv but did not include it among the six timed systems. The Gaia catalog frequencies differ. The VSX row via VizieR lacks a period. SIMBAD and live VSX were unavailable. Other reports may exist. No priority claim.
reported_to: not yet
---
## Plain-language summary

This star fades briefly every 101.84 minutes. The timing measured from TESS images predicts when Gaia caught the star at its faintest, even years earlier.

## Introduction

[Haden Wasserbaech](https://skydex.org/gaia-false-quasar-redshift-stars) included this star in a [sample of 946 stars with suspect Gaia quasar redshifts](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-false-quasar-redshift-stars/spike_stars.csv). It was outside the six systems timed there. [Gaia DR4](https://gea.esac.esa.int/archive/) classifies it as a cataclysmic variable, but the classifier and short-timescale frequencies correspond to 109.72 and 36.31 minutes.

## Methods

A box search in 176 Gaia G visits suggested 101.843 minutes. I extracted aperture photometry from eight [TESS sectors](https://mast.stsci.edu/tesscut/). In the five sectors sampled every 200 seconds, I independently scanned 3–45 cycles per day by summing Lomb–Scargle powers at each trial frequency and its next three harmonics.

## Results

The five separate searches gave 101.842–101.853 minutes. For each of the three strongest distinct peaks in the combined search, I used the faintest of 100 TESS phase bins to predict the Gaia dips without adjusting the phase. All eight visits more than 0.35 mag below median brightness fell within 0.026 cycle of the best prediction.

| TESS period (min) | Deep Gaia visits within 0.04 cycle |
| --- | --- |
| 101.84310 | 8 of 8 |
| 101.83605 | 0 of 8 |
| 101.85018 | 0 of 8 |

A single sinusoid can favor half the period. Comparing the dip with the opposite phase on 129 paired days gives a mean flux deficit of 1.92 ± 0.11 electrons per second. Alternating dips at 101.843 minutes had consistent depths.

## Discussion

The deepest difference pixel coincided with the target pixel in all five fast sectors. None of ten nearby Gaia sources showed comparable dips, but the nearest two are only 3.0 and 4.5 arcseconds away inside a 21-arcsecond TESS pixel. Two late Gaia dips were weak or absent in BP.

The narrow dips suggest eclipses. Fast resolved photometry could locate the source, and spectra across the cycle could test for accretion and establish the orbital period.
