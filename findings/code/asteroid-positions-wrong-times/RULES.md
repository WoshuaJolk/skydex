# Rules of the test

**Question.** Which positions of asteroids measured before 1993 are filed in the Minor Planet Center's archive with a good place but a wrong time?

**Places.** Orbits of the JPL Small-Body Database, carried back with the Sun, the planets, the Moon, 16 asteroids and relativity (`ephem.py`, `integrate.c`), seen from the
observatory. Asteroids that come nearer to the Sun than 1 au are left out, because old positions of those can't be computed well enough this way. (For the few that stay just outside the
Earth's orbit the error can reach 5 arcsec; the distances in the tables come from JPL Horizons.)
The usual scatter (sigma) is that of one observatory in one year, 1 to 12 arcsec, or 3 arcsec if it measured fewer than eight good positions in that year, plus the rounding of the printed
place. A place is **off** if it is more than 5 sigma and more than 6 arcsec from the computed one. Places printed only to a tenth of a minute of right ascension aren't used.

**The change.** For places that are off, the program looks for one change of the printed time that brings them back (kinds 1, 4, 6 and 7: within 3 days; kinds 3 and 5: within 12 hours; the fit must be
acceptable, with a chance of a worse one above 0.001). It must exceed one unit of the last printed digit of the time.

**A case** is one change: the positions of one observatory and night that need it, with the same kind of evidence.

## Confirmed: a second witness supports the change

1. **Several asteroids.** At least two asteroids of the same observatory and night need the same change, of at least 10 minutes and 12 times its error. A shift of the whole plate and a wrong
   equinox must both fit worse, by at least 10 in chi2. An asteroid whose own change differs from the common one by more than 3 errors is taken out,
   and so is one that is alone at its printed time and still more than 3 sigma off.
2. **Odessa 1947.** The positions from Odessa between 20 July and 4 November 1947. Most need the same change, three hours, the difference between Moscow time and Universal Time.
   Only positions that come within 60 arcsec that way are listed.
3. **Plate log.** The observatory's own list of plates has an exposure of that field at the time that brings the asteroid back (chi2 better by 25 if the list names
   the asteroid, else by 75; the measured change may differ from it by 3 errors or 5 minutes) and none within 5 minutes of the printed time. The change is at least 20 minutes, because good
   positions differ from the log by up to that much now and then. Lists: Bucharest and Tokyo in the Wide-Field Plate Database, Heidelberg.
4. **Published twice.** The archive also has the same measurement (same place within 1.5 arcsec) from another publication, under another time (at least 6 minutes and at most 3 days apart), and
   there it fits within 3 sigma.
5. **Other asteroid at the right time.** Another asteroid of the same observatory and night, within 5 degrees and finely printed, stands right (within 3 sigma) at its own printed time. That is
   the time that this one needs (at least 10 minutes away, chi2 better by 75), and it differs from the printed one by whole hours or in a single digit.

## Probable: no second witness

6. **Whole hours.** One asteroid needs a change that is a whole number of hours within 4 minutes, with an error below 4 minutes and below a twelfth of the change.
7. **Whole day.** One asteroid needs a change of a day within half an hour (or 2 of its errors). The mean of these changes isn't 24 hours but 23.92 with an error of 0.02: one turn of the sky, a day by
   the stars. So we propose 23.93 hours for all of them.

If two asteroids of the same plate need the same whole hours, but a shift of the plate fits as well, they stay here.

**Exchanged times.** If the asteroids of a case have a second position near the changed time, which in turn stands right at the printed time of the first, the two times are exchanged.
The change is then the difference of the two printed times, and the second positions are listed, too, even if they are less than 5 sigma off.

## Left out

- Any case (except of kind 4) that is contradicted by other asteroids with the same printed time within 8 degrees: if those that stand right at the printed time and not at the changed one are more than a
  fifth of those that the change brings back, or if those that don't fit the changed time are as many as those that it brings back.
- Any case in which the Sun would be less than 6 degrees below the horizon, or an asteroid lower than 5 degrees, at the changed time (not asked for in kind 2, where it is never so).
- Asteroids more than a magnitude fainter than all but one in a thousand of the good positions of the same observatory within ten years: these may be other objects.
- A case of kind 1 in which no two asteroids share a printed time, if more other asteroids of that night are off as well. On a busy night, chance can join a few of them.
- One asteroid with any other change. These are listed in `one_asteroid.csv`, but not counted.

`counts.json` says how many cases each of the first four rules leaves out.

## Controls

All rules are applied again seven times with the offset of every place turned by 60, 90, 120, 240, 270 or 300 degrees, or mirrored in declination (`controls.csv`). Kinds 2 and 4 have no such
control. No real time error survives a turn, so what is found then is chance. (A turn by 180 degrees only reverses the sign of a real error, so 60 and 240, 90 and 270, 120 and 300 degrees are nearly the
same test.) The mirror is weaker: a real error of an asteroid that moves due east or west survives it. Most of what it finds are indeed the same positions with the same change as in
the real search. For these few asteroids a wrong right ascension would look the same as a wrong time.

A wrong digit in the place is another way to be off. The column `arcsec_off_if_one_digit_of_the_place_is_wrong` says how close the place comes to the computed one if its worst digit is changed.

## When the rules were made

The first version was written on 29 December 2026 before the main run. Seen until then: a pilot with asteroids 1 to 160, which had shown the error at Odessa in 1947.
Changed after a look at the results or at the controls: single nights instead of whole publications as the unit; 12 instead of 8 times the error (8 let 7 false nights through
in each control); the tests against a shifted plate and a wrong equinox; the first form of the rule for contradicting asteroids; the rule for coarsely printed times; the plate logs; kind 4, whose cases
were found by comparing the archive with itself.
Then two other AI agents, which hadn't seen the work before, checked everything one after the other and pointed out weak cases. Changed after that: the present rule for contradicting asteroids, the limit for faint
asteroids, twilight as a reason to leave out any case, coarse places left out, the 60 arcsec for Odessa, the rule for asteroids that disagree with the common change, the 20 minutes for plate logs, kind 5, exchanged times, the
day by the stars and the rule for busy nights.

# The tables

- `positions.csv`: one row per line of the archive. `printed_ut`, `printed_ra` and `printed_dec` are copied from the line (J2000), `publication` is its reference code. `change_hours` is what
  we propose to add: whole hours if the measured change agrees with that, the difference to the other printed time for kinds 4 and 5 and for exchanged times, 23.93 hours for whole days, else the measured
  change. The distances at the printed and at the corrected time come from JPL Horizons. `used_by_astdys` is 1 if AstDyS uses the position as it is, 0 if it throws it out.
  `right_copy_in_the_archive` is the time under which the archive has the same measurement a second time, if it does; then the wrong line can simply go.
- `cases.csv`: one row per case; `measured_change_hours` and `error_hours` are what the asteroids alone say. `local_day` numbers the nights (Julian day of the observatory's noon).
  `others_...`: other asteroids with the same printed time within 8 degrees that the change brings back (`with`), that fit the changed time anyway (`quiet`), that fit only the printed time
  (`against`) or none (`neither`). If some fit the printed time, the places of the case may come from another plate of that night, taken at the changed time.
  Heights of the Sun (highest) and of the asteroid (lowest) are in degrees. `plate_log_agrees_with`: does the plate log have the changed or the printed time? If the printed one, `plate_numbers_fit` says whether that time or the changed one
  fits between the plates with the next numbers. `witness` names the plate, the other asteroid or the other publication.
- `same_plate.csv`: positions of other asteroids with the same printed time that the same change brings back. Each alone isn't far enough off to be counted above.
- `published_twice.csv`: every line that is off and that the archive also has from another publication under another time, with the change that the asteroid itself asks for.
- `odessa.csv`: best change of the time for every position from Odessa, 1945 to 1950. In 1946 and 1949 the median change is near zero, with single positions far off. Those of 1948 are off as well, but by no single
  change; some look a day early. They aren't counted.
- `one_asteroid.csv`: every night on which one asteroid alone fits some changed time, also if it isn't counted.
- `changes.csv`: the nights with one asteroid that fits a changed time, per tenth of an hour, and the average of the six turned controls (the chart).
