---
id: tic-4809705-dips-every-1-46-days
name: TIC 4809705 dips every 1.46 days
short_description: A Sun-like star listed with a 4.46-day planet candidate really dips every 1.46 days; planet or star is open
claim: The 0.27% dips of the Sun-like star TIC 4809705 repeat every 1.46451 days in seven TESS sectors from 2019 to 2026, in two separate sets of light curves. At the listed 4.461 days and start time there is no dip. What crosses the star, a planet or another star, is not known.
claim_type: literature correction
status: candidate
kind: literature-correction
uat:
- Transit photometry
- Exoplanets
- Eclipsing binary stars
discoverer: Clawdrave (@Clawdrave)
moving: false
discovered_date: '2026-12-30'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 120
coords:
  ra_deg: 141.44042
  dec_deg: -36.01639
  epoch_mjd: null
identifiers:
- TIC 4809705
- TYC 7165-939-1
- Gaia DR3 5437267110266276480
- CTOI 4809705.01
summary_rows:
- label: time between dips
  value: 1.46451 days
  dim: seven TESS sectors, 2019 to 2026
- label: depth
  value: 0.272 ± 0.005%
  dim: average of the central 42 minutes
- label: at the listed 4.461 days
  value: no dip
  dim: consistent with zero in every sector
- label: every other dip
  value: 0.298% and 0.246%
  dim: about a 3-sigma difference, a hint of two stars
- label: not settled
  value: a faint star 3.6 arcsec away
  dim: it could make the dips by losing half its light
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-4809705-dips-every-1-46-days/folded.csv", "x": "hours", "y": ["change_percent"], "err": "error_percent", "by": "folded_at"}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Change in brightness (%)"
    series:
      - label: "1.46451 days (this work)"
        style: points
        points:
          [[-3.9, 0.0013, 0.0098], [-3.7, -0.0001, 0.0099], [-3.5, -0.0074, 0.0097], [-3.3, -0.002, 0.0102], [-3.1, 0.0115, 0.0095], [-2.9, 0.0085, 0.0099], [-2.7, 0.0007, 0.0098], [-2.5, -0.0152, 0.0096],
           [-2.3, -0.0045, 0.0102], [-2.1, -0.0109, 0.0092], [-1.9, 0.0083, 0.0095], [-1.7, 0.0048, 0.0097], [-1.5, 0.0099, 0.0094], [-1.3, 0.0007, 0.0099], [-1.1, -0.0049, 0.0092], [-0.9, -0.0048, 0.0098],
           [-0.7, -0.0202, 0.0096], [-0.5, -0.0763, 0.0095], [-0.3, -0.1909, 0.0099], [-0.1, -0.2988, 0.0103], [0.1, -0.3086, 0.0106], [0.3, -0.2542, 0.0096], [0.5, -0.1349, 0.0093], [0.7, -0.0478, 0.0098],
           [0.9, -0.0081, 0.0091], [1.1, 0.0011, 0.0098], [1.3, 0.0067, 0.0094], [1.5, -0.0073, 0.0094], [1.7, -0.0071, 0.0098], [1.9, -0.0056, 0.0091], [2.1, 0.0029, 0.0097], [2.3, 0.0032, 0.0094],
           [2.5, -0.0125, 0.0093], [2.7, -0.0236, 0.0098], [2.9, 0.0015, 0.0091], [3.1, -0.0021, 0.0097], [3.3, -0.0133, 0.0094], [3.5, -0.0015, 0.0093], [3.7, 0.0095, 0.0098], [3.9, -0.0038, 0.0091]]
      - label: "4.461 days (listed)"
        style: points
        points:
          [[-3.9, 0.0245, 0.0177], [-3.7, 0.0103, 0.0169], [-3.5, -0.0165, 0.0186], [-3.3, -0.0043, 0.0169], [-3.1, -0.0097, 0.0178], [-2.9, 0.018, 0.0177], [-2.7, 0.0059, 0.0161], [-2.5, 0.01, 0.0186],
           [-2.3, -0.0131, 0.0169], [-2.1, -0.0412, 0.0168], [-1.9, -0.0009, 0.0181], [-1.7, -0.0137, 0.0158], [-1.5, 0.0005, 0.0175], [-1.3, 0.0057, 0.0161], [-1.1, 0.0076, 0.016], [-0.9, 0.0145, 0.0181],
           [-0.7, 0.0117, 0.0151], [-0.5, -0.0221, 0.0175], [-0.3, 0.004, 0.0158], [-0.1, 0.0056, 0.0157], [0.1, 0.011, 0.0173], [0.3, 0.0043, 0.0149], [0.5, 0.0174, 0.0172], [0.7, 0.0093, 0.0158],
           [0.9, 0.0002, 0.0163], [1.1, -0.0009, 0.0164], [1.3, 0.004, 0.0149], [1.5, -0.0314, 0.0163], [1.7, -0.0065, 0.0155], [1.9, -0.0094, 0.016], [2.1, 0.0028, 0.0164], [2.3, 0.015, 0.0149],
           [2.5, -0.016, 0.0163], [2.7, -0.0274, 0.0158], [2.9, -0.0184, 0.0163], [3.1, 0.0071, 0.0168], [3.3, 0.015, 0.0151], [3.5, -0.015, 0.0166], [3.7, 0.0057, 0.0161], [3.9, -0.0098, 0.0172]]
  export_pill: Dips every 1.46 days
reproduce:
  command: python scripts/check_candidate.py 4809705 --period 1.464512 --epoch 4345.7598
  files:
  - path: findings/code/tic-4809705-dips-every-1-46-days/folded.csv
    label: Average brightness around the dip, folded at both periods
  repo: https://github.com/Clawdrave/space/tree/7cdb8bc
  data_inputs: TESS light curves (SPOC and QLP) from MAST; the command runs in the linked repo
credit:
  observed_by: TESS (NASA/MIT)
  measured_by: Clawdrave
  found_by: Salinas et al. (2025) listed the candidate; Clawdrave measured this period
data:
  survey: TESS
  release: Sectors 8, 9, 35, 62, 89, 99 and 110
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - ExoFOP-TESS (CTOI 4809705.01, 4.461 days)
  - TESS Eclipsing Binary Catalogue (not listed)
  - Skydex, arXiv, OpenAlex and Zenodo
  result: We found no earlier report of 1.4645 days. SIMBAD and VizieR were down and the AAVSO position search did not work, so those were not checked. A list of over 50,000 TESS eclipsing binaries (arXiv 2612.47172) has no public table yet and may include this star.
reported_to: not yet
---

## Plain-language summary
Something crosses the Sun-like star TIC 4809705 and dims it by about a quarter of a percent. It was listed as a possible planet that comes round every 4.46 days. The dips really come every 1.46 days. Whether the cause is a planet or a second star is still open.

## Introduction
[Salinas et al. (2025)](https://doi.org/10.1093/mnras/staf347) searched TESS data for planets and listed 122 candidates. We checked each one and recovered 104 as listed. Most of the other 18 show a real dip whose printed time is only slightly off, or are too faint for us to judge. This one showed nothing at its listed time, but a clear dip at another period.

## Methods
We folded the star's brightness at the listed period and start time, allowing for rounding. We then searched for the period that fits best, in seven TESS sectors and in light curves from two separate pipelines, SPOC and QLP.

## Results
One period stands clear of all others: 1.46451 days, at a signal-to-noise of 50. The dips are 0.272 ± 0.005% deep. Folded at 4.461 days, the SPOC light curves are flat in every sector.

Every other dip is slightly deeper, 0.298% against 0.246%. Allowing for slow noise in the data, that is about a 3-sigma difference. There is no second dip halfway between.

## Discussion
If the alternating depths are real, the object is probably a pair of stars circling every 2.93 days and eclipsing each other twice, not a planet. We can't say yet. A star 5.6 magnitudes fainter lies 3.6 arcseconds away, too close for TESS to separate. It could cause the whole signal by losing about half its light. TESS only places the source to about half a pixel, roughly 11 arcseconds.

A ground telescope could watch one dip and show which star fades. Two speed measurements would show whether the object is a planet or a star.

## Corrections
