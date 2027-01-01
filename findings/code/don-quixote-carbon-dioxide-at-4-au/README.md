# Files for (3552) Don Quixote

`python3 check.py` counts the numbers of the entry again and compares each with the page. It is plain Python and needs some seconds. `python3 check.py --table` also writes `light.csv`.

## Files
- `pictures.json`: eleven small pictures of both visits (41 by 41 pixels of 6.15 arcseconds) with error, bad pixels and the telescope's star shape. `usable` follows the rule below, `stars_add` is the light in millijansky that known stars add to the circle.
- `later.json`: seven pictures measured after the entry was drafted. Two show the body at 4.31 micrometers, five the same places in the sky while it was elsewhere.
- `spitzer-filter.txt`: response of Spitzer's camera at 4.5 micrometers, from IRSA.

## light.csv

| Column | Meaning |
|---|---|
| visit | the date, or for empty sky the date whose place it is |
| mjd | start of the picture (Modified Julian Date, UTC) |
| wavelength_um | color at the measured place, micrometers |
| sun_au, earth_au | distance of the body from the Sun and from the Earth |
| light_mjy, error_mjy | light within 2 pixels less the middle value of the ring from 5 to 9 pixels, thousandths of a jansky; the error is the scatter of the same circle at empty places |
| used | used for the amounts of the entry |
| note | why not, and what else to know |

The picture of 18 May 2026 (4.24 micrometers) shows the glow, too, in front of other stars. But 14 pixels in its middle carry the flag for cosmic rays, so it isn't used.

## Which pictures count
No bad pixel within 2.5 pixels of the place. Known stars (AllWISE) together add at most 0.05 millijansky to the circle, none is brighter than 2 millijansky within 5 pixels or 10 within 8. Band: 4.230 to 4.290 micrometers. Beside it: 4.08 to 4.20 and 4.32 to 4.41.

## All tests

| Test, fixed before | Needed | Result |
|---|---|---|
| Is the glow of May wider than a star? | a cloud fits better by 25 (sum of squared misfits) | yes, by 193 and 211 |
| Do lone stars in the same pictures look like stars? | 7 of 8 | 8 of 8 in both |
| Carbon monoxide: less than a third of the light of carbon dioxide, with twice the error added | yes | **Missed**: 13 ± 11%, so "can't tell" |
| Water on one date | 5 errors | not seen (0.3 and -1.3) |
| First check without names: both dates; 3 of 4 planted glows; nothing at six empty places and asteroids | all | **Failed**: both dates, 1 of 4 planted glows, nothing at the empty places (one had no usable picture) |
| Second and last check, new places and planted glows, another agent | all | passed: both dates, 4 of 4, 0 of 6 |

**The first check in numbers.** For the planted glows the agent found 0.74, 0.42, 1.03 and 2.40 millijansky. Our key held 1.06, 0.58, 2.01 and 3.92, the light before the telescope blurs it. The circle can hold only 0.68, 0.34, 0.93 and 2.43 of it. We had not written down which of the two counts, so we took the strict reading. For Don Quixote the agent found 1.55 ± 0.19 and 3.56 ± 0.18.

**The second check in numbers.** Found 1.29, 2.56, 1.62 and 3.51, planted 1.30, 2.66, 1.52 and 3.51. The six places without a glow stayed below 3 errors.

## How the numbers hang together
- **Gas.** Even outflow at 0.8 km/s divided by the root of the distance in au, life of a molecule 5.0 × 10^5 seconds times the square of the distance, 2.6 × 10^-3 photons a second for each molecule at 1 au, less with the square of the distance (J. Crovisier's table, as used by Mommert and others). A calculation from the lifetime of the vibration and the Sun's light gives 2.7 × 10^-3.
- **Color.** Lines of cold carbon dioxide at 50 kelvin, folded with a color width of 0.0387 micrometers. With 30 or 100 kelvin the amounts change by less than 10%. The three colors of May (4.235, 4.272, 4.308) fit best at about 95 kelvin (80 to 115), those of December at about 55 (15 to 95).
- **Weaker farther out.** 22 ± 7% comes from the errors of the cloud fit and gives about 3 errors against the square law. If the errors of the pictures beside the band are added, as in the table of the entry, it is about 2.
- **Lines, corrected on 1 January 2027.** Sunlight lifts a molecule to another level, and how strongly a line then glows depends on that upper level. Until that day `check.py` took the lower one, as in light that gas swallows. Numbers before and now: amounts 1.02 and 1.31, now 1.03 and 1.30 × 10^26; weaker farther out 23%, now 22; expected at 4.31 micrometers in May 0.6 to 0.9, now 0.7 to 1.1; carbon monoxide 18 ± 12%, now 13 ± 11. The temperatures above had been counted with the right lines from the start. The planted glows of both checks without names were made with the old ones. Water: its band, worked out line by line, is broader than the curve we had used and lies at slightly longer colors; that turns 4.1 and 7.2 molecules for each of carbon dioxide into about 4 on both dates.
- **Place.** Two separate calculations of the path from Lowell Observatory's orbit (epoch 26 December 2026), with the Sun, the planets and the Moon, agree within 0.01 arcseconds. In all four band pictures the middle of the glow lies within half a pixel of the calculated place.
- **Nearest known stars.** December: 18 arcseconds (AllWISE, 4.6-micrometer magnitude 15.1). May: 17 and 20 arcseconds (16.5 and 15.4). None in Gaia DR3 or 2MASS within 18.

## What check.py does not count again
Carbon monoxide, water and sunlight; the eight lone stars; the checks without names; the path of the body; the temperatures.

Data: SPHEREx level 2 images, processing version 27, December 2025 and earlier from data release 1, May 2026 from quick release 3, from NASA/IPAC's Infrared Science Archive and its public copy at Amazon.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
