---
id: "6562-takoyaki-binary-candidate"
name: "(6562) Takoyaki: a binary asteroid candidate"
short_description: "This asteroid seems to be two, orbiting every 31.2 hours with one deep and one shallow eclipse per orbit"
claim: "We propose that (6562) Takoyaki is two asteroids orbiting each other every 31.2 hours, not one turning that slowly. Its two dips per orbit are too short for one rock without deep hollows. The companion has not been seen directly, so this is a candidate."
claim_type: "follow-up"
kind: "binary asteroid candidate"
uat: ["Asteroid satellites", "Main belt asteroids", "Eclipses", "Light curves"]
moving: true
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-27"
viewer: "figure"
images: {"figure": "findings/assets/6562-takoyaki-binary-candidate/figure.png", "figure_caption": "Top: TESS brightness over one lap, against one smooth rock. Bottom: 3,606 readings the orbit never used, against its prediction."}
viewer_data: {}
identifiers: ["6562", "6562 Takoyaki", "1991 VR3"]
summary_rows: [{"label": "orbit", "value": "31.1914 +/- 0.0001 h"}, {"label": "reference deep dip", "value": "24 August 2028, 05:44 UT, +/- 0.5 h"}, {"label": "dips, TESS 2018", "value": "0.42 and 0.21 mag (second reduction: 0.31 and 0.21)"}, {"label": "sizes", "value": "about 3.5 and 1.6 km (from NEOWISE, 3.8 km for both together, and equal surfaces)"}, {"label": "separation", "value": "about 4.1 to 4.7 primary radii"}, {"label": "fast signal", "value": "2.28 h, 0.06 mag, matched by 0 of 1,000 shuffles"}, {"label": "next good view", "value": "mid-July to August 2028, V about 16.5-17"}]
reproduce: {"command": "python3 findings/code/6562-takoyaki-binary-candidate/check_dips.py", "files": [{"path": "findings/code/6562-takoyaki-binary-candidate/DETAILS.md", "label": "The details: every test, the spin, density and depths"}, {"path": "findings/code/6562-takoyaki-binary-candidate/check_dips.py", "label": "Compares the fixed orbit with the unused readings"}, {"path": "findings/code/6562-takoyaki-binary-candidate/check_spin.py", "label": "Searches TESS for the 2.28-hour signal"}, {"path": "findings/code/6562-takoyaki-binary-candidate/readings.csv", "label": "The 3,606 unused readings"}, {"path": "findings/code/6562-takoyaki-binary-candidate/tess_2018.csv", "label": "TESS 2018 light curve, folded"}, {"path": "findings/code/6562-takoyaki-binary-candidate/dip_times_2027_2028.csv", "label": "Every predicted dip in 2027 and 2028"}], "repo": null, "data_inputs": "TESS (Pál et al. 2020 light curve; 2020 images), ZTF, Gaia DR4, Minor Planet Center, JPL Horizons"}
credit: {"observed_by": "NASA TESS, ZTF, ESA Gaia, and the ATLAS, Catalina, Pan-STARRS, LINEAR and other surveys reporting to the Minor Planet Center", "measured_by": "Analysis and draft largely by Claude (Anthropic AI), directed by Naelis; not checked by a professional astronomer", "found_by": "Period first published by Pál et al. 2020; also McNeill et al. 2023, Vavilov & Carry 2025, Gaia DR4 (Cellino et al. 2026). Earlier ground light curve: F. Colas and R. Behrend, 2020. Binary interpretation and orbit: Naelis"}
data: {"survey": "TESS, ZTF, Gaia, MPC", "release": "public archive data", "usage_rules": "public"}
known_check: {"date": "2026-12-27", "sources": ["Johnston's Archive, main and possible lists (web copies updated 19 Dec and 30 Sep 2026)", "JPL", "LCDB", "Gaia DR3, FPR and DR4 satellite candidates", "VizieR", "Behrend's pages (web copy)", "Minor Planet Bulletin", "CBET titles", "arXiv", "DataCite", "Skydex"], "result": "We found no earlier report of a companion. Takoyaki is not in Johnston's Archive of asteroid companions, main or possible list (copies checked 27 December 2026). We could not search the full text of every paper."}
reported_to: "not yet"
---

## Plain-language summary
Takoyaki is an asteroid that fades twice every 31.2 hours, once by a quarter to a third and once by about a sixth. The fades are too short for one slowly turning rock, and the light also flickers every 2.28 hours, so we think it is two asteroids taking turns to block each other's light.

## Introduction
About one small asteroid in seven has a moon, both near Earth (Pravec & Harris 2007) and in the main belt (Pravec & Scheirich 2012), and when the two pass in front of each other, their light dips on a regular beat. Takoyaki's 31.2-hour beat was taken as one slow rotation (Pál et al. 2020), but its dips look more like those of a pair.

## Methods
We fitted two orbiting spheres to TESS and ZTF brightness data, then tested the result on Gaia and Minor Planet Center readings it had never used. As controls, we tried 145 wrong timings for the dips and shuffled the data behind the fast signal 1,000 times.

## Results
- **The dips are too short for one rock.** The deep one lasts 3.7 hours from start to finish. A smooth single rock would take about 15.6. The deep dip is also more than the companion alone could block; its shadow on the larger body adds the rest.
- **Something spins much faster.** Between the dips, the 2018 TESS light also rises and falls every 2.28 hours, far too fast for a body that turns once in 31. We shuffled the data 1,000 times, and chance never made a pattern nearly as strong.
- **The dips keep time.** Of 3,606 unused readings from 2000 to 2026, 956 fall in a predicted dip, and they fade on schedule. None of the wrong timings did as well. This shows the dips repeat, not what causes them.

## Discussion
Our simple model gives a density of 0.7 to 1.1 g/cm³, too low to hold a loose rubble pile together at a 2.28-hour spin. Either the spin is really 4.55 hours, twice as long, or the model is off.

The dips themselves are easier to check. **A telescope of 0.3 m or larger should show the deep ones,** about 0.5 mag, on 22 August 2028 at 22:32 UT (southern Africa), 24 August at 05:44 (Chile, southwestern United States) and 25 August at 12:56 (Australia, Japan). All the predicted times are attached.
