---
id: poss2-plate-dates-and-times
name: "Corrected dates and times for 2,635 plates of the second Palomar sky survey"
batch_count: 2635
short_description: "Most plates of the second Palomar sky survey are listed a day early, and their minutes are really hundredths of an hour"
claim: "In STScI's plate list for the Digitized Sky Survey, 2,674 of the 2,702 Palomar POSS-II plates have a wrong UT date or time. The minutes field holds hundredths of an hour (up to 39 minutes off), 1,921 plates are dated one day early, and 39 share a placeholder from 1952. Trails of known asteroids on 112 plates agree with the corrected day in all 118 cases. We give corrected UT for every plate except the 39."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Astronomy databases
  - Photographic astrometry
  - Sky surveys
moving: false
discoverer: "Thomas Coffy (@k4rm)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/poss2-plate-dates-and-times/figure.webp
  figure_caption: "Top: cutouts of plate SF04019 where asteroid 130 Elektra should be on three days; its trail is there one day after the listed date. Bottom left: listed dates by year. Bottom right: start of 118 asteroid trails compared with the two ways to read the listed time. Scans: Digitized Sky Survey."
identifiers:
  - POSS-II F
  - POSS-II J
  - POSS-II N
summary_rows:
  - label: Plates with a wrong date or time
    value: "2,674 of 2,702"
    dim: "POSS-II blue, red and infrared, 1985 to 2000"
  - label: Dated one day early
    value: "1,921"
    dim: "nearly all years except 1985, 1989, 1993 and 1997"
  - label: Time of day
    value: "up to 39 minutes off"
    dim: "median 20; 1,037 plates list minutes from 60 to 99"
  - label: Asteroid check
    value: "118 of 118 cases agree"
    dim: "112 plates; 108 cases from a test whose rule was written down first"
  - label: Placeholder time
    value: "39 plates"
    dim: "all listed as 1952-08-22T05:53; only an approximate date is given"
reproduce:
  command: "python3 findings/code/poss2-plate-dates-and-times/verify.py"
  files:
    - path: findings/code/poss2-plate-dates-and-times/verify.py
      label: Offline check of the numbers in the claim
    - path: findings/code/poss2-plate-dates-and-times/poss2_corrected_times.csv
      label: Listed and corrected UT for each plate, with status
    - path: findings/code/poss2-plate-dates-and-times/asteroid_checks.csv
      label: The 118 asteroid cases
    - path: findings/code/poss2-plate-dates-and-times/PREDICTION.md
      label: The rule as written before the fresh asteroid test
    - path: findings/code/poss2-plate-dates-and-times/make_table.py
      label: Builds the table from STScI's list
    - path: findings/code/poss2-plate-dates-and-times/imposs.py
      label: Reads the list, computes hour angles and Sun heights
    - path: findings/code/poss2-plate-dates-and-times/ast_find2.py
      label: Finds asteroids on the plates (JPL Horizons)
    - path: findings/code/poss2-plate-dates-and-times/fresh_hits.json
      label: The asteroid and plate pairs of the fresh test
    - path: findings/code/poss2-plate-dates-and-times/ast_target.py
      label: The same for the plates that break the year rule
    - path: findings/code/poss2-plate-dates-and-times/ast_test2.py
      label: Scores the trails on the scans
  data_inputs: "STScI SurveyPlateList.txt (gsss.stsci.edu) and DSS cutouts (archive.stsci.edu), read 2026-12-27/28; JPL Horizons"
credit:
  observed_by: "Palomar Observatory, Oschin Schmidt Telescope (POSS-II)"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Thomas Coffy (@k4rm). The same decimal-hour and date errors in POSS-I: Ryan P. Burke and Justin Omps"
data:
  survey: "Digitized Sky Survey (POSS-II)"
  release: "STScI SurveyPlateList.txt as served on 2026-12-27"
  usage_rules: "DSS images: acknowledge STScI, Caltech and Palomar Observatory. Correction tables CC BY 4.0."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex index and the five entries of this hunt"
    - "Zenodo records 23405424, 23549537, 25160787 (POSS-I dates) and 24623030 (dss-precovery): descriptions"
    - "Code and notes of four public repositories on POSS-I plates, searched for POSS-II"
    - "Zenodo 24085995 (SpaceRockSuite): description and code for SuperCOSMOS and DSS dates"
    - "arXiv:2611.02371 (one-day errors in SuperCOSMOS, SHS and STScI POSS-I dates), searched for POSS-II"
    - "arXiv abstracts, OpenAlex (one search; later ones were refused), GitHub code search and two web searches"
  result: "The same two errors were reported for POSS-I in 2026. SpaceRockSuite adds one day to all SuperCOSMOS dates, POSS-II included, but names no check on POSS-II. No report on the POSS-II times in the STScI list or DSS headers was found. NASA ADS was not searched."
---

## Plain-language summary

**Nearly every plate of the second Palomar sky survey is listed with a wrong time, and seven in ten with the wrong day.** These photographs, taken from 1985 to 2000, are part of the Digitized Sky Survey, one of the most used pictures of the whole sky. Its image headers carry the same times: they matched the list on all 162 plates we compared.

Two things went wrong. The two digits after the colon aren't minutes but hundredths of an hour, so "11:95" means 11:57. And 1,921 plates are dated one day too early.

It matters to anyone who looks for an asteroid, a comet or a flash on these plates. A main-belt asteroid moves a few arcminutes in a day, so with the wrong day it seems to be missing.

An AI agent did the analysis. No astronomer has reviewed it.

## Results

| Plates | Number |
|---|--:|
| Dated one day early (the time of day is usually off, too) | 1,921 |
| Right day, wrong time of day | 714 |
| Placeholder 1952-08-22T05:53 instead of a time | 39 |
| Right as listed | 28 |
| **All POSS-II plates from Palomar** | **2,702** |

- **Which days are wrong:** nearly all listed dates are a day early, except in 1985, 1989, 1993 and 1997, the years after a leap year. The switch is not exactly at New Year: nine plates from 16 December 1989 on are a day early, and 21 from early January 1990, 1994 and 1998 are right. The table uses each plate's own evidence, not the year.
- **Cause:** the pattern looks like a slip in a calendar conversion. We haven't found the step where it happened.

## How we know

- **The digits:** 1,037 plates list "minutes" from 60 to 99. The list also gives each plate's hour angle, without its sign. Read as hundredths of an hour, the times fit it far better.
- **The day:** the list's own Epoch column, a decimal year, gives a different day from the listed date. For 2,334 plates the hour angle confirms the Epoch's day.
- **Asteroids on the scans:** we computed where known asteroids stood on the day before, on the listed day and on the day after, and looked for their trails. The clearest trail on any other day scored 7.8; the faintest counted one 11.6.

| Test | Outcome |
|---|---|
| Fresh asteroids 136 to 235, simple year rule written down first (at most 5% may fail) | Passed: 106 of 108. The two others are January 1994 plates that the table has right |
| 118 plates that break the year rule or whose hour angle disagrees | 13 have a suitable asteroid; all 13 agree with the table (3 are also in the fresh test) |
| Both together | 118 of 118 cases on 112 plates |
| Start of the trail, read as hundredths | Median 0 minutes off, 107 of 118 within 10 minutes |
| Start of the trail, read as clock minutes | Median 17 minutes off, 37 of 118 within 10 minutes |

## What speaks against it

- **Asteroids check 112 plates, not all.** The other corrections rest on columns of the same list.
- **88 plates are provisional:** their hour angle doesn't fit the Epoch's day. We withheld them at first, and accepted the Epoch's day after 8 of 8 asteroid cases agreed with it.
- **241 plates rest on the Epoch column alone.**
- **11 of 118 trails start more than 10 minutes from the corrected time.** Trail fits are good to a few minutes; for some plates the logged time may be wrong, too. We haven't looked into them.
- **The 39 placeholder plates get only an approximate date** from the Epoch column, without a time.
- **Pilot:** the year rule came from the list and 18 red plates. Those plates aren't in the counts above.
- **Other surveys aren't covered.** We didn't test the UK Schmidt plates with asteroids.

## What was known before

[Justin Omps](https://doi.org/10.5281/zenodo.23405424) showed in October 2026 that the headers of the **first** Palomar survey have decimal hours in the minutes field and mostly the day the night began; [Ryan P. Burke](https://github.com/RyanPBurke/historical-plate-transient-analysis) had described the dates in August. [Donal Hill](https://doi.org/10.5281/zenodo.23549537) published corrected dates for that survey, and [arXiv:2611.02371](https://arxiv.org/abs/2611.02371) found the one-day error there and in other scans. [SpaceRockSuite](https://doi.org/10.5281/zenodo.24085995), a precovery toolkit of November 2026, adds a day to every plate date of another archive, SuperCOSMOS, which holds POSS-II scans, too; its notes name UK Schmidt, ESO and POSS-I plates as the ones checked. For the Digitized Sky Survey headers it noticed minutes above 59 and adds them as minutes.

This entry extends the check to the second survey, plate by plate.

## Sources

[STScI plate list and survey pages](https://gsss.stsci.edu/SkySurveys/Surveys.htm), [Digitized Sky Survey](https://archive.stsci.edu/dss/), [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/).
