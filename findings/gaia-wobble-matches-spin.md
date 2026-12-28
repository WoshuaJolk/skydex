---
id: gaia-wobble-matches-spin
name: "Gaia's asteroid wobbles often match the spin: 110 of 335 possible pairs, where chance gives 26 to 36"
short_description: 110 of 335 possible asteroid pairs with a known spin wobble at half, one or two times the spin period
claim: 'Of 335 asteroids on the Gaia DR4 list of astrometric binary candidates with a catalogued rotation period, 110 have a published wobble period within 5% of the spin period (76), half of it (25) or twice it (9); chance gives 26 to 36. Above 30 km it is 65 of 106 (chance 12 to 21). The pattern of Gaia''s visits does not explain the half-period cases: a wobble injected at the spin period comes back at half of it in 0.4% of trials, at most 4.5% for any one of the 25. Whether a turning uneven body or a moon in step with the spin causes a given wobble stays open.'
claim_type: statistical test of a published candidate list
kind: asteroid binary candidates against rotation
uat:
- Asteroids
- Asteroid satellites
- Asteroid rotation
- Astrometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-wobble-matches-spin/figure.webp
  figure_caption: 'Top: published wobble period divided by spin period (three asteroids fall outside the plot; bar edges differ slightly from the 5% rule of the text). Bottom: matches at half, one or two times the spin, by size.'
identifiers:
- Gaia DR4 astrometric_satellite_detections
summary_rows:
- label: Wobble period within 5% of the spin, half of it or twice it
  value: 110 of 335 asteroids
  dim: chance gives 26 to 36
- label: Same as the spin / half of it / twice it
  value: 76 / 25 / 9
  dim: chance gives 10 to 20 / 6 to 10 / 7 to 10
- label: Larger than 30 km
  value: 65 of 106
  dim: chance gives 12 to 21
- label: Injected wobble at the spin period found at half of it
  value: 0.4% of trials
  dim: at most 4.5% for any one of the 25 half-period asteroids
reproduce:
  command: 'cd findings/code/gaia-wobble-matches-spin/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/gaia-wobble-matches-spin/README.md
    label: What each file is, the method, every test
  - path: findings/code/gaia-wobble-matches-spin/candidates.csv
    label: The 335 asteroids, with wobble, spin and match
  - path: findings/code/gaia-wobble-matches-spin/measure.py
    label: Makes every number of the page
  - path: findings/code/gaia-wobble-matches-spin/results.json
    label: Its output
  - path: findings/code/gaia-wobble-matches-spin/visits.csv
    label: Gaia visits used in the injection test
  - path: findings/code/gaia-wobble-matches-spin/build_tables.py
    label: Makes the two tables from the public files
  - path: findings/code/gaia-wobble-matches-spin/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Two tables made from public Gaia DR4 tables and the Asteroid Lightcurve Database. The command takes about 2 minutes.
credit:
  observed_by: ESA Gaia (DPAC); the observers of the light curves collected in the Asteroid Lightcurve Database
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The coincidence itself was known: Liberato et al. 2024 and 2026, Gaia Collaboration, Tanga et al. 2026, and Durech & Hanus 2026 show it.'
data:
  survey: Gaia DR4; Asteroid Lightcurve Database (LCDB)
  release: gaiadr4.astrometric_satellite_detections and sso_observation; LCDB of 2023 October 1
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). LCDB: Warner, Harris & Pravec 2009, Icarus 202, 134, updated 2023 October 1; only the periods, quality codes and diameters used here are repeated.'
known_check:
  date: '2026-12-28'
  sources:
  - ADS, arXiv, a local index of Zenodo records (to 2026-12-27), GitHub, VizieR (keyword search, only general Gaia tables came back), local copies of 22 public result archives, Skydex entries and pull requests
  - 'Read for this effect: Liberato et al. 2024 (arXiv:2406.07195) and 2026 (arXiv:2605.22702), Gaia Collaboration, Tanga et al. 2026 (arXiv:2612.04628), Durech & Hanus 2026 (arXiv:2610.06082), Lallemand et al. 2026 (arXiv:2606.13353)'
  result: 'The first four papers plot the coincidence, the fifth notes it for single asteroids. We found no count against chance and no injection test of the half-period cases. The Skydex entry repsolda-wobble-interpretation reports the half-period match for one asteroid, (906) Repsolda, of the earlier Gaia list.'
reported_to: not yet
---

## Plain-language summary
Gaia sees some asteroids shift back and forth, usually by about a thousandth of an arcsecond, which can betray a moon. In one of three such asteroids with a known spin, the wobble period is close to the spin period, half of it or twice it. That is three to four times as often as chance would give. A moon locked to the spin can do that, but so can a single lumpy body as it turns, so a match alone does not show a moon.

## Introduction
The Gaia Collaboration (Tanga et al. 2026) lists 718 asteroids with such wobbles: 705 candidate pairs and 13 known ones. That many wobbles match the spin was known. Liberato et al. (2024, 2026) saw it in earlier Gaia lists and note that in large asteroids a single uneven body can cause it; Ďurech & Hanuš (2026) plotted it with their own spins. For DR4, Tanga et al. link the peak at the spin period mainly to moons in step with the spin, with about 20% likely to be single bodies of large apparent size, and call the one at half of it most likely an alias, as Liberato et al. (2024) had suggested. We took alias to mean a false period made by the timing of the visits, the sense in which Liberato et al. (2024) use the word for (2871) Schober. We add the count against chance, a table of the asteroids, and a test of that alias.

## Methods
We took each asteroid's most significant wobble and its spin from the Asteroid Lightcurve Database (quality 2 or better), and counted matches within 5%. Chance comes from wrong spins drawn in three ways. For the alias test we put artificial wobbles at the spin period into Gaia's real visits, with the real scatter, and searched for the period again.

## Results

| Asteroids | Match | Chance |
|---|---|---|
| All 335 | 110 | 26 to 36 |
| Wobble = spin | 76 | 10 to 20 |
| Wobble = half the spin period | 25 | 6 to 10 |
| Wobble = twice the spin period | 9 | 7 to 10 |
| Above 30 km (106) | 65 | 12 to 21 |
| 10 to 30 km (110) | 37 | 8 to 11 |
| Below 10 km (119) | 8 | 6 to 7 |

At twice the spin period, and below 10 km, the counts are close to chance. The largest that match are (10) Hygiea, (532) Herculina and (488) Kreusa. Some asteroids are listed for more than one date. Of those that match at the spin or half of it, 29 of 69 other dates match again; of those that do not, but turn slowly enough (7 hours or longer), 10 of 66.

## Ruled out

| Explanation | Why not |
|---|---|
| Chance | At most 59 matches in 20,000 swaps of the spins |
| Half-period cases are aliases, made by the timing of the visits | An injected wobble at the spin period, as a sine or a round orbit, returns at half of it in 0.3 to 0.4% of trials; at most 4.5% for any one of the 25. Four other versions of the test gave 0.1 to 0.8%, at most 5% |
| The catalogue spin of the half-period cases is twice the true one | 18 of the 25 have one of the two best quality grades (3- or 3), where such an error is unlikely; chance gives 4 to 6 with these grades |
| Gaia positions that shift with brightness, by the same rule for all asteroids | The mean shift for the 25 is -0.3 ± 0.5 thousandths of an arcsecond per magnitude, and about 6 is needed |

## Limits
- A match does not rule out a moon. (720) Bohlinia, which matches at twice its spin, is a known pair, and one abstract counts (542) Susanna, which matches at its spin, as another (Kruhlyi et al., EPSC 2026-1126). (206) Hersilia, which matches in the earlier Gaia list, dimmed a star twice for one observer, as two bodies or a contact binary could (Lallemand et al. 2026).
- We compared wobbles with published asteroid shapes; this could not separate the two causes.
- Some of the 110 match by chance, and we cannot say which.
- The alias test does not show what makes the half-period cases; that is open. It also fails to reproduce one halving in the same list. For the suspected pair (1967) Menzel, Gaia gives 31.9 hours, about half of the 63 found from its brightness (Monteiro et al. 2026). Liberato et al. (2026) blame the short run of visits, here 48 hours, but a 63-hour wobble put into that run came back near half in at most 1 of 2,000 trials. For each of the 25, the run is longer than one spin.
- The listed wobble periods stop at 7 hours, so of the 118 asteroids that spin faster, none could match at half the spin period and only one at the spin. Of the other 217, 107 match (chance 22 to 35).
- Our simpler search returns the published period for 277 of the 335 asteroids, and for 20 of the 25 half-period ones.
