# ESO 1-m Schmidt plate log: is the date a day early? Rules fixed before any test was run

Ella Puerto (@eagnespuerto), 2027-01-02. Skydex hunt `misdated-historical-images` (asked for by Josh Bloom).

## Block

All 8,055 rows of the ESO 1-m Schmidt telescope (`ESO100`, La Silla, 1972-1991) in the Wide-Field Plate
Database (WFPDB) at the GAVO data centre, table `wfpdb.main`, read on 2027-01-02. 7,706 rows have a date.
Control block: the 14,383 rows of the UK Schmidt Telescope (`SID124`, Siding Spring, 1973-1993) in the same table.

## What is already known, and what I had seen when I wrote this

- SuperCOSMOS dates of ESO, UK Schmidt and POSS-I plates are a day early: archive warning (2020), my ED138
  plate note (10.5281/zenodo.23765290, October 2026), Murtagh et al. (arXiv:2611.02371), and Owen Colegrove's
  Skydex follow-up `supercosmos-times-a-day-off`, which gives the causes and right times for 606 ESO plates.
- Colegrove also says in one sentence that the WFPDB list of this telescope keeps the evening's date, so that
  nearly all of 7,706 plates "very probably" stand a day early (7,437 begin after 0h UT). Evidence: 102 of 105
  plates with asteroids (1976-1982, one from 1991) and the order of plate numbers 1984-1991. No table for the
  WFPDB rows was published, and asteroids on plates of 1984-1990 were named as the missing test.
- Maxime Alay-Eddine measured mid-exposures from asteroid trails on 3,478 SuperCOSMOS plates, 226 from ESO.
- I had looked at row counts per year, filters, object names, and four single rows. I had not compared any WFPDB
  time with an asteroid, the Moon, a neighbour plate or another list.

So the day error is not my discovery. The questions are whether it holds for the whole log, when it starts and
stops, by exactly how much, and which rows are exceptions.

## Hypotheses

- H0: listed UT start is right. H1: rows with listed hour 0-12h UT are one day early; rows with listed hour
  12-24h UT are right.
- Size of the shift, if H1 holds: H1a exactly 1 solar day; H1b one sidereal day (0.99727 d), which is what
  results if UT was computed from star time with the evening's date.

## Tests

Shifts tried everywhere: s = -3 ... +3 days. Every shift is reported.

**T0, no images.** Listed times shared by several plates; dates outside 1969-1998; Sun above -12 deg or field
below the horizon at mid-exposure; repeated plate numbers; ESO/SERC field numbers against coordinates; dates more
than 6 days outside the range of the five plate numbers before and after ("out of order").

**T1, Moon.** Deep plates were exposed with the Moon down. Sample: direct photographs, exposure >= 50 min,
waveband not I or H. Count plates with the Moon (lit >= 10%) above the horizon at mid-exposure, for each s.
The right shift has the fewest. Pass: lowest count, and McNemar p < 1e-3 against every other s. Also by year
(descriptive), and where it starts and stops. Predictions: ESO listed 0-12h, s = +1; ESO listed 12-24h, s = 0 (may
be too few to decide); UK Schmidt, s = 0. Null: 15 runs with a random offset of 4-11 days per plate. The idea of using moonlight is
Bloom's (2026), who used it to separate candidate nights.

**T2, order.** Consecutive plate numbers, the first listed 21-24h and the second 0-12h UT. Under H1 the listed
time runs backwards by about a day and the corrected time runs forwards. Reported by year. Pass: >= 90% of
pairs that have a listed gap between -1 and +1 day.

**T3, moving targets.** Plates whose object is a named comet, planet or numbered asteroid, against JPL Horizons
at La Silla. Names used: P/HAL 1P, P/CRO 27P, P/GUN 65P, P/V-B 53P, P/W-H 123P, planets and Pluto, "(n)".
Names like 1986L are supernovae and are left out; plain "COMET" is left out at ESO. A plate decides if the target
moves >= 6 arcmin/day, the nearest shift puts it within 10 arcmin of the listed plate centre and the next best shift
is at least twice as far. Pass: >= 90% of at least 10 deciding plates at s = +1. Control: UK Schmidt "COMET" plates
of September 1985 to December 1986 against 1P, expected s = 0.

**T4a, asteroid trails (Alay-Eddine's measured middles)**, joined by plate number. Pass: >= 95% of the joined
plates within 30 min of the H1 time. H1a against H1b: median of (measured middle - listed middle - 1 d); H1a predicts
0, H1b -3.9 min; decided if the bootstrap 99% interval excludes one and holds the other.

**T4b, MPC positions of code 809.** Numbered asteroids discovered at La Silla 1974-1991 with an ESO100 direct
plate listed within 1.5 days of the discovery date; 200 drawn with seed 20270102. A position matches a plate at shift s if it
is within 2.6 deg in both axes of the centre and its time is within the exposure +/- 5 min. Plates that match at
one s only are counted. Pass: >= 90% of at least 20 plates at s = +1. Shifts other than 0 and +1 give chance.

**T5, star motions with Color Blind Date++.** A day cannot be seen in star motions; this tests the year.
12 ESO red plates drawn with seed 20270102 from the 606 in SuperCOSMOS, two 15 arcmin cutouts each, dated with the unchanged
`dssfit.py`/`wcsfit.py` of github.com/profjsb/blinddate, never reading the date. Flag: off by > 1 yr and > 4 sigma
on both cutouts. Control: shuffled motions (must lose the date). Any out-of-order plate of T0 that has a SuperCOSMOS
scan is dated too. Filters are not tested unless >= 40 stars match.

**T6, separate record.** Star time at start in the SuperCOSMOS list against the star time of the WFPDB time, for the
plates in both: does star time + evening's date give the WFPDB hour?

## Table

- corrected start = listed start + shift, if the listed hour is 0-12h UT; otherwise unchanged. Shift = H1a or
  H1b as T4a decides; if undecided, 1 day with +/- 4 min.
- **confirmed**: the plate itself has a passing T3, T4a or T4b test. **provisional**: rule only.
  **contradicted** rows (a test picks another shift) and **open** rows (out of order by > 6 days, or Sun up or field
  down at the corrected time) get no corrected time and are listed with the reason.
- If T1, T2 and T4a do not all pass, no table is published for the years that fail.
- Rows also in Colegrove's table are marked, so they are not counted as new.

## Stop rule

Each test is run once with these rules. Anything added later is labelled "added later".

## Added later (2027-01-02, after T0-T4a had run)

**Results that made this necessary.** T3 failed: 14 of 15 deciding plates do not fit H1. Twelve of them show Halley on 27 April to
10 May 1986, each pointed where the comet was 24 h before the H1 time. Either the pointing came from the 0h UT
row of the ephemeris for the evening's date (H1 holds), or this run was logged under the morning's date (H1 fails
there, and rows listed 21-24h are a day late instead).

**T3b, referee plate 6494.** Red survey plate of the night listed as 1986-05-05, in SuperCOSMOS. Rule, written before
any pixel was fetched: take all asteroids with V < 16.5 (JPL) inside the plate at 1986-05-05 07:15 UT (log right) and
at 1986-05-06 07:11 UT (H1). Cut out the predicted trail at both times. Score each trail against 15 parallel
trails offset by 12-54 arcsec. The day with more trails above its highest control wins, if the difference is at least 2.
If H1 loses, all rows from 1986-04-27 to 1986-05-10 become "contradicted". If undecided, they become "open".

**T7, where the minutes come from (exploratory, found while reading T6).** On the 604 plates that are also in the SuperCOSMOS list, star time at
start and listed UT disagree by whole steps of 3.93 min (one sidereal day). The steps follow the calendar: +1 if the Greenwich star time
passes 24h, -1 in April and September, -31 on 31 January (3 of 3 plates), 0 otherwise. Both halves of the plates (even and odd
numbers) show it, but I printed them together, so this is a description and not a blind test. If it is right:

    true start = listed start + 1 day + (steps - 1) x 3.9318 min        (rows listed 0-12h UT; without "+ 1 day" and "- 1" for 12-24h)

Tests written before they were run:
- **T7a, 31 January.** The star time says that these plates began 2h02m before the listed hour. On the SuperCOSMOS red plates 3142, 5938 and 6354, asteroids
  with V < 16.5 at the middle of the exposure by star time and by listed UT (both on the next day), scored as in T3b (trail of the whole
  exposure, 15 controls). The time with more trails above their controls wins, over all three plates together, if the
  difference is at least 2. Secondary: hour angle (star time minus RA) of all plates listed on 31 January against all others.
- **T7b, MPC positions (T4b).** Their times against the middle of the exposure: the scatter must be smaller, or the median
  closer to 0, with the steps than without.
- If T7a fails, rows of 31 January are "open". If T7b fails, corrected times are given as +1 sidereal day with +/- 5 min.

**T7a, second try (written 2027-01-02, after the first gave no asteroid and before any pixel was fetched).** No asteroid with V < 16.5 was
in any of the three fields, which lie 52 to 88 deg from the ecliptic. So: the two fields at 52 and 53 deg (3142, 5938), V < 18.5, same score and
same rule (a difference of at least 2 over both plates together). JPL is asked once per plate, at the middle by star time; the place at the
middle by listed UT follows from the rates. If this is undecided too, the rows of 31 January are "open", and the likely time
stands in the note only. The hour angles (secondary) do not change that.

**Change to the second try (written before its asteroid lists or pixels were seen).** JPL's field search did not answer in 300 s, twice. The lists now come from the
Minor Planet Center's orbit file, integrated here with the Sun and eight planets; on plate 6494 this finds all five asteroids of T3b. Exact places come
from JPL Horizons. Plate 6354 is added, since it costs nothing now. Rule unchanged: a difference of at least 2 over all plates together, else "open".

**Outcome of the second try.** No asteroid with V < 18.5 was inside any of the three plates, so there was nothing to score. T7a stays undecided and the rows of 31 January are "open".
