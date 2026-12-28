---
id: v-sagittae-2083-merger-orbit-test
name: "V Sagittae, still on course for a 2083 merger"
short_description: "The star forecast to flare up as bright as Sirius around 2083 passes a new test, using 62 years of eclipses"
claim: "V Sagittae (12.34-hour eclipsing binary) was forecast in 2020 to merge in 2083 +/- 16 from its rate of brightening. Eclipse times from 1962 to 2024, including new ones from TESS in 2019, 2022 and 2024, fit an orbit that runs away in 2083 better than one shrinking at a steady rate (chi-squared 16.0 against 21.4 for 28 points). A steady orbit would do this by chance 3% of the time, or 9% with slow 7-minute wobbles, so this is a hint, not a detection. The orbit alone gives a runaway date of 2044 (68% range 2035 to 2065, 95% range 2030 to 2153). By 2035 the two cases differ by 17 minutes."
claim_type: measurement
status: candidate
kind: eclipsing-binary-period-change
uat:
- Cataclysmic variable stars
- Eclipsing binary stars
- Eclipsing binary minima timing method
- Stellar mergers
- Variable star period change
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/v-sagittae-2083-merger-orbit-test/timing.webp
  figure_caption: "Eclipse times compared with a steady spiral. The blue curve is a merger in 2083, dashed where it is a prediction."
coords:
  ra_deg: 305.06124
  dec_deg: 21.10289
  epoch_mjd: null
identifiers:
- V Sagittae (V Sge, Gaia DR3 1829046152689890560)
summary_rows:
- label: forecast tested
  value: "merger in 2083, give or take 16 years"
  dim: "Schaefer, Frank and Chatzopoulos 2020"
- label: verdict
  value: "still on course"
  dim: "a hint: 3 to 9% odds of a steady orbit doing this"
- label: date from the orbit alone
  value: "2044, 68% range 2035 to 2065"
  dim: "95% range 2030 to 2153"
- label: next test
  value: "eclipses 17 minutes early by 2035"
  dim: "about 9 minutes by 2030"
- label: data
  value: "106 published eclipse times and 5 TESS runs"
  dim: "1962 to 2024"
viewer_data: {}
reproduce:
  command: python3 findings/code/v-sagittae-2083-merger-orbit-test/v_sge_2083.py
  files:
  - path: findings/code/v-sagittae-2083-merger-orbit-test/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/v-sagittae-2083-merger-orbit-test/v_sge_2083.py
    label: The whole test, from light curves to dates
  - path: findings/code/v-sagittae-2083-merger-orbit-test/output.txt
    label: What it prints, with one choice changed at a time
  - path: findings/code/v-sagittae-2083-merger-orbit-test/published_minima.csv
    label: Published eclipse times, 1947 to 2020
  - path: findings/code/v-sagittae-2083-merger-orbit-test/tess_eclipses.csv
    label: Eclipse times measured here from TESS
  - path: findings/code/v-sagittae-2083-merger-orbit-test/get_tess.py
    label: Downloads the TESS images and rebuilds the light curves
  repo: null
  data_inputs: TESS full-frame images (MAST), the BAV Lichtenknecker Database and Table 1 of Smak (2022), all public
credit:
  observed_by: NASA TESS, and the observers listed in the BAV Lichtenknecker Database and by the AAVSO
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the test
data:
  survey: TESS and published eclipse timings
  release: TESS Sectors 14, 54, 55, 81 and 82
  usage_rules: Public archive data. TESS images are from MAST. Eclipse times are credited to the BAV Lichtenknecker Database and Smak (2022).
known_check:
  date: '2026-12-27'
  sources:
  - Schaefer, Frank and Chatzopoulos (2020), the 2083 forecast, poster and technical notes
  - Smak (2022), arXiv 2206.02177, who first reported that the shrinking is speeding up
  - Zang et al. (2022), MNRAS 511, 553, TESS and AAVSO timings, abstract only
  - Hakala et al. (2025), arXiv 2507.22637
  - arXiv and general web search
  - All entries of Skydex on 27 December 2026
  result: "The forecast and the first report of a speeding-up orbit are not ours. No earlier test of the 2083 date with the 2022 and 2024 TESS data was found."
reported_to: not yet
---

## Plain-language summary

Two stars called V Sagittae are spiralling together, and a 2020 forecast says they will merge around 2083 and shine as bright as Sirius for about a month. Eclipse times, a separate clock from the one used in the forecast, suggest it is still on course.

## Introduction

Schaefer, Frank and Chatzopoulos [forecast](https://aas.org/sites/default/files/2020-01/AAS235_Schaefer.pdf) a merger in 2083, give or take 16 years, from how fast the star is brightening. If they are right, the orbit should be shrinking about twice as fast in 2024 as in 1962. [Smak (2022)](https://arxiv.org/abs/2206.02177) found it speeding up, at 2.6 sigma, but did not test the date.

## Methods

We used 106 photoelectric and CCD eclipse times from 1962 to 2020, averaged by year, and measured new ones from five TESS observing runs in 2019, 2022 and 2024. We then compared a steady orbit with one whose shrinking grows as 1/(D - t), the shape of the forecast, where D is the merger date.

## Results

| Test | Steady orbit | Merger in 2083 | Best date |
| :--- | :--- | :--- | :--- |
| Main (chi-squared, 28 points) | 21.4 | 16.0 | 2044 |
| Without TESS | 17.3 | 14.0 | 2027 (edge of the search) |
| Only after 1985 | 11.7 | 12.3 | none |
| With eye and photographic timings | 54.1 | 49.4 | 2096 |

Simulated steady orbits fit 2083 this much better in 3% of cases, or 9% if the orbit also wobbles slowly by 7 minutes. The 95% range for the date is 2030 to 2153.

## Discussion

This is a hint, and it leans on the older timings: data after 1985 alone show no preference. It also assumes the orbit shrinks in step with the mass flowing between the stars, and Smak disputes the white-dwarf model behind the forecast.

In 2024 the eclipses first looked about 20 minutes early. Most of that came from a lopsided light curve, so we fit the lopsidedness separately and claim no sudden change.

If 2083 is right, eclipses should come about 9 minutes earlier than a steady orbit predicts by 2030 and 17 minutes by 2035. Small telescopes can check that.

## Corrections

None yet.
