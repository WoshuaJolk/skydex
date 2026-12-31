# The start and the middle: the times of ZTF's asteroid positions

`python3 check.py` counts the main numbers of the entry again. Plain Python 3, no packages, no internet, under a second. `python3 check.py nights` also prints every night of the sample.

"The change" is New Year 2021 everywhere. All times are Universal Time.

## The tables

| File | One line is | Columns |
|---|---|---|
| `nights.csv` | one of the 94 nights, all positions counted | `positions`, `with_an_exposure` (a public exposure was open there at the listed time), `within_1s_of_start`, `within_1s_of_middle`, `seconds_before_middle` (middle value of the night). The columns beginning with `second_set_` are the same count for 5,758 other asteroids |
| `positions.csv` | one position, up to 30 a night, drawn by lot (2,797 of 19,788) | `asteroid` (number), `listed_seconds` (seconds after 0 h), `ra_deg`, `dec_deg` |
| `exposures.csv` | one exposure of ZTF near these positions | `start_seconds`, `length_seconds`, `field_ra_deg`, `field_dec_deg` (middle of the field, as the mean of its quadrants in the list) |
| `pauses.csv` | two exposures of different length, one after the other | `first_length`, `next_length`, `seconds_from_start_to_start` |
| `sky.csv` | one telescope in one of four programs | seconds by which the listed time is early, `before` and `after` the change, the `jump`, and their errors |
| `sky_by_year.csv` | one telescope in one year, first program | the same, for the lower half of the picture |
| `sky_nights.csv` | one night of ZTF, program "same exposure only, 2" | `seconds_early`, `error`, number of `positions`. 494 of 969 nights: those with an error below 1.5 seconds |

`chart.py` draws the picture (matplotlib, pillow): `python3 chart.py OUTPUT.webp`. Nights of 2025 are counted, but lie outside the picture.

## What `check.py` doesn't count again

- The rows of `nights.csv`, beyond the sample. The same count was made by three programs. They differ by up to 24 positions of 19,788, depending on whether the field is taken as a circle or as a square.
- The seconds in the three `sky` tables. They come from about 640,000 positions of ZTF and more of the other telescopes, too many for this place.
- The first test on the sky.

## The list: rules

1. Asteroids: 1,919 numbered ones. 1,263 of them have positions of ZTF in the 94 nights. 54 nights were drawn by lot, 40 are all nights of December 2020 and January 2021 with positions. No position in either set of asteroids is from 23 to 31 December 2020.
2. An exposure belongs to a position if its field covers the place (within 5.5 degrees of the field's middle) and it was open at the listed time, with 2 seconds of play.
3. "At the start" and "at the middle" mean within 1 second.
4. Three nights of early 2018 have no exposure in the public list. So 91 nights count.
5. Mark, fixed before the look: at least 95 in 100 positions in at least 9 of 10 nights. Outcome: all nights.

**Is the list's time always the start?** ZTF's handbook says so. `pauses.csv` checks it. Between two exposures of different length the shortest pause is 9 seconds before the change and 10 after it, if the listed times are the starts. If they were the middles, the pause would be far below zero whenever the longer one comes second. The sky agrees: the middle calculated from ZTF's list is early by 1.2 ± 0.2 seconds before the change and by 1.0 ± 0.2 after it. So the exposure list didn't jump.

**Published late.** 63 of the positions from before the change came out in the same circulars as positions with the middle, or later. 60 carry the start within 1 second, 3 within 1.6. So the day of observing counts, not the day of publishing.

## The sky: rules

The orbit of each asteroid comes from Gaia's fourth release. We calculate its place at the listed time and fit for each night: shift = seconds × motion + a constant.

- **First program:** one constant for each night and each piece of sky 6 degrees wide. The constant takes up faults of the star list.
- **Without names:** another AI agent, own program, tables without names or dates, one telescope left out.
- **Same exposure only, 1 and 2:** two more programs by two more agents. They compare only asteroids of the same exposure with each other.

Left out: exposures above 35 seconds (with them the jump is 15.7), places more than 1.5 arcseconds off. Errors: asteroids drawn again, then nights drawn again, the larger one counts. The error of the jump is at least the scatter of the other telescopes' jumps. `check.py` works that out.

With the direction of motion turned by 90 degrees nothing is left: 0.1 seconds at most.

## Marks on the sky, also those that were missed or changed

| Test | Mark | Outcome |
|---|---|---|
| First test, 1,919 asteroids: ZTF in each half year | within 1.0 second of half the exposure | missed: 15.6 to 16.6 seconds in 2018 to 2020, five of six half years too far off, and three of six after the change |
| First test: seven other telescopes at zero | within 1.0 second | missed by two |
| Second test, 5,758 new asteroids, A: jump of 15.0 | distance + 2 errors below 1.0 | 0.71 |
| B: no other jump from year to year | within 1.0 second | 0.5, 0.0, -0.5 |
| C: motion turned by 90 degrees | within 1.0 second | 0.1 at most |
| D: five other telescopes don't jump | within 1.0 second | 0.2 at most |
| E: the agent without names finds the same | same verdict | jump 15.2 ± 0.2 |
| Level: 15 before, 0 after | distance + 2 errors below 2.0 | 1.99 and 1.60 |

- **Why the first test missed.** The star lists used then stand still in the year 2015, so asteroids seem to swing with the seasons. Without the swing five of the six half years would still have missed, because of the last second (below). One of the five misses came from a few long exposures that spoiled the expected value.
- **The jump became the main question after the numbers of the first test had been read.** The new asteroids hadn't been looked at then.
- **The mark for the level was 1.0 at first, without counting the error.** It was widened to 2.0 with the error counted, after practice with the old asteroids and before the look at the new ones. By the old mark the level before the change (16.31) would have missed, and the one after it (0.92) would just have passed.
- **An earlier version asked every single year to lie within 1.0 second of 15 or of 0.** Test B took its place, also before the look. The years 2019 (16.37) and 2020 (16.32) would have missed it, and 2021 by two thousandths of a second (1.002).
- **In the last two programs Mt. Lemmon (G96) jumps by 0.6 ± 0.2 and 0.4 ± 0.2 seconds.** All other telescopes stay below 0.3.
- The counts of the second set of asteroids in the list, the pauses, the single nights and the last two programs came after the result was known.

## Single nights

With an error below 1.5 seconds, the 273 nights before the change lie between 9.8 and 21.3 seconds, the 221 after it between -3.6 and 7.6. With worse nights the two groups begin to touch: with errors up to 3 seconds, 2 of 449 and 6 of 325 nights lie on the wrong side of 8 seconds.

## Exceptions we know

- Fast asteroids found by their trails: 32 positions of five asteroids have the right time within 2 seconds, before the change too.
- 2020 SQ: four positions of September 2020 with about the middle.
- (6478) Gault: four positions of August and October 2020 with the middle.
- (21088): eleven positions with the start after the change. Some of its pictures stand in the archive twice.
- (153267), 13 February 2020: three positions from a trail.

## How large the shift is

Middle value of the motion before the change: 8.8 thousandths of an arcsecond in a second, so 0.13 arcseconds in 15 seconds. ZTF's own scatter is about 0.08 arcseconds in each direction. An asteroid turns round in the sky once a year, seen from Earth. So the shift points to both sides over the years: averaged over 2018 to 2020, 46 in 100 of it are left for the middle asteroid, within one season 61 in 100. We didn't test what this does to an orbit.

## The last second

ZTF stands at about 16.1 before the change and 1.0 after it, not at 15 and 0. The rest is the same if the middle is taken from ZTF's list instead of the archive (1.2 ± 0.2 and 1.0 ± 0.2). So the archive's listed times aren't its cause.

It isn't a general fault of the method either, as far as we can see. The table of Li, Mohammad and Salunkhe (skydex.org/asteroid-station-time-offsets, CC BY 4.0) gives clock errors from other asteroids and with another method. Seconds by which the listed times are early, 2018 to 2020:

| Telescope | Their table | First program | Without names | Same exposure only, 1 and 2 |
|---|---|---|---|---|
| ATLAS Haleakala (T05) | -0.02 ± 0.05 | 0.00 | -0.05 | -0.03, -0.05 |
| ATLAS Mauna Loa (T08) | 0.05 ± 0.05 | -0.04 | | 0.14, 0.09 |
| Mt. Lemmon (G96) | -0.01 ± 0.05 | 0.16 | 0.19 | 0.28, 0.19 |
| Pan-STARRS 1 (F51) | 0.47 ± 0.06 | 0.54 | 0.52 | 0.63, 0.65 |
| Pan-STARRS 2 (F52) | 0.50 ± 0.07 | 0.65 | | 0.66, 0.61 |

The largest difference is 0.3 seconds. We made this comparison after the result. The mark for the level had taken Pan-STARRS's half second for our own error, so it was stricter than needed. It stays as it was.

Still open: asteroids moving east and west differ by 0.1 to 0.4 seconds in the check without names, at all four telescopes. ZTF's handbook says that the time in a file's name is typically one second earlier than the start in its header. Whether that has to do with it we don't know.

## How to test more nights

- Positions: the Minor Planet Center's `get-obs` service, station I41.
- Exposures: table `ztf.ztf_current_meta_sci` at IRSA, columns `obsjd` (start), `exptime`, `ra`, `dec`. Ask for one night at a time.

Positions: the surveys and the IAU Minor Planet Center. Exposures: ZTF and the NASA/IPAC Infrared Science Archive. Orbits: ESA Gaia. Tables and text CC BY 4.0, programs Apache 2.0.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
