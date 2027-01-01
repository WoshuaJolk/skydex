# Files for "Twelve comets measured again"

`python3 check.py` counts the numbers of the text again from the tables here and from the atlas's own `comet_atlas_catalog.csv`, and says whether each is the one in the text. Plain Python, no network, a few seconds.

| File | What it holds |
|---|---|
| `light.csv` | 15 comets, 378 pictures: day, color, distances, light in the circle with the other days taken away, its error, the light that stood at the same place on other days (`fixed_light_mJy`), why a picture was left out |
| `bands.csv` | What share of a band's top a picture at each color catches: water at 2.7 and carbon dioxide at 4.26 micrometers, gas at 100 kelvin |
| `edge.csv` | 235P and C/2026 A1: the pictures at the edge of the carbon dioxide band |
| `comets.csv` | The ratios, for the chart |

## Method

1. **Places.** Orbits of the Minor Planet Center, integrated by our own program and checked on published positions. The fragments 240P-B and C/2023 R1-B have no orbit there, so 15 of the atlas's 17 comets with water were left.
2. **Pictures.** All SPHEREx pictures between 2.40 and 2.95 and between 4.08 and 4.41 micrometers, within 45 days of the visit that is nearest to the atlas's distance from the Sun, and within 0.2 au of that distance.
3. **Light.** A circle of 2 pixels (12.3 arcseconds), less the middle value of a ring of 5 to 9 pixels. Up to six pictures of the same place on other days in the nearest color were laid on top, and their middle value was taken away. A star leaves 6 in 100 of its light behind this way, which goes into the error.
4. **Fit.** Sunlight on dust as a straight line in color, plus the band. The dust may differ by 10 in 100 from picture to picture.
5. **Molecules.** One photon for each molecule that sunlight lifts: 3.2e-4 a second for water and 2.6e-3 for carbon dioxide, 1 au from the Sun. Straight flight at 0.8 km/s over the root of the distance, life 83,000 and 500,000 seconds at 1 au. [Ootsubo and colleagues](https://arxiv.org/abs/1006.2640) used 3.6e-4 and 2.9e-3 for the satellite AKARI. What counts for the ratio is the quotient: 8.1 in both.

A comet got a water amount with at least one clean picture between 2.60 and 2.76 micrometers and three beside. It got a carbon dioxide amount with at least one picture that catches 20 in 100 of the top or more, and three that catch less than 8.

## Order of the steps

- Written before any picture was loaded: the 15 comets, the words for the water (5 errors, 3 errors), the two tests with known answers, the comparison of the two kinds by a rank test, both over all distances and inside 2.4 au.
- The rule of 20 in 100 was written before any light near 4.26 micrometers was measured, but **after** we had seen from the colors alone that three of the atlas's four lowest ratios belong to the three comets without a picture in the middle of the band (C/2026 A1, 235P and, less far off, C/2025 R1). It leaves C/2026 A1 out. 235P's picture would have passed it. It fell out because of one faulty pixel in the circle.
- The comparison with limits was planned. Mixing our ratios with three of the atlas's (5 against 6) wasn't, nor the count between 1.9 and 2.4 au, nor the one against distance.
- The pictures at the edge were looked at last, outside the rules.
- The order rests on our own notes. We can't prove it.

## The comparison of the two kinds, every way we counted

Exact rank test, both sides. "Chance" is how often a random split gives a difference at least as large.

| | Jupiter family | Long period and new | Chance |
|---|--:|--:|--:|
| The atlas's ratios | 4 | 6 | 0.26 |
| The atlas's ratios and limits | 9 | 13 | 0.18 |
| Only our ratios | 4 | 4 | 0.11 |
| Ours and the atlas's, edge cases as in the atlas | 6 | 7 | 0.18 |
| The same without the edge cases | 5 | 6 | 0.08 |
| Ours and the atlas's with limits, edge cases as in the atlas | 9 | 14 | 0.28 |
| The same without the edge cases | 8 | 13 | 0.21 |
| Without the edge cases, inside 2.4 au | 5 | 4 | 0.19 |
| With them, inside 2.4 au | 6 | 5 | 0.43 |
| Without the edge cases, 1.9 to 2.4 au, where both kinds were seen | 3 | 4 | 0.63 |

Over the 11 comets without the edge cases the ratio follows the distance from the Sun at least as well as the kind (rank correlation 0.64, chance 0.04).

One comet shows how much distance or time can do. C/2026 A2 has 0.062 near 2 au here. The record named in the text has a band ratio of 2.24 for it at 2.9 to 3.6 au. By that record's own conversion for 3I/ATLAS (21.7 in light is 3.5 in molecules) this is about 0.4. Two programs, so only roughly comparable.

## The edge of the band

- 235P at 4.301 micrometers: 7.66 mJy in the circle, between 7.56 and 7.87 however the faulty pixel is filled. The dust below it is 3.7 to 4.3 mJy, depending on which pictures it is taken from. So 3.4 to 4.0 mJy are left.
- Pictures near 4.30 caught 0.06 (C/2024 J3), 0.16 (486P), 0.26 (C/2025 R2) and 0.35 (220P) of the light in the middle. 499P gave 0.53 ± 0.23, too poor to use. By theory it should be 0.18 to 0.33. Colder gas has a narrower band.
- Near 4.32: 0.04 (3I/ATLAS) and 0.23 (220P). 499P gave -0.06 ± 0.20.
- 220P's light changes from picture to picture by more than its errors, so its shares are soft.

## Tests

- **Stars.** 769 fixed stars of 0.3 to 10 mJy in the same pictures. Gone means less than 3 errors or less than 5 in 100 of the star left: 697, or 90.6 in 100. Asked were 90.
- **3I/ATLAS,** December 2025. Asked was a ratio between 0.16 and 0.33. The program first gave 0.29, because the fit had stopped after five rounds. Run to the end it gives 0.26. No other ratio changes.
- **Empty places,** 30 and 42 pixels beside each comet, the same fits: 52 for water, 39 for carbon dioxide. Beyond 3 errors 1 and 2, beyond 4 none.

## Second count

A second agent measured the light in the saved pictures again with its own program: the same within a quarter of an error everywhere, and 697 of 768 stars gone. With its own fit and another shape of the water band the ratios come out at 0.0074 (220P), 0.033 (499P), 0.046 (P/2018 VN2), 0.25 (486P), 0.061 (C/2025 R1), 0.063 (C/2026 A2), 0.50 (C/2025 R2), 0.68 (C/2024 J3) and 0.27 (3I/ATLAS). Gas at 60 or 150 kelvin or a bent line for the dust moves them by up to a third. Only C/2024 J3 almost doubles with the bent line: its water is a faint bump on bright dust. C/2026 A2 gives 0.085 from the visit without a star and 0.051 from the other.

## Against the atlas

- Water, ours over the atlas's: 0.9 to 1.2 for C/2024 J3, 3I/ATLAS, 499P, 220P, 235P, 486P, C/2025 R2 and C/2026 A1, 0.8 for P/2018 VN2, 1.5 for C/2025 R1, 0.5 for C/2026 A2, 3.2 for C/2025 L1. The atlas uses a circle of 24 arcseconds, we one of 12.3. We don't know why C/2025 L1 differs.
- The atlas lists C/2026 A1 as dynamically new or hyperbolic. It is a [Kreutz sungrazer](https://arxiv.org/abs/2602.17626), probably a piece of a comet seen in the year 363.

## Earlier work

- [Varun Mathur's spectra](https://skydex.org/spherex-spectra-761-solar-system-bodies): 220P as a candidate for carbon dioxide, no amounts.
- [The record in the archive ag8/sci-archive](https://github.com/ag8/sci-archive/tree/main/sci/publications/92/92c228e186bac92ac9f96a893b2d8627714a3a206da24a69c97d7646b871024e) (13 December 2026, no author named): SPHEREx band ratios of 38 comets over their whole time in view. In molecules it has 1.1 for C/2025 R2 and 0.1 for C/2024 J3, a ratio for C/2026 A2, and no carbon dioxide beyond 1 error at 220P and 235P.
- [Harrington Pinto and colleagues](https://arxiv.org/abs/2209.09985): 25 comets from many telescopes, middle ratio 0.12.
- On arXiv we found no SPHEREx paper on several comets (1 January 2027).

## What can't be counted again from here

The places of the comets, the light itself, the star test and the empty places need the pictures: NASA's public archive IRSA, SPHEREx Level-2 images, by day and color in `light.csv`.

## Data and thanks

The comparison rests on Brian Jordan's public table. This work uses data of SPHEREx, a NASA mission run by JPL and Caltech, from the NASA/IPAC Infrared Science Archive ([QR3](https://doi.org/10.26131/IRSA662), [DR1](https://doi.org/10.26131/IRSA678)), and orbits of the Minor Planet Center.

AI agents of one model made and checked this. No astronomer has checked it.
