# Tables and program

`python3 findings/code/ordinary-novae-cloud-weight-vlass/recount.py` fits all 12 ways to count again (plain Python, no packages, about ten seconds).

Weights are in masses of the Sun in the tables and in Earths in the text: one Sun is 333,000 Earths. "100 Earths" stands for 3e-4 of the Sun's mass.

## The tables

- **values.csv:** the 201 usable pictures of 108 ordinary novae, half a year to eight years after the eruption. The program reckons the age from `eruption_day` and `date`. `mjy` and `error_mjy` at 3 GHz, divided by 0.85, because VLASS's quick pictures read up to 15% low. The main fit uses the 93 novae with `no` in `in_table_of_chomiuk_2021`. Distances in kiloparsecs, from Schaefer 2022. How each value was measured, and the names of the pictures: entry `how-often-novae-glow-in-radio-waves-vlass`.
- **before-the-eruption.csv:** the same measurement in 154 pictures from before the eruptions. It shows what an empty place gives. The highest value within 2 arcseconds is mostly above zero.
- **weights-17.csv:** the 17 novae weighed one by one. Columns as in entry `v612-scuti-heavy-cloud-radio-light`.

## The fit

1. For each of 61 weights (1e-8 to 1e-2 of the Sun's mass), six top speeds (350 to 2,000 km/s) and the age of each picture the program works out the light of the cloud. The cloud is the one of the entry on V612 Scuti: round, growing evenly, gas between 0.55 and 1 times the top speed, hydrogen, 15,000 degrees.
2. The chance to measure what was measured, with the real noise. The model may be wrong by 25% for each value.
3. Speeds are summed over a bell curve in the logarithm around 700 km/s, one sigma a factor 1.57. Distances over their own range, or over 12 typical distances of the other novae.
4. The weights follow a bell curve in powers of ten: 71 middles, and widths of 0.2 to 0.6 (a factor 1.6 to 4). In the wider way up to 1.0 (a factor 10).
5. The ranges for the middle, the share above 100 Earths and the comparison include 0.2 in powers of ten (a factor 1.6, one sigma) for the difference between the two ways of weighing.
6. "Heavier" means: the 90% range of the middle of the 17 divided by the middle of the others lies above 1.

**Small differences.** Our first run drew 6,000 random numbers for point 5, this program calculates them. So the last digits differ a little. In two ways the word itself hangs on that: for all 108 novae the range begins at 1.03, for the farther ones at 1.00. The first run gave "no difference shown" for both, and the entry keeps that. The main way begins at 1.06.

## What the program doesn't calculate again

The tests with a known answer, the 17 weights, and what the fitted curve gives back (two sources between 1.5 and 3 years, 0 to 4; the brightest value 4.5 millijansky, 1.4 to 20).

## Data

- VLASS: National Radio Astronomy Observatory (Lacy and others 2020, arXiv 1907.01981), quick pictures from the Canadian Astronomy Data Centre
- K. Mukai's list of Galactic novae (NASA). Distances: Schaefer 2022 (doi 10.1093/mnras/stac2900). Radio novae: Chomiuk and others 2021 (arXiv 2107.06251)
- Computed novae: Yaron and others 2005 (arXiv astro-ph/0503143)

Tables, picture and text: CC BY 4.0. Program: MIT.
