# Do the candidate activity cycles of Gaia DR4 carry on in ZTF?

| File | What it is |
| --- | --- |
| `check.py` | prints the shares, errors and star counts of the page from `stars.csv`, `cycle_lengths.csv` and the two example light curves |
| `stars.csv` | one row per star and sample (columns below) |
| `example_stars.csv` | Gaia visits and ZTF nightly medians of the two stars in the figure; times in days since 2010.0 |
| `measure.py` | the measurement: wave fit to Gaia, share of the wave in ZTF |
| `run_all.py` | raw light curves to `stars.csv`; the raw data are public and not attached |
| `cycle_lengths.py`, `cycle_lengths.csv` | simulated cycles of uneven length, same visits and nights, no noise (needs the raw data) |
| `still_changing.py`, `still_changing.csv` | test that the listed stars still change after their last Gaia visit (needs the raw data) |
| `make_figure.py` | the figure |

## Columns of stars.csv
`sample`: `main` = 727 stars drawn at random in 20 classes of period and wave size (37 to 40 each, fewer where the list has fewer), later weighted to the mix of the list; `repeat` = 150 stars drawn at random from the same pool without classes; `large_190-216` and `large_600+` = 45 and 70 further stars with waves of 0.015 mag or more; `second` = 233 stars drawn and first measured by an agent who did not know the result (waves of about 0.01 mag or more); `red_giant` = 16 stars from `gaiadr4.vari_long_period_variable` picked for regular light, as a control. They replace a first set of 24 giants, not picked that way, whose own light proved irregular; with the same program, 12 of the 18 of those with enough data had a share above 0 in the next two years, and 14 of 23 later. Five stars are in two samples: 1,220 different listed stars, 1,154 with enough ZTF data in at least one window (677 in `main`, 144 in `repeat`, 44 and 67 in the two `large` draws, 225 in `second`; three of them are in two samples).
`steady_star`: a star that does not vary in Gaia, of similar brightness (within 12 arcmin in `main`, 0.5 degrees in `second`, anywhere in the others). `last_gaia_visit`: days since 2010.0.
`star_`, `steady_`, `added_` + window (`a` both watching, `b` next two years, `c` later) + `_xx`, `_xy`: the share is the sum of xy over the sum of xx. `added` is the wave added to the steady star, with its period, size and phase moved by their errors. `star_a_g`, `star_a_r` and so on: share in one colour.

## Method in short
Gaia lists a period only. Size and phase come from our own fit to Gaia's G visits, so the Gaia points of 2018 and 2019 are part of the fit, and the first window is not a forecast. ZTF: nightly medians, one zero level per object and window, every 10-day block counts once, green and red light averaged. Errors come from drawing the stars again with replacement. Isolated means no Gaia neighbour within 8 arcsec that is brighter than G + 3 (`second`: none within 5 arcsec, and none that bright within 10). Stars in 38 sky regions reserved for another project are left out.

## What was planned and what changed
- The plan, the classes and the controls were written before any ZTF curve of a listed star was read. These numbers are a third measurement with new code, after a first analysis, a referee's repeat and a blind one. All programs and all agents are ours.
- The four measurements differ most in how they treat colour. The first divided by a factor from Gaia and ZTF points of the same nights, changed after its first table was seen, and got 0.54 +- 0.07 / 0.12 +- 0.05 / -0.03 +- 0.04. The referee used no factor and mostly red light: 0.49 +- 0.06 on the same stars, 0.40 +- 0.08 on the `repeat` stars. Here green and red are averaged: 0.59, with 0.71 in green and 0.46 in red. The page therefore gives 0.4 to 0.7.
- A plan based on Gaia alone (shuffling the visit days) had expected a share of about 0.24 or higher in the first window. More was found.
- Single small groups scatter more than their errors: the steady stars of the 37 short-period `repeat` stars give 0.54 +- 0.16 in the first window. The same number is -0.01 +- 0.06 for the 255 of `main`.
- Added at the last reading: the stars themselves go on changing. In means over 60 days, 77% of the `main` stars vary more than their steady star in the next two years and 75% later (errors 3%; 50% by chance); in `second` it is 86% and 88%. The extra variance is about that of the wave itself or more (`still_changing.csv`).
- We looked for an explanation of the short periods (a half-year mirror image of slower changes). It fits part of the largest waves near 200 days, and is not used on the page.
