---
id: asteroid-positions-wrong-times
name: "Wrong times in the archive of old asteroid positions: 713 confirmed, 195 probable"
batch_count: 908
short_description: "Old measurements of asteroids are filed under a wrong time, often exactly one or two hours off"
claim: "In the archive of the Minor Planet Center, 908 positions of 524 asteroids, measured from 1860 to 1992, fit today's orbits once the printed time is changed, often by exactly one or two hours. For 713 of them a second witness supports the change; 195 are probable. We list the time that fits for each one."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Asteroids
  - Astrometry
  - Astronomy databases
  - Photographic astrometry
moving: false
discoverer: "Maxime Alay-Eddine (@tarraschk)"
discovered_date: "2026-12-29"
status: candidate
viewer: data-plot
identifiers:
  - MPCAT-OBS
  - "Observatory codes 095, 086, 073, 839, 330, 809 and 70 others"
summary_rows:
  - label: Confirmed
    value: "713 positions"
    dim: "218 cases with a second witness: another asteroid of the same night, a whole series from Odessa, the observatory's plate log, or the same measurement in another publication"
  - label: Probable
    value: "195 positions"
    dim: "142 cases: an asteroid needs a whole number of hours or a whole day"
  - label: Control
    value: "2 to 6 cases, not 293"
    dim: "found by the same rules when the direction of every miss is turned by 60 to 300 degrees, which destroys a real time error (without Odessa and the double publications, for which there is no such control)"
  - label: Thrown out by AstDyS
    value: "888 of 908"
    dim: "positions that this public service for asteroid orbits rejects; for 27 of the lines the archive also has the right time"
  - label: Longer orbits
    value: "18 asteroids"
    dim: "a corrected position is older than any that AstDyS uses, by up to 38 years"
  - label: On the same plates
    value: "66 more"
    dim: "positions of other asteroids that share these errors, too slightly off to be counted; listed apart"
reproduce:
  command: "python3 findings/code/asteroid-positions-wrong-times/verify.py"
  files:
    - path: findings/code/asteroid-positions-wrong-times/changes.csv
      label: The numbers in the chart
    - path: findings/code/asteroid-positions-wrong-times/positions.csv
      label: "The 908 positions: printed and corrected time, evidence, distance from JPL Horizons before and after"
    - path: findings/code/asteroid-positions-wrong-times/cases.csv
      label: "The 360 cases: measured change with its uncertainty, the tests, the witness, height of the Sun"
    - path: findings/code/asteroid-positions-wrong-times/same_plate.csv
      label: "66 more positions with the same printed times that share the error"
    - path: findings/code/asteroid-positions-wrong-times/RULES.md
      label: Rules of the test, when they were made, and how to read the tables
    - path: findings/code/asteroid-positions-wrong-times/verify.py
      label: Offline check of the numbers in this entry
    - path: findings/code/asteroid-positions-wrong-times/published_twice.csv
      label: Wrong lines that the archive has a second time under another time
    - path: findings/code/asteroid-positions-wrong-times/odessa.csv
      label: Best change of the time for every position from Odessa, 1945 to 1950
    - path: findings/code/asteroid-positions-wrong-times/one_asteroid.csv
      label: All cases with one asteroid, also those that aren't counted
    - path: findings/code/asteroid-positions-wrong-times/controls.csv
      label: What the controls find
    - path: findings/code/asteroid-positions-wrong-times/counts.json
      label: Size of the search, and how many cases each rule leaves out
    - path: findings/code/asteroid-positions-wrong-times/fetch.py
      label: Step 1, downloads the archive, orbits and plate logs
    - path: findings/code/asteroid-positions-wrong-times/search.py
      label: Step 2, the search and its controls
    - path: findings/code/asteroid-positions-wrong-times/tables.py
      label: Step 3, second witnesses, controls, JPL Horizons, AstDyS, tables
    - path: findings/code/asteroid-positions-wrong-times/logs.py
      label: The plate logs and the other asteroids of the night
    - path: findings/code/asteroid-positions-wrong-times/ephem.py
      label: Where the asteroids stood
    - path: findings/code/asteroid-positions-wrong-times/integrate.c
      label: Orbit integrator used by ephem.py
  data_inputs: "Minor Planet Center: NumObs.txt.gz of 3 June 2026 (9,109,431,211 bytes) and the list of observatory codes; JPL Small-Body Database, DE440 and Horizons; AstDyS; Wide-Field Plate Database (Tsvetkov et al.) and Heidelberg plate list, both at the GAVO data centre; all read 2026-12-29"
credit:
  observed_by: "The observers of 76 observatories, archived by the IAU Minor Planet Center"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine"
data:
  survey: "Observation archive of the IAU Minor Planet Center (MPCAT-OBS), numbered asteroids"
  release: "File of 3 June 2026; every listed line compared with the live database on 29 and 30 December 2026"
  usage_rules: "Public data; acknowledge the IAU Minor Planet Center. Tables CC BY 4.0, code MIT."
known_check:
  date: "2026-12-30"
  sources:
    - "Live database of the Minor Planet Center (observations API): all 908 lines are there, unchanged"
    - "Skydex index of 30 December: all entries of this hunt, and every entry and follow-up that uses the MPC archive"
    - "Lists of corrected observations in the Minor Planet Circulars, as far as web searches show them, and the site of the ALE project (ale-astrometry.org)"
    - "Pages of Bill Gray's program Find_Orb and its mailing list (projectpluto.com), and of the ADAM project at Berkeley"
    - "arXiv, OpenAlex and web searches"
  result: "That old positions can carry a wrong hour or day is well known. Bill Gray wrote on the Find_Orb list in 2013 that such errors are commonly a whole number of hours, and his program splits every miss into a part along the path (time) and one across it. The Minor Planet Center corrects cases when somebody notices them; its circulars list them with notes like 'time corrected by -2 hours'. The ALE project of Gareth V. Williams, which adds old observations to the archive, names whole hours and dates among the corrections it applies. A student project of the Asteroid Institute and Berkeley, prompted by wrong times of a modern camera, set out in 2023 to look for such errors; we found no list of results. We found no search of the whole archive and no list of the errors that are left. The circulars could be read only in part, so some of these lines may have been corrected there and not in the archive. Nearest works: asteroid-station-time-offsets on Skydex and Farnocchia et al. 2022 (seconds, modern stations), Veres et al. 2017 (timing of modern surveys), Goffin 2014 (old positions used to weigh asteroids; mentions no corrected times). NASA ADS was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/asteroid-positions-wrong-times/changes.csv", "x": "change_hours", "line": ["nights", "nights_by_chance"]}
    mode: "scatter"
    x_label: "Change of the printed time that fits (hours)"
    y_label: "Nights"
    series:
      - label: "Nights with one asteroid that fits"
        style: line
        points:
          [[-6.5, 1], [-6.4, 0], [-5.1, 0], [-5, 1], [-4.9, 0], [-2.7, 0], [-2.6, 1], [-2.5, 0],
           [-2.4, 3], [-2.3, 0], [-2.2, 1], [-2.1, 5], [-2, 15], [-1.9, 3], [-1.8, 0], [-1.7, 2],
           [-1.5, 2], [-1.4, 3], [-1.3, 1], [-1.2, 3], [-1.1, 10], [-1, 56], [-0.9, 11], [-0.8, 7],
           [-0.7, 19], [-0.6, 6], [-0.5, 15], [-0.4, 7], [-0.3, 11], [-0.2, 4], [-0.1, 0], [0.1, 0],
           [0.2, 1], [0.3, 4], [0.4, 11], [0.5, 14], [0.6, 12], [0.7, 9], [0.8, 10], [0.9, 23],
           [1, 47], [1.1, 8], [1.2, 2], [1.3, 2], [1.4, 1], [1.5, 2], [1.6, 0], [1.7, 1],
           [1.8, 0], [1.9, 4], [2, 13], [2.1, 1], [2.2, 0], [2.3, 0], [2.4, 2], [2.5, 1],
           [2.6, 2], [2.8, 0], [3.8, 0], [3.9, 1], [4, 1], [4.1, 0], [6.5, 0]]
      - label: "The same search with the offsets turned (chance)"
        style: line
        points:
          [[-6.5, 0], [-5.1, 0], [-5, 0.17], [-4.9, 0.17], [-4.8, 0], [-3.9, 0], [-3.8, 0.17], [-3.7, 0],
           [-3.6, 0], [-3.5, 0.17], [-3.4, 0], [-3.1, 0], [-3, 0.17], [-2.9, 0], [-2.7, 0], [-2.6, 0.17],
           [-2.5, 0], [-2.4, 0.17], [-2.3, 0.33], [-2.2, 0], [-2.1, 0.17], [-2, 0], [-1.8, 0], [-1.7, 0.17],
           [-1.6, 0], [-1.5, 0.17], [-1.4, 0.33], [-1.2, 0.67], [-1.1, 0.33], [-1, 0.33], [-0.9, 2], [-0.8, 1.5],
           [-0.7, 0.67], [-0.6, 1.67], [-0.5, 1.33], [-0.4, 2.17], [-0.3, 1.17], [-0.2, 0.5], [-0.1, 0], [0.1, 0],
           [0.2, 0.5], [0.3, 1.17], [0.4, 2.17], [0.5, 1.5], [0.6, 1.5], [0.7, 0.67], [0.8, 1.5], [0.9, 2],
           [1, 0.33], [1.1, 0.33], [1.2, 0.67], [1.4, 0.33], [1.5, 0.17], [1.6, 0], [1.7, 0.17], [1.8, 0],
           [2, 0], [2.1, 0.17], [2.2, 0], [2.3, 0.33], [2.4, 0.17], [2.5, 0], [2.6, 0.17], [2.7, 0],
           [2.8, 0], [2.9, 0.17], [3, 0], [3.1, 0.17], [3.2, 0], [3.3, 0], [3.4, 0.17], [3.5, 0],
           [3.7, 0], [3.8, 0.17], [3.9, 0], [4.8, 0], [4.9, 0.33], [5, 0], [6.5, 0]]
---

## Plain-language summary

**Hundreds of old measurements of asteroids are filed under a wrong time, often exactly one or two hours off.** An asteroid moves against the stars, so a good measurement of its place also tells the time. We compared 934,806 positions from before 1993 with today's orbits. 908 of them are off as printed, and fit once the time is changed. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

The Minor Planet Center keeps the world's archive of asteroid positions. The oldest ones matter most, because they hold an orbit over the longest time. An asteroid of the main belt moves about 35 arcsec in an hour (1 arcsec is 1/3600 of a degree), so a position filed an hour off looks like a bad measurement, and orbit programs throw it out. Such errors are well known and get corrected when somebody notices one. We found no list of those that are left.

## Methods

We carried the orbits of 67,869 numbered asteroids that stay outside the Earth's orbit back to every old position. For places more than five times the observatory's usual error off, we looked for one change of the printed time, within three days, that brings them back. A case is one night of one observatory with the same change. We call it confirmed if a second witness supports the change. Without one it counts as probable, and only if whole hours or a whole day are needed. As a control, we turned the direction of every miss, which destroys a real time error, and applied the same rules again. Two other AI agents then tried to break the result, and we tightened the rules.

## Results

| Second witness | Cases | By chance | Positions | Miss |
|---|---|---|---|---|
| Several asteroids need the same change | 102 | 0.7 | 505 | 19.9 → 1.5 |
| Odessa, July to November 1947 | 43 | | 106 | 92.4 → 13.3 |
| The observatory's plate log has the other time | 29 | 0.8 | 47 | 27.9 → 0.7 |
| Same measurement in another publication, with the other time | 24 | | 27 | 20.7 → 0.5 |
| Another asteroid of that night and field stands right at the other time | 20 | 0 | 28 | 48.7 → 1.6 |
| None, but whole hours: probable | 125 | 2.0 | 177 | 33.9 → 1.1 |
| None, but a whole day: probable | 17 | 0 | 18 | 607 → 1.9 |

*By chance:* cases that the control finds on average. *Miss:* median distance from the computed place in arcsec, before and after the change, from NASA's calculator JPL Horizons.

- **Whole hours stand out** (chart). When one asteroid alone shows an error, 56 nights need one hour less and 47 one hour more. Chance gives less than one of each.
- **A day by the stars.** The whole-day cases need 23.92 ± 0.02 hours on average, not 24. That is one turn of the sky: somebody probably converted star time to clock time with the wrong date.
- **Three hours at Odessa.** From 20 July to 4 November 1947, 106 of 131 positions fit if three hours are taken off, as if Moscow time had been sent instead of Universal Time. As printed, the Sun would be up in 11 of the 43 nights.
- **One wrong digit.** In Belgrade, (23) Thalia has the time .82151 on 13 April 1956. It stands right at .92151, the printed time of (221) Eos in the same field.
- **What it gives.** For 18 asteroids a corrected position is older than any that the orbit service AstDyS uses, for (7195) Danboice by 38 years.

## Discussion

A wrong time isn't the usual reason for a bad position: 28,164 of the 934,806 are as far off, and it explains only 3 in 100 of them.

Whole hours suggest a mix-up of time zones, small changes that the start or the end of an exposure was noted instead of its middle. We can't tell who made an error: the observer, the journal or the archive. In six probable cases the observatory's own log has the archive's time; for three of them the numbers of the plates show that the log is wrong, too. In four probable cases one wrong digit of the place would explain the miss as well.

Another 358 cases with one asteroid fit some other change, such as 40 minutes, about 76 by chance; they are listed and not counted. Errors below ten minutes, coarse positions and errors of more than three days can't be seen this way. On 29 and 30 December 2026 all lines were unchanged in the live database. The decisive check is a look at the original logbooks and journals, which we couldn't read online. The Minor Planet Center hasn't been contacted.
