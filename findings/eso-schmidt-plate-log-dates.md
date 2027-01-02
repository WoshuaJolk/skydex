---
id: eso-schmidt-plate-log-dates
name: "ESO Schmidt plate log, 1972 to 1991"
batch_count: 7390
short_description: "7,390 start times in ESO's Schmidt plate log are a day early. A corrected list, 6,804 of them for the first time"
claim: "In the Wide-Field Plate Database, nearly all photographs of ESO's 1-m Schmidt telescope listed between 0h and 12h UT (7,437 of 7,706 dated rows) began one star day, 23 h 56 min, later than listed, give or take 4 min."
claim_type: correction
kind: correction
uat:
  - Astronomy databases
  - Sky surveys
  - Photographic astrometry
  - Asteroids
moving: false
hunt: misdated-historical-images
discoverer: "Ella Puerto (@eagnespuerto)"
discovered_date: "2027-01-02"
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "WFPDB ESO100"
summary_rows:
  - label: corrected
    value: "7,390 plates"
    dim: "6,804 not in an earlier list"
  - label: confirmed on the plate itself
    value: "295"
    dim: "the other 7,095 are provisional"
  - label: no corrected time
    value: "55 plates"
    dim: "39 open, 16 contradicted"
  - label: passed
    value: "261 plates"
    dim: "began before 0h UT"
viewer_data:
  plot:
    made_from: {"file": "findings/code/eso-schmidt-plate-log-dates/moon.csv", "x": "days_added", "y": ["moonlit_percent"], "by": "log"}
    mode: "scatter"
    x_label: "Days added to the listed date"
    y_label: "Deep plates with the Moon up (%)"
    series:
      - label: "ESO Schmidt, listed 0-12 h UT"
        style: points
        points:
          [[-3, 29.4], [-2, 24.09], [-1, 17.86], [0, 13.28], [1, 9.88], [2, 11.26], [3, 15.44]]
      - label: "UK Schmidt (control)"
        style: points
        points:
          [[-3, 24.12], [-2, 17.6], [-1, 10.78], [0, 6.89], [1, 9.26], [2, 15.65], [3, 22.16]]
reproduce:
  command: python3 findings/code/eso-schmidt-plate-log-dates/verify.py
  files:
    - path: findings/code/eso-schmidt-plate-log-dates/moon.csv
      label: The numbers in the chart
    - path: findings/code/eso-schmidt-plate-log-dates/corrections-1972-1979.csv
      label: Correction table, 1972 to 1979
    - path: findings/code/eso-schmidt-plate-log-dates/corrections-1980-1984.csv
      label: Correction table, 1980 to 1984
    - path: findings/code/eso-schmidt-plate-log-dates/corrections-1985-1991.csv
      label: Correction table, 1985 to 1991
    - path: findings/code/eso-schmidt-plate-log-dates/passed.csv
      label: Plates that passed
    - path: findings/code/eso-schmidt-plate-log-dates/asteroid-trails.csv
      label: 226 plates against Alay-Eddine's asteroid trails
    - path: findings/code/eso-schmidt-plate-log-dates/mpc-positions.csv
      label: 87 plates against asteroid positions at the Minor Planet Center
    - path: findings/code/eso-schmidt-plate-log-dates/wrong-field-positions.csv
      label: Side note, 83 plates whose field number and coordinates disagree
    - path: findings/code/eso-schmidt-plate-log-dates/verify.py
      label: Recounts the numbers from these tables, offline
    - path: findings/code/eso-schmidt-plate-log-dates/README.md
      label: Columns, rules, every test with its outcome
    - path: findings/code/eso-schmidt-plate-log-dates/PREREGISTRATION.md
      label: Rules fixed before the first test, and what was added later
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/common.py
      label: Readers, Sun and Moon, altitude
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t0_metadata.py
      label: Checks without images
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t0_fields.py
      label: Field numbers against coordinates
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t1_moon.py
      label: Moon test, control log, scrambled dates
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t2_order.py
      label: Plate numbers across 0h UT
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t3_targets.py
      label: Comets and planets in the field
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t3b_referee.py
      label: Asteroid trails on plate 6494
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t4a_trails.py
      label: Alay-Eddine's trails; star times
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t4b_fetch.py
      label: Fetches those positions
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t4b_match.py
      label: Minor Planet Center positions
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t4b_why.py
      label: Why that test missed its mark
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t5_fetch.py
      label: Cutouts for the star motions
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t5_date.sh
      label: Runs Color Blind Date++
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t5_score.py
      label: Star-motion dates against the log
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7_ha.py
      label: 31 January, hour angles
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7_calendar.py
      label: Every date of the year, hour angles
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7_trails.py
      label: 31 January, asteroid trails (undecided)
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7_mpcorb.py
      label: Asteroids in a field decades ago, from the MPC orbit file
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7_faint.py
      label: 31 January, fainter asteroids
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7b_minutes.py
      label: The minutes
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t7b_late.py
      label: The 7 minutes of 1989 to 1991
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t8_table.py
      label: Builds the correction table
    - path: findings/code/eso-schmidt-plate-log-dates/scripts/t10_usnob.py
      label: USNO-B plate list
  repo: null
  data_inputs: "WFPDB at the GAVO data centre, table wfpdb.main, instruments ESO100 and SID124, read on 2 January 2027; cutouts of plates from the SuperCOSMOS Sky Survey; JPL Horizons and sb_ident; MPC orbit file of 1 January 2027; Gaia DR3"
credit:
  observed_by: "ESO 1-m Schmidt telescope, La Silla"
  measured_by: "Maxime Alay-Eddine (asteroid trails), Minor Planet Center observers (code 809), Ella Puerto"
  found_by: "Error known since 2020 (SuperCOSMOS archive); this log's share named by Owen Colegrove; tested and tabulated by Ella Puerto"
data:
  survey: "Wide-Field Plate Database, ESO100"
  release: "GAVO wfpdb.main, read 2 January 2027"
  usage_rules: "Public"
known_check:
  date: "2027-01-02"
  sources: ["Skydex (all entries of this hunt, follow-ups, pull requests)", "Zenodo", "web search", "SuperCOSMOS release notes", "arXiv:2611.02371"]
  result: "The day error is known. No table for this log was found, and no mention of the 31 January error. ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

ESO's Schmidt telescope in Chile photographed the southern sky from 1972 to 1991, and its log gives most photographs a start time one day too early. That matters for asteroids, flares and novae on these plates. Here are corrected times.

## Introduction

The error itself is not my find. The [SuperCOSMOS archive warned of it in 2020](http://ssa.roe.ac.uk/releasehistory.html). [My note on 2026 ED138](https://doi.org/10.5281/zenodo.23765290) and [Murtagh et al.](https://arxiv.org/abs/2611.02371) met it on single plates. [Owen Colegrove](https://skydex.org/seven-plate-cameras-wrong-times#followup-supercosmos-times-a-day-off) found the cause (the log keeps the evening's date after midnight UT), corrected 596 ESO plates and wrote that this larger log probably has the same fault. I tested that on all of it.

## Methods

I fixed the rules [before the first test](https://github.com/dexes-org/skydex/blob/main/findings/code/eso-schmidt-plate-log-dates/PREREGISTRATION.md) and moved every date by -3 to +3 days. Deep plates were taken with the Moon down, so the right shift has the fewest moonlit plates, an idea from [Bloom](https://doi.org/10.83295/ehmw-cvvn). The UK Schmidt log served as the control. Star motions were measured with [Color Blind Date++](https://github.com/profjsb/blinddate), unchanged.

## Results

| Test | Outcome |
|---|---|
| Moon, 4,412 plates | passed: +1 day. UK Schmidt: 0 days. Scrambled dates: 0 of 15 runs pass |
| Plate numbers across 0h UT | passed: 202 of 208 pairs run backwards as listed, forwards when corrected |
| [Alay-Eddine's](https://skydex.org/asteroid-trails-in-old-sky-surveys) asteroid trails, 1979 to 1990 | passed: 226 of 226 on the next day |
| USNO-B plate list, a separate record ([read by Wayde Lyle](https://skydex.org/gavo-usnob-945-misdated-plates)) | 583 of 585 start times fit the corrected time, 0 the listed one |
| Star motions, 24 cutouts | the year is right: 23 within a year, 0 with shuffled motions |
| Minor Planet Center positions | **missed:** 73 of 87 plates, 90% was asked |
| Comets in the field | **missed:** 1 of 15 |

The shift is a star day, so the log's times were computed from star time. Some are a further 3.9 minutes off: in April, in September, and when star time passes 24h at Greenwich. With that included, 73 plates agree with the Minor Planet Center's times to about half a minute (median 0.0).

By their listed hours, the 24 plates of 31 January, from eleven years, point 2 hours west of the meridian, while plates of the weeks around point at it. Those hours are probably 2 h 2 min late.

## Discussion

In 10 of the 14 misses with the Minor Planet Center, the positions belong to another plate of the same field. Twelve of the 14 comet misses are Halley plates of 1986, aimed where the comet was a day earlier. On [plate 6494](https://github.com/dexes-org/skydex/blob/main/findings/assets/eso-schmidt-plate-log-dates/plate-6494.webp) from that run, five asteroid trails score above their controls for the next day (three are visible by eye) and none for the listed day. These two checks, USNO-B, the minutes and 31 January were added after the first results.

Most rows rest on the rule alone. The 31 January plates stay open: no asteroid brighter than V 18.5 was in the three fields with a scan. ESO's paper logbook, which I have not seen, would settle them. An AI agent (Claude) wrote and ran the code under my direction.
