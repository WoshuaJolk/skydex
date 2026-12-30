# Potsdam plates: a second clock reading for the page's batch C, and 424 more rows

`python3 check.py` counts the numbers of the follow-up again and says whether they are the ones in the text. Only those of the first attempt at the order test and of the overlap test are missing: they need all Potsdam rows, which aren't attached. It needs plain Python 3, no packages and no network. `python3 check.py --write` writes the three tables.

## Files

| File | What it holds |
|---|---|
| `provisional_191.csv` | The page's 191 provisional rows of batch C. `page_ut_mid` is the page's new middle time, `ut_mid_from_series` ours, `result` and `use` say what we found and what we would do, `note` says why |
| `new_times_424.csv` | 424 more exposures. `listed_ut_mid` is the archive's middle time, `new_ut_mid` ours, `earliest_ut_mid` and `latest_ut_mid` the limits, `off_by_at_most_min` the larger distance to them in minutes, `moved_h` the change in hours |
| `series_188.csv` | The 188 series: both written readings, minutes between them, minutes of light, seconds to spare for each gap. `light_if_no_gaps` repeats the minutes between the readings, for the line in the chart |
| `written_starts.csv` | 344 untouched exposures with a written start, from the 121 nights of the new times, as the archive gives them. For the test with the plate numbers |
| `potsdam_exposures.csv` | 999 rows of the exposure table of APPLAUSE DR4, archive 1, as the archive gives them: all exposures on the 179 plates with a blank start. `in_audit` marks the page's batch C |

Star times are written as in the archive, such as `ST 18:30`. All other times are UT (world time).

## Method

1. A series begins at an exposure with a written start. It ends at the last written end before the next written start on the same plate. The order is that of the exposure numbers.
2. The time between the two readings is turned from star time into ordinary time (divided by 1.00273791). The lengths of all exposures are taken off. What is left is the time for the gaps.
3. A series fits if 0 to 10 minutes are left for each gap. One minute less than nothing is forgiven, because the readings are rounded to the minute. No series needed that: the only one below zero, plate 5364, is short by 61 seconds.
4. The new middle time assumes equal gaps. The limits come from the two extremes: all the free time after the exposure, or all of it before. Half a minute is added on each side for the rounding.
5. The last exposure of a series is tied to the written end, as on the page.

A second agent with its own program got the same 612 middle times (188 in batch C, 424 more) within half a second.

## The order of the plate numbers

Potsdam numbered its plates one after the other. So a new time should lie after the plate with the next lower number of the same night and before the one with the next higher number. We had written this test down before the count.

The first attempt told us nothing: only 184 of 630 untouched exposures passed, against 92 of 124 new times of batch C. There were two reasons. Many of the "untouched" exposures had the same fault. And Potsdam often exposed two plates at the same moment: of 288 written starts in `written_starts.csv`, 55 stand on two plates or more. Such twins can't come one after the other. So we changed the comparison after seeing that result. It now uses exposures with a written start only, and leaves out twins (plates that share a written start).

The change didn't make the test easier. With written starts only and the twins left in, 418 of 440 new times pass, but only 158 of 273 untouched exposures. Leaving out the twins lifts the untouched ones to 97 percent, and the mark with them.

We had planned a second test: the archive lists one telescope, so a new time shouldn't overlap with an exposure on another plate. It can't tell anything. Of the untouched exposures of these nights 297 of 681 overlap, of batch C 2 of 144 at the new times and none at the listed ones.

| Exposures | In the right order |
|---|--:|
| Untouched, with a written start, same nights | 222 of 228 |
| New times, batch C | 95 of 100 |
| New times, the 424 | 256 of 277 |
| All new times | 351 of 377 |
| The same at the listed times | 189 of 377 |
| New times moved earlier by 0.5, 1 and 2 hours | 350, 300 and 243 of 377 |
| New times moved later by 0.5, 1 and 2 hours | 268, 194 and 131 of 377 |

The others have no plate from their night to compare with, or only a twin. The mark we had set was 95 percent of what untouched exposures reach. Batch C gets 97.6 percent and passes. The 424 get 94.9 percent and miss it. All that fail are from the two nights below, and on all other nights every tested new time is in the right order. We saw that only afterwards, so it may explain the miss but doesn't undo it. The 377 rows aren't independent: they lie on 75 plates, and on 71 of these every tested row is in order. At the listed times only rows without a lower number in their night pass, 189 of 189. With a lower number it is 0 of 188, at the new times 166 of 188. The test is coarse: it doesn't notice a shift of half an hour to earlier times.

## Open points

- **13 December 1937 and 17 February 1938.** All 26 new times that fail the order test are from these two nights, on plates 5580, 5582, 5586 and 5597. On plates 5586 and 5597 (19 rows) a long series ran while another plate was exposed. For 5580 and 5582 (7 rows) the written starts themselves don't follow the numbers: 5581 and 5582 begin half an hour before 5580. Four of the six untouched exposures that fail are from 13 December, too. All this needs two cameras, as the twins do. The archive lists a single telescope, the Zeiss Triplet. We didn't follow this up.
- **21 November 1937.** 28 blank starts are from this night, on plates 5563 and 5565, three of them in batch C. We give no times for them, because it isn't clear whether "ST" is star time there.
- **The page's placeholder rows.** The page mentions 3,643 rows with a placeholder start in the whole archive and gives no list. We can't say how many of the 424 are among them.

## Data

APPLAUSE DR4, https://doi.org/10.17876/plate/dr.4, CC0. Funding for APPLAUSE has been provided by DFG (German Research Foundation, Grant), Leibniz Institute for Astrophysics Potsdam (AIP), Dr. Remeis Sternwarte Bamberg (University Nürnberg/Erlangen), the Hamburger Sternwarte (University of Hamburg) and Tartu Observatory.

Made with AI agents. No journal has reviewed it.
