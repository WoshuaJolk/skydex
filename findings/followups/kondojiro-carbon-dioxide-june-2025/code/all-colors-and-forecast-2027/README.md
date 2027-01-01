# Files for "Kondojiro in every color"

`python3 check.py` counts the limits and the forecast again (plain Python 3, no packages, no network, a second). It was written by the reader, not by the author, with an own model of the rock, the bands and the cloud.

## Tables

In the first three tables one row is one picture of SPHEREx. A color is the one at the body's own place on the detector.

- `kondojiro-light.csv`: 401 pictures, June 2025, April and September 2026. Six more of the 407 dropped out while loading, most at the very edge.
- `quiet-asteroids-light.csv`: 20 asteroids without known gas, only the colors around water gas and carbon monoxide.
- `atlas3i-light.csv`: comet 3I/ATLAS, December 2025.
- `water-band.csv`: which share of its photons water gas of 30, 60, 100 and 150 kelvin sends at which color, in steps of 0.005 µm.

| Column | Meaning |
|---|---|
| detector | 1 to 6, from short to long colors |
| mjd | day, modified Julian date |
| micrometer | color |
| mJy, error_mJy | light within 12.3 arcseconds (2 pixels) less the ring of 5 to 9 pixels, after the same sky without the body was taken off pixel by pixel. The error is the scatter of the same circle at other places |
| sun_au, earth_au | distance of the body from the Sun and from the Earth |
| left_out | why a picture doesn't count: a bad pixel within 2.5 pixels, or a star. Empty: it counts |

## Method

- **The lines of the gases.** Sunlight lifts a molecule from level J to J+1 or J-1. From that upper level u it falls back and sends one photon: to u+1 (long side of the band) with the share (u+1)/(2u+1), to u-1 (short side) with u/(2u+1). Carbon dioxide has only even J in its ground state. For water: the energy levels of a lopsided spinning molecule from its three constants in the ground state (27.881, 14.522, 9.278 per cm) and in the excited one (26.648, 14.433, 9.138; 3755.93 above), three molecules of the ortho kind for one of the para kind, no hot bands. The lowest levels come out within 0.1 per cm of the measured ones.
- **The two mistakes we corrected.** First: until 31 December 2026 all our programs weighted the lines by the lower level, as in light that is absorbed. Then the short side is the stronger one. Three programs agreed, because they shared it. Second: they took the band of water as a narrow bell curve around 2.665 µm. Worked out line by line it is broader and lies around 2.68. Two of us did that separately; comet 3I/ATLAS fits the real band far better (for 60 kelvin the misfit drops to about a fifth). `check.py` of the entry itself had the first mistake, too, until 1 January 2027. With the right lines it gives 5.3 kilograms a second for June 2025 (as before), 11.4 for April 2026 (13.1) and 12.8 for September (13.4), and 90 kelvin (70 to 110) instead of 95 (80 to 115). The two pictures of June then agree within a tenth at 95 kelvin; its README said "by a third" until then. The entry's program doesn't count water.
- **Carbon monoxide:** light at 4.63 to 4.715 µm above a curve for warm rock through 4.43 to 4.61 and 4.74 to 5.01, less what the 20 quiet asteroids show.
- **Water gas:** light at 2.60 to 2.74 µm above a straight line through 2.43 to 2.58 and 2.76 to 2.86, less what the quiet asteroids show at the same step between both sides. Water bound in rock darkens the far side and looks like gas.
- **Molecules:** photons a second for each molecule at 1 au: carbon dioxide 2.6e-3, carbon monoxide 2.5e-4, water 2.8e-4 (J. Crovisier's table), all less with the square of the distance from the Sun. Crovisier and Encrenaz (1983) have 2.86e-3 and 2.46e-4 for the first two. That would raise both limits by about a tenth. The gas leaves at 0.8 km/s over the root of that distance.
- **Carbon dioxide:** 0.56 to 0.69 (June 2025) and 1.31 to 1.56 × 10^26 (April 2026) molecules a second, for gas of 60 to 150 kelvin, from the light on the page this belongs to. Blurring and the sky ring take away about a fifth of the light of all three gases. That isn't in these numbers; with it they are 5 to 6.5 and 12 to 14.5 kilograms a second.
- **Warmth:** the limits in the text hold for gas of 100 kelvin. Monoxide: 1.5 at 70 kelvin, 2.8 at 110. Water: see the table. 3I/ATLAS: 0.56 monoxide and 0.22 dioxide for each molecule of water, if that has 60 kelvin; 0.60 and 0.24 at 30, 0.47 and 0.19 at 150.

| Limit for water in April 2026, molecules for each of carbon dioxide | 30 kelvin | 60 | 100 | 150 |
|---|--:|--:|--:|--:|
| our other count (30 to 100 kelvin are in the text) | 3.1 | 3.5 | 4.0 | 4.5 |
| `check.py`, without correction for water bound in the rock | 2.8 | 3.2 | 3.8 | 4.5 |
| `check.py`, with it | 4.1 | 4.5 | 5.2 | 6.0 |

The correction rests on few pictures, so it makes the error larger. At 150 kelvin the program lies clearly above our other count; the carbon dioxide of June 2025 fits 70 to 110 kelvin.

- **Seen** would have been 5 errors. One quiet asteroid, (1542), reached 4.6 in monoxide, from a single picture in the band (4.649 µm); its scatter goes into the error of Kondojiro, most of all for June 2025. For half of the asteroids with planted gas 5 errors are 0.42 mJy of water or 1.3 of monoxide. Plan, marks and forecast were fixed before the author opened the light outside the carbon dioxide band. One part was known: the recount on the page had seen no carbon monoxide in June 2025 (four pictures of 8 June).

## Forecast

Light = leak / (r^1.5 × D), r from the Sun, D from the Earth. In it: sunlight 1/r^2, the way 1/D^2, times D because a circle of fixed angle holds more of the cloud, times the root of r because the gas is slower. Mid-June 2027: r 4.78, D 4.43 au. The days come from the Minor Planet Center's orbit, carried on with the pull of all planets: 86 to 123 degrees from the Sun.

How often would a story land in its own row, with one or three pictures of 0.2 mJy each and the error of April's own light (9 in 100) in it?

| If the leak | below 0.5 | 0.5 to 1.4 | 1.4 to 2.2 | above 2.2 |
|---|--:|--:|--:|--:|
| is as in April 2026 | 0, 0 | 9, 4 | 86, 95 | 5, 1 |
| is as in September 2026 (later look) | 0, 0 | 1, 0 | 58, 60 | 41, 40 |
| falls with the square of the distance from April on | 2, 0 | 95, 100 | 3, 0 | 0, 0 |
| is as in June 2025 | 10, 2 | 90, 98 | 0, 0 | 0, 0 |
| falls with the square of the distance from June 2025 on | 81, 93 | 19, 7 | 0, 0 | 0, 0 |

In 100 cases, first number one picture, second number three. Without the conversion to 4.275 µm a leak just as in April would land in the wrong row in 28 of 100 cases with one picture.

## Not counted again by check.py

The light of each picture, the planted clouds (0.25 mJy of water in 11 asteroids, 103 in 100 came back; 0.6 mJy of monoxide in 14: 78 in 100 at first, 85 were asked, because each asteroid's own noise stood in the number, then 94 against the same picture without the cloud; none of the 14 was bright enough to count as seen), the test on ice (failed twice), the light around the body (none beyond that of bare asteroids, below 18 in 100), the days of the forecast, and the table above.

## Two older sources

- **WISE, 2010 to 2024.** Its pictures at 4.6 µm could show the same gases. The plan asked our program to pass a test first. Passed: 3,504 empty places, 55 bare asteroids one by one, planted clouds. Missed: the 17 nearest bare asteroids together showed a cloud of -7.4 ± 3.0 in 100 of their light, 3 were allowed. Of four visits to comets with published values two fitted, three were asked; for the other two our foretold places were 26 and 31 arcseconds off. So no picture of Kondojiro was opened.
- **Photographs** (scans of the SuperCOSMOS Sky Survey, Edinburgh). Light in the ring from 6 to 30 arcseconds around the body's line, in 100 parts of the light expected from it:

| | 7 March 1984 | 22 December 1954 |
|---|--:|--:|
| Plate | Siding Spring 9108, blue, 60 minutes | Palomar 1311, red, 45 minutes |
| Distance from the Sun (au) | 2.78 | 3.86 |
| Coat | 1.5 ± 3.8 | -24 ± 32 |
| Ruled out by the rule set before | above 19 | above 161 |
| Planted coats found | 18 of 20 with half of its light | 17 of 20 with twice its light |

The first test of the 1954 plate failed, because we had the wrong day and observatory; the second passed. A coat narrower than 6 arcseconds would escape the ring.

Data: SPHEREx (NASA, Caltech, JPL), public copy at Amazon. Paths: IMCCE and the Minor Planet Center. Tables, program and text CC BY 4.0.
