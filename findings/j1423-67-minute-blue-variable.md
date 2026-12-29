---
id: j1423-67-minute-blue-variable
name: A blue pulsator candidate with a 67.52-minute cycle in Gaia and TESS
short_description: Four TESS sectors recover the cycle. Gaia singles out the bluer of two close stars.
claim: I measure a 67.518866-minute brightness cycle in TIC 1043031031. Separate searches of four TESS sectors recover
  the signal, and matched Gaia observations favor this star over two neighbours.
claim_type: recovery
kind: Short-period blue variable and candidate pulsator
uat:
- Variable stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 215.976751
  dec_deg: -51.002507
identifiers:
- Gaia DR4 5898939673264802304
- Gaia DR3 5898939673264802304
- TIC 1043031031
summary_rows:
- label: Gaia cycle
  value: 67.518866 min
  dim: 0.064 mag peak to peak in G
- label: TESS confirmation
  value: 4 sectors
  dim: 28,024 measurements in the primary aperture
- label: Closest neighbour
  value: 1.51 arcsec
  dim: 65 matched transits with two comparison stars
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1423-67-minute-blue-variable/cycles.webp
  figure_caption: The Gaia period and a common zero point fold all five light curves. Brighter is up. Gaia points
    are individual measurements. TESS points are means in 16 phase bins with standard errors. Each orange curve
    fits the unbinned data.
reproduce:
  command: python3 findings/code/j1423-67-minute-blue-variable/verify.py
  files:
  - path: findings/code/j1423-67-minute-blue-variable/verify.py
    label: Independent period searches, phase comparison and figure
  - path: findings/code/j1423-67-minute-blue-variable/README.md
    label: Data sources, extraction and test definitions
  - path: findings/code/j1423-67-minute-blue-variable/extract.py
    label: Reduction from public TESSCut images
  - path: findings/code/j1423-67-minute-blue-variable/gaia.csv
    label: Gaia transits of the target and two neighbours
  - path: findings/code/j1423-67-minute-blue-variable/s11.csv
    label: TESS Sector 11 differential photometry
  - path: findings/code/j1423-67-minute-blue-variable/s65.csv
    label: TESS Sector 65 differential photometry
  - path: findings/code/j1423-67-minute-blue-variable/s101.csv
    label: TESS Sector 101 differential photometry
  - path: findings/code/j1423-67-minute-blue-variable/s102.csv
    label: TESS Sector 102 differential photometry
  - path: findings/code/j1423-67-minute-blue-variable/centroids.csv
    label: SkyMapper positions projected toward the neighbour
  - path: findings/code/j1423-67-minute-blue-variable/blue.csv
    label: Gaia DR3 XP flux in broad wavelength bins
  data_inputs: Gaia DR4 epoch photometry, Gaia DR3 XP, NASA TESS full-frame images from MAST and SkyMapper DR4 positions.
credit:
  observed_by: ESA Gaia / DPAC, NASA TESS and SkyMapper Southern Survey
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, TESS and SkyMapper
  release: Gaia DR3 and DR4, TESS Sectors 11, 65, 101 and 102, SkyMapper DR4
  usage_rules: Derived data with attribution. Archive links and extraction instructions are in the README.
known_check:
  date: '2026-12-29'
  sources:
  - Gaia DR4 classification features and short-timescale table
  - VSX, ASAS-SN, TIC, NED and 2MASS
  - Skydex, GitHub, arXiv, OpenAlex and Zenodo
  result: Gaia DR4 lists a model frequency of 4.973124 cycles/day. I found no earlier 67.52-minute period for this
    star in the records checked. SIMBAD and ExoFOP did not return usable results. Priority remains open.
reported_to: not yet
---

## Plain-language summary

Every 67 minutes and 31 seconds, a faint star in Lupus brightens by about six percent. A second star sits just 1.51 arcseconds away. Which one is changing? Gaia recorded the two separately, and the cycle is strongest in the bluer star.

## Introduction

I found the signal while searching Gaia G light curves for short cycles. The [Gaia archive](https://gea.esac.esa.int/archive/) lists a different frequency in the DR4 classification features. The key test was whether an independent telescope would recover the shorter cycle in this crowded field.

## Methods

I searched 80 Gaia transits and each of four [TESS](https://mast.stsci.edu/) sectors separately with floating-mean Lomb–Scargle fits. I located the target from the image coordinates and averaged the surrounding pixels with weights that decrease with distance. I removed trends shared by more distant pixels. I used the Gaia period to compare phases across the five light curves.

## Results

| Data | Measurements | Strongest peak (minutes) | Phase offset (cycles) |
|---|---:|---:|---:|
| Gaia G | 80 | 67.518866 | 0 |
| TESS 11 | 823 | 67.5200 | −0.011 |
| TESS 65 | 9,608 | 67.5011 | −0.017 |
| TESS 101 | 8,809 | 67.5239 | −0.029 |
| TESS 102 | 8,784 | 67.5094 | −0.063 |

The observations span 11.29 years. The Gaia sinusoid gives a peak at BJD TDB 2460000.014409 and a peak-to-peak amplitude of 0.064 mag. The table uses one aperture recipe for all four sectors. The single-pixel search in Sector 11 and the aperture without shared-trend removal in Sector 65 favor longer periods. Both alternative reductions recover the short cycle in Sectors 101 and 102.

TESS blends the stars. On 65 Gaia visits with all three stars measured within ten seconds of the target time, the fitted flux semi-amplitude was 49.4 electrons per second for the target. It was 2.0 for TIC 332791999 at 1.51 arcseconds and 2.9 for TIC 332791997 at 5.73 arcseconds.

## Discussion

In ten selected [SkyMapper](https://skymapper.anu.edu.au/) exposures the median light centroid moves 0.61 arcseconds toward the closest neighbour from the green g band to the redder z band. The target appears bluer. The Gaia DR3 mean XP spectrum rises steeply toward the blue end, where calibration and contamination matter most. The catalogue temperature near 7,570 K is therefore worth revisiting with resolved spectra.

Pulsation could explain the smooth cycle. Determining the temperature and surface gravity of the bluer star would help distinguish a hot pulsator from a cooler variable. The light curves show no consistent alternation between successive cycles.
