# Files for the calendar of answer days

`python3 check.py` counts the numbers of the entry again. It is plain Python, needs no network and takes less than a second.

An answer day is the day on which a signal sent from Earth at the time of the pass would come back if somebody at the star answered at once. It says nothing about whether anybody is there.

## Files

- `passes.csv`: all 89 passes. `pass_utc`: when star and planet were closest, at the time of sending. `arcmin_from_planet`: how close, in arcminutes (1/60 of a degree). `answer_day`, `error_days`: our day and its error (one error). `write_it_as`: how we name it: up to ten days of error the day, up to sixty the month, above that the year. `second_program_answer_day`, `second_minus_first_days`: a second AI agent's program with star data it fetched itself. `outside_our_error`: 1 for the seven days that missed the mark. `class`, `record`: only for the 28 with an answer day before 2040.
- Classes. A: a record shows this dish sending while the star was inside its beam. B1: sending shown, star outside the beam. B2: the craft was followed, sending not shown. C: only the planet's place is known.
- `stars.csv`: the 135 stars. Place in degrees at `epoch`; `pmra`, `pmdec` in thousandths of an arcsecond a year; `plx`, `e_plx`: parallax (it gives the distance) and its error in thousandths of an arcsecond, after the repair told below; `e_own`: the error the source itself states; `rv`, `e_rv`: speed along the line of sight in kilometers a second (positive: away from us). V* TZ Ari is TZ Arietis, Wolf 28 is van Maanen's star, CD-23 14742 is Ross 154, BD-11 3759 is Gliese 555.
- `mars-places.csv`: where a dish had to point during the four proven passes, every five minutes, seen from the middle of the Earth: `ahead` is Mars where the signal meets it, `seen` is Mars where we see it. From NASA's planet table DE440.
- `pictures-on-past-days.csv`: what Breakthrough Listen, CASDA, ALMA, the VLA Sky Survey and the LOFAR sky survey list within three errors (at least two days) of the days that are over. The last five columns count days with pictures in the same weeks of the years around it (CASDA, ALMA and VLA Sky Survey only).
- `chart.py`: draws the picture.

## How a day is made

A star's picture in a catalog shows where it was when the light left it. From there it moves on in a straight line with its known motion and speed. We solve for the moment when the signal meets it, turn round at once, and go back from the same place. Mars bends or delays the signal by far less than a second. TZ Arietis comes toward us at 29.5 kilometers a second, which makes its day 1.1 days earlier. Error: distance (at least 0.02 thousandths of an arcsecond) and speed. For TZ Arietis: distance 4.1 days, speed 0.01 days.

## The beams

From the middle to where the strength is half: 10.3 arcminutes for a 26 m dish and 3.8 for a 70 m dish at 2.1 gigahertz, 2.3 for a 34 m dish at 7.2 gigahertz (handbooks of the Deep Space Network). A star counts as inside only if it is inside wherever the craft stood on its orbit, and both if the dish pointed ahead of the planet and if it pointed to where the planet was seen.

## The records of the four proven passes

| Pass | Record | Sending (UTC) |
|---|---|---|
| 7 February 2004, TZ Arietis | tracking file 4038f45a.tnf, set MGS-M-RSS-1-EXT-V1.0, dish 45 | "transmitting out the horn" 09:47:09 to 11:10:03; measuring tone 09:57:07 to 11:08:01, taking half of the steady tone's power; commands off in all 21,293 records |
| 13 February 1972, TZ Arietis | NASA report 19730015543 (JPL TM 33-523, volume 3), page 116, dish 62 | commands transmitted 12:23 to 20:15 |
| 15 January 1972, HD 4628 | the same, page 91, dish 41 | commands transmitted 07:48 to 12:45. The head of the same entry says "0 commands" |
| 15 January 1972, van Maanen's star | the same, page 91, dish 12 | commands transmitted 21:51 to 05:26. The star was closest three hours before that |

"Commands transmitted" doesn't mean without a break. For two of the stars the error is large (66 and 123 days), because by our rule an older satellite, Hipparcos, counts too where Gaia has trouble.

## Loudness

Dish of 2004: 10 kilowatts, half of it in the measuring tone, gain 67.1 decibels at 7.145 gigahertz, star 1.14 arcminutes off the middle of the beam (85 in 100 of the full strength; at the start of the 76 minutes about 66). Listener: noise of 10 jansky, five minutes, channels of 2.7 hertz, both polarizations. Dishes of 1972: 10 kilowatts, gain 51.8 decibels. The file of 2004 gives the power as 10.3 to 10.6 and the unit as watts; we read kilowatts, see the entry.

## All tests

| Test | Mark | Outcome |
|---|---|---|
| 20 passes behind craft that leave the solar system, printed by Derrick and Isaacson 2023 | 18 of 20 in the same year, give or take one | 20 of 20. A rough test: it doesn't notice a star that moves the wrong way |
| Five stars that planets really covered, 1959 to 1981 | all five within the planet's radius plus 0.2 arcminutes | 5 of 5. We had changed this mark before the plan was fixed |
| Second program, same star data | passes within an hour and 0.5 arcminutes, days within a day | 89 of 89 |
| **Second program, star data it fetched itself** | **every day inside our stated error** | **Missed: 32 of 89 outside, after the one repair 7** |
| Direction of sending against planet places of the Paris observatory | all within 0.1 arcminutes | 35 of 35 |
| Star places run back to the infrared survey of 1997 to 2001 | 9 of 10 within 1.5 arcseconds | 121 of 126 |
| Three faults put in on purpose | each found by one test at least | yes |
| Third program, written new for this entry, planet table DE440 (added later) | none | the same 89 passes within two minutes and 0.06 arcminutes, all days within a day |

**The missed test in full.** The plan said: if a test still fails after one repair, no calendar. Gaia's third and fourth star lists differ by more than the fourth one's stated errors. In the repair each star's distance error became at least as large as this difference; no day moved. So for many stars our error is this very difference, and the 82 days inside prove little. Of the seven outside, six are off by less than a day and one by 4.2 days (LP 756-18, answer in 2063; the second program had no speed for it). For April 2033 the second program says 1 April. The agent that had read the plan ruled that the calendar may go out, because a stated error holds in about two of three cases only. It had let the mark through before.

## Not counted again by check.py

The search for the passes itself (it needs the planet table), the tests except for the count of the missed one, the readings of the records, the archives' lists.

## Sources

R. Derrick and H. Isaacson 2023, arXiv 2304.07400. P. Fan, J. T. Wright and T. J. W. Lazio 2025, arXiv 2508.15425. A. Quirrenbach and others 2022, arXiv 2203.16504 (planet of TZ Arietis, one lap in 771 days; Gaia's fourth release finds 764 give or take 5). Gaia DR4 and DR3 (ESA). Hipparcos (ESA). Gaia Catalogue of Nearby Stars. C. Reylé and others 2021 (ten-parsec sample). SIMBAD (CDS, Strasbourg). DE421 and DE440 (Jet Propulsion Laboratory). Miriade (IMCCE, Paris).

One star, 2MASSW J1507-1627, stands in Derrick and Isaacson's table, too: through Voyager 2 its first possible answer is due in 2031, before our own days for it (2034 and later).

Tables and text: CC BY 4.0. Programs: Apache 2.0. Made with AI agents. No journal has reviewed it.
