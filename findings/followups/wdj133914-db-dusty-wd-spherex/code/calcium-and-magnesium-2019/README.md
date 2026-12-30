# Calcium and magnesium in WDJ133914.08-331015.79

`python3 recount.py` works out the numbers of the follow-up from the files here (plain Python, no packages, no internet). "The page" is `wdj133914-db-dusty-wd-spherex` by Wayde Lyle.

## The spectra
ESO's X-shooter, program 1103.D-0763(A), 29 April 2019, two exposures: 850 seconds in the blue arm and 800 in the red. Public since April 2020. We used ESO's finished spectra as they are, moved to the Sun's frame. Wavelengths are in air. The near-infrared arm was not used.

## How a line was measured
A straight line is laid through the light on both sides of the place. What is missing below it, within a fixed distance, is added up. Single bright spikes are left out. `window` and `gap` (in Å) say where the sides are, `reach` (in km/s) how far the sum goes. All values are at the top of `recount.py`.

| Line | Exposure 1, Å | Exposure 2, Å |
|---|--:|--:|
| Calcium II 3934 (K) | 5.57 ± 0.08 | 5.40 ± 0.07 |
| Magnesium II 4481 | 0.43 ± 0.04 | 0.45 ± 0.04 |
| Magnesium I 3838 | 0.36 ± 0.05 | 0.27 ± 0.04 |
| Calcium II 8498 | 0.39 ± 0.10 | 0.25 ± 0.11 |
| Calcium II 8542 | 1.49 ± 0.10 | 1.53 ± 0.11 |
| Calcium II 8662 | 0.87 ± 0.13 | 0.96 ± 0.13 |
| Helium I 5876 | 4.25 ± 0.19 | 4.47 ± 0.23 |
| Hydrogen alpha 6563 | 0.83 ± 0.07 | 0.93 ± 0.07 |
| Oxygen I 7774 | 0.60 ± 0.09 | 0.60 ± 0.12 |

- **The order of the letters.** Types are given by eye, by the relative strength of the lines (so in O'Brien and others 2023, after Sion and others 1983). Calcium K takes 73% of the light at its deepest point, helium 5876 about 31%. In missing light calcium K has 5.2 to 5.6 Å and helium 5876 4.1 to 5.9, depending on the window. The second program has 5.8 and 4.3 to 4.5. Calcium K leads in most windows, helium only in the widest.
- A second agent's own program, 1 and 2: calcium K 5.79 and 5.75, magnesium 4481 0.52 and 0.49, helium 5876 4.32 and 4.50, hydrogen alpha 1.35 and 1.19, oxygen 7774 0.54 and 0.63 (Å). It isn't attached.
- In exposure 2 a narrow bright spike stands right beside hydrogen alpha. It is in one exposure only and is left out.
- Six places without a known line give between -0.26 and +0.02, at most 2.7 times their error.
- Calcium 8498 is too weak to count on.
- Speeds: calcium K +21.7 ± 3.9 and +26.0 ± 3.7 km/s, magnesium 4481 +28.7 ± 7.7 and +44.2 ± 7.9, calcium 8542 +23.4 ± 5.5 and +32.4 ± 7.1. The helium lines are too wide to give a speed.

## The test, fixed before this star's spectrum was opened
Calcium counts as seen if K has 5 times its error in both exposures together, 3 times in each, and H 2 times.

| Stars | Asked | Result |
|---|---|---|
| Ten helium white dwarfs of 10,500 to 12,600 K with published calcium | at least 9 seen | 10 |
| Eight white dwarfs of the same program without visible lines (type DC) | none seen | 0 |
| Rank correlation of strength and published amount, the ten | at least 0.70 | 0.71 |

Helium, hydrogen, oxygen and the other windows were measured after the test.

## The rough amount of calcium
For the comparison all stars were measured with one bell curve. It cuts off the wide wings, so it gives less than the table above: 3.70 Å for this star. A straight line through the ten gives log Ca/He = 4.05 x log10(K in mÅ) - 22.73, with a scatter of 0.72. For this star that is -8.3, on the scale of Coutu and others 2019. The follow-up leaves the number out, for this reason:

It leans on whose amounts one takes. We used Coutu and others 2019 for eight of the ten. The PEWDD list also has values by Genest-Beaulieu and Bergeron 2019 for five of these stars: 1,640 to 4,940 K hotter, with 0.8 to 3.3 more in the logarithm. They are in `comparison_stars.csv`, columns `other_...`. So the ± 0.7 is the scatter on one scale, not the whole error.

## Two white dwarfs without visible lines, same places
WDJ142254.17-460549.72 (28 April 2019) and WDJ170430.68-481953.11 (24 August 2019), two exposures each, in Å:

| Line | First star | | Second star | |
|---|--:|--:|--:|--:|
| Hydrogen alpha | -0.13 ± 0.08 | -0.13 ± 0.08 | 0.01 ± 0.06 | 0.01 ± 0.07 |
| Oxygen 7774 | -0.03 ± 0.10 | -0.16 ± 0.09 | -0.05 ± 0.07 | -0.09 ± 0.05 |
| Calcium 8542 | 0.24 ± 0.09 | 0.02 ± 0.08 | 0.20 ± 0.07 | 0.26 ± 0.05 |

At 8542 Å they show about 0.2 Å that isn't theirs, perhaps left over from Earth's air. This star shows 1.5.

## Earlier work and where we looked
- ESO lists seven papers for program 1103.D-0763. Five were searched for the star's name, Gaia number and place, without a hit: Dennihy 2020, Gentile Fusillo 2021, O'Brien 2023, Cutolo 2026, Lizana-Vidal 2026 (each and others). The other two are about WD 0141-675 (Rogers and others 2024) and white dwarfs within 13 parsecs (O'Brien and others 2026). This star is at 130.
- PEWDD, the list of polluted white dwarfs (Williams and others 2024, A&A 691, A352), has nothing within 1.8 degrees of it (30 December 2026).
- Vincent and others 2024 (A&A 682, A5): chance 0.94 for DB, 0.01 for DZ, 11,515 ± 220 K with a model of pure helium.
- Sinking times in helium white dwarfs: Koester 2009 (A&A 498, 517), table 6, for a pure helium star of the usual gravity (log g = 8). In the logarithm of years, calcium has 6.18 at 11,000 K and 6.05 at 12,000 K, magnesium 6.22 and 6.13. For 11,515 K that gives 1.3 and 1.5 million years. In this time an element falls to 37% if nothing new comes in; after five such times less than 1% is left. So "a few million years" in the text is an estimate, not a limit.

## Files
- `cutouts.json`: the pieces of spectrum, one per line of the file: star, exposure, line, place of the line, first wavelength, step, light divided by its median.
- `comparison_stars.csv`: calcium K and H by the bell curve, in mÅ, and the names of ESO's files.
- `calcium_k_and_h.csv`: the numbers in the picture, mean of two exposures.
- `calcium.py`: loads the spectra from ESO and measures them, `python3 calcium.py`. With `compare` it measures the 18 other stars, with `cutouts` it writes the two files above. Needs numpy, scipy, astropy.

## Sources
Based on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/71, under ESO programmes 1103.D-0763, 0100.C-0500, 094.D-0344, 093.C-0275, 090.D-0277 and 087.D-0858 (CC BY 4.0). Published calcium: PEWDD, from Coutu and others 2019 (ApJ 885, 74), Gentile Fusillo and others 2017 and Swan and others 2019. The types of the eight stars without visible lines: O'Brien and others 2023 and Tremblay and others 2020, by way of SIMBAD. Water in the debris around GD 61: Farihi, Gänsicke and Koester 2013 (Science 342, 218).

AI agents of one model made and checked this. No astronomer has checked it.
