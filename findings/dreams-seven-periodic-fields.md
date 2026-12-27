---
id: dreams-seven-periodic-fields
name: Seven short-period variables in the DREAMS bulge fields
short_description: Two filters recover an 8.15-minute signal. Another source brightens sharply every 54.8 minutes.
claim: We find recurring brightness changes in seven crowded fields toward the Galactic centre. At DREAMS 05199176
  the strongest peaks in z and r agree within 0.002 seconds near 488.72 seconds. Several fields show competing
  periods or nearby stars that could contribute light.
claim_type: candidate sample
kind: short-period variable candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 7
coords:
  ra_deg: 268.08478397
  dec_deg: -29.7907542
identifiers:
- DREAMS DR1 05199176
- DREAMS DR1 50727416
- DREAMS DR1 23611913
- DREAMS DR1 6255511
- DREAMS DR1 19544033
- DREAMS DR1 8668095
- DREAMS DR1 47081944
summary_rows:
- label: DREAMS 05199176
  value: 488.72 seconds
  dim: 826 z and 151 r measurements
- label: DREAMS 23611913
  value: 54.80 minutes
  dim: Rapid rise and slower decline
- label: DREAMS 50727416
  value: 533.17 seconds
  dim: Strongest z peak only
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/dreams-seven-periodic-fields/folds.webp
  figure_caption: DREAMS phase folds with 16 bin medians. Teal shows z and orange shows r.
reproduce:
  command: python3 findings/code/dreams-seven-periodic-fields/verify.py
  files:
  - path: findings/code/dreams-seven-periodic-fields/catalog.csv
    label: Positions, trial periods and caveats
  - path: findings/code/dreams-seven-periodic-fields/photometry.csv
    label: Working photometry
  - path: findings/code/dreams-seven-periodic-fields/verify.py
    label: Check weighted powers in the full series and both halves
data:
  survey: DREAMS
  release: DREAMS DR1
  usage_rules: Derived measurements with survey attribution.
known_check:
  sources:
  - SkyDex
  - Project cross-matches and published catalogues
  result: We checked SkyDex identifiers and available OGLE and VSX matches. Nearby sources and daily aliases remain
    relevant. The identifiers refer to fields and we make no claim of first detection.
reported_to: not yet
---
## Plain-language summary
We find recurring brightness changes in seven crowded fields toward the Galactic centre. At DREAMS 05199176 the strongest peaks in z and r agree within 0.002 seconds near 488.72 seconds. Several fields show competing periods or nearby stars that could contribute light.

## Methods
We searched DREAMS DR1 difference photometry for rapid variability. The catalogue gives a trial fold for each field. We fit a constant plus a sine and cosine using inverse variance weights. The script recomputes the fractional reduction in weighted squared residuals, including a split by time. Times are days relative to MJD 60856, with approximate barycentric corrections for the two shortest periods. Brightness is signed so a positive change means more light, in instrumental counts. The plot centres each band and divides by its 90th percentile absolute deviation, clipping the displayed range. The table retains the points.

## Results
For 05199176 the separate searches give 488.7184 and 488.7198 seconds over roughly 105 days. The z peak persists when dropping individual nights. The r halves are less consistent. For 50727416 the z peak at 533.17 seconds competes with a daily alias around 529.85 seconds. The strongest r peak is at 466.23 seconds. These data do not establish multiple pulsation modes.

Both filters show the asymmetric 54.80-minute profile at 23611913 and a much smaller modulation at 6255511. The three remaining fields show additional peaks. The table identifies the trial frequencies so that the same measurements can be used to test alternative folds.

## Interpretation
The 488.72-second modulation could arise from a rapid pulsator. The colours alone do not establish a hot subdwarf or a blue large-amplitude pulsator. Phase-resolved difference images could identify the variable within each field. The two bands share observing conditions. We selected the sample after inspecting period searches and have no calibrated sample-wide false-positive rate.

Xinghang Yu, Tianjin University. Data from [DREAMS DR1, Westlake University](https://nadc.china-vo.org/article/20261022100030).
