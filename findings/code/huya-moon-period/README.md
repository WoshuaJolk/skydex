# Huya's moon: files

`uv run --with numpy,scipy python check_orbit.py` computes the quoted numbers from the tables here in a few minutes. One part at a time: `places`, `others`, `keck`, `gaia`, `orbit`, `star`. `precess` (several minutes) tests an old-period orbit whose plane and long axis turn at a steady rate, from random starts.

Not in the script (we ran these separately):

- Two wider searches for chance in Gaia: 2 of 200 shuffled sets did as well as the real one from 0.4 to 300 days, 5 of 300 from 3 to 300 days. A second program found 3 of 300 from 2.6 to 5.5 days and 6 of 300 from 0.8 to 60 days.
- The eight published places with the period held at the printed value, round and oval orbits, 200 to 400 random starts each: chi-squared 2,116 at 3.46290 days and 2,170 at 3.46293 for ovals up to e = 0.6; 1,658 and 1,637 for extreme ovals (e = 0.82). At 3.46188 days the same search gives 36.
- A second program, written without this one, that rebuilt all tables from the raw Gaia rows and the published lists. It gave the same periods, distances and chi-squared values.

Turning orbits (precession): `uv run --with numpy,scipy python turning_orbit.py` works out again, in seconds, the best ones we found (`turning_orbits.csv`). With more words it searches anew; the first lines of the script say how. Best totals of chi-squared:

| Turning | Data | Old period | New period |
|---|---|---|---|
| (a) as a flattened Huya would cause it | 8 published places + Gaia | 115 | 74 |
| (a) | the same + 4 Keck nights | 295 | 103 |
| (b) any direction | 8 published places + Gaia | 99 | 66 |
| (b) | the same + 4 Keck nights | 179 | 95 |

(a) Node backwards by up to 400 degrees a year, long axis forwards by up to 720, tilt up to 30 degrees. Rommel et al. expect a full turn in about 5 years or less; in their own trial fit the long axis turned once in 1 to 1.5 years and the plane once in 2 to 3. One old-period orbit gives 2 for the places and 115 for Gaia. (b) Up to four turns a year either way, tilt up to 80 degrees. The 179 needs a tilt of 55 degrees and 3.4 turns a year, and Gaia stays at 128, against 132 without a moon. Best of 5,000 to 19,000 tries each. In (a) two programs with different starts gave the same totals; in (b) other starts gave 193 instead of 179 and 104 instead of 99, so these are not guaranteed minima.

Files:

- `moon_places.csv`: places of the moon relative to Huya (mas east and north) with errors, the time the light left (TDB), mas per km, and the east and north directions on the sky. The first eight rows are Table 5 of Rommel et al. (2025). The last four are ours: the mean of fits 1 and 2 in `keck_fits.csv`, with an error of 10 mas each way. For 2021-08-27 the error is the spread of the six frames, 24 mas east and 12 north; all three fits show it. The images of that night are 96 to 124 mas wide, no wider than in 2013 and 2014, so blur alone does not explain it.
- `keck_fits.csv`: the four Keck nights measured three times. Fit 1 gives each frame its own smooth image shape and adds a fainter copy of it. Fits 2 and 3 only assume that a single body looks the same when turned by 180 degrees; fit 2 works on the images, fit 3 on the phases of their Fourier transform. All searched all around Huya without using an orbit. In two of the nine frames of 2013-03-21 fit 1 put the source on the opposite, north side (fit 2: one frame); the table gives medians. Fit 3 gave the two Keck nights of the published table (2021-06-28 and 29) within 6 mas of the published places. One column: fit 2 again, with the lopsided pattern of single stars of the same night taken out. That pattern alone looks like a second source 53 to 72 mas away, with 0.13 to 0.39 of the light, much like the moon. Turned with the telescope, it lies about 120 degrees from the moon on 2013-03-21 and 25 degrees on 2014-05-08, but in the same direction on 2020-02-05, so that night is the weakest of the three. A fifth night, 2024-08-15, was too faint to use.
- `gaia_huya.csv`: Gaia DR4 `sso_observation`, averaged over each of the 49 passes: residual along the scan against Gaia's own orbit of Huya, its error, the scan direction, mas per km, and the effect of six changes of Huya's orbit round the Sun (`p1` to `p6`, any scale). The script adds 1.5 mas of noise to each pass, and also gives the result without it.
- `stations_2019.csv`: the star passage of 2019-03-18. For the 16 stations that saw nothing (Santos-Sanz et al. 2022, Tables A.1 and A.2): the star's place relative to Huya's centre (km east and north) at the moment nearest to Huya, and its speed. We placed Huya's centre by fitting 13 of their timed chords; the outline came out at 218 by 193 km (they have 218 by 194). The paper says that no light curve shows the moon. It does not give the noise or the recording times of most of these 16.
- `sun_to_huya.csv`: direction from the Sun, for the year in which the orbit is seen edge-on. Two-body motion.
- `make_figure.py`: the figure.

Density: the outline of Huya was seen on 2019-03-18, so the flattening is worked out with the tilt of that day (45 degrees), assuming that Huya spins in the plane of the moon's orbit. With the tilt of June 2023, which Rommel et al. used, the new orbit gives 0.83 instead of 0.88 g/cm3.

The Keck images are not attached. They are public in the Keck Observatory Archive: object Huya, instrument NIRC2, the four nights. The archive's own tool PyKOA fetches them.
