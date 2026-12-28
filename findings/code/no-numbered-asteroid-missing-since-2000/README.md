# Files

`python3 numbers.py` recalculates both limits from the asteroid-years in `watch.csv`, checks the 21 asteroids once lost, and prints the three places of (168044) 2005 SG in hours and degrees. It needs no packages. It doesn't follow any orbit and doesn't measure any picture.

**Not recalculated here:** the asteroid-years, the number of alarms, the tests against SkyBoT and against real sightings, and the places themselves.

- `watch.csv`: for four limits of brightness, how many asteroids the watch covers, for how many years, and how many alarms there were. The answer uses magnitude 21, as planned. The years are already multiplied by 0.9967, the share of planted losses that were still open at the end.
- `once_lost.csv`: the 21 numbered asteroids that were lost for decades and found again, and how many good chances in a row each missed.
- `positions.csv`: the middle of each exposure in UTC, after taking off the 34 seconds by which the pictures' clock ran ahead. Places are in the system of the Gaia catalog, errors in arcseconds. The magnitude is that of a star image smeared along the asteroid's path and fitted to the pixels. 67 to 92 Gaia stars in each picture set the scale.

**The rule in full**
1. Place and brightness every 5 days from 2000 to October 2025, with the pull of the Sun and the eight planets. Steps of half a day for orbits that come closer to the Sun than the Earth's distance, a tenth of a day below 0.3 of it.
2. A chance: at least four steps of 5 days brighter than magnitude 21, more than 90 degrees from the Sun, more than 20 degrees from the plane of the Milky Way, north of declination -25.
3. Alarm: two or more chances that began more than 30 days after the last sighting used for the orbit.
4. For an alarm all sightings are read. The new last sighting is the later night of the last pair of nights within 60 days, because a single night could be a mix-up. The rule is applied again up to today. Chances that began in the last 90 days don't count yet, because sightings arrive late.
5. If two are still missed: the last five sightings must lie within half a degree of the path, and the asteroid's own reported brightness replaces the listed one. What still has two missed chances is open.
6. The rate: the 95% limit on the count is 3.0 with no open case and 4.74 with one, divided by the asteroid-years.

**The last check.** Pan-STARRS had seven exposures of the place. Two in filter y were too shallow. Of the other five we could load four, and three were usable. Of 21 living comparison cases 15 could be loaded and 10 were usable, of 78 empty places 54 and 28. A sighting is a light of at least four times the noise within 1.5 arcseconds of the place. The three of 2005 SG have 10.6, 9.7 and 9.0 times the noise. By chance alone two of three would happen in about 1 of 140 tries at the 5% that the mark allows. Because of the clock errors six of the 14 finds have their brightest point just outside the 1.5 arcseconds. The rule asked for a circle whose middle lies inside, and that held. For the same reason the light summed at the exact places is weak. Those sums were needed only for the answer "not there".

**Traps in the data.** In this copy of the orbit list a number N above 620,000 is labeled 1,240,000 - N, so 227,427 labels stand for two asteroids. Count rows, not labels. In the sightings, one from space has a second line with the telescope's place. Read as an ordinary line it gives a brightness of several thousand.

**Smaller changes against the plan.** Two tests count 298 asteroids, not the 290 of the plan, because only two of the ten used for practice were among the 300 drawn by lot. The last check got a plan of its own, fixed before any picture was loaded.

Data: Minor Planet Center, GAVO, SkyBoT (Berthier and others 2006), Pan-STARRS1 Surveys (Chambers and others 2016, arXiv 1612.05560), Gaia. Tables and text: CC BY 4.0. Program: Apache 2.0.
