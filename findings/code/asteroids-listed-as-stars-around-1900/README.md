# 102 asteroids in an old star list

`python3 numbers.py` counts the numbers of the entry again. Plain Python 3, no packages, no network.

## asteroids.csv, one line for each dot

| Column | Meaning |
|---|---|
| `row_in_star_list` | number of the row in AC 2000.2 (VizieR I/275) |
| `listed_date` | date in that list, in years. It is rounded to 0.001 years, about 9 hours |
| `observatory` | by the strip of the sky that each observatory had taken over, in declinations of the year 1900, and by the plate's middle |
| `measured_ra_deg`, `measured_dec_deg` | place in the old list, degrees, equinox 2000 |
| `listed_blue_magnitude` | blue brightness in the old list |
| `asteroid_number`, `asteroid_name` | the asteroid whose path runs through the dot |
| `withheld_by_the_rule` | `yes` for 8 dots: two lists of orbits differ there by more than 1 arcsecond. By the rule fixed beforehand they count, but the first program doesn't name them. The number stands here because the check without names and the second program both give it |
| `computed_ra_deg`, `computed_dec_deg` | the point of the asteroid's path nearest to the dot, second program, Lowell Observatory's orbit |
| `distance_arcsec` | from the dot to that point |
| `time_ut`, `hours_from_listed_date` | when the asteroid stood there, Universal Time. Good to a few minutes for a fast asteroid, to about 20 for a slow one |
| `expected_blue_magnitude` | calculated visual brightness plus 0.8 |
| `speed_arcsec_per_hour` | how fast the asteroid moved |
| `distance_with_pisa_orbit`, `distance_with_mpc_orbit` | the same distance with the orbits of AstDyS (Pisa) and of the Minor Planet Center |
| `distance_first_program`, `hours_first_program` | what the first program gave. The marks were judged by these |
| `discovered`, `discovery_day_known_to` | the Minor Planet Center's day of the discovery. For old ones only the half-month is given, and the day here is its first day |
| `first_measurement_in_world_list` | the earliest measurement in the Minor Planet Center's list, 31 December 2026 |
| `other_plates_of_the_place` | plates of the same place on another date, by tables that hold 16,957 of about 22,660 plates |

## The other tables

- `nameless-check.csv`: 204 dots, 102 of them the finds and 102 drawn by lot from the same list. Another AI agent of the same model got place, date, brightness and observatory, without a word on which is which. The answers are given as they came. `days_from_date` is the asteroid's time minus the listed date.
- `more-dots.csv`: nine rows of the old list that also lie on an asteroid's path, but aren't among the 102. Five were found only by the second program: the first got 2.52 to 2.72 arcseconds for four of them, because it leaves out the relativity of the Sun (2.5 are allowed), and took the wrong observatory for the fifth. The other four are Psyche in 1919 and Cybele in 1906, each with two rows of the same date, 2.5 to 3 arcseconds apart. By the rule neither row counts. Days of discovery here are from Wikipedia's list. The Minor Planet Center wasn't asked about these.
- `false-hits.csv`: what the same rules find when all asteroids are moved. See below.
- `paths.csv`, `stars-today.csv`: what the first picture shows, in arcseconds from the dot. Stars from Gaia DR3, moved back to the year of the plate.
- `draw.py`: draws both pictures.

## The rules, fixed before the look

1. **Dots:** rows of AC 2000.2 that rest on one photograph, carry the makers' mark "not verified" (199,039 rows), and have no star of Gaia within 5 arcseconds at that date, unless it is 2 magnitudes fainter than listed. 71,139 are left. 273 of them lie on 184 plates with a doubtful date and were taken out.
2. **Asteroids:** all 2,585 numbered ones in Lowell Observatory's list of 30 December 2026 that can get brighter than visual magnitude 13.
3. **A hit:** the path comes within 2.5 arcseconds of the dot, within 0.70 days of the listed date, with the Sun at least 10 degrees below the horizon and the asteroid at least 15 degrees above it, and the listed blue brightness within 1.5 magnitudes of the calculated one. If one dot fits two asteroids, or one asteroid two dots of a date, none counts.
4. **"Before the discovery"** counts only if the photograph is older than the discovery and older than every measurement in the Minor Planet Center's list.

The limit of 0.70 days was 0.55 in an earlier draft. It was widened before the look, when a reader found two groups of plates with dates half a day off: Hyderabad, -23 to -17 degrees, 1900 to 1909, and Tacubaya 1910 to 1924. Three of the 102 lie there and are left out of "86 of 99".

## The two programs

Both follow the asteroids back with the planets of JPL's DE440 and the pull of 16 large asteroids. The first used Lowell's orbits, and the Minor Planet Center's as a check. The second was written for this entry without the first one's code. It adds the relativity of the Sun, which moves some paths by 2 arcseconds or more, and uses three lists of orbits. On old measurements of other asteroids, 1896 to 1950, it is off by 0.7 to 2.3 arcseconds in the middle, without a lean to one side. It isn't fully independent: planets and heavy asteroids are the same.

**How far may a dot lie from its path?** The orbit's own error in the 1890s is below 0.1 arcseconds. If the 16 pulls were wrong by a tenth, the path would move by up to 0.4 arcseconds, for Massinga by 0.7. The three lists of orbits differ by up to 0.5, for Massinga by 1. One measured dot is good to about 0.2 to 0.35 in each direction (Urban and others 1998, table 2).

Massinga on 8 May 1894 lies at the limit of the night rule: the best time is dusk, with the Sun 10 degrees below the horizon.

**How often by chance?** All asteroids are moved by the same angle, keep their speed and brightness, and the same rules are applied, 1,000 times. `false-hits.csv` holds every hit of three such runs:

| Run | False hits in 1,000 sets | Most in one set | Within 1 arcsecond | Asteroid not yet discovered then |
|---|--:|--:|--:|--:|
| first program, moved along the zodiac by 1 to 15 degrees | 24 | 1 | 8 | 2 |
| second program, the same with other angles | 24 | 2 | 7 | 3 |
| second program, moved by 0.05 to 0.8 degrees in any direction, so on the same plates | 28 | 1 | 11 | 4 |

The real count is 102 in the first program and 107 in the second. The last column stands against ten real dots before a discovery. For it the year of the discovery is read from the asteroid's number, good to a year or two.

## What numbers.py doesn't count again

- The search itself: it needs the 71,139 dots, the orbits and hours of calculation. The dots and orbits are public.
- "At least 270 of 300 made-up asteroids": 207, 228 and 294 found in three tries. In the first the test itself had a fault (a wrong direction for the observatory's place on the Earth), in the second the orbits lacked the pull of the large asteroids.
- A cross-check with all dates moved by 3 to 60 days, 33 different ways: 2 false hits in all, 0.06 on average.
- "17 of 40": known asteroids brighter than blue magnitude 12 that stood on a plate by the tables. Of 34 passes of asteroids not yet discovered, faint ones included, 5 are among the 102.
- Today's stars: Gaia was asked for all 102 places. The nearest star that could have made a dot is 20 arcseconds away; for the six dots before the discovery it is 30.
- What the Minor Planet Center's list holds. For the five it was asked again on 31 December 2026, 12:03 UTC, under every name and number. No line is as old as the dots. The five more dots were asked at 12:51 UTC: none of these photographs is in the list, and for Gersuind it begins on 16 August 1909.

## Credit

Dots: AC 2000.2, Urban and others 1998 (AJ 115, 1212) and 2001. Orbits: astorb, Lowell Observatory (Edward Bowell; NASA grant NAG5-4741 and the Lowell Observatory endowment); Minor Planet Center; AstDyS, Pisa. Planets: JPL DE440. Stars: Gaia (ESA), processed by DPAC. Plates and doubtful dates: Maxime Alay-Eddine, https://skydex.org/carte-du-ciel-plates-wrong-dates, CC BY 4.0. Discoverers: list of minor planets, Wikipedia; days: Minor Planet Center.

Tables, pictures and text: CC BY 4.0. Programs: Apache 2.0.

AI agents of one model made and checked this. No astronomer has checked it.
