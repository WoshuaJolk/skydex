# Files for the follow-up on the clock of ZTF20aawxqzw

`python3 check.py` counts the numbers of the text again (plain Python, no network). It reads the tables here and the page's own `lightcurve.csv`.

| File | What it holds |
|---|---|
| `atlas_nights.csv` | One value a night for the star and 26 stars beside it. `flux` 1 = as bright as expected from Gaia, with a fixed factor for each star that drops out in every ratio |
| `atlas_pictures.csv` | The 707 pictures by name, start of exposure and the star's light in each, on the same scale. Empty: not measurable there (12 pictures) |
| `timing.csv` | For every dimming the days between which the light fell below half and came back, as dates and as days from the page's clock. Drawn in the chart where both sides are known |

## How the light was measured

- **Pictures:** orange (o) pictures of ATLAS's two telescopes on Hawaii, 15 March 2025 to 12 November 2026, with a listed limit of 18.3 or fainter. Each is a cutout of 0.1 degrees from the public archive of the University of Maryland. A list of all pictures of the place: `https://catch-api.astro.umd.edu/fixed` with ra, dec and the sources atlas_haleakela and atlas_mauna_loa.
- **Light:** all Gaia stars of the field are drawn at their places with one star shape per picture. Then the star alone is taken out of the drawing and measured. The nearest star in Gaia's list is 12 arcseconds away, about six of ATLAS's pixels, and it stays in the drawing. So neighbors can't have kept the light up: on days known to be dark the same method gives 0.14.
- **The programs aren't attached.** They need the pictures and a list of Gaia's stars that aren't here.
- **Normal light:** the mean of 7 July to 17 August 2025. The page's table then stands at 0.92 of its own normal light. With ATLAS times 0.92 no beginning or end moves by more than two days. In June to early August 2026 the star reached 1.15 ± 0.05, the stars beside it 0.99. Against that level the last nights stand at 0.72 ± 0.05.

## Tests and marks, set before the star's values were opened

| Test | Mark | Result |
|---|---|---|
| Steady stars beside it, scatter in steps of ten days | at most 20% | 9.5% |
| Invented dimmings to a tenth, found | 8 in 10 | 22 of 26 |
| The star on known dark days of spring 2025 | below 0.25 | 0.14 ± 0.06 |
| Within 20 days of both expected dates in 2026: above one half by 3 errors | | passed: 0.95 ± 0.06 and 0.82 ± 0.06 |
| "Dimmed at another time": two dark steps of ten days side by side, or both halves of one step dark | | **missed twice.** Spring 2026: one dark step, all three nights in one half. Autumn 2026: 0.37 to 0.58, not below one half by 3 errors in any step |

## After the look

- **Beginnings and ends:** the last night at 0.6 or more, the first and last night below 0.5, the next night at 0.6 or more. ATLAS counts from September 2025 on, with errors up to 0.2 and at least one error away from 0.5.
- **The beginnings on a straight line.** From November 2021 to spring 2025: one every 175.7 ± 0.8 days. Drawn on, that gives day -61 ± 7 of the page's clock for November 2025 and -74 ± 8 for November 2026. Seen: -67 to -63 and -91 to -67. But this start was chosen with the whole table in view, so it isn't a real forecast.
- **All ten up to spring 2025:** one every 179.6 ± 1.6 days, which gives -45 ± 18 and -51 ± 20. Both dimmings began earlier than that, by 1.1 and 1.4 errors.
- **The next one:** any first dimming from May 2021 to November 2023 leads to 13 to 17 February 2027. With November 2020 it is 1 March ± 18 days.
- **Soft spots:** on 5 September 2025 the page's table has 0.4999, so just below half. From 1 to 9 September it stays between 0.50 and 0.61. If that night isn't counted, the beginning lies between 7 and 30 September 2025. In August 2026 the last night that counts as bright is the 7th. A less exact one on the 27th (0.84 ± 0.20) was bright, too.
- **November 2025:** ATLAS has no pictures between 11 September and 9 November. From then to 2 January 2026 the star stood at 0.78 ± 0.06, neither dark nor fully back.

## Gaps and other tries

- The archive couldn't deliver 12 pictures of 10 and 11 September 2025 and four nights from 9 to 16 June 2026. Between 3 January and 30 March 2026 there is one usable night, 8 March: 0.50 ± 0.18.
- **SPHEREx, opened first:** gone in May 2025 (0.21 ± 0.09). November 2025, May 2026 and November 2026 can't be told (0.51 ± 0.18, 0.79 ± 0.27, 0.61 ± 0.21). One of its detectors failed a test and was left out. One test was run again because its first form wasn't what the plan said.
- **NEOWISE** failed its tests on invented stars twice and was dropped. The star was never looked at there.
- **SIMBAD:** one question to its copy in South Africa on 31 December 2026, circle of 30 arcseconds: nothing. The control star R CrB came back.
- We found no earlier word on the drift: neither on the page, nor in copies of other public archives of AI-made findings, nor in three web searches.

## Sources

- ATLAS: University of Hawaii, with the pictures from the Planetary Data System's Small Bodies Node at the University of Maryland
- ZTF: through the page's `lightcurve.csv`
- Gaia DR3 (ESA), SPHEREx (NASA/IRSA)
- KH 15D: Lamitina, Hillenbrand and Poon 2025, arXiv:2506.04914 (read: the abstract)
