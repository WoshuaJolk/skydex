---
id: seven-plate-cameras-wrong-times
name: "24,531 old sky photographs from seven cameras carry a wrong time"
batch_count: 24531
short_description: "Seven old plate cameras are listed with the wrong clock: 24,531 photographs. We worked out the right times"
claim: "In the Wide-Field Plate Database (copy at the GAVO Data Center, data of November 2022) 24,531 plates of seven cameras carry a wrong time. Each camera has its own mix-up of clocks: a clock on the wall, hours from noon or star time taken for Universal Time, clock hours read as star time, star time converted twice, or hours halved. For 14,016 plates of five cameras the middle error is 7.4 hours, for 10,515 it is one or three hours. The corrected times in the tables are worked out, not measured: 3,242 agree with a second record of the same plate, 8 don't, the others are provisional."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
- Astronomy databases
- Photographic astrometry
- History of astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/seven-plate-cameras-wrong-times/possible.webp
  figure_caption: "Share of plates that could have been taken at the listed time (orange) and the corrected one (blue). Konkoly, an hour off, isn't shown."
identifiers:
- WFPDB KON060
- WFPDB SON050
- WFPDB UPS100
- WFPDB BAL080
- WFPDB SON014B
- WFPDB MYK012
- WFPDB SIM012A
summary_rows:
- label: Plates with a wrong time
  value: "24,531"
  dim: "seven cameras, 1909 to 1999; for 7,832 the date changes, too"
- label: Listed time is possible
  value: "2 to 77 of 100 plates in six of the cameras"
  dim: "dark sky, field above the horizon; corrected: 98 to 100 of 100"
- label: Second record of the same plate
  value: "3,242 agree, 8 don't"
  dim: "the observatory's own list, asteroids or comets; none for the other plates"
- label: Repeated blind
  value: "6 of 7 cameras found again"
  dim: "Mykolaiv missed its mark: 79 instead of 90 of 100 plates; now corrected"
- label: Checked entries
  value: "415,145 plates of 93 cameras"
  dim: "381,782 of them with an hour; no picture was looked at"
- label: The rest of the list
  value: "2.4 in 1,000 impossible"
  dim: "340,110 plates with an hour; the test misses many clocks that are off by an hour or less"
reproduce:
  command: python3 findings/code/seven-plate-cameras-wrong-times/numbers.py
  files:
  - path: findings/code/seven-plate-cameras-wrong-times/numbers.py
    label: Works out every corrected time again and counts the numbers
  - path: findings/code/seven-plate-cameras-wrong-times/README.md
    label: Columns, rule for each camera, how exact, credits
  - path: findings/code/seven-plate-cameras-wrong-times/KON060.csv
    label: Konkoly 60 cm, recorded and corrected times
  - path: findings/code/seven-plate-cameras-wrong-times/SON050.csv
    label: Sonneberg 50 cm
  - path: findings/code/seven-plate-cameras-wrong-times/UPS100.csv
    label: Kvistaberg 100 cm
  - path: findings/code/seven-plate-cameras-wrong-times/BAL080.csv
    label: Baldone 80 cm
  - path: findings/code/seven-plate-cameras-wrong-times/SON014B.csv
    label: Sonneberg 14 cm (B), times after its twin camera A, very probably the middle of the exposure
  - path: findings/code/seven-plate-cameras-wrong-times/MYK012.csv
    label: Mykolaiv 12 cm, planets only
  - path: findings/code/seven-plate-cameras-wrong-times/SIM012A.csv
    label: Simeiz 12 cm
  - path: findings/code/seven-plate-cameras-wrong-times/UPS100_places.csv
    label: Kvistaberg, corrected centers of the fields
  - path: findings/code/seven-plate-cameras-wrong-times/still_impossible.csv
    label: The 917 impossible entries that our corrected times don't explain
  - path: findings/code/seven-plate-cameras-wrong-times/single_dates.csv
    label: 142 single plates for which one slip in the date fits
  - path: findings/code/seven-plate-cameras-wrong-times/cameras_checked.csv
    label: All 93 cameras checked for impossible hours; the test misses many clocks that are off by an hour or less
  repo: null
  data_inputs: "Wide-Field Plate Database at the GAVO Data Center (dc.g-vo.org, wfpdb.main), read on 27 December 2026"
credit:
  observed_by: "The observers of Konkoly, Sonneberg, Kvistaberg, Baldone, Mykolaiv and Simeiz"
  measured_by: "The list: M. Tsvetkov, K. Tsvetkova and colleagues, Sofia"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "Wide-Field Plate Database (WFPDB)"
  release: "Copy at the GAVO Data Center, data last updated 3 November 2022"
  usage_rules: "Public database, with credit to its authors. The corrected tables are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Skydex: the other entries of this hunt, two on Harvard's plates (harvard-fa-plate-times-1949-1954, harvard-plate-dates-and-times) and ours on APPLAUSE"
  - "Web search, the database's description, the Kvistaberg archive page in Uppsala"
  result: "We found no earlier word on these seven cameras. We haven't read every paper by the database's team, and some appeared only in print. Bloom, Coughlin and Guillochon found similar errors in Harvard's plates; Bucher, Faye and Mercer in APPLAUSE."
reported_to: "not yet"
---

## Plain-language summary

**In a large public list of old sky photographs, 24,531 plates from seven cameras carry a wrong time.** For 14,016 of them half are off by more than seven hours; for the others the clock is one or three hours ahead. Each camera has its own simple mix-up, so the right time can be worked out again by one rule for each camera. It matters because whoever finds a strange dot on an old plate asks first whether an asteroid stood there at that hour. With a wrong hour, an ordinary asteroid can look like a new star.

Against it: we found the mix-ups after the search that we had planned, and that search missed several of its own marks. Only 3,242 plates have a second record that agrees. We looked at no picture, and 917 impossible entries stay unexplained. AI agents did all the work, and no astronomer has checked it. This is about old paperwork, not about the sky.

## Results

| Camera | Plates | What happened | Middle error | Possible as listed | Possible corrected |
|---|--:|---|--:|--:|--:|
| Konkoly, Hungary, 60 cm, 1962 to 1980 | 8,760 | Clock on the wall, one hour ahead, never converted | 1 h | 99.1% | 99.7% |
| Sonneberg, Germany, 50 cm, 1952 to 1993 | 7,236 | Clock hours counted from noon, converted as if they were star time | 7.1 h | 41.6% | 99.8% |
| Kvistaberg, Sweden, 100 cm, 1963 to 1999 | 3,193 | Star time converted to Universal Time twice | 9.5 h | 42.5% | 100.0% |
| Baldone, Latvia, 80 cm, only 1969 and 1984 | 1,755 | Clock three hours ahead, never converted | 3 h | 76.8% | 98.9% |
| Sonneberg, 14 cm (B), 1930 to 1933 | 1,728 | Hours after noon halved | 5.6 h | 31.6% | 99.9% |
| Mykolaiv, Ukraine, 12 cm, planets only | 1,023 | Saturn and Jupiter: star time listed as Universal Time. Venus in the morning sky: date a day early | 11.2 h | 43.5% | 98.9% |
| Simeiz, Crimea, 12 cm, 1909 to 1915 | 836 | Local hours from noon, listed as Universal Time | 9.7 h | 2.1% | 97.5% |

*Possible* means that at the begin of the exposure the Sun stood more than 5 degrees below the horizon and the field more than 5 degrees above it. *Universal Time* is the common clock of astronomy. *Star time* follows the stars and gains four minutes a day. The picture shows the last two columns for six cameras, for Mykolaiv only the plates of Saturn and Jupiter.

For 7,832 plates the date changes, too. By luck 313 are off by less than a quarter of an hour.

The corrected times of Sonneberg's 14 cm camera B follow its twin camera A. A very probably lists the middle of the exposure, so these times are very probably middles, too. The list gives no exposures for B; A's were mostly 30 minutes, so B's plates probably began about a quarter of an hour earlier.

**At Kvistaberg the place is off, too,** by about half a degree, in the south by up to four. The centers of the fields were moved from the coordinates of 1950 to those of 2000 twice, like the hours, and south of the equator the minutes were added instead of subtracted. Doing this again gives the listed center within 3 arcminutes for all 3,205 plates whose center of 1950 we know. The file `UPS100_places.csv` holds corrected centers.

In the rest of the list only 2.4 in 1,000 entries are impossible (340,110 plates with an hour). But this test misses small clock errors: with mistakes planted in whole years of a camera it found about 8 of 10 clocks that were two hours off, between 1 in 20 and 1 in 2 that were one hour off, and we didn't test smaller shifts. Found later: 37 of the 93 cameras seem to list the middle of the exposure, and perhaps only the copy's word "start" is wrong. Jena's 60 cm camera is very probably an hour late ([follow-up](https://skydex.org/seven-plate-cameras-wrong-times#followup-listed-time-is-often-the-middle)). Also found later: ESO's 1 m Schmidt camera (ESO100) keeps the evening's date after midnight Universal Time, so nearly all of its 7,706 plates very probably stand a day early ([follow-up](https://skydex.org/seven-plate-cameras-wrong-times#followup-supercosmos-times-a-day-off)). A test for possible hours can't see that.

**What stays unexplained:** 917 of the 10,071 impossible entries, 553 from 53 other cameras, 176 from Baldone, 133 from Konkoly, 55 from the other five.

## What was known before

- **Similar errors in other archives were found first by others.** Joshua Bloom dated Harvard plates from the sky itself ([Color Blind Date++](https://github.com/profjsb/blinddate)) and found 899 that are 6.5 hours off. [Michael Coughlin](https://skydex.org/harvard-fa-plate-times-1949-1954) and [James Guillochon](https://skydex.org/harvard-plate-dates-and-times) corrected 1,083 and 2,933 more. In the archive APPLAUSE, C. Bucher found exchanged places, [D. Faye](https://github.com/damianfye/applause-plate-clocks) wrong time zones and [A. Mercer](https://github.com/anthonymerx/plate-transient-checks) shifted days.
- **In the archive APPLAUSE** the same mix-up, hours from noon read as star time, also stands, at Potsdam in 1956. That archive has [an entry of its own](https://skydex.org/applause-plate-archive-wrong-times).
- **On these seven cameras we found no earlier word** on 27 December 2026. We haven't read every paper by the database's team.
- **The database itself** marks missing and doubtful hours. Its notes hold the logbook lines that let us find the causes.

## The data we used

| Source | Used for | Left out |
|---|---|---|
| Wide-Field Plate Database, copy in Heidelberg, data of 3 November 2022 | 415,145 plates of 93 cameras; 381,782 with an hour | Harvard, Palomar, Tautenburg, Hamburg, Bamberg, Potsdam |
| Kvistaberg's own list in Uppsala | second record for 3,192 plates | |
| Minor Planet Center | asteroids and comets that Kvistaberg, Simeiz and Konkoly measured on their plates | |

Of the seven cameras, 170 plates have no hour or exactly 0h. They get no corrected time.

## How we measured

- **First question, for every plate:** was it night, and was the field up? An entry is *impossible* if in the middle of the exposure the Sun stood higher than 6 degrees below the horizon, or the field lower than 5 degrees above it. 10,071 plates are impossible. 191 more show Venus, comets or other bright bodies that one may photograph at dusk; they aren't counted.
- **Where the errors sit:** six cameras explain nine in ten of the 10,071. The seventh, Konkoly, is only an hour off and hardly shows this way.
- **The causes:** we read these cameras' notes and tried simple mix-ups until logbook, list and dark sky fitted together. The program holds the seven rules.
- **Second question:** do the dates run in the order of the plate numbers? In these seven cameras 37 plates also have a wrong-looking date, for example one "of 1900" between plates of October 1984, and 25 fit the order only a day earlier or later. There we repair only the hour, and the table says so. The 25 are a hint, not a proof: the one that can be checked has our day in the observatory's list. A wider rule finds 83, and at Kvistaberg it is wrong for all 8.
- **One formula behind two cameras:** take the logbook's hours, subtract the longitude and Greenwich's star time at 0 hours of that day plus 2 minutes (half of its daily gain), and forget to turn star hours into clock hours. Used once on Sonneberg's clock hours (50 cm), this gives the listed times. Used twice on Kvistaberg's star time, it gives the listed times there. We worked backwards from it.
- **How exact:** minutes at Konkoly, Kvistaberg, Baldone and Mykolaiv if the clocks were right, about 9 minutes for Sonneberg's 14 cm, a quarter of an hour at Simeiz, an hour or two for Sonneberg's 50 cm.
- **Status in the tables:** C if a second record of that very plate agrees, X if it disagrees, P (provisional) if there is none.

## How we tested it

The plan was read twice by an AI agent who wasn't involved, and frozen before the entries were loaded. The seven mix-ups came afterwards, outside the plan. Then we wrote down marks for a blind repeat: an AI agent of the same model, who didn't know our result, got ten cameras without their names and was asked whether their times can be right.

| Test | Mark | Outcome |
|---|---|---|
| Kvistaberg against the observatory's own list, day and begin to the minute | none, added later | 3,189 of 3,192 agree; as listed 11. The list is very probably the entries' source |
| Kvistaberg against 205 asteroid places measured on its plates | none, added later | 204 fall into an exposure, give or take 3 minutes; as listed 9 |
| Simeiz against its asteroids | none, added later | 27 of 32 plates agree within minutes, 5 are half an hour to two and a quarter hours off |
| Konkoly against three comets of 1974, 1977 and 1980 | none, added later | 28 of 33 places fit an hour earlier, none as listed, 5 neither way |
| Sonneberg 14 cm (B) against camera A beside it | none, added later | 1,610 of 1,725 pairs within 9 minutes. Not independent: the rule was read off these pairs |
| Does the one formula give the listed times to 2 seconds? | none, added later | Sonneberg 50 cm, used once: all 7,249. Kvistaberg, used twice: 3,189 of 3,192; used once: none |
| Steps back in time from one plate number to the next, listed and corrected | none, added later | Sonneberg 50 cm 304 and 26, Kvistaberg 141 and 28, Mykolaiv 31 and 4. Shows nothing for the other four |
| Plates possible only corrected, or only as listed | none, added later | Sonneberg 50 cm 4,213 against 2, Baldone 388 against 2, Konkoly 138 against 1 |
| Mykolaiv: the planet's place tells the day | none, added later | Saturn and Jupiter 38 of 44, Venus 145 of 152 for the corrected day |
| Blind: Kvistaberg, Simeiz, Sonneberg 50 cm | 90 of 100 plates | Passed: 97.9, 100 and 99.6 of 100, against our tables of that time |
| Blind: Mykolaiv, Saturn and Jupiter | 90 of 100 plates | **Missed:** 79 |
| Blind: Sonneberg 14 cm, Konkoly, Baldone | none | Found again without a hint |
| Blind: three cameras without a known error | "right as listed" | Passed: no false alarm |
| Planned search: share of impossible entries | 1.7 to 15 in 1,000 | **Missed:** 26, because of these cameras |
| Planned search: dates that one slip explains | 0.8 to 7 in 1,000 | **Missed:** 0.4 |
| The same: false hits | at most 10 in 100 | Passed barely: 9.9. **Missed** for quieter cameras, which get no dates |
| The same: Moon and direction of the telescope | 0.80 with 50 nights | **Can't tell:** 0.72 and 0.64 with 30 and 25 nights |
| The same: second records, open and blind | 20 plates; 27 of 30 | **Missed:** too few exist; blind 21 of 21 agree |

**Why Mykolaiv failed.** The hours agreed, but the helper put every fifth plate a day later. The planets show that the helper was right and we were wrong. The table now holds the helper's rule.

**Where we don't follow the helper.** They would take an hour off at Konkoly after 1980, too. Nine comet places from 1985 to 1989 fit the time as listed, so the mistake ends between 1981 and 1985. Some summer plates up to 1990 still look an hour late; we don't correct them.

**What readers found in our tables.** 111 Sonneberg plates had the time of another exposure on the same plate. 13 Kvistaberg plates had got a time although their hour is unknown. 11 more, begun just before midnight, stood a day too early. That led us to the exact formula; our first rule had been 1 to 6 minutes late. And we had overlooked two notes of the blind helper, on the places and on one Kvistaberg night listed in 1995 that shows comet Hyakutake of 1996. And our program had misread the 50 lines of the observatory's list that have no end time. All of this is repaired or marked.

**Single dates.** In all cameras together, 716 of 336,290 plates stand out of order, and for 142 exactly one slip fits, such as a wrong month. These are only about 50 cases, because a slip often covers a whole night, and about 14 plates will be false hits. Heidelberg's own list bears out our date in 4 of 4 cases, Kiso's speaks against us in 3 of 10. So we say "a slip fits", not "is a slip". One pattern stands out: by the local date, plates of 31 January are listed 31 days early, all 31 at Kiso, 24 of 60 at Asiago, 2 in Rome.

## What speaks against it

- **Most corrected times rest on indirect signs:** logbook lines, the dark sky and the places of planets. For Sonneberg's 50 cm, Baldone and Mykolaiv no plate has a second record of its hour.
- **The zone of Sonneberg's 50 cm camera is assumed.** Every clock from Universal Time to an hour and a half ahead fits the dark sky. We took Central European Time; summer time may add an hour.
- **Mykolaiv's day is a second try,** not tested blind again.
- **70 corrected times are still impossible,** and 17 of these were possible as listed. The tables mark them, except at Konkoly.
- **8 plates disagree with their second record,** 3 at Kvistaberg and 5 at Simeiz.
- **We used one copy of the database.** The original in Sofia may be better. We don't know at which step the hours went wrong. One formula at two observatories speaks for a step on the way into a common list, not for the observatories.
- **We didn't do steps 3 and 4 of this hunt:** dating the pictures themselves from the motion of stars, from asteroids or from variable stars.
- **Most single slips can't be seen from the numbers alone.** Two cameras in Kyiv that worked together show it: of seven wrong months and years our rule repaired one.

## What would settle it

- One page each from the logbooks of Sonneberg, Mykolaiv and Baldone would show how the hours were counted.
- An asteroid or comet on a scan from Sonneberg's 50 cm camera gives the time to a few minutes, and with it the zone.

## Sources

[Wide-Field Plate Database](https://dc.g-vo.org/tableinfo/wfpdb.main), Institute of Astronomy, Sofia: M. Tsvetkov, K. Tsvetkova and colleagues. [Kvistaberg's plate archive](https://www.astro.uu.se/history/schmidtarchive/schmidtarchive_info.html), Uppsala. [Minor Planet Center](https://www.minorplanetcenter.net/). Kiso Observatory and Landessternwarte Heidelberg: their own plate lists.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: We had called the rest of the list good. Our test can't show that.
- 2026-12-27: The corrected times of Sonneberg's 14 cm camera B are very probably the middle of the exposure. We had left that open, and the README called them the start.
