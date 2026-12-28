# Seven plate cameras with a wrong time: files

`python3 numbers.py` works out every corrected time again from the recorded one by the rule of its camera, compares it with the tables, and counts the numbers of the entry that come from these files. It needs Python 3, nothing else, and takes a few seconds.

**One table per camera** (KON060, SON050, UPS100, BAL080, SON014B, MYK012, SIM012A), 24,531 plates together:
- `plate`: the plate's number in the Wide-Field Plate Database, without the camera's name.
- `recorded`: time of the exposure in Universal Time as the database lists it (its copy says start), read on 27 December 2026.
- `corrected`: the begin as we work it out by the rule of the camera, for SON014B very probably the middle of the exposure. It is not measured on the plate.
- `status`: **C**, checked (the hunt's word is "confirmed"), only if a second record of this very plate agrees (3,242). **X**: a second record of this plate disagrees with our time (8). **P**, provisional: no second record (21,281).
- `warning`: "date doubtful" (37 plates with a wrong-looking date), "a day later?" or "a day earlier?" (25 plates that fit between their neighbors by number only after that; in both cases only the hour is repaired), "marked uncertain" (15, by the database itself), "still impossible" (70: by daylight or too low even at the corrected time; not worked out for Konkoly).
- `object`, only for Mykolaiv: Venus, or another planet (Saturn or Jupiter), because Venus has its own rule.

| Camera | Rule | C means | How exact |
|---|---|---|---|
| KON060, Konkoly, 1962 to 1980 | listed time minus 1 hour | a comet that Konkoly measured on the plate (26) | minutes |
| SON050, Sonneberg | the formula below, backwards, gives the clock hours from noon; minus 1 hour for Central European Time | none | the zone is assumed: up to 1 hour, one more in years with summer time |
| UPS100, Kvistaberg | the formula below, backwards twice, gives the logbook's star time and evening; from there the usual way to Universal Time | the observatory's own list has the same day and begin, to the minute (3,189) | a minute |
| BAL080, Baldone, 1969 and 1984 | listed time minus 3 hours | none | minutes, if the clock is right |
| SON014B, Sonneberg | noon plus twice the listed hours after noon, plus 0.495 hours | none; the rule was read off the twin camera A | 9 minutes for 1,610 of 1,725 pairs |
| MYK012, Mykolaiv, planets only | Saturn and Jupiter: the listed hour is local star time in the night that begins on the listed date. Venus listed before noon: one day later | none; the planets' places speak for the day | minutes, if the day is right |
| SIM012A, Simeiz | local hours from noon, longitude 34.0 degrees east | an asteroid that Simeiz measured on the plate, within 5 minutes (27) | a quarter of an hour is open |

**What stands behind single points**
- The corrected times of SON014B follow its twin camera A. A very probably lists the middle of the exposure, so these times are very probably middles, too. The list gives no exposures for B; A's were mostly 30 minutes.
- 197 plates of SON050 hold several exposures, each with its own logbook line. We used the line whose hours, read as star time, give the listed moment. 13 plates of 22 to 30 August 1990 really carry star time; they are right as listed and not in the table.
- **The formula.** Hours *s* of the evening *E*, minus the longitude, minus Greenwich's star time at 0 hours of day *E*, minus 2 minutes (half of its daily gain); a result before noon belongs to the next date. Star hours were not turned into clock hours. Used once on Sonneberg's clock hours and twice on Kvistaberg's star time, it gives the listed times within 2 seconds (all 7,249 and 3,189 of 3,192 plates).
- The 37 doubtful dates: 15 come from the search for dates out of order. Four are one night at Kvistaberg listed in 1995, also in the observatory's own list: three of the plates carry the name of comet Hyakutake, which was found in January 1996 and stood in the field of two of them on 23 March 1996; the third (003059) is listed at 4 hours of right ascension instead of 14, probably a slip. 18 lie over 150 days from the six plates nearest by number, or over 20 days from the plates just before and after, which belong together. Smaller slips may still hide.
- Baldone: the blind helper thinks that in the summers of the 1980s 4 hours were taken off instead of 3. We leave that open. Latvia had summer time then, so 4 may be right. 220 plates of 1995 and 2004 look two or three hours late, too; that is only suspected, and they aren't in the table.
- Plates without an hour (103) and plates listed at exactly 0h (67) are left out.

**UPS100_places.csv**: centers of 3,206 Kvistaberg plates in degrees, coordinates of 2000, as listed and corrected. The listed ones went from 1950 to 2000 twice, and for southern fields the minutes were added instead of subtracted each time (-5 degrees 25 minutes was read as -5 + 25/60). `from`: where the center of 1950 stands, in the plate's note (2,131) or in the observatory's own list (1,074). Sent the faulty way, it gives the listed center within 3 arcminutes for all 3,205. One plate, 000091B, has no such center and was worked out backwards. 003059 probably has a wrong hour of right ascension in the original already.

**Only suspected, not in the tables:** 39 plates of Pulkovo's 34 cm camera seem to carry star time. Some plates of small Sonneberg cameras from the 1950s to 1970s fit only if they were taken in Windhoek, Namibia; then the place is wrong, not the time.

**single_dates.csv**: 142 plates of all cameras whose date is out of order and for which exactly one slip fits. `fits` is the date after that slip, not a proven date. About 14 of them are false hits by our count. `plates_together`: how many plates in a row share the slip.

**still_impossible.csv**: the 917 entries of all 93 cameras that are impossible as listed and that our corrected times don't explain. Heights of Sun and field in degrees, in the middle of the exposure at the listed time. `in_our_tables`: 1 if the plate has a corrected time that is impossible, too.

**cameras_checked.csv**: all 93 cameras that we checked for impossible hours. `impossible_entries` leaves out bright bodies that one may photograph at dusk. "No camera-wide error seen" doesn't mean that each plate is right, and the test misses many clocks that are off by an hour or less. Found later: 37 of the 93 cameras seem to list the middle of the exposure, and perhaps only the copy's word "start" is wrong. JEN060 is very probably an hour late. The [follow-up](https://skydex.org/seven-plate-cameras-wrong-times#followup-listed-time-is-often-the-middle) has a table of all 93 cameras with rule and certainty.

**Not counted by the program:** the shares of possible plates, the tests with asteroids, comets, planets and the twin camera, the blind repeat, and the tests of the single dates.

**Credits.** The list is the Wide-Field Plate Database, Institute of Astronomy, Sofia (M. Tsvetkov, K. Tsvetkova and colleagues), read through the GAVO Data Center in Heidelberg. Second records: Uppsala Astronomical Observatory and the Minor Planet Center. Text and tables CC BY 4.0, program Apache 2.0.
