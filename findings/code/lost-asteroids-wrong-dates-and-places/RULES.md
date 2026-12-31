# Rules of the search

**Question.** The archive of the Minor Planet Center has 9,144 designations of asteroids that were measured before 1993 and never again. Which of them are known asteroids that were left without a link, because the date
or the place is wrong in one simple way, or because the link is just missing?

**Lost designations.** From the file of asteroids without a number (3 June 2026): every designation whose last position is from 1992 or earlier. The search uses the 12,525 positions that are printed finely
enough (rounding error below 5 arcsec); they belong to 7,786 designations. A **unit** is what one observatory measured of one designation in one night; there are 8,482.

**Known asteroids.** Orbits of the JPL Small-Body Database: all numbered asteroids, and those without a number that were seen over at least 700 days, except the ones that come nearer to the Sun than 1 au.
`near.c` carries them back quickly and finds all within a degree of a place. `ephem.py` and `integrate.c` (with the pull of 16 asteroids, and relativity) then compute the place again for every match. The distances in
the tables come from JPL Horizons.

**A match.** After one change (below) an asteroid stands within 20 arcsec of the unit, and it moves the same way: the distances of the single positions differ from their mean by less than 4.5 arcsec
(three times the rounding error if that is more).

## The changes that are tried

| What is wrong | Changes tried |
|---|---|
| as printed: nothing is wrong, only the link is missing | 1 |
| one day | 2: a day later or earlier |
| one or two months | 4: the same day of the last two or the next two months |
| ten or twenty days | 4: within the month |
| years | 28: the same day up to ten years, or 20, 30, 40 or 50 years away |
| other date | 65: the other days from 32 before to 33 after, and the same day of the other months of the year |
| precession over 50 years | 2: the step from the equinox of 1950 to that of 2000 was left out, or done twice |
| precession over 25 years | 2: the same with 1975 |

As printed and for precession all 1,319,372 asteroids brighter than about magnitude 20 count. For other dates it is the 562,439 with an absolute magnitude below 17.2, if brighter than about 19.

**Chance.** For every match we count the known asteroids within 3,400 arcsec that are about as bright or brighter and move alike (this one included), and add 1. This tells how many would stand as near as the match by
chance (distances below 3 arcsec count as 3). Multiplied by the number of changes in the group, and by 8 for the groups, it is `expected_by_chance`. If other known asteroids that the observatory measured stand right at
exactly the changed time (within 9 seconds) in the same field, only the dates with such a witness count as tried.

**Accepted** is a match with `expected_by_chance` below 0.0001 (evidence "place"), or below 0.01 if there is also one of these:

- another night of the same designation fits the same asteroid after the same change;
- another lost object of the same plate needs the same change;
- the archive has the same measurement (within 5 arcsec) a second time, under this asteroid and with the right date or equinox;
- the line says that the object was first reported as this asteroid (columns 57 to 63).

**Refused** is

- a changed date if a known asteroid of the same observatory stands right at exactly the printed time within 8 degrees: then the printed date is right;
- a match if the observatory measured the asteroid itself elsewhere on the same plate;
- a match as printed if the known asteroids of the same plate stand elsewhere, by more than 5 arcsec and 3.5 times their scatter;
- an asteroid more than a magnitude fainter than all but one in a thousand of the right positions of the same observatory within ten years.

For none of the accepted objects does another asteroid or another change reach 0.01.

**Half an exposure.** 1992 QX2 was found as printed, 10 arcsec off. The plate list explains it: its times are those of the start and the end of two exposures at Palomar, minus half of the exposure. With 35 and 30 minutes added,
the four positions fit within 1.1 arcsec, and so do the known asteroids filed with the same times. `tables.py` checks this for every match as printed whose plates are in a list.

## Plates with wrong places

On some plates of 1985 to 1987 the places of known asteroids are off as well (`plates.csv`). Only units with at least two positions are used, and only if the observatory didn't measure the asteroid itself that night.
A match also needs fewer than 0.01 asteroids expected by chance in the area named below.

- **Palomar.** The declinations are right, the right ascensions wrong by up to minutes of arc, for each asteroid by another amount. A lost object is accepted if an asteroid that moves alike has the right
  declination (within 6 arcsec) and stands 8 to 400 arcsec away in right ascension, and if known asteroids of the plate are off in the same way. The area is the one between them. 15 of the 26 are farther off than every known asteroid
  of their plate; objects with smaller errors were probably linked at the time.
- **Caussols.** The error grows smoothly towards the edge of the plate. We put a polynomial (of degree 3 if there are more than 13 objects, 2 if more than 7, else 1) through the errors of the known asteroids and the
  lost objects. The area is the circle around the place that all other objects of the plate predict, out to the asteroid. A lost object that fails is taken out, and the rest is tried again. At least two known asteroids of the plate must be more than 5 arcsec off.
  The weakest is 1987 VK, on a plate with five known asteroids.

## All positions must fit

In the end every position of the designation, also the coarse ones, must fit after the same change, within 20 arcsec plus three times the rounding error.

**Not counted** (`not_counted.csv`): eight designations with only some positions that fit, because two objects may be mixed up there, or another asteroid just passed by; and four on two plates from Caussols: 1987 OR1 and 1987 YP6 stand too
far from where the other objects put them, and 1987 YJ6 and 1987 YK6 come from the plate of 1987 YP6, near its edge, where all six known asteroids, nearer the middle, are right. These four are probably right, but the evidence is thinner.

## Controls

- **Displaced skies.** The search, without the bad plates, runs again 20 times with every place moved by 600 to 2,700 arcsec in some direction, with all rules. What it finds then is chance (`controls.csv`): 0.5 on average. In the real sky it is 114: 92
  that are counted here, 7 that fit only partly, and 15 that the Minor Planet Center has linked itself. For Palomar there are 40 displacements, with 0.1 units on average against 32. For Caussols there is no such control, only the number expected by chance.
- **What the Minor Planet Center found itself.** Between June and 31 December 2026 it linked 17 of the 9,144 designations to other asteroids. We use the file of June and looked at these links only at the end (`linked.csv`). The search finds 15 of
  them, always the same asteroid. Of the other two, one is fainter than its limit, and one has only a cancelled line. All 15 fit as printed, so this tests the matching, not the changes of the date.
- **Other asteroids.** `known_asteroids_right_at_the_corrected_time` counts known asteroids that the same observatory measured at exactly the corrected time (within 9 seconds), right and within 8 degrees. 20 objects have some. On none of the other dates tried is there one.
- **Plate lists.** For some telescopes of seven of the observatories (Palomar, Tautenburg, Rozhen, Siding Spring, Crimea, Uccle, Bergedorf) the list of plates is in the Wide-Field Plate Database. We looked for a plate of the field (centre within 5 degrees) exposed at
  the printed and at the corrected time of a position, give or take 15 minutes. It wasn't used to accept anything. 20 of the redated objects come from these observatories. Nine, from six nights, have a plate at the corrected time and none has one at the printed time.
  The other eleven have none at either time and may come from other telescopes. On another of the dates tried, 0.05 objects would have a plate.
- **First name.** Where the line names an asteroid that has a number today, it was compared with the one found (`that_is_today`).
- **Stars.** We looked for stars brighter than G = 18 (Gaia DR3) within 3 arcsec of every position. There is none.
- **Moon.** For dates moved by more than a day, `objects.csv` gives the height of the asteroid and of the Moon, their distance and how much of the Moon is lit, at the printed and at the corrected date. "Bright" in the entry means: above the horizon and more than 60 percent lit.
  14 of the 25 plates move by about one or two months, which hardly changes the Moon.

## When the rules were made

A first search with coarser rules came before. It showed the wrong days and months, the 50 years of precession and the two kinds of bad plates. Then the rules above were written down and applied to the real and the displaced skies alike.
Changed after a look at the results: the four reasons for a refusal, which removed eight matches that earlier versions had accepted (1932 HF, 1942 RH, 1952 TK, 1953 TA4, 1969 VN3, 1970 VD, 1979 OZ16, 1985 SJ7), and the limit for the Caussols plates.
Then another AI agent, which hadn't seen the work before, checked everything. It found the half exposure of 1992 QX2 and that the known asteroids are right on one of the Caussols plates; since then at least two of them must be off.
Also looked at, without anything secure: precession over 75 and 100 years, changes by whole hours, one wrong digit in the place.

# The tables

- `objects.csv`: one row per lost designation that is counted. `days_to_add`, `minutes_to_add` or `precession_to_apply` is the change. The dates are those of the first position of the best unit.
  `arcsec_off_...`: median distance from the place of JPL Horizons. `further_minutes_that_would_fit_best`: what else would have to be added to the time for the best fit. 1992 TY1 and 1992 TZ1 would have to be another 22 and 21 minutes earlier.
  `magnitude_minus_noted`: predicted V minus the noted magnitude. `lost_objects_with_the_same_change`: on the same plate. `plate_list_at_...`: number of the plate in the Wide-Field Plate Database.
  `minutes_from_...`: how far the corrected time is from the start, the middle or the end of its exposure. `arcsec_from_where_the_others_put_it`: distance from the place that the other objects of the plate predict (Caussols) or from
  the asteroid's place moved by the median error of the known asteroids of the plate (all others). `years_before_it`: how much older the position is than the first one that JPL uses for the orbit of the asteroid.
- `not_counted.csv`: the same for the twelve that aren't counted, with the reason.
- `positions.csv`: all positions of these designations. The printed columns are copied from the archive (J2000); `publication` is its reference code. `horizons_...`: place, magnitude and uncertainty from JPL Horizons at the corrected date.
- `plates.csv`: the plates with wrong places: known asteroids and lost objects, their place on the plate and their error (computed minus printed).
- `changes.csv`: how many lost objects with at least two positions in a night fit an asteroid (within 8 arcsec, brighter than 18, at most 15 alike) when so many days are added to the date, and the average of the displaced skies (the chart).
- `controls.csv`, `linked.csv`, `counts.json`: the controls and the size of the search.
