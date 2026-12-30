---
parent: applause-dr4-timing-transpose-midpoint-color-audit
id: potsdam-star-time-second-clock
title: "Potsdam's provisional times: 187 of 191 can be used, four should wait, 424 more rows need the same fix"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "A second clock reading backs the page's new times for Potsdam: 186 of 191 provisional rows fit, one misses by a minute, four should wait. 424 more exposures have the same fault, on 145 plates of 1934 to 1938. They were taken 17 to 27 hours later than listed."
evidence:
  - label: "Use: 187 rows"
    value: "185 fit, 1 fits by hand (plate 5452), 1 misses by a minute (plate 5364)"
  - label: "Hold back: 4 rows"
    value: "Exposure 78719 (plate 5480) and exposures 78878, 78880 and 78882 (plates 5563 and 5565)"
  - label: "Same fault: 424 more rows"
    value: "New times for 145 plates. If readings and lengths are right, 274 of them are off by 10 minutes at most, the worst by 87"
  - label: "Test: ends dealt out by lot"
    value: "187 of 188 series fit with their own end reading. With another series' end 6 fit on average, 14 at most in 1,000 tries"
  - label: "Test: order of the plate numbers"
    value: "351 of 377 new times lie in the right order (93%), 189 of 377 listed times (50%), 222 of 228 untouched exposures (97%). Mark set before the count, 95% of what untouched ones reach: the page's rows pass (97.6), our 424 miss it (94.9)"
  - label: Data
    value: "APPLAUSE DR4, https://doi.org/10.17876/plate/dr.4 (CC0), plates of the Potsdam observatory. Funding for APPLAUSE has been provided by DFG (German Research Foundation, Grant), Leibniz Institute for Astrophysics Potsdam (AIP), Dr. Remeis Sternwarte Bamberg (University Nürnberg/Erlangen), the Hamburger Sternwarte (University of Hamburg) and Tartu Observatory"
reproduce:
  command: python3 findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/check.py
  data_inputs: "The attached files and the page's own corrections_timing.csv. No network"
  files:
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/series_188.csv
      label: "The 188 series: both readings, minutes of light, time to spare (the numbers in the chart)"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/provisional_191.csv
      label: "The page's 191 provisional rows, one by one: result, use or hold back"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/new_times_424.csv
      label: "424 more rows: listed time, new time, earliest and latest possible time"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/README.md
      label: "Method, columns, the test with the plate numbers, open points"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/check.py
      label: "Counts the numbers of this follow-up again, except those of the first attempts at the tests (plain Python, no packages)"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/potsdam_exposures.csv
      label: "The archive's 999 rows for the 179 Potsdam plates with a blank start"
    - path: findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/written_starts.csv
      label: "344 untouched exposures of the same nights, for the test with the plate numbers"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/series_188.csv", "x": "min_between_readings", "y": ["min_of_light"], "line": ["light_if_no_gaps"], "log": "xy"}
    mode: "scatter"
    x_label: "Minutes between the two written readings"
    y_label: "Minutes of light, all exposures of a series"
    x_log: true
    y_log: true
    series:
      - label: "Minutes of light in a series"
        style: points
        points:
          [[61.8, 60], [4, 3], [12, 8], [3, 1.1], [3, 1.1], [2, 0.3], [2, 0.3], [2, 0.5],
           [2, 0.5], [7, 1.8], [5, 1.8], [19.9, 16], [18.9, 16], [4, 3], [6, 4], [5, 3.5],
           [5, 3.7], [9, 6.5], [8, 6], [2, 1.8], [8, 6], [6, 5], [9, 7], [9, 6.7],
           [4, 3], [9, 6.7], [17, 15], [9, 6.7], [4, 1.8], [8, 6.7], [6, 4.2], [17, 13.7],
           [18, 13.7], [10, 7.2], [11, 7.2], [18, 14.2], [14, 12.3], [14, 12], [6, 4.2], [6, 4.2],
           [13, 6.2], [16, 6.2], [20.9, 6.2], [17, 5.8], [8, 5.7], [8, 6], [5, 2.5], [20.9, 6.3],
           [8, 6.3], [10, 5.9], [10, 6.7], [13, 9], [10, 7.6], [13, 12], [12, 8.8], [21.9, 10],
           [10, 8.5], [12, 10.3], [16, 11], [16, 15], [7, 5.2], [7, 5.2], [16, 15], [14, 12.5],
           [15, 12.5], [17, 15], [15, 14], [16, 14], [17, 12], [7, 8], [17, 15], [13, 11.5],
           [17, 15], [17, 15], [17, 15], [15, 1.7], [17, 2], [13, 2.2], [13, 2.2], [21.9, 2.9],
           [17, 2.2], [44.9, 41.2], [44.9, 41.2], [14, 2.2], [11, 1.4], [8, 1.5], [8, 1.2], [14, 1.7],
           [79.8, 78], [55.8, 54], [13, 1.7], [15, 3], [4, 2.3], [20.9, 13], [2, 1.5], [4, 2.8],
           [12, 1.6], [4, 2.8], [2, 0.8], [13, 2.6], [19.9, 4], [15, 13.5], [16, 13.5], [18, 2.5],
           [6, 4.5], [4, 3.5], [11, 2.3], [14, 2.3], [4, 3.5], [66.8, 62.3], [65.8, 62.3], [12, 2.3],
           [21.9, 3.4], [5, 4], [20.9, 4.1], [5, 4], [65.8, 62], [56.8, 54], [14, 3], [13, 3.6],
           [30.9, 4.2], [20.9, 3.6], [18.9, 3.8], [26.9, 3], [8, 3], [3, 2.5], [6, 3], [8, 3],
           [16, 4.8], [15, 3.8], [23.9, 5.2], [105.7, 102], [105.7, 102], [18, 3.8], [14, 3.9], [16, 4.2],
           [19.9, 3.9], [23.9, 3.7], [23.9, 3.6], [11, 3.4], [14, 3], [10, 3], [6, 3.1], [55.8, 53],
           [55.8, 53], [61.8, 59], [61.8, 59], [11, 8.8], [11, 8.8], [55.8, 55], [55.8, 55], [18, 17],
           [18, 17], [16, 15], [16, 15], [74.8, 71], [74.8, 71], [18, 14.8], [18, 7.5], [44.9, 43],
           [44.9, 43], [141.6, 120], [23.9, 21], [17, 15], [115.7, 100], [27.9, 18], [27.9, 18], [27.9, 18],
           [27.9, 18], [29.9, 18], [9, 8], [9, 8], [9, 8], [9, 8], [28.9, 24], [46.9, 29],
           [150.6, 81], [103.7, 68], [46.9, 32], [26.9, 19], [157.6, 68], [35.9, 25], [32.9, 19], [28.9, 19],
           [29.9, 19], [28.9, 19], [10, 8.5], [9, 8.5]]
      - label: "Limit: no time left for gaps"
        style: line
        points:
          [[2, 2], [157.6, 157.6]]
---

**SinatrasC's page is right about the fault in the Potsdam plates, and a second clock reading now backs nearly all of its new times.** Batch C there gives new times for 193 exposures, 191 of them marked provisional. We tested these 191 against a written time that the page hadn't used. 186 fit, one misses by a minute, and four should wait. We also found 424 more exposures with the same fault. (The page solved 22 rows that we had left open in earlier work. Thank you!)

## What to do with the rows

- **Use 187 of the 191.** [This table](https://github.com/macrogrants/skydex/blob/main/findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/provisional_191.csv) lists all of them, with "use" or "hold back" for each.
- **Hold back four:** exposures 78719, 78878, 78880 and 78882. The reasons are below.
- **Correct 424 more, as provisional times.** We haven't compared them with the logbook. [This table](https://github.com/macrogrants/skydex/blob/main/findings/followups/applause-dr4-timing-transpose-midpoint-color-audit/code/potsdam-star-time-second-clock/new_times_424.csv) gives the listed time, the new time, and the earliest and latest possible time.
- **Leave out 156 others.** Their starts are blank, too, but we have no new time for them. They are the rows of `potsdam_exposures.csv` that start at 00:00:00 and stand in neither batch C nor our table.

## The fault, and the second reading

Potsdam often took several exposures in a row on one plate: a series. The observer wrote down star time (ST), read from a clock that follows the stars and gains about four minutes a day on an ordinary one. They wrote it when the first exposure of a series began and when the last one ended. For those in between they noted only the length. The archive turned every blank start into 00:00:00 UT (world time) of the written date. That is what the page found.

The first series on plate 4970 shows it. The times are for the middle of each exposure. (SinatrasC read the logbook page of this plate.)

| Exposure | Written | Listed middle, UT | New middle, UT |
|---|---|---|---|
| 1 | 30 s, begins ST 23:03 | 18 August, 00:28:16 | stays |
| 2 | 5 s | 17 August, 00:00:03 | 18 August, 00:29:12 |
| 3 | 10 s | 17 August, 00:00:05 | 18 August, 00:29:57 |
| 4 | 20 s, ends ST 23:06 | 17 August, 12:15:30 | 18 August, 00:30:51 |

The page corrects the last exposure of a series, from its written end alone. But the start of the first one is written, too. So all exposures of a series have to fit between two readings.

We took every Potsdam series with a blank start, both readings and all lengths: 188 series. In 187 the lengths fit, with 0 to 10 minutes to spare for each gap between two exposures, and 59 seconds in the typical series. Could that be chance? We dealt the end readings out to the series by lot, 1,000 times. On average 6 of 188 fit, and never more than 14. In the chart, every point has to lie below the line. One lies just above it: plate 5364, see below.

**The order of the plates mostly agrees, too.** Potsdam numbered its plates one after the other. So a new time should lie after the plate with the next lower number of that night, and before the next higher one. We could test 377 of the 615 new times, the page's and ours. 351 are in the right order (93%). At the listed times only 189 are (50%), and only where the night has no lower number: a time that is too early can't fail there. Of untouched exposures from the same nights 222 of 228 are in order (97%). We changed this test after seeing its first result, see the end.

Before the count we had set a mark: 95 percent of what untouched exposures reach. The page's rows pass it, with 97.6 percent. **Our 424 rows miss it, with 94.9.** All 26 new times that fail are from two nights, 13 December 1937 and 17 February 1938. Plates were exposed side by side then, so their numbers don't follow the clock. On all other nights every tested new time is in order. We saw this only afterwards. It may explain the miss, but doesn't undo it.

## The 191 rows, one by one

185 fit, 1 fits by hand, 1 misses by a minute, 1 contradicts its series and 3 can't be decided. That makes 191.

| Rows | Plate | Result | Use? |
|--:|---|---|---|
| 185 | many | They fit. Our middle times agree with the page's to about a second, as they should: both start from the written end. So do its two confirmed rows. | yes |
| 1 | 5452 | Fits by hand. The length of one exposure is missing, but there is room for 30 minutes. | yes |
| 1 | 5364 | Misses by a minute: 8.0 minutes of light between readings 7.0 minutes apart. The readings are rounded to the minute, and that can explain nearly all of it. | yes, good to a minute or so |
| 1 | 5480 | Contradicts its series. | wait |
| 3 | 5563 (one row), 5565 (two rows) | Can't be decided. | wait |

## Why four should wait

- **Exposure 78719, plate 5480, 17 July 1936.** The written end is only "ST 18", without minutes. The page's middle, 21:24:57 UT, follows if that means 18:00. But the first exposure of this plate began at ST 18:20, which is 21:45:39 UT, and this is the fourth. So the new time is at least 23 minutes too early.
- **Exposures 78878, 78880 and 78882, plates 5563 and 5565, 21 November 1937.** These are the page's three twilight rows. Read as star time, plate 5563 begins at 12:39 UT, with the Sun 14 degrees up. Nobody can photograph a faint asteroid then. Read as ordinary clock time (Central European Time), both plates were taken between 16:32 and 19:56 UT, with the Sun at least 12 degrees down. So the "ST" may be wrong here.

The logbook pages of these plates could settle it. We haven't seen them.

## 424 more rows with the same fault

The exposures in the middle of a series have no written end. The archive put them right after midnight at the beginning of the written date. It was dark then, too, so a daylight test doesn't catch them. The two readings do: these exposures were taken 16.6 to 27.3 hours later than listed, typically 21.6.

They lie on 145 plates with written dates from 17 August 1934 to 24 October 1938. 172 show the star RY Ursae Majoris and 160 the asteroid Eros. For an asteroid the time matters most, because it moves.

The new times assume equal gaps between the exposures. The true gaps aren't known, so the table says how far off each time can be at most, if the readings and lengths are right. That is 10 minutes or less for 274 rows, 7 minutes for the typical row and 87 minutes for the worst.

## What this doesn't show

- We tested written times against each other, not against the sky or the logbook pages. Both readings come from the same clock. If it was wrong, both are. A wrong date, or a whole series shifted by half an hour, could pass both tests.
- The order of the exposures is taken from their numbers. The earliest and latest times hold only if this order, the readings and the lengths are right.
- The limit of 10 minutes for each gap wasn't fixed before we saw the rows.
- We planned the test with the plate numbers beforehand, but changed it after seeing its first result. Only 184 of 630 untouched exposures had passed, against 92 of 124 of the page's new times. Many of the untouched ones had the same fault. And twin plates, exposed at the same moment, can't come one after the other. Both are left out now, which made the mark harder to reach (see the README).
- We had planned one more test: new times shouldn't overlap with another plate. It can't tell anything, because 297 of 681 untouched exposures overlap, too.
- Potsdam has 773 blank starts. Of these, 188 are in batch C and got a time from their series, 424 are new here, and 161 got none from the program. Of those 161, 108 have no written length, 28 are from 21 November 1937, and 25 stand in series without a whole set of readings. Five of the 161 are rows of batch C, which we looked at by hand.
- We looked at Potsdam only. The page mentions 3,643 placeholder rows in the whole archive, without new times. Some of our 424 may be among them.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
