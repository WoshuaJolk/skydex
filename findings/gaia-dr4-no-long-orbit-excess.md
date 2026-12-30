---
id: gaia-dr4-no-long-orbit-excess
name: "No confirmed surplus of long orbits among heavy unseen companions (Gaia DR4)"
batch_count: 43
short_description: "A first group of stars hinted at extra long orbits around heavy unseen objects; a fresh group did not show it"
claim: "Among Gaia DR4 stars with an unseen companion of at least 1.4 Msun on a 1.1-10 yr orbit, a first sample had 17 of 28 periods beyond 4.38 yr where a published period law (index -0.75) predicts 8.1. A separate sample, tested once under rules fixed beforehand, had 5 of 15 against 5.4 expected (one-sided p = 0.68), so the surplus is not confirmed. A mild surplus is not ruled out."
claim_type: null-result
kind: null-result
uat:
- Astrometric binary stars
- Compact objects
- Neutron stars
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: First group
  value: 17 of 28 beyond 4.38 yr
  dim: 8.1 expected; this is where the pattern was noticed
- label: Fresh group
  value: 5 of 15 beyond 4.38 yr
  dim: 5.4 expected; one test, rules fixed first, p = 0.68
- label: Period index, fresh group
  value: -0.65 (-1.55 to 0.25)
  dim: published value -0.75
- label: How common (first group's star type)
  value: 5.7 per million (3.8-8.2)
  dim: if the companions are like neutron stars; candidates, not confirmed
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-no-long-orbit-excess/chart.csv", "x": "period_yr", "y": ["first", "fresh"], "line": ["expected"]}
    mode: "scatter"
    x_label: "Orbital period (years)"
    y_label: "Share of stars with a shorter period (%)"
    series:
      - label: "First group (28 stars)"
        style: points
        points:
          [[1.5, 3.6], [2, 7.1], [2.5, 14.3], [3, 21.4], [3.5, 28.6], [4, 35.7], [4.5, 39.3], [5, 42.9],
           [5.5, 50], [6, 53.6], [6.5, 64.3], [7, 64.3], [7.5, 75], [8, 85.7], [8.5, 96.4], [9, 100],
           [9.5, 100], [10, 100]]
      - label: "Fresh group (15 stars)"
        style: points
        points:
          [[1.5, 0], [2, 13.3], [2.5, 20], [3, 46.7], [3.5, 60], [4, 66.7], [4.5, 66.7], [5, 66.7],
           [5.5, 80], [6, 86.7], [6.5, 86.7], [7, 93.3], [7.5, 93.3], [8, 100], [8.5, 100], [9, 100],
           [9.5, 100], [10, 100]]
      - label: "Expected from the published law"
        style: line
        points:
          [[1.5, 10.1], [2, 23.3], [2.5, 33.2], [3, 48.1], [3.5, 52.2], [4, 57.9], [4.5, 67.3], [5, 79.6],
           [5.5, 81.6], [6, 83], [6.5, 83.9], [7, 86], [7.5, 92.2], [8, 94.3], [8.5, 96.2], [9, 97.9],
           [9.5, 100], [10, 100]]
  export_pill: "43 stars · Gaia DR4 · surplus not confirmed"
reproduce:
  command: python3 findings/code/gaia-dr4-no-long-orbit-excess/reproduce.py
  files:
  - path: findings/code/gaia-dr4-no-long-orbit-excess/chart.csv
    label: The numbers in the chart
  - path: findings/code/gaia-dr4-no-long-orbit-excess/reproduce.py
    label: Rebuilds the period test and the chart
  - path: findings/code/gaia-dr4-no-long-orbit-excess/stars.csv
    label: The 43 stars with orbits and masses
  - path: findings/code/gaia-dr4-no-long-orbit-excess/recovered_injections.csv
    label: Simulated companions that the search recovered
  - path: findings/code/gaia-dr4-no-long-orbit-excess/protocol.md
    label: Rules, changes and results as they were written down
  repo: null
  data_inputs: Gaia DR4 epoch astrometry, gaia_source and two-body orbit tables (ESA Gaia archive)
credit:
  observed_by: ESA Gaia / DPAC
  measured_by: ESA Gaia DPAC (epoch data and orbits); independent refit by the submitter
  found_by: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis
data:
  survey: Gaia
  release: DR4
  usage_rules: Public ESA Gaia archive data; credit ESA/Gaia/DPAC
known_check:
  date: '2026-12-29'
  sources:
  - arXiv 2610.00454 (period law, rate and eccentricities from Gaia DR3)
  - arXiv 2612.15890 (eccentric heavy companions in DR4)
  - arXiv 2405.00089 (neutron star candidates from DR3)
  result: "The rate and the high eccentricities were already published and are not claimed as new. arXiv 2610.00454 covers periods of 100-1,600 days and says longer ones are not constrained; that is the range tested here. All 43 stars already have an orbit in DR4, and some are on published candidate lists; none is claimed as a discovery."
reported_to: not yet
---

## Plain-language summary
Some stars circle a heavy object that nobody can see, and in our first group of them, long orbits of more than about four years looked twice as common as expected. We then checked a fresh group of stars, and the surplus was not there.

## Introduction
Earlier work with Gaia DR3 found that such companions become rarer toward longer periods, but could not test periods beyond about 4.4 years. DR4's longer time span can.

## Methods
We refitted raw DR4 epoch astrometry of stars with G = 13-16 and kept companions with a best mass of at least 1.4 Msun and a 3-sigma minimum of at least 1.0 Msun. The first group has absolute magnitudes of 5-8.5, the fresh group 4-5, so no star is in both. Simulated companions added to real epoch data (699 and 300) gave the numbers expected from the published law. The test for the fresh group was fixed before its periods were looked at, and it was run once.

## Results

| | Stars | Beyond 4.38 yr | Expected | Period index (95% range) |
|---|---|---|---|---|
| First group | 28 | 17 | 8.1 | 1.00 (0.25 to 1.85) |
| Fresh group | 15 | 5 | 5.4 | -0.65 (-1.55 to 0.25) |

The first group's surplus had already failed one of our own checks: leaving out the stars seen before the question was asked removes it (index 0.05, -1.10 to 1.30). The fresh group agrees with the published law.

## Discussion
- **What the test could see:** if the index were 1.0, as in the first group, a sample of 15 would pass the test 80% of the time. For a mild surplus (index 0.25) it would pass only 35% of the time, so that is still possible.
- **Different stars:** the fresh group's stars are somewhat heavier. The two groups do not differ significantly (Fisher p = 0.12), but a surplus only around lighter stars is not excluded.
- **Changes on the way:** the period question was added after 18 of the first 28 stars had been seen. The attached protocol lists every change.
- **Limits:** the companions are candidates, and some may be heavy white dwarfs. Host masses come from brightness alone. Companions for which DR4 published no orbit can be missed.
- **Decisive test:** the same fixed test on a larger sample, for example fainter stars.
- Claude Code (Anthropic) did this analysis, and no astronomer has checked it.
