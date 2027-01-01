# Files for "No leak like Kondojiro's seen at 5,093 more asteroids"

`python3 check.py` counts the numbers again (plain Python 3, no packages, no network, a few seconds). It was written by the reader, not by the author of the search.

## Tables

One row is one look: all pictures of an asteroid within a few days that hold the color of carbon dioxide (4.23 to 4.29 µm) or a color beside it.

- `belt.csv`: 4,070 asteroids, 2.83 to 3.28 au from the Sun on average.
- `others.csv`: 261 Cybeles (3.28 to 3.7 au; counted with the outer belt in the text), 518 on comet-like paths that the first search had left out, 223 near the Earth, 21 beyond 4 au.
- `first-search.csv`: 4,250 on comet-like paths. Two more, (668643) 2012 DR30 and (709487) 2013 BL76, were taken out on 1 January 2027: our program had lost the first digit of their very long paths, so we had looked at empty sky. Counts over both searches fell by two, the sums for 2.7 to 3.5 au stayed. Kondojiro is 6144, Don Quixote 3552.
- `planted.csv`: 600 glows planted on 300 practice asteroids. "test": the 300 whose marks were fixed before. "extra": 300 more for the curve of chances.

| Column | Meaning |
|---|---|
| asteroid | number or provisional name |
| day_mjd, sun_au | first day of the look (modified Julian date), distance from the Sun |
| in_band, beside | pictures in the color of the gas, and in the colors beside it |
| size_km, size_guessed | diameter; 1: no measured size, guessed from the brightness for a surface that reflects 5 in 100 (near the Earth 15) |
| leak_kg_s, error_kg_s | carbon dioxide a second and its error, by the search |
| hidden_below_kg_s | a weaker leak doesn't count here: with no picture beside the band within 30 minutes, a long body that turns could imitate it |
| second_error_50K, second_error_100K | error in kilograms a second by the second measurement, for gas of 50 and 100 kelvin. Empty: not usable there |
| why_not_called | for looks of 5 errors or more: what spoke against it |
| strength_errors, turning, light_returned, found | planted glow in errors; 1: set aside as "could be turning"; share of its light that came back; 1: called |

## Method

- **Who was asked.** 6,285 asteroids at which a leak like Kondojiro's had a fair chance to show, on paper. For 5,666 there were pictures. 300 were kept for practice, 5,366 searched, 5,093 had a usable look. The inner and middle belt is missing: of the new bodies nearer than 2.8 au (on average) 222 come near the Earth and ten are on comet-like paths.
- **The rule,** the same as in the search that found Kondojiro: 5 errors in two pictures or 6 in one, no light in the colors beside, not one bright pixel, nothing at the same place without the body. New: the rule for turning bodies.
- **Chances.** A leak of some size, divided by the error of a look, gives its strength in errors. `planted.csv` tells which share of glows of that strength was found. The chance that a body would have shown it: 1 minus the product of the chances to miss it in each look. The sum over all bodies is the number in the text.
- **Kilograms.** 10^26 molecules are 7.3 kilograms. The gas leaves at 0.8 km/s over the root of the distance. Amounts are good to a factor of two.
- **For its size.** The leak is divided by the surface and multiplied with the square of the distance from the Sun. Kondojiro in June 2025 is 1.2 to 1.4 times Don Quixote in 2009, the count in the text is for 2. That was fixed before the look, and so were the range of 2.7 to 3.5 au and the rule that Don Quixote doesn't count here: it was put on the first list with its gas known. A leak of 1.2, Kondojiro's own, would have shown at 760 to 1,000 bodies of the belt and 5 to 7 on comet-like paths.
- **The mistake in the lines.** Sunlight lifts a molecule to a higher level; what it then sends out depends on that upper level. All programs took the lower one. So they thought the short side of the band the stronger one; it is the long side. Found by another agent after the plan was fixed on 31 December 2026. The look, once, on 1 January 2027, used the plan's pattern.
- **Second measurement.** Written by the reader: own circles, own errors from empty places, own check for stars, own model of rock and gas, the right lines. No look reaches 5 errors there that isn't among the 16 of the search.

| Would have shown it | search's count | author, right lines, 50 and 100 kelvin | second measurement, 50 and 100 kelvin |
|---|--:|--:|--:|
| 5 kilograms a second, both searches | 8,858 | 8,867; 8,811 | 8,733; 8,661 |
| 1.5 times Kondojiro's leak for its size, belt | 1,792 | 1,786; 1,554 | 1,575; 1,342 |
| the same, comet-like paths | 18.2 | 18.7; 13.7 | 11.4; 8.9 |

## Limits

- None among 4,600 to 4,730 in the new search: fewer than 1 in 1,500 of such bodies leaked 5 kilograms a second when we looked (95 in 100 sure). Two among 8,858: between 1 in 1,200 and 1 in 37,000. But Don Quixote was on the first list with its gas known, and Kondojiro is why we asked.
- Strong planted glows with a picture beside the band: 136 of 137 found. Without one: 37 of 48.

## Not counted again by check.py

- The light of each picture. The second measurement did that, but its program isn't attached.
- Six empty places beside every asteroid, 57,170 usable looks: 5 calls, all taken off because a star shows at the same place on other days. Two wrong colors at the asteroids, 5,846 usable looks: no call. The 300 practice asteroids without a planted glow: none called.
- Known leaks seen again with the same program: Kondojiro in June 2025, Don Quixote in both visits, 7 of 8 comets measured by [Brian Jordan](https://skydex.org/spherex-dr1-qr3-comet-volatiles-outbursts). Our amounts there are 1.2 times those, in the middle. Don Quixote's light agreed within 2 in 100 when measured the same way; against the numbers written in the plan, which came from another way of measuring, it was 45 and 43 in 100 off. That was a miss.

Data: SPHEREx and AllWISE (NASA, Caltech), public copies at Amazon. Orbits: Lowell Observatory. Sizes: SsODNet (IMCCE, Paris). Tables, program and text CC BY 4.0.
