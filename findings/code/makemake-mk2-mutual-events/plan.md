# Do all telescopes together see Makemake's moon cross in front?

31 December 2026. **Frozen before any of the new Palomar data was downloaded.**

**Question.** Makemake looked 3–5% too faint in three predicted crossings, none of which proves one. Do all public nights together prove it, new nights included?

Nights are not added until the result becomes significant, because chance alone would get there in the end. The list below holds every night I could find. It is measured once.

## Data

| Date (UT) | Telescope | Moon | Expected loss (mmag) | State |
|---|---|---|---:|---|
| 29 March 2012 | Pan-STARRS | in front | 43 | already seen |
| 25 March 2013 | Palomar | in front | 46 | already seen |
| 1 June 2014 | CFHT | in front | 34 | already seen |
| 16 March 2013 | Palomar | **behind (control)** | 0 (45 if it were in front) | already seen |
| **21 January 2011** | Palomar, 2 frames | in front | 29 | **new** |
| **16 March 2011** | Palomar, 2 frames | in front | 23 | **new** |
| **14 May 2014** | Palomar, 2 frames | in front | 43 | **new** |
| **30 March 2014** | Palomar, 2 frames | **behind (control)** | 0 (26 if it were in front) | **new** |

- **New files:** 58 public Palomar star catalogues in R, 99 MB: every one of 2009–2014 not used before. The 31 new nights without a passage set the normal brightness.
- **Searched and empty:** the image index of the Canadian Astronomy Data Centre, Palomar's public release, the Pan-STARRS, Spacewatch and ATLAS archives and the positions reported to the Minor Planet Center. The last list shows two more passages observed by Palomar (12 and 21 March 2014), whose images were never released.
- **Left out:** ten Palomar frames in g, and Gaia's unexplained faint pass of 10 May 2015, which would raise the result.

## Method

moon_all.py makes one fit to nightly brightness: an offset per telescope and band, a slope with phase angle, one wave of spin with a period of 11.4132 h, and two numbers.

- **`front`** multiplies the loss that the orbit predicts for each night, averaged over the orbit's errors and moon diameters of 175–250 km. The moon gives about 1, no moon gives 0.
- **`behind`** does the same for the control passages, as if they were in front. It must be 0 either way.
- **Errors** use the night-to-night scatter of each telescope, measured on nights without a passage. Palomar's detectors may differ by 0.015 mag. New frames are calibrated as in the frozen 2013 test, with its 5-pixel aperture.
- **Second control:** the fit is repeated with the moon at 46 or more wrong places in its orbit, without the true passages.

## What was known beforehand

The method was settled on the nights already seen. They give `front` 0.90 ± 0.23 (3.8 times the error), `behind` 0.36 ± 0.42, and at most 2.3 at the wrong places. So the independent evidence is in the new nights, and they have their own condition.

## Rule

| Result | Condition |
|---|---|
| **Pass** | `front` at least 4 times its error with all nights, **and** at least 2 times with the new crossing nights alone, **and** `behind` below 2 times its error, **and** no wrong place as high as the true one |
| **Fail** | the new nights exclude a full dip (`front` plus twice its error is below 1), or all nights together stay below 2 times the error |
| **Inconclusive** | anything else |

With made-up brightness at the real times, the rule passes 70% of the time if the moon is there and never in 200 tries if it is not. This assumes that all new frames are usable. The nights of January 2011 and May 2014 are blurred, so the true chance is lower.

- `moon_all.py stars` runs first and shows only how many new frames can be calibrated. If the code must be mended after that, the change is written here.
- **No more nights are added after the result, whatever it is.**
- A pass is not called a detection without a look at the images.

## Changes after the field-star step

31 December 2026, after the download and before Makemake was measured in any new frame. The first version of the code is kept as `data/binaries/makemake/moon_all_first_freeze.py`.

- **Frames without common stars.** The five frames of detector 6 (February and 16 March 2011) got no zero point, because a star had to be in all of them and Makemake had moved too far. Frames of a detector that fail this way are now calibrated in groups less than 10 days apart. All 58 frames then have a zero point. Without this the crossing of 16 March 2011 would be lost.
- **Error of each Palomar frame.** Every frame had the same error, 0.012 mag, but stars as bright as Makemake scatter by 0.15 mag in the worst cloudy frame. The scatter of stars of r 16–18 is now the frame's error, with 0.012 as the least. It applies to the frames of 2013 too. The night-to-night scatter of each telescope now takes these errors into account.
- **On the nights already seen** `front` is now 0.86 ± 0.23, still 3.8 times its error, and `behind` 0.31 ± 0.37.
- **The rule is unchanged,** and nothing more is changed after this. The next run measures Makemake.
- **Omission.** The data section leaves out a control night that was known: Isaac Newton Telescope, 26 January 2012, moon probably behind. It stays out of the test.
