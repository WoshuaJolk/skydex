# Eclipsing white dwarfs in ZTF: data and checks

`python3 verify.py` recomputes the numbers of the entry from these tables (standard library, a few seconds, exit code 1 on any mismatch).

| File | What it holds |
|---|---|
| `sample.csv` | Stars by brightness: chosen, with a ZTF file, searched, covered by the limit; planted eclipses found; the score a star must reach |
| `listed_stars.csv` | All 307 stars on the two lists: position, period, dip length, score, line, status, second-survey result |
| `second_survey_tests.csv` | 135 stars tested at the ZTF period and phase in ATLAS, Gaia DR4 and Pan-STARRS |
| `planted_eclipses.csv` | 3,200 artificial eclipses: period, length, depth, exposures in eclipse, found or not |
| `twenty_known_eclipsers.csv` | 20 known systems kept apart |
| `catalogue_check.csv` | 88 systems of the public ZTF catalogue (doi:10.5281/zenodo.15007293) with periods of 1 to 24 hours |
| `limit_by_kind.csv` | The limit for each depth and length |
| `limit.py` | The limit for any number of counted stars, e.g. `python3 limit.py 146 100` (numpy, scipy) |
| `detector_column_test.csv` | Two listed stars, WDJ183418.10+223432.42 and WDJ080345.75+074422.09: exposures and faint exposures on and off columns 330 to 335 of ZTF detector 16, quadrant 2 |
| `detector_column_nights.csv` | The same two stars on their best-covered nights (MJD 58646 and 58794): column of the star, brightness and image fit of every exposure |
| `wdj1350p0522_near_dip.csv` | ZTF points of WDJ135024.28+052252.36 within 8 minutes of the predicted dip; `fit_chi` near 1 means a good fit of a star's shape |
| `searches.json` | Where earlier reports were looked for, and when |
| `make_figure.py` | Draws the figure (matplotlib, numpy, Pillow) |

## How to read the tables

- Periods are in hours, lengths in minutes, depths in magnitudes in the green filter. `gaia_dr3_id` is also the Gaia EDR3 number.
- Status `unresolved` means that no check has settled the star. It is not a claim of an eclipse.
- `counted_in_limit` is `yes` for 146 stars above the main line, among them the 17 kept-apart ones. The other 65 on the main list are not counted: 36 known systems set aside, 28 of the 20,350 stars whose light curves set the line, and one star of a trial run.
- `dip_min` is the length of the search's best-fitting box, about 2 minutes or longer. The eclipse of WDJ083605.04+225818.10 (1.99 in the tables) lasts 1.4 minutes at half depth, see wdj0836p2258-eclipsing-brown-dwarf-candidate.
- `rule` in the second-survey table: `general` means that the typical image taken in eclipse is at least 1.5 sigma too faint; `short dips`, for dips of at most 3 minutes, that all images in eclipse together are at least 4 sigma too faint. All other conditions are the same for both.
- `atlas_own_photometry` gives the result of the same test on the photometry that ATLAS itself provides (forced-photometry server) instead of our measurements of its public images; `atlas_own_rule` the rule it passes. `no data` for 12 stars: ten, WDJ083605.04+225818.10 among them, were not requested from the server, WDJ135024.28+052252.36 has no result, and one table was damaged. So ATLAS confirms the new system only through our measurements of its images. Of the 42 stars confirmed by ATLAS images (41 eclipsing systems and one smooth variable) 34 have such a result and 32 pass, WDJ135057.39+255554.50 only by the rule for short dips (typical image 1.48 sigma too faint). WDJ212119.46+450951.21 (a known eclipsing system) and WDJ232411.16+653053.05 (a smooth variable) do not: the typical image in the dip is 1.49 and 1.22 sigma too faint, not 1.5, although both are faint at the ZTF phase (chance below 1e-30) and meet all other conditions. Two known systems, WDJ201951.33+200758.90 and WDJ202811.64+350525.08, pass only there. WDJ150722.37+523039.81 also passes at one of 32 other phases (0.57), by the rule for short dips: the only pass in 1,416 such tests at other phases.
- `kept_apart_sample` marks the 17 stars among the 9,388 kept-apart ones, `other_ordinary_sample` the 156 among the other 126,946. `on_list` in the second-survey table says which of the 135 tested stars are on the two lists; the other 57 come from the same light curves but lie below both lines or were removed for bad exposures.
- The limit is the largest share f for which 146 or fewer listed stars would still occur in at least 1.25% of cases, with the recovery in each brightness range at its own lower bound (another 1.25% in all). The remaining 2.5% covers the choice between two lines, so the confidence is 95%.

## Limits

- 139,895 stars were searched. 1,517 fast-moving ones have no calibrated line and 305 were removed for single bad exposures, so 138,073 could enter the lists.
- A planted eclipse lasts at most 15% of the period. Period, length and depth are spread evenly on a logarithmic scale.
- The numbers 126,946 ordinary stars, 156 above the line, 17 of 9,388 kept-apart stars (20 for the second list) and 0 of 918 comparison stars (248 of them tested with dips of at most 3 minutes) are totals of the full search; the light curves behind them are public (ZTF data release 23) and too large to include.
- One of the 9,388 kept-apart stars (Gaia DR3 3114596105649038208) had been looked at before for another search. It crosses neither line.
- The public ZTF catalogue comes from the same telescope: `catalogue_check.csv` tests the method, not the data.
- WDJ135024.28+052252.36 is on neither list: its score is 620, the line for its brightness 1,128.
- The period of a listed star is the one with the highest score, which can be a simple multiple of the true one or a daily alias.
