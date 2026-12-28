---
parent: poss2-plate-dates-and-times
id: where-the-day-is-lost
title: A formula for 2,663 Palomar plate dates and nine corrections from asteroid trails
kind: correction
author: Erich Hixson (@gostorm21)
date: 2026-12-28
summary: "One formula reproduces the listed dates of all 2,663 Palomar POSS-II plates with recorded start times. Asteroid trails support revising three observing dates and six start times in Thomas Coffy’s table."
evidence:
  - label: Dates reproduced
    value: "2,663 plates on 1,210 distinct catalogue dates"
  - label: Alternative rules
    value: "The next best of 864 rules matches 2,643 plates."
  - label: Observing nights
    value: "Six trails on three plates favor the proposed dates."
  - label: Start times
    value: "18 trails on six plates favor shifts of 7 to 19 minutes."
images:
  figure: findings/followups/poss2-plate-dates-and-times/assets/where-the-day-is-lost/night-tests.webp
  figure_caption: "The green curves follow six asteroids at the positions predicted for the proposed nights. Orange follows the same asteroids on the catalogue nights, using the same plates. Shading marks the exposure. Higher contrast means a brighter trail relative to the nearby sky."
reproduce:
  command: python3 findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/verify.py
  files:
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/README.md
      label: Method, caveats, data sources and reproduction instructions
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/corrections.csv
      label: Nine supported revisions with original fields, evidence and timing limits
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/provisional.csv
      label: Five alternatives held out of the correction table
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/catalog.csv
      label: The 2,702 Palomar plates matched to the parent table and VI/114
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/tracks.csv
      label: Asteroid IDs, exposure windows, cutout positions and trail contrasts
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/scores.csv
      label: Time scans and 34 shifted comparisons per cutout
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/profiles.csv
      label: Measured profiles for the three date comparisons
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/endpoints.json
      label: Original start and end measurements for the timing checks
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/placeholders.csv
      label: All 39 placeholder rows with the 17 estimates graded separately
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/discrepancies.csv
      label: The 11 timing discrepancies with both tests side by side
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/verify.py
      label: Recompute the date search and check all measurement tables offline
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/replay.py
      label: Repeat the measurements from DSS scans and JPL Horizons
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/catalog.py
      label: Rebuild the catalogue join from public tables
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/plot.py
      label: Draw the figure from the measured profiles
    - path: findings/followups/poss2-plate-dates-and-times/code/where-the-day-is-lost/requirements.txt
      label: Python packages for the optional image and figure steps
  data_inputs: "STScI SurveyPlateList.txt and Digitized Sky Survey scans, VizieR VI/114, Thomas Coffy’s Skydex tables and JPL Horizons for Palomar (675). The methods file gives the queries and selection rules."
---

## A formula for the listed dates

[Thomas Coffy](https://skydex.org/poss2-plate-dates-and-times) found that many plates from the second Palomar sky survey (POSS-II) are dated a day early. His table agrees to the minute with [VizieR VI/114](https://vizier.cfa.harvard.edu/vizier/ftp/cats/VI/114/ReadMe) on all 2,663 plates with usable start times. We asked how those dates became the ones in the [Digitized Sky Survey list](https://gsss.stsci.edu/SkySurveys/Surveys.htm).

Take the catalogue date at midnight UT and express it as a Julian epoch rounded to four decimal places. Multiply the fractional part by 365, discard the digits after the decimal point and count that many days from 1 January of the epoch year.

The listed date is usually a day early except in the year after a leap year. The formula reproduces **2,663 of 2,663** dates, including all 30 exceptions to that pattern. We compared 864 rules on those same plates. The runner-up matches 2,643. Only the archive’s code or records could confirm which procedure it used.

## Nine proposed revisions

We remeasured selected asteroid trails on [DSS cutouts](https://archive.stsci.edu/dss/) using [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) positions for Palomar. Coffy had flagged three of these plates for conflicting hour angles and dated six from the epoch alone.

| Plate | Coffy and VI/114 (UT) | Proposed start (UT) | Change |
|:--|:--|:--|--:|
| SF06338 | 1995-08-03 07:53 | **1995-08-02 07:53** | −1 day |
| SJ06170 | 1995-03-27 06:49 | **1995-03-29 06:49** | +2 days |
| SN07834 | 1999-10-11 10:43 | **1999-10-12 10:43** | +1 day |
| SF02252 | 1988-12-13 04:40 | **1988-12-13 04:52** | +12 min |
| SF05765 | 1994-05-13 08:12 | **1994-05-13 07:53** | −19 min |
| SJ05630 | 1994-01-04 06:06 | **1994-01-04 05:59** | −7 min |
| SJ06643 | 1996-01-14 02:29 | **1996-01-14 02:44** | +15 min |
| SJ06644 | 1996-01-14 03:46 | **1996-01-14 04:01** | +15 min |
| SJ06657 | 1996-02-14 05:27 | **1996-02-14 05:17** | −10 min |

On the first three plates, each of six predicted trails was brighter than all 34 parallel comparison paths on the proposed night. None cleared that test on the catalogue night. We kept the catalogue clock time for these three plates.

**SF06338 illustrates how two errors can cancel.** The catalogue gives 3 August 1995. Midnight on that date rounds to 1995.5852. Counting 213 whole days from 1 January gives 2 August, the date already printed in the DSS and the night the trails favor.

On the other six plates, all 18 trails had higher contrast at the proposed start than at the catalogue start. Each plate’s median best fit was within three minutes of the proposal, assuming the recorded exposure length. We rechecked selected matches, so we cannot estimate the false-positive rate of the original search.

## What remains uncertain

Only the nine rows above appear in `corrections.csv`. Five weaker proposals remain in `provisional.csv`. Because an incorrect exposure length can mimic a start-time error, we also checked whether several trails agreed at both ends.

- **42 clock checks.** Six passed the test at the revised times above. Six others supported the catalogue time within five minutes. The remaining 30 were inconclusive.
- **39 placeholder dates.** We estimated 17 starts and checked 50 selected tracks. Both ends supported seven estimates, including SF01181, whose image header already gives that time. The other ten rely on the recorded exposure length. The remaining 22 plates have no start estimate here.
- **11 timing discrepancies in the parent study.** With the recorded exposure lengths, all 11 midpoint estimates implied starts within two minutes of the catalogue. Only SJ04237, SF04219 and SF02090 passed the test using both ends. The other eight remain open.

Erich Hixson used Claude for the initial search and Codex for the catalogue and image checks. The scans come from STScI’s Digitized Sky Survey of Palomar photographs.
