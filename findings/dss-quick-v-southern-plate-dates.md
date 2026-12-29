---
id: dss-quick-v-southern-plate-dates
name: "Corrected dates and times for 85 Quick V and UK Schmidt entries in the plate list of the Digitized Sky Survey"
batch_count: 85
short_description: "52 old sky photos are listed with a wrong or missing date or time, and 33 more are a few minutes off"
claim: "In MAST's plate list of the Digitized Sky Survey, 52 entries listed under the Palomar Quick V survey and the UK Schmidt Telescope have a UT date or time that is missing or more than 10 minutes off, and no right correction to this list had been published. We correct them (40 confirmed, 12 provisional), and 33 more that are 2 to 10 minutes off. On 15 of the 52 the telescope's own log is wrong, too, as asteroid trails show on 13. Of the 1,302 corrections that Lyle, Keen and Bloom had found, 1,279 agree with ours."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Astronomy databases
  - Photographic astrometry
  - Sky surveys
  - Asteroids
moving: false
discoverer: "Maxime Alay-Eddine (@tarraschk)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/dss-quick-v-southern-plate-dates/figure.webp
  figure_caption: "Circles: where an asteroid should be at the listed and corrected time (right: mean of three pieces). Below: the log, tested. Scans: DSS."
identifiers:
  - Palomar Quick V survey
  - SERC-J
  - SERC-EJ
  - SERC-ER
  - SERC-I
  - SERC-SR
  - SERC-QV
  - AAO-SES
  - AAO-GR
summary_rows:
  - label: New, missing or more than 10 minutes off
    value: "52 entries"
    dim: "12 Quick V, 40 southern; 40 confirmed, 12 provisional; for 7 of them lists of other archives already had the right time"
  - label: New, two to ten minutes off
    value: "33 entries"
    dim: "6 Quick V, 27 southern; 31 confirmed, 2 provisional; for 4 of them another archive's list already had the right time"
  - label: The telescope's log, tested by asteroid trails
    value: "25 of 1,755 over 10 min off"
    dim: "1,704 fit; 10 of the 25 found by Wayde Lyle, too; on 181 other photographs the trails decide nothing; the control gave 9 false fits"
  - label: Found by others, recomputed here
    value: "1,279 of 1,302 agree"
    dim: "Lyle 1,287, Keen 14 (four of them as open cases), Bloom one more; 21 differ because the log that Lyle follows is wrong, too, two because the exposures were begun again (by 7 and 9 minutes)"
  - label: The three minutes, seen in the sky
    value: "3.4 minutes"
    dim: "median by which the middle of the asteroid trails comes before the listed time on 774 of the late photographs; it fits the log"
  - label: Quick V asteroids in place
    value: "2,370 of 2,474"
    dim: "within 8 minutes, on the photographs that pass; on the corrected ones 113 of 120 at the new time, 5 of 115 at the old"
reproduce:
  command: "python3 findings/code/dss-quick-v-southern-plate-dates/verify.py"
  files:
    - path: findings/code/dss-quick-v-southern-plate-dates/corrections.csv
      label: "Missing or more than 10 minutes off: the 52 new entries and 46 that others had, with evidence, status and who had them"
    - path: findings/code/dss-quick-v-southern-plate-dates/minutes_off.csv
      label: "A few minutes off: the 33 new entries and 1,235 of Lyle's, with the right time and how sure it is"
    - path: findings/code/dss-quick-v-southern-plate-dates/passed.csv
      label: The 2,246 entries that pass
    - path: findings/code/dss-quick-v-southern-plate-dates/verify.py
      label: Offline check of the numbers in this entry
    - path: findings/code/dss-quick-v-southern-plate-dates/RULES.md
      label: Test rules, what was written beforehand and what wasn't
    - path: findings/code/dss-quick-v-southern-plate-dates/star_time.csv
      label: 2,963 listed southern times, recomputed from the log in three ways
    - path: findings/code/dss-quick-v-southern-plate-dates/trail_times.csv
      label: When the shutter was open, from asteroid trails on 1,936 photographs
    - path: findings/code/dss-quick-v-southern-plate-dates/trail_control.txt
      label: Control for the trails
    - path: findings/code/dss-quick-v-southern-plate-dates/trail_test.csv
      label: Test of the four minutes, with rules written beforehand
    - path: findings/code/dss-quick-v-southern-plate-dates/quick_v_images.csv
      label: Quick V photographs, one row per photograph
    - path: findings/code/dss-quick-v-southern-plate-dates/quick_v_asteroids.csv
      label: The same, one row per asteroid
    - path: findings/code/dss-quick-v-southern-plate-dates/quick_v_control.txt
      label: Control for the Quick V photographs
    - path: findings/code/dss-quick-v-southern-plate-dates/asteroid_test.csv
      label: Test of the day, with rules written beforehand
    - path: findings/code/dss-quick-v-southern-plate-dates/asteroid_checks.csv
      label: Test of the day, one row per asteroid
    - path: findings/code/dss-quick-v-southern-plate-dates/control.txt
      label: Control for the test of the day
    - path: findings/code/dss-quick-v-southern-plate-dates/guide_star_epochs.csv
      label: Epochs in the Guide Star Catalog for the corrected photographs
    - path: findings/code/dss-quick-v-southern-plate-dates/image_headers.csv
      label: Times in the headers of 2,349 images
    - path: findings/code/dss-quick-v-southern-plate-dates/list_changes.csv
      label: What changed in the list since 2008
    - path: findings/code/dss-quick-v-southern-plate-dates/fetch_lists.py
      label: Step 1, downloads the four public lists
    - path: findings/code/dss-quick-v-southern-plate-dates/compare_lists.py
      label: Step 2, compares the lists
    - path: findings/code/dss-quick-v-southern-plate-dates/asteroid_test.py
      label: Step 3, test of the day
    - path: findings/code/dss-quick-v-southern-plate-dates/trail_test.py
      label: Step 4, test of the four minutes
    - path: findings/code/dss-quick-v-southern-plate-dates/trail_times.py
      label: Step 5, times from the trails
    - path: findings/code/dss-quick-v-southern-plate-dates/quick_v_images.py
      label: Step 6, asteroids on the short exposures
    - path: findings/code/dss-quick-v-southern-plate-dates/star_time.py
      label: Step 7, recomputes the listed times from star time
    - path: findings/code/dss-quick-v-southern-plate-dates/final_tables.py
      label: Step 8, writes the tables
    - path: findings/code/dss-quick-v-southern-plate-dates/image_headers.py
      label: Step 9, reads the image headers
    - path: findings/code/dss-quick-v-southern-plate-dates/orbits.py
      label: Asteroid positions, within 0.23 arcsec of JPL Horizons
    - path: findings/code/dss-quick-v-southern-plate-dates/integrate.c
      label: Orbit integrator used by orbits.py
    - path: findings/code/dss-quick-v-southern-plate-dates/plates.py
      label: Readers for the lists
    - path: findings/code/dss-quick-v-southern-plate-dates/reported.py
      label: Who had published which entry before
  data_inputs: "SurveyPlateListLatest.csv (MAST), SurveyPlateList.txt of 2008 (gsss.stsci.edu), UK Schmidt plate catalogue (ROE), Wide-Field Plate Database (GAVO), Guide Star Catalog 1.2 (VizieR I/254), images of the Digitized Sky Survey (archive.stsci.edu) and of the SuperCOSMOS Sky Survey (www-wfau.roe.ac.uk/sss), JPL Small-Body Database, all read 2026-12-28 and 29"
credit:
  observed_by: "Palomar 48-inch Schmidt (Quick V; observer Charles T. Kowal, by the Wide-Field Plate Database); UK Schmidt Telescope, Siding Spring"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine. Not counted as new: what Wayde Lyle (2026-12-29), Anthony Keen (2026-12-29) and Joshua S. Bloom (2026) had corrected rightly, see known_check and the column reported_before"
data:
  survey: "Digitized Sky Survey (Palomar Quick V and UK Schmidt photographs)"
  release: "SurveyPlateListLatest.csv as served by MAST on 2026-12-28 (page updated 2026-10-21)"
  usage_rules: "DSS images: acknowledge STScI, Caltech, Palomar Observatory and the UK Schmidt Telescope; SuperCOSMOS images: Royal Observatory Edinburgh. Tables CC BY 4.0."
known_check:
  date: "2026-12-29"
  sources:
    - "Skydex index of 29 December, 12:00 UT: all entries of this hunt, their follow-ups and their tables, row by row"
    - "Color Blind Date++ (Bloom 2026): paper, scripts and results on the Digitized Sky Survey"
    - "Zenodo search, and records 24623030 (dss-precovery) and 23420179 (POSS-I times)"
    - "arXiv, OpenAlex and seven web searches"
  result: "Two entries on the same list came out on 29 December, while this one was being checked. Wayde Lyle's stsci-dss2-ukst-timing-audit corrects 1,263 southern entries that are about three minutes late, ten wrong times in the UK Schmidt log and 21 differences between list and log. Anthony Keen's quick-v-plate-timestamp-corrections corrects ten Quick V entries and has the right time or day of four more as open cases. We had found all of these independently. Bloom (2026) had named four of the southern ones and counted nine more. An entry counts as new here if nobody had given its right time for this list. That includes 14 of Lyle's late ones, where the log that he follows is wrong, too; on seven others of his the second error cancels the first, and the listed time is right within 3.5 minutes. For 11 of the 85, lists of other archives have the right time (Owen Colegrove's for SuperCOSMOS ten, Lyle's for GAVO one), and Keen had noticed five without finding the time. Justin Omps and Thomas Coffy had shown that the minutes of the Palomar surveys were hundredths of an hour. NASA ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

**In one of the most used pictures of the whole sky, 52 photographs are listed with a wrong date or time, or none, and no right correction to this list had been published.** Another 33 are a few minutes off. Anyone who looks for an asteroid, a nova or a flash on them needs the right time, and the archive's image files repeat the wrong one, on all 49 that we could read. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

We checked all 3,612 entries listed under the Palomar Quick V survey (1982 to 1985) and the UK Schmidt Telescope in Australia. On 29 December, before we were done, two others published corrections to the same list: [Anthony Keen](https://skydex.org/quick-v-plate-timestamp-corrections) for Quick V and [Wayde Lyle](https://skydex.org/stsci-dss2-ukst-timing-audit) for the south. Lyle's main result is that 1,263 entries are about three minutes late. We had found that on our own, and both lists name the same photographs. We count as new only entries for which neither they nor [Bloom](https://github.com/profjsb/blinddate) had the right correction.

## Methods

We compared each southern photograph with the [telescope's own log](https://www.roe.ac.uk/ifa/wfau/ukstu/pltcat.html), from which the list was once computed, and each Quick V photograph with the order in which they were taken. Asteroids are an independent clock: each stands in one place at one time, and on a long exposure its trail shows when the shutter was open. We looked for them on 2,449 photographs. The rules for testing the day and the three minutes were written before the main tests, the others weren't.

## Results

| What is wrong | New | Others had it |
|---|--:|--:|
| Day, month or year | 1 | 21 |
| Time of day | 8 | 9 |
| Time of day, wrong in the telescope's log, too | 15 | 10 |
| Changed by an update of the list | 9 | 0 |
| Date or time missing | 18 | 4 |
| Scan of another photograph | 1 | 2 |
| **Missing or more than 10 minutes off** | **52** | **46** |
| Two to ten minutes off | 33 | 0 |
| About three minutes late | 0 | 1,235 |

- **The log is wrong, too.** Asteroid trails show it on 13 of the 15 new cases. Two were taken one hour of star time before the log's time, probably a typing error. Four come from the same few nights in November 1986 and July 1991 as three of Lyle's, as if a clock had been wrong. Three exposures were interrupted or begun again. For 11 of the 15, Lyle's list gives the log's time.
- **The update.** The minutes of the two Palomar all-sky surveys were really hundredths of an hour, as Justin Omps showed for the first and [Thomas Coffy](https://skydex.org/poss2-plate-dates-and-times) for the second. The current list has them converted, and with them 14 Australian photographs that already had true minutes. Nine are now 12 to 35 minutes early (two of these exposures were interrupted as well), the other five are among the 33. [Owen Colegrove's list](https://skydex.org/seven-plate-cameras-wrong-times#followup-supercosmos-times-a-day-off) for another archive has the right time of ten of the 14.
- **Quick V.** Six photographs of 21 to 23 July 1982 are listed an hour too early, two are 20 minutes late, one a day late. The scan listed as ST854 shows an older photograph of the same field.
- **The three minutes.** Trails on 774 of the late photographs confirm Lyle's result: their middle lies 3.4 minutes before the listed time (median). 28 of his 1,263 have a second error and are counted elsewhere.

The other 2,246 entries pass.

## Discussion

- **Twelve of the 52 corrections are provisional,** and two of the 33, which rest on a single asteroid. Of the twelve, six Quick V ones rest on the order or the hour angle of the photographs or on the list's epoch column; Palomar's observing log would settle them. Five entries aren't in the UK Schmidt log, and at least three of them aren't its photographs. On I15061 we suspect a typing error in the log.
- **Passing doesn't always mean proven.** At least two asteroids vouch for 372 of the 581 Quick V entries that pass and 824 of the 1,665 southern ones; most of the others only fit the order or the log. Where trails could test the log, it was more than 10 minutes wrong on 25 of 1,755 photographs. At that rate, some 17 more such errors would hide among the 1,164 southern entries without a test.
- **Two or three minutes are the limit of this method.** The tables say how sure each time is. All times are the middle of the exposure; if it was interrupted, the mean of its pieces.
