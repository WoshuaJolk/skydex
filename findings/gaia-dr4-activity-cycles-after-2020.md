---
id: gaia-dr4-activity-cycles-after-2020
name: "The waves behind Gaia DR4's candidate activity cycles hardly carry on in ZTF data after 2019"
short_description: On average, ZTF data after 2019 hardly follow the waves behind Gaia DR4's candidate activity cycles
claim: "For 1,154 isolated stars (G 13.5 to 17, waves of 0.004 mag or more) from Gaia DR4's list of candidate activity cycles, a wave with the listed period, fitted to Gaia's data, hardly predicts later brightness on average. While both telescopes watched, ZTF shows 0.59 ± 0.06 of the wave (main draw of 677 stars; 0.4 to 0.7 depending on sample, colour and program), in the next two years 0.09 ± 0.04, and after that, to October 2025, 0.00 ± 0.04. The same waves added to steady stars come back at 0.94 to 1.00. Listed periods of 190 to 330 days are hardly seen even at the same time (0.13 ± 0.06)."
claim_type: archival audit
kind: test of candidate stellar activity cycles
uat:
- Stellar activity
- Stellar magnetic fields
- Variable stars
- Light curves
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-activity-cycles-after-2020/figure.webp
  figure_caption: 'Top and middle: two stars, picked as clear examples (Gaia DR4 4505412210968985856 and 188532983939886976). Bottom: average share of the wave in ZTF, main sample.'
coords: null
identifiers:
- Gaia DR4 vari_rotation_modulation cycle_period
summary_rows:
- label: Both telescopes watching (2018 to 2019)
  value: 0.59 ± 0.06 of the wave
  dim: 0.4 to 0.7 depending on sample, colour and program
- label: Next two years
  value: 0.09 ± 0.04
  dim: added steady wave 0.99
- label: Later, to October 2025
  value: 0.00 ± 0.04
  dim: added steady wave 0.94
- label: Listed at 190 to 330 days
  value: 0.13 ± 0.06, even at the same time
  dim: a quarter of the DR4 list
reproduce:
  command: 'cd findings/code/gaia-dr4-activity-cycles-after-2020/ && uv run --with numpy,pandas python check.py'
  files:
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/README.md
    label: What each file is, what was planned, what changed
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/check.py
    label: The shares, errors and star counts on this page
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/stars.csv
    label: The stars and their shares
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/example_stars.csv
    label: Light curves of the two stars in the figure
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/measure.py
    label: How a share is measured
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/run_all.py
    label: From raw light curves to stars.csv (needs the raw data)
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/cycle_lengths.py
    label: Simulated cycles of uneven length (needs the raw data)
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/cycle_lengths.csv
    label: Result of that simulation
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/still_changing.py
    label: Test that the stars still change after 2019 (needs the raw data)
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/still_changing.csv
    label: Result of that test
  - path: findings/code/gaia-dr4-activity-cycles-after-2020/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public light curves from Gaia DR4 and ZTF. They are attached for two stars only.
credit:
  observed_by: ESA Gaia (DPAC); ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The cycle list is by Distefano et al. 2026 (arXiv:2612.02744), who call its entries candidates, found no more agreement with Kepler, ZTF and ASAS-SN period lists than expected by chance, and warn about the longest periods. Bayraktar (2026-12-24, Zenodo 25595717) showed from Gaia alone that the observing calendar has left a mark on the listed periods.'
data:
  survey: Gaia DR4; ZTF
  release: Gaia DR4 epoch photometry and vari_rotation_modulation; ZTF light curves to October 2025, through the SNAD service
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves through SNAD (Malanchev et al. 2023).'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex entries and follow-ups (copy of 2026-12-28) and pull requests
  - ADS full text, arXiv, web search, GitHub repositories and code, the ag8 SCI archive
  - Our index of December 2026 Zenodo records on astronomy (complete to 04:30 UTC on 27 December)
  result: 'We found no comparison of the DR4 cycle candidates with the later brightness of the same stars. Distefano et al. 2026 compared periods with other period lists. Bayraktar 2026 tested the list against the observing calendar with Gaia data only, and writes that this does not show how many periods do not belong to the stars.'
reported_to: not yet
---

## Plain-language summary
The Sun's activity rises and falls in a cycle of about 11 years. Gaia's latest release lists 3.1 million stars that may have shorter cycles, because their brightness seemed to rise and fall like a wave. We checked 1,154 of them with another telescope, the Zwicky Transient Facility (ZTF) in California, which kept watching for almost six more years. The stars go on changing, but on average they hardly follow the wave any more.

## Introduction
Distefano et al. (2026), who made the list, call its entries candidates. They compared the periods with three other surveys, found no more agreement than expected by chance, and write that this need not mean the changes are false. Bayraktar (2026) found that Gaia's observing calendar has left a mark on the periods. We add a test of the brightness itself, during and after the Gaia data.

## Methods
We fitted a wave with the listed period to each star's Gaia visits and measured how much of it ZTF shows in step: 1 is the whole wave, 0 none. Gaia's own points of 2018 and 2019 are part of the fit, so the first window is not independent of it; only the later two are a forecast. Stars were drawn at random: isolated, G 13.5 to 17, north of declination -25°, wave at least 0.004 mag (half of peak to peak). We left out periods of 330 to 400 days, too close to ZTF's yearly gaps. The table gives the main draw (677 stars), weighted to the mix of such stars on the list.

## Results

| Listed period | Both watching | Next two years | Later |
| :--- | :--- | :--- | :--- |
| 190 to 330 days | 0.13 ± 0.06 | 0.04 ± 0.05 | 0.00 ± 0.04 |
| 400 to 600 days | 0.55 ± 0.10 | 0.02 ± 0.08 | 0.01 ± 0.08 |
| 600 to 1,430 days | 0.77 ± 0.09 | 0.13 ± 0.06 | 0.00 ± 0.05 |

Two further random draws agree (144 and 225 stars; the second has no periods of 400 to 600 days). In the first, the steady stars for the 37 short-period stars are off while both watched (0.54 ± 0.16), so that small group proves nothing. Another 111 stars were drawn only among waves of 0.015 mag or more; with three stars drawn twice, that makes 1,154. So the waves above 600 days are mostly real changes in the star's light, but little or none of the wave carries on in step. At 400 to 600 days the result depends on size: waves of 0.015 mag or more (48 stars, all draws) show only 0.17 ± 0.06 while both watched.

| Ruled out | Test |
| :--- | :--- |
| ZTF cannot see such small waves | The same waves, added to steady stars with the errors of the period included, come back at 1.00, 0.99 and 0.94 |
| ZTF's own drifts | Steady stars show 0.02, 0.03 and 0.02 |
| Faults in the method | 15 red giants, picked for regular pulsations, all still showed more than half of their wave in the next two years |
| Slightly uneven cycles | Simulated cycles above 600 days whose length varies by 30% (no noise) keep 0.50 in the next two years, about 0.4 when scaled to the 0.77 above; the stars show 0.13 ± 0.06 |

## Discussion
This does not show that the stars lack cycles: very irregular ones could look the same. A small part may also stay in step for the first two years (0.09 ± 0.04 over all periods). But for stars like these, a wave with the listed period says little about later brightness, and ZTF hardly sees the waves listed below 330 days at all. Why those fail is open.

**Not tested:** smaller waves (a third of comparable stars), crowded, brighter or fainter stars, and the far south. Most waves are too small to judge star by star; the results are averages.
