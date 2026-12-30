---
id: ogle-gd-ecl-262255-period-decrease
name: Five yearly period measurements for OGLE-GD-ECL-262255
short_description: A second look at Flink’s data suggests the orbit shortened by two minutes in four years.
claim: Yearly fits to Ludvig Flink’s ATLAS photometry give a period change of −125 ± 29 s for OGLE-GD-ECL-262255 from 2022 to 2026. This reanalysis of the same observations supports the candidate departure from the earlier trend that Flink reported.
claim_type: reanalysis
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Variable star period change
- Contact binary stars
moving: false
discoverer: Erich Hixson (@gostorm21)
discovered_date: '2026-12-30'
credit:
  observed_by: ATLAS (University of Hawaiʻi and NASA), via CATCH. OGLE and ESA Gaia supplied the binary identification.
  measured_by: Ludvig Flink released the ATLAS photometry and reported the shortening and possible timing change. This entry measures the period separately in each year of his data.
  found_by: Erich Hixson (@gostorm21) used Claude for the initial search and Codex for the literature check, refits and draft.
data:
  survey: ATLAS
  release: Flink (2026), version 1, 10.5281/zenodo.25596448, with the timing discussion in version 2, 10.5281/zenodo.25666165.
  usage_rules: ATLAS tables adapted from Ludvig Flink’s archive under CC BY 4.0. See README.md for sources and changes.
known_check:
  date: '2026-12-30'
  sources:
  - Skydex findings, follow-ups and hunts
  - OGLE Galactic disk eclipsing binaries, Gaia DR3, SIMBAD, AAVSO VSX via VizieR and ExoFOP-TESS
  - OpenAlex, Zenodo and arXiv
  result: Known eclipsing binary. Flink reported the period decrease on December 24 and revisited the late timing shift on December 26. No matching Skydex entry found in the search. The contribution here is a test with no shared phase across years.
reported_to: not yet
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 65
  survey: auto
coords:
  ra_deg: 197.384399
  dec_deg: -64.712598
  epoch_mjd: null
identifiers:
- OGLE-GD-ECL-262255
- Gaia DR3 5859014138355634048
- TIC 964683655
- VSX 5060531
- VIRAC2 16174520002660
summary_rows:
- label: Period change
  value: −125 ± 29 s
  dim: 2026 minus 2022
- label: Earlier trend predicts
  value: −47 s
  dim: at the same mean dates
- label: Sample
  value: 1,986 measurements
  dim: 448 distinct dates in five years
reproduce:
  command: python3 findings/code/ogle-gd-ecl-262255-period-decrease/refit.py chart.csv
  files:
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/README.md
    label: Method, controls, limitations and data credits
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/refit.py
    label: Yearly and joint period fits with resampling tests
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/atlas.csv
    label: Compact version of Flink’s neighbor-modeled ATLAS photometry
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/apertures.csv
    label: Alternative aperture measurements for comparison
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/extract.py
    label: Rebuild both input tables from the public archive
  - path: findings/code/ogle-gd-ecl-262255-period-decrease/chart.csv
    label: Periods, errors and earlier model predictions
  data_inputs: https://doi.org/10.5281/zenodo.25596448
viewer_data:
  plot:
    made_from: {"file": "findings/code/ogle-gd-ecl-262255-period-decrease/chart.csv", "x": "epoch", "y": ["period"], "line": ["reference"], "err": "error"}
    mode: "scatter"
    x_label: "Mean Julian year"
    y_label: "Orbital period (seconds)"
    series:
      - label: "ATLAS annual fit"
        style: points
        points:
          [[2022.341, 135410.47, 20.51], [2023.321, 135356.06, 20.35], [2024.354, 135330.28, 21.36], [2025.367, 135304.64, 17.14], [2026.266, 135285.74, 20.7]]
      - label: "Flink 2010–23 trend"
        style: line
        points:
          [[2022.341, 135376.79], [2026.266, 135329.65]]
---

## Plain-language summary

Ludvig Flink made his measurements public, letting us check the change he reported without counting eclipses between observing seasons. Measuring each year separately, we find that the stars appeared to take about two minutes less to circle each other in 2026 than in 2022.

## Introduction

[Flink’s original study](https://doi.org/10.5281/zenodo.25596448) found that the orbital period of this [OGLE binary](https://www.astrouw.edu.pl/ogle/ogle4/OCVS/gd/ecl/) shortened by 12.0 ± 0.3 seconds per year from 2010 to 2023. His [revised note](https://doi.org/10.5281/zenodo.25666165) describes eclipses arriving about five hours earlier than that trend predicted by mid-2026, prompting us to measure how much the length of one orbit changed.

## Methods

We split Flink’s 1,986 ATLAS measurements by Julian year and fitted a wave with two dips per 1.57-day orbit, letting the period, phase and amplitude vary freely between years. We used the archive’s weights and refitted its corrections for observing conditions. To estimate statistical errors, we randomly flipped the signs of the residuals in day-long blocks and repeated the search 2,000 times.

## Results

The fitted period fell by **125 ± 29 seconds** between the first and last years, compared with 47 seconds predicted from Flink’s earlier trend at the same mean dates. The five estimates give a slope of −30.4 ± 6.4 seconds per year, or −24.0 ± 9.3 if we leave out 2022. When we simulated the earlier trend at the actual observation times, 13 of 2,000 trials gave a slope this steep or steeper in the same direction.

| Mean year | ATLAS period (seconds) | Earlier trend (seconds) |
| --- | ---: | ---: |
| 2022.34 | 135,410 ± 21 | 135,377 |
| 2023.32 | 135,356 ± 20 | 135,365 |
| 2024.35 | 135,330 ± 21 | 135,353 |
| 2025.37 | 135,305 ± 17 | 135,340 |
| 2026.27 | 135,286 ± 21 | 135,330 |

## Discussion

We recover a decline at both sites and after fitting a nearby binary’s 1.46653-day signal, with most of the evidence coming from the orange filter. Our yearly fits do not reliably recover it with cyan alone, equal weights or some alternative ways of measuring the blended light, so the statistical errors understate the uncertainty. These data cannot predict a merger, but sharper observations of both eclipses in 2027 could help distinguish a single drop from a sustained faster decline.

