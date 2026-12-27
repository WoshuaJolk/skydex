---
id: j1828-unequal-eclipses
name: A blue eclipsing binary candidate with a possible 13.56-hour orbit
short_description: J1828+3236 fades every 6.78 hours. In 2,077 ZTF observations, alternate dips look deeper in both filters.
claim: J1828 shows a 6.78-hour signal. At twice that period, the two windows differ by 0.056 mag in ZTF g and 0.070 mag in r. Uneven sampling leaves a 13.56-hour orbit unconfirmed.
claim_type: recovery
kind: alternating eclipse depths in a Gaia variable
uat:
  - Eclipsing binary stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 277.2392539236529
  dec_deg: 32.60343589687522
identifiers:
  - Gaia DR4 4592199446865014912
  - TIC 1687659441
  - PS1 147122772392094686
summary_rows:
  - label: Dip spacing
    value: 6.781 hours
    dim: ZTF g and r independently recover the Gaia timescale
  - label: Alternating dips
    value: 0.056 and 0.070 mag
    dim: Median differences between phase windows in g and r
  - label: Possible orbit
    value: 13.5616 hours
    dim: Two dips per cycle
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1828-unequal-eclipses/figure.webp
  figure_caption: ZTF observations folded over two successive dips. The lines trace median brightness. Shading marks the comparison windows. The lower panels show a brighter neighbor on a different vertical scale.
reproduce:
  command: python3 findings/code/j1828-unequal-eclipses/check.py
  files:
    - path: findings/code/j1828-unequal-eclipses/README.md
      label: Source identifiers, archive query and tests
    - path: findings/code/j1828-unequal-eclipses/ztf.csv
      label: ZTF photometry for the target and its neighbor
    - path: findings/code/j1828-unequal-eclipses/check.py
      label: Period searches, depth differences, uncertainty and figure
  data_inputs: Public IRSA ZTF photometry and the Gaia DR4 hybrid frequency. The attached data allow offline reproduction.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and public ZTF light curves at IRSA
  usage_rules: Derived analysis with original survey credits.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR4 gaia_source, vari_classifier_feature and vari_eclipsing_binary
    - AAVSO VSX and Chen et al. 2020 via VizieR
    - SkyDex findings and GitHub pull request search
  result: Gaia already classifies this source as ECL and supplies the short timescale. No row was returned for this ID in the Gaia DR4 eclipsing binary model table. No VSX or Chen catalog match was found within 8 arcsec. SIMBAD was unavailable. Earlier orbit measurements under other names remain possible.
reported_to: not yet
---
## Plain-language summary

J1828+3236 dims about every 6 hours and 47 minutes. Every other dip appears deeper in two colors. If we are seeing first one star and then the other pass in front, a full orbit could take 13 hours and 34 minutes.

## Introduction

Gaia DR4 already identifies [4592199446865014912](https://gea.esac.esa.int/archive/) as an eclipsing variable. Its classifier lists a hybrid frequency of 3.5394034 cycles per day. I used independent ZTF observations to ask whether consecutive dips look alike.

## Methods

I searched each ZTF filter separately from 0.45 to 12 cycles per day. For the alternating-depth test I used twice the Gaia timescale, 13.5616076 hours. I compared median magnitudes within 0.04 cycle of each minimum, using the same phase centers in both colors. I resampled observing days 5,000 times. AI tools assisted with the analysis, figure and writing.

## Results

| Filter | Points | Strongest period (h) | Difference (mag) | 95% interval (mag) |
| --- | ---: | ---: | ---: | ---: |
| ZTF g | 914 | 6.780778 | 0.056 | 0.029 to 0.124 |
| ZTF r | 1,163 | 6.780755 | 0.070 | 0.024 to 0.101 |

The same dip is deeper in each time half of both filters. The early r interval includes zero, as does the full r sample with a narrower window of 0.025 cycle. These intervals assume the chosen fold and windows.

A brighter star lies 3.28 arcseconds away. At the Gaia frequency its ZTF powers are 0.0053 in g and 0.0003 in r, compared with 0.1945 and 0.1720 for J1828+3236. The signal is much stronger at the target position, although some light may be shared.

## Discussion

Within each filter, no observing day (integer HJD) samples both minimum windows at the adopted half-width of 0.04 cycle. In r, the median observing dates of the two windows differ by about 633 days. Long-term changes could therefore mimic part of the apparent depth difference.

Allowing just the two dip depths to differ improves the fit in both colors. A more flexible model that lets the whole waveform change between dips loses its advantage after accounting for the extra parameters. The strongest measured period remains 6.78 hours. Spectra covering both dips could test whether the radial velocity returns to its starting value only after 13.56 hours.

## Corrections

2026-12-28 — I clarified that different nights sample the two minimum windows and that the red observations have uneven date coverage. The 13.56-hour orbit remains a possibility.
