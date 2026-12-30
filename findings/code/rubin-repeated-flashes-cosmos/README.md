# Files for the search for repeated flashes

`python3 recount.py` works out the numbers of the entry again from the tables here. It needs plain Python 3 and nothing else.

**Ricardo Pinho asked nearly the same question before us.** [That search](https://github.com/rpinho/ztf-optical-flash-seti-2026) of 13 December 2026 ([archived copy](https://doi.org/10.5281/zenodo.25159909)) took 200 places from the alerts of the Zwicky survey and asked which of them flash again on at least three nights. None was left after the checks. A flash there may last up to about half a day, and a place may lie on a star. None of Pinho's files is copied here, and `recount.py` doesn't count those numbers again.

- `steps.csv`: how many places are left after each step, without and with a visible star or galaxy. Neighboring places overlap: the 1,114 are about 800 different spots, the 1,188 about 990. From the third row on the numbers without a star or galaxy are the same either way.
- `shares.csv`: the share of invented flashers that the first rule finds. The second look isn't in these numbers. The flashers flash at random times, once every so many hours on average, and are sent through the telescope's real exposures in this field. `SN10` means 10 times the noise in every color filter. The magnitudes are averages over the 30 seconds of an exposure. At one flash every 0.1 hours the bright ones drop out, because only objects with up to 100 detections were loaded.
- `tests.csv`: the tests, what was asked beforehand, and what came out.

## The rule

The first rule is the first three points. The second look comes after it.

- **A good point of light:** new against Rubin's deep comparison picture, at least 8 times the noise, about as large as a star's image, not a flat bar, and without a warning from the camera.
- **A flash:** a good point in one exposure only. Exposures of the same color 9 to 100 seconds before and after covered the place, and nothing was seen in them within 2 arcseconds.
- **A repeater:** at least three flashes within one arcsecond, on at least two nights, at a place where the comparison picture shows neither star nor galaxy, and where at most one in four of the lights lasts longer than one exposure.
- **The second look:** Rubin also measures how much light comes from a fixed place, seen or not. If there is light of at least 4 times the noise in the exposures beside a flash, the light glows on and is struck.

## Why there is no planned limit

The plan asked for the share of real single lights that pass the second look. In the practice field only 9 single lights were left for this test, and only one of them had the measurement. A rule written before that count asked for at least 30. So the entry gives the count, and the weaker limit that `recount.py` works out. We thought of that one only after the count.

## Data

Alerts of the Vera C. Rubin Observatory from the broker ALeRCE: 63,326 objects with 3 to 100 detections on at least two nights, 1,747,049 rows, of which 1,484,650 are left after joining doubles. 2,811 exposures on 86 nights, 15 December 2025 to 22 December 2026. The field is a circle of 1.75 degrees around right ascension 150.11, declination +2.23 (COSMOS). A circle of 0.25 degrees, in which everything was built and tried, is left out. One night (18 to 19 February 2026) and 15 single exposures are left out, because too many lights are missing there.

Our tables: CC BY 4.0.
