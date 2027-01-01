# Files for (6144) Kondojiro

`python3 check.py` counts the numbers of the entry again and compares each with the page. It is plain Python and takes a second or two.

## Files

- `first-measurement.csv`: light of the body in 51 pictures from 4.00 to 4.43 micrometers, as the find was made. `with_body_mJy`: circle of 2 pixels (12.3 arcseconds) less the middle value of the ring from 5 to 9 pixels. `without_body_mJy`: the same circle at the same place in the sky, from up to eight pictures (`sky_pictures`) taken at least ten days away. `light_mJy` is the difference. `rock_model_mJy`: warm rock for the listed brightness; only its shape counts, its height is fitted. `left_out`: why a picture doesn't count.
- `recount.csv`: the same pictures and 17 more from 4.45 to 4.94 micrometers, measured by another agent with another program. `light_mjy` is not yet less `same_place_without_mjy`. `error_mjy` is the scatter of the same circle at empty places of the picture. `difference_mjy`: here the same sky was taken off pixel by pixel first; `empty_middle_mjy`, `empty_scatter_mjy`: the same at `empty_places` places of the same picture; `empty_places_brighter`: how many of them were brighter than the body (badly subtracted stars).
- `pictures.json`: twenty small pictures, 19 by 19 pixels, with the body and of the same place without it.
- `visits.csv`: all 9,731 looks of the search. The bodies carry numbers drawn by lot, no names. Two numbers are missing, 1359 and 3794 (see "Two bodies taken out"). An empty line of numbers: no usable picture. `called_and_then`: the look passed the rule, and the place in the sky at other times is free, taken (a fixed light) or open.
- `planted.csv`: 620 invented glows (320 in practice, 300 in the exam), their strength in errors, and whether rule and place test found them.

## Which pictures count

No bad pixel within 2.5 pixels. In the search also: listed stars (AllWISE) add at most 0.15 millijansky, none is brighter than 2 millijansky within 5 pixels or 10 within 8. Band: 4.23 to 4.29 micrometers. Beside it in the search: 4.08 to 4.20 and 4.32 to 4.41. For Kondojiro's whole curve: 4.00 to 4.19 and 4.33 to 4.43.

The search itself had one picture beside the band in June 2025 and gave 14.7 errors. The 22 errors come from the later measurement with nine.

## All tests

| Test | Mark | Outcome |
|---|---|---|
| Five known comets, first try of the method | none | 3 seen, **2 missed** (one in front of the middle of the Milky Way, one in a crowded field) |
| Eight comets with published carbon dioxide | 8 of 9 usable visits | **Failed**: 5. The places used for new comets were wrong |
| The same with better places, same pictures | 7 of 8 | passed: 7. Middle of our amount over the published one: 1.23 |
| 300 invented glows | 90 in 100 of the strong ones (8 errors or more) | passed: 190 of 202 |
| Empty places beside the bodies, 47,741 usable | below 1 false find in the search | 5 called, all taken off by the look at the same place at other times. Below 0.5 with 95% certainty |
| The bodies in two false colors, 4,719 usable looks | the same | 0 called. With 95% certainty that still allows about 5 in the 7,961 looks in the true color. Only a quarter of the looks were usable |
| Other known asteroids within 60 arcseconds, June 2025 | none | none (SkyBoT) |
| A second agent, 14 numbered places without names | 5 errors at the body; planted glows found, nothing at empty places | passed: 11.9 errors at Kondojiro (2.31 ± 0.19, ours by the same rule 2.18), 4 of 4 planted glows, nothing at 8 places without one. The planted glows had no warm body in the middle, so the test was easier than it sounds |
| Is the glow wider than a point? (added later) | none | June 2025: a cloud fits better than a point, by 65 and 42 in the sum of squared misfits. 15 to 37 arcseconds: 2.3 ± 0.35 millijansky in the band, 0.5 ± 0.15 beside it |
| Does the glow sit on the body? (added later) | none | It stands 1.5 ± 0.2 arcseconds east of the place calculated for the middle of the Earth. Seen from the telescope the body was 1.9 east |
| September 2026, second way (added later) | none | 3.7, 4.8 and 3.3 millijansky at 4.25, 4.26 and 4.28 micrometers, 22, 28 and 11 times the scatter; the author's own program: 3.3, 4.7 and 3.3 millijansky, 24, 30 and 11 times |

One of the six called looks can't be judged, because another light passed through the comparison pictures. It is no find and stays without a name here.

## How strong a leak would have shown

| Leak, molecules a second | Kilograms a second | Bodies of 4,474 that would have shown it | Such leaks at most (95% certainty) |
|--:|--:|--:|--:|
| 3 × 10^24 | 0.2 | 103 | 8.9 in 100 |
| 10^25 | 0.7 | 1,158 | 0.67 in 100 |
| 3 × 10^25 | 2 | 3,636 | 0.17 in 100 |
| 10^26 | 7 | 4,176 | 0.11 in 100 |

The last column counts every call that strong, also those that weren't gas. It holds for the days of the pictures. A strong glow that changes during a visit can be lost by the rule; one comet of the exam was.

## Two bodies taken out on 1 January 2027

In Lowell Observatory's list the half axis of a path begins one column earlier than our program read. So paths of 1,000 au or more lost their first digit. That happened to nine of the 1,605,158 rows, and two of them came into our search: (668643) 2012 DR30 (1,020 au, read as 20) and (709487) 2013 BL76 (1,221 au, read as 221). They never come nearer to the Sun than 14.5 and 8.4 au, and the search asked for bodies that come nearer than 4. We had looked at empty sky: five looks, four of them usable, none called.

| | Before | Now |
|---|--:|--:|
| Bodies in the list | 4,476 | 4,474 |
| with a usable look | 4,252 | 4,250 |
| Looks, usable looks | 9,736; 7,965 | 9,731; 7,961 |
| Would have shown 0.2, 0.7, 2, 7 kilograms a second | 106; 1,162; 3,630; 4,179 | 103; 1,158; 3,636; 4,176 |

The last row comes from planted glows drawn by lot, so a count can also rise by a few. Of the four limits only the one for the weakest leak moved, from 8.6 to 8.9 in 100. The 47,741 empty places still hold those beside the two bodies.

## Doubts we looked into

- **A leak in the color filter** would show at other asteroids, too, above all at the bright ones. It doesn't.
- **A fault of one spot of the camera.** The glow stood at different places of the camera in June 2025, April and September 2026. In June it moved 115 pixels with the body from one picture to the next. The known faint strip at the edge of SPHEREx's fourth camera doesn't matter: this is the fifth, and in June the body stood near its middle.
- **A feature of the rock** can't glow 50,000 kilometers away from it.
- **A wrong temperature of the rock.** A dark ball of the published size and reflection, without any fit, gives 81% of the light beside the band. One height for all 25 colors fits. With heat and sunlight fitted separately, or with a straight line, the extra light stays at 2.29 to 2.33.
- **Motion.** The body moved about 0.3 arcseconds during a picture, a twentieth of a pixel.
- **Weights.** The two pictures of June give 2.9 and 1.9 millijansky. Their plain mean is 2.4. The first measurement and the recount weight them a little differently.
- **September 2026, how sure?** Of about 100 other places in each picture none is as bright as the glow on 9 and 11 September, 8 are on 14 September (badly subtracted stars). Outside the gas color, eight pictures of 6 and 10 September have a star of 5 to 7.6 millijansky in the circle. In the four of 10 September 0.5 to 0.9 millijansky of it are left, in one pixel that stays at the same place in the sky.
- **Temperature of the gas.** The first measurement took 50 kelvin. Then the two pictures give amounts that differ by half. At 90 kelvin, as the colors want it (70 to 110), they agree within a tenth. A second line model, by the author of the search, gives 90 to 125 kelvin from the three colors with much light.
- **Lines, corrected on 1 January 2027.** Sunlight lifts a molecule to another level, and how strongly a line then glows depends on that upper level. Until that day `check.py` took the lower one, as in light that gas swallows. Then the two pictures of June differed by a factor of two at 50 kelvin and by a third at 95, the colors wanted 95 kelvin (80 to 115), carbon monoxide was -2 ± 7% and April 2026 gave 13 kilograms. The measured light, its errors and the rule are the same. The search itself ran with the old lines.

## How the numbers hang together

- **Gas.** Even outflow at 0.8 km/s divided by the root of the distance from the Sun in au, life of a molecule 5.0 × 10^5 seconds times the square of the distance, 2.6 × 10^-3 photons a second for each molecule at 1 au, less with the square of the distance (as in Mommert and others 2014). Kilograms: 5 in June 2025, about 11 in April and 13 in September 2026 (gas of 50 kelvin; for 60 to 150 kelvin April gives 12 to 14). So the leak seems stronger farther out. We can't explain that and build nothing on it.
- **Patch of ice.** Bare carbon dioxide ice in full sunlight at 3.06 au loses 2 × 10^-4 kilograms a second for each square meter.
- **Carbon monoxide.** -3 ± 7% of the light of carbon dioxide, from four pictures of 8 June 2025. One molecule shines about ten times more weakly.
- **Water.** At 2.72 and 2.79 micrometers a bright star stood about 14 arcseconds away. So: can't tell.

## What check.py does not count again

The share of the cloud's light that stays in the circle (a fixed number in the program), the place of the glow, the fits of cloud against point, the full table of leaks (a rough count is shown), water, the exam with comets, the false colors and empty places, the measurement without the name. Dust: two pictures of the Canada-France-Hawaii Telescope from April and May 2025 show no coat around the body, with only 5 and 4 comparison stars where 10 were asked.

Data: SPHEREx level 2 images, processing version 27, from the public copy at Amazon (NASA/IPAC Infrared Science Archive); orbits from Lowell Observatory; stars from AllWISE; SkyBoT and Miriade (IMCCE, Paris).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
