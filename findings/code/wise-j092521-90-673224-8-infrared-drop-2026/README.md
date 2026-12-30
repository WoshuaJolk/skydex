# Files for WISE J092521.90-673224.8

`python3 check.py` counts the numbers of the entry again from `light.csv` and compares each with the page. It is plain Python and needs some seconds. `python3 check.py --points` also writes `points.csv`, the table behind the picture.

## light.csv
One row for each picture of the star and of six quiet stars nearby, June 2025 to August 2026.

| Column | Meaning |
|---|---|
| object | `star` or `quiet 1` to `quiet 6` |
| mjd | start of the picture (Modified Julian Date, UTC) |
| wavelength_um | color at the star's place in the picture, micrometers |
| light_mjy, error_mjy | light from the fit of the telescope's star shape, thousandths of a jansky, and its error |
| camera | SPHEREx's detector, 1 to 6; 4 to 6 see 2.4 to 5.0 micrometers |
| visit | number of the visit, 0 to 5; the fall lies in visit 4 |
| neighbors_mjy | light of known neighbors that was taken off |
| column, row | place on the detector |
| good_share | share of good pixels in the middle of the star |

The quiet stars (place, brightness at 4.6 micrometers in AllWISE): 1: 140.73341, -67.37645, 8.750. 2: 141.68263, -67.76836, 8.411. 3: 141.62911, -67.16150, 8.904. 4: 140.55153, -67.50147, 8.797. 5: 141.05375, -67.93201, 8.429. 6: 141.31676, -67.38936, 9.197. The star itself: 8.647.

## The rule for "changed within weeks"
Fixed before any dusty star was measured: gain above 16; size at least 8%; no single day carries it; every second picture shows the same change; more than in each of the star's own quiet stars. A rule against glowing gas was added after the plan was fixed and before the dusty stars were opened: the change has to stay without 4.20 to 4.35 and 4.50 to 4.85 micrometers. Here it does (gain 86, size -16%).

## All tests of the whole search

| Test | Needed | Result |
|---|---|---|
| Quiet stars called changed | at most 1 in 100 visits | 0 of 339 |
| The same with a made-up glow in one color, in all visits | at most 1 in 100 | 0 of 861 |
| The same with made-up dust that changes only between visits | at most 1 in 100 | 1 of 861 |
| First exam: planted straight change of 15% found | 2 of 3 | **Missed** by one: 191 of 287 |
| Second exam, after the one repair (places for the day of each picture): straight, sudden | 2 of 3 | 216 and 235 of 287; with the rule against gas 191 and 205 |
| Change of the star itself told from one of the dust | 9 of 10 and 2 of 3 | **Missed**: 63 and 39 of 68. No second try was allowed |
| Star without its name, second program: same visit, size within a third | yes | yes, -14 ± 1%, all between 6 and 17 June |

## Looks made after the opening, without a limit fixed before
- The simple comparison without the fit, the pairs of the same color, the months before, and the year color by color. `check.py` prints them all.
- **Taking off what the quiet stars show together** in each picture: gain 60 instead of 111, change -13%.
- **Place on the detector.** Camera 4 reads 3.3% less near its left edge than near its right one, cameras 5 and 6 differ by up to 2% from place to place. That comes from pairs of pictures of 195 quiet stars in 33 fields, two pictures of the same color each time. A second count, with another method, gave the same 3.3% for camera 4. Camera 6 took all pictures of early June, and in it the star stood in nearly the same columns before and after the fall (1051 to 1057 and 1426 to 1436). With these slopes taken off, the gain is 110 instead of 111, the change -13.0 instead of -13.6%, the deepest point still -15%. Even slopes twice as large leave -12.5%. `check.py` holds the slopes and counts this again.
- **Slow or sudden?** Sum of squared misfits for 201 pictures: 282 without a change, 210 with a straight line over the whole visit, 169 with line and bend, 158 with one step between 6 and 17 June (-14%). A slow fall from 6 to 17 June fits as well as a step, because there are no pictures in between.
- **The raw pictures.** We looked at eleven of them at the star's place. Four have a dead or damaged pixel close to the star, which was left out of the fit. The worst is the one of 11 July at 5.00 micrometers, with a hit about two pixels beside the star's middle. The pair at 5.00 micrometers hangs on it.
- **Glow.** The share of the dust light in 2010 (24%, tried from 20 to 28%) comes from WISE against the star's own light at 2.2 micrometers. The scale between WISE and SPHEREx comes from the six quiet stars.

## What check.py does not count again
The light itself (it needs the pictures and SPHEREx's star shape), the exams, the second program's result, the error of 2%, which comes from changes planted into the six quiet stars, the gas rule, how the slopes of the cameras were measured, and the comparison of the 31 stars.

Data: SPHEREx level 2 images, processing version 27. Until February 2026 from data release 1, from June 2026 on from quick release 3.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
