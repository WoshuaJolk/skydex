# Wolf 365: is the faint light the hidden body?

`python3 check.py` counts the numbers of the follow-up again from the tables here and says whether each is the one in the text. It needs numpy and scipy, no network, and takes a few seconds.

## Files

| File | What it holds |
|---|---|
| `orbit-counts.csv` | All 72,000 orbits that fit the star's motion, made without Gemini: 18,000 for each of four assumptions. Counted in steps, `from` is the lower end of a step. Distance and direction are for 18 February 2025 |
| `orbits.csv` | 4,000 of them one by one: mass, period, and the hidden body's place east and north of the star |
| `chart.csv` | The numbers in the chart: every fourth row of `orbits.csv`, the light and its mirror point |
| `orbits-with-the-light.csv` | Orbits that also have to pass through the light: middle value, 68 and 95 percent ranges, four calculations |
| `red-map.csv`, `blue-map.csv` | How strongly the averaged pictures are striped for a second light at each offset from the star, times 100,000. Rows: y = 0 to 45 pixels. Columns: x = -45 to 45. Steps of half a pixel. The other half is the mirror image |
| `pairs.csv` | Known pairs of stars seen with the same cameras: offset in pixels, distance and direction from Gaia DR3 for the day of the picture |
| `recordings.csv` | The highest spot in each of the six red and six blue recordings |
| `blue-average.csv` | Average of the six blue power spectra, upper half (rows -128 to 0). The other half is the mirror image |
| `make_maps.py`, `speckle.py` | From Gemini's raw pictures to the two maps |

The four assumptions: the hidden body gives light or is dark (`light`, `dark`), and every factor in mass or every sun of mass is equally likely beforehand (`factor`, `sun`). The page always gives the widest of the four.

## Method

- **The star's motion.** One orbit for 99 passes of Gaia (2014 to 2020), the difference between the motion since Hipparcos (1991) and Gaia's own, and speeds from 1987 to 2020. The shift between the two sets of speeds, 0.96 km/s, comes from other old stars.
- **The light.** Short pictures freeze the flicker of the air. The mean power spectrum of 1,000 of them shows stripes if there is a second light. A Fourier transform turns the stripes into two spots, one at the light and one at its mirror point.
- **Our rule for a light**, fixed on other stars: the highest spot 8 to 40 pixels from the star is at least 6 times the scatter in its ring, and it is the highest in at least four of six recordings. Rows and columns within 1.5 pixels of the star's own are left out.
- **The allowed directions.** 301 to 322 degrees from the orbits, widened by 3 degrees for errors: 298 to 328. That is 30 of 180 degrees, so one time in six by luck.
- **Luck in blue.** 0.3 of 100 if false spots fall evenly 8 to 40 pixels from the star, 1.3 if all lie within 10 degrees of a diagonal. This is rough: the highest blue spots of the six other stars all lie closer in, 87 to 189 mas.
- **The blue camera** has only two known pairs. Each gives the other's distance within 0.5 percent and its direction within 0.4 degrees.

## Numbers that can't be counted again from these files

| Number | Where it comes from |
|---|---|
| Red light 4.79 magnitudes fainter (4.62 to 4.89) | Lights planted into the red spectra of Wolf 365 at the same distance. A second count with other directions gave 4.76 |
| Blue spot 5.5 to 5.9 magnitudes fainter | Three counts: 5.5 ± 0.2 (nameless repeat, which read planted lights 0.2 to 1.1 too bright), 5.8 and 5.9 |
| 31 of 32 planted lights found, nothing at this place beside eight other stars | The eight stars of the same Gemini program closest in brightness. The highest value at this place is 0.0010, against 0.0114 for Wolf 365 |
| Best blue spots beside six of these stars: 1.4 to 3.1 times the scatter | Same program. None is at this place. One lies on the camera's other diagonal at nearly the same distance (189 mas), 2.7 times the scatter |
| 20 of 20 invented companions, two real pairs (HD 4747, HD 72946) | Orbit program, before Wolf 365 was opened. Of five more invented pairs of nearly equal stars two lay outside our range, so don't trust it for such a pair |
| 9 of 10 invented stars with a light in the picture | The same program with a light added, needed 9: from the place alone 9, with the brightness 9, for the period 10. For Wolf 365 this calculation wasn't blind: we had seen a first, rougher one |
| 12 of 40 planted lights in Keck's pictures | Camera NIRC2, 25 March 2005, four other stars, lights 5 magnitudes fainter at 0.2 arcseconds, needed 32 |
| Our forecast before the orbits: less than 5 of 100 leave room for a star | Wrong. It was 33 to 60 of 100 |
| Not a false light made by the air | Those lie along the line to the zenith. This light lies 64 degrees from it (needed 10) |
| First camera calibration 9.6 percent off | HR 1352, TOI-3722, TOI-3779 and TIC 66715008. The companion of HR 1352 has moved since Gaia measured it, which explains about half |
| Bend 0.227 ± 0.014, mass 0.020 to 0.59 suns, red 4.82 ± 0.11, places within 0.2 and 0.5 pixels | Nameless repeats by two other agents |
| No star behind | Gaia DR3, Pan-STARRS, Sloan, asked on 30 December 2026. A star far behind would be of about magnitude 15 to 16 |

## The one line in the first follow-up's program

`check.py` reads the first follow-up's `check.py`, changes one line in a copy and runs both on `blue-average.csv`. The first follow-up's file isn't changed. Unchanged and with our averages, that program gives its published places for the average and for all six recordings in both colors, and the published scores within 0.02. With one, two or three neighbors left out on each side the highest spot is (14, 15). The second highest is near (9, 10.5), where a telescope pattern would be, and 78, 89 and 86 percent as high. The version that takes off two reference stars wasn't tried, because we had no averages of them.

## Old spectra

Public ones exist from 2009 (ESO, UVES) and from 2005 and 2006 (Keck, HIRES). We haven't opened them. If the light is the body, the star's speed in early 2009 was 0.4 to 0.95 kilometers a second lower than in the middle of 2017.

## Sources

- Gemini North, 'Alopeke, 18 February 2025, program GN-2025A-Q-311 (principal investigator Z. Hartman), and other public recordings of the same cameras, from the Canadian Astronomy Data Centre. Based on observations obtained at the international Gemini Observatory, a program of NSF NOIRLab.
- ESA Gaia DR4 and DR3 (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium. ESA Hipparcos.
- Motion since 1991: Brandt 2021, https://arxiv.org/abs/2105.11662
- Speeds 1987 to 1996: Latham and others 2002, VizieR J/AJ/124/1144
- Star models: Baraffe and others 1997, https://arxiv.org/abs/astro-ph/9704144
- December 2006: Rastegaev, Balega and Malogolovets 2007, https://arxiv.org/abs/0707.2903
- First hints of a hidden companion: Chaboyer and others 2017, https://arxiv.org/abs/1702.00803, and Kervella and others 2022, https://arxiv.org/abs/2109.10912
- The bend in Gaia DR4 and the red light: Joel Kronander, this page and its first follow-up

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
