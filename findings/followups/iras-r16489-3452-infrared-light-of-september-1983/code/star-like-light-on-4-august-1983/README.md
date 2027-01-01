# Tables and programs
- `check.py`: counts the numbers of the page again from the tables. Plain Python 3, no packages, no network.
- `photographs.csv`: the photographs we looked at, and some of those we haven't. `middle_ra`, `middle_dec`: where the camera pointed (degrees). `limit_near_place`: faintest magnitude Harvard's list gives near the place. `word`: what our fixed rule says. `strength_fixed_program`: light at the place in units of the grain's scatter. `offset_arcsec`: distance from the place in Harvard's list of the blue photograph. "Not looked at" means: the place itself wasn't looked at.
- `measured.csv`: a second program's measurement. `field`: `spot` holds the place, `n`, `s`, `e`, `w` lie 25 arcminutes beside it. `what`: `light` (strongest dot within 45 arcseconds of the place), `star` (known star standing alone) or `empty` (300 places without a bright star on each photograph). `magnitude_today`: worked out from Gaia, blue for dsb, yellow for dsr, good to one or two tenths. `strength`: in units of the scatter. `east_arcsec`, `north_arcsec`: measured minus listed place, before the photograph's own shift is taken off.
- `judge.csv`: 23 pictures in random order that another AI agent judged without knowing where they came from.
- `infrared.csv`: the satellite's visits, from the entry.
- `measure.py`: makes `measured.csv`. It needs the pictures, which aren't attached. Harvard's service gives them.
- `chart.py`: draws the chart.

## The tests in full
| Test, mark fixed beforehand | Needed | Result |
|---|---|---|
| Blue camera: known novae with two bright nights | at least 3, else the end | 3, **none to spare** |
| Blue camera: these recognized | 3 of 3 | 3 of 3 |
| Blue camera: ordinary stars recognized | 80 in 100 | 21 of 25, **just passed** |
| Blue camera: lights at 50 empty places | at most 1 in 20 looks | none in 202 |
| Yellow, 09:47: empty places above the bar | at most 1 in 100 | 0.3 in 100 of 2,247 |
| Yellow, 09:47: ordinary stars seen | 6 in 10 | 13 of 14 |
| Yellow, 09:05: the picture lies straight | within 45 arcseconds in each direction | 58 in one, 77 in all. **Missed** |
| Yellow, 09:47: the light | 3 times the scatter, within 30 arcseconds | 21.3 times, at 5 |
| Judge without names: the place on 4 August, on 5 July | yes, no | yes on all three, no |
| Judge: known stars; empty places | 5 in 6; at most 1 of 12 | 7 of 7; 0 of 12 |
| Color of a nova behind this dust | yellow 10.5 to 11.9 | 10.1. **Outside** |

- Two more novae in the blue camera's exam had one bright night each: V1819 Cygni (not recognized, the image carries a mark for a fault) and V4135 Sagittarii (seen once; told beforehand as not counting).
- Twelve known stars were planned for the judge; only seven fitted the rule for choosing them. Some pictures show the same piece of a photograph, so the empty places aren't all independent.
- After the look one agent measured the four photographs with its own program: blue 12.4 to 12.5, yellow 10.0 to 10.5, a light on all three, none on 5 July. `measured.csv` is from another: blue 12.3, yellow 10.3, the three places within 3 arcseconds of each other.
- The grain of the three photographs doesn't agree (at most 0.03 on a scale where a copy gives about 1). So they aren't scans of one plate.
- **How rare is an unrelated star?** Within 1.5 degrees VSX lists 161 pulsating red stars that get brighter than 13. By that, 5 in 1,000 circles of 30 arcseconds hold one.
- **The 2MASS star of 11.6** (its K band) is the brightest within 30 arcseconds. WISE and the satellite's nine scans of March 1983 show no bright star either. A variable red giant 94 arcseconds away is too far: the place is good to about 10.
- Harvard's list names eight blue photographs from 3 April to 27 May 1984. Seven have a listed limit, 13.7 to 14.6. Two of them show the place too near the edge. The other five were read later with the blue camera's rule, after a test on the same five: ordinary stars found in 13 of 15 looks, none wrongly called dark, no light in 150 looks at empty places. The nearest listed star, 2.7 arcminutes away, was measured at 13.2 to 13.5 on all five. Two yellow ones of 5 July 1983 were used for practice, 25 arcminutes beside the place.

Not counted again here: the exam of the blue camera and the fixed program's numbers, which are told as its printouts give them.

Photographs: Harvard College Observatory, DASCH data release 7. Stars: Gaia DR3, 2MASS, VSX. Asteroids: SkyBoT. Dust: [Schlafly and Finkbeiner 2011](https://doi.org/10.1088/0004-637X/737/2/103). Tables, text and chart CC BY 4.0, programs Apache 2.0.
