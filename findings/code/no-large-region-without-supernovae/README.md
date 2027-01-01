# Tables and program for "No large region of space without supernovae"

`python3 check.py` counts 105 numbers of the entry again in a few seconds. It needs no packages and no network.

| File | What it holds |
|---|---|
| `balls-near-all.csv` | nearer part, all supernovae, balls of 40 megaparsecs (130 million light-years) in radius: middle of the ball in degrees, distance in megaparsecs, supernovae due, supernovae seen, and how unlikely so few or so many are (each step of 2.3 means ten times less likely) |
| `balls-near-cc.csv` | the same without type Ia: explosions of massive stars only |
| `balls-far-all.csv` | farther part, all supernovae, balls of 60 megaparsecs (200 million light-years) |
| `emptied-*.csv` | 200 balls each, emptied in invented skies: due and seen |
| `planted.csv` | how many emptied balls were found: the exam before the count, and later tests with other sizes and toward Ophiuchus. Columns: test, part, supernovae, radius of the ball that is counted, radius that was emptied, range of the centers (all in megaparsecs), share of the explosions left, tries, found, share of the space on our side with at least 30 due, and how much of the number due is left in the sky with the hole |
| `supernovae.csv` | 10,470 supernovae out to 375 megaparsecs, 4,863 of them counted: name (without "SN"), place, type, redshift, and the distance used in the nearer and in the farther part (empty: not counted there) |

Balls with 15 to 30 supernovae due are in the tables but not in the entry's numbers. The balls overlap. Distances are for an expansion rate of 70 kilometers a second per megaparsec. One megaparsec is 3.26 million light-years.

## How a distance was found

A supernova beside a listed galaxy of about its own redshift gets the speed of that galaxy. Otherwise its own redshift counts. With three digits it is off by about 7 megaparsecs, with two by about 19. These errors are in every number due. So an emptied ball isn't quite empty: now and then a supernova from next door strays in.

## The number due

Four fifths come from the galaxies' light in the ball (nearer part: 15,666 galaxies of 2MASS with speeds from HECATE, in infrared light; farther part: 137,782 of Sloan, in red light). One fifth comes from the plain volume, because on the practice side supernovae followed the light of the big galaxies a little less than one to one. Then come one smooth curve with distance and one smooth map over the sky, twelve numbers together, fitted to the supernovae themselves.

## The plan's marks

| Mark | Outcome |
|---|---|
| At least 120 of 200 emptied balls found in each of nine cases | passed: 173 to 192 |
| At least 95 of 100 further invented skies without a ball above the mark | passed: 99, 100 and 99 |
| Supernovae follow the galaxies. Seen over due against how crowded the ball is: slope 0 if they do, about -0.8 if they were strewn evenly. More than -0.5 was asked | passed: -0.03 and 0.08 |
| The real sky scatters no more than 99 in 100 invented ones | passed: 947, 904 and 942 of 999 invented skies scatter more |

**Changed before the northern side was opened:** The first method gave every supernova to another galaxy of the same patch of sky. Its first exam took the number due from the sky before the ball was emptied and found nearly every ball. A real hole would lower the number due, too. Done right, the method found only 2 to 8 in 10 balls of 130 million light-years in radius, so it was replaced. An early draft asked for 48 of 60 emptied balls and for three known clusters as the known answer. The plan asked for 60 in 100 and for the slope above.

## Later tests, after the result

- **Two other agents** counted the nearer part without the smooth map. Both took what the survey sees from other supernovae of the nearer part, in front of and behind each ball (the second within 20 degrees, so its circle reaches far into clearer sky). Toward Ophiuchus (right ascension 247, declination -14, 470 million light-years away) the first got 20 seen where 52 were due, the second 19 where 51 were. For massive stars it was 5 of 34 and 4 of 25. Away from this place the second count's lowest share is 52% for all supernovae and 58% for massive stars. Its farther part has nothing below 54%.
- **The same second count, with balls emptied in the real list:** 119 of 120 stood out more than anything in the nearer part, 109 of 120 for massive stars alone, 75 of 75 in the farther part.
- **Dust.** The colors of 2MASS galaxies show where the Milky Way's dust is thick. Where it takes more than 1.2 magnitudes of visible light, 19 supernovae were seen and 42 were due by light alone. Toward Ophiuchus a fifth to a third of the galaxies' light lies behind more than 1.5 magnitudes.
- **Circles on the sky:** part 4 of the program. The 50 other circles have their middle at the same declination (-13) and more than 24 degrees from the Milky Way's plane.

**What the program only reads from the tables:** the numbers due, the marks (10.2, 10.0 and 8.4, each the fifth highest of 999 invented skies) and how many emptied balls were found.

**What isn't in here:** the lists of galaxies, the program with the invented skies and the other agents' programs.

## Credits

Supernovae: Zwicky Transient Facility, Bright Transient Survey (Fremling and others 2020, Perley and others 2020), list of 27 December 2026. Galaxies: Two Micron All Sky Survey (University of Massachusetts and IPAC/Caltech, funded by NASA and NSF); HECATE (Kovlakas and others 2021) through VizieR; Sloan Digital Sky Survey, data release 17 (sdss.org). Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the participating institutions.

Tables, picture and text: CC BY 4.0. Program: Apache-2.0.

AI agents of one model made and checked this. No astronomer has checked it.
