# Tables and program

`python3 findings/code/remnant-candidates-radio-color-lofar-meerkat/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

**Slope** is the radio spectral index between 144 MHz (LOFAR) and 1,284 MHz (MeerKAT). It comes from the ratio of the two lights: slope = -ln(ratio) / 2.188. A slope of -0.2 is a ratio of 1.55. Places are J2000.

## candidates.csv: all 121 candidates

| Column | Meaning |
|---|---|
| `name`, `lists` | Name, and every list that has it. G42.62+0.14 stands twice, because two lists give two sizes and places |
| `group` | `new`: found with MeerKAT, Anderson and others 2025. `older, in Anderson 2025`: older ones that this paper still calls candidates. `older, other lists`. These 91 are the count. Four of them belong outside, because others had already published a clear slope: G38.62-0.24, G35.3-0.0, G043.502+0.667 and G039.516+00.501. `apart: found with LOFAR` (14) and `apart: slope published before` (16) stand outside it |
| `class_in_anderson_2025` | Their class, I (surest) to III, for the new ones |
| `l_deg`, `b_deg`, `ra_deg`, `dec_deg`, `diameter_arcmin` | Place in the Milky Way and on the sky, size, as published |
| `height_over_ground`, `height_needed`, `stands_out` | How far MeerKAT's light rises above the unevenness of the ground, and what 2 of 3 empty circles of the same size don't reach |
| `slope_first_fit`, `slope_second_fit` | Slope from fitting LOFAR's picture to MeerKAT's and the other way round. Each errs to its own side |
| `ratio_lowest`, `ratio_highest` | Limits of the ratio with all errors (2 errors). Zero or less: no limit toward flat. Empty: none toward steep |
| `verdict` | `steep`: stands out, and even the lowest ratio is above 1.55. `flat`: stands out, and even the highest is below. `can't tell`. `no data` |
| `nameless_verdict`, `nameless_slope` | The second measurement, for the 72 that stand out |
| `published_slope`, `published_error`, `published_by` | Slopes of other teams that we compared with |
| `gas_cloud_beside` | The nearest listed gas cloud of the WISE catalog, if the middle of one lies inside the circle of the other |
| `remark` | What else is known |

`can't tell` also stands where the slope limits would allow a verdict but the candidate doesn't stand out, for example at G39.04+0.75 (`G039.038+00.748`).

## The other tables

- **tests.csv:** the 10 known remnants and 71 known gas clouds that were measured before the candidates. Six small clouds had too little clean sky.
- **dimmed-test.csv:** known objects made as faint and as large as the candidates and laid over empty circles, between longitude 30 and 40 degrees. These are the numbers of the test.
- **rates.csv:** verdicts on all dimmed objects and empty circles that stand out, by part of the sky (longitude 40 to 61, 30 to 40), size and height over the ground. From these the program works out what the rule would say if all 72 were one kind of thing.
- **nameless.csv:** the 152 numbered circles of the second measurement, with what each really was. Where it says `nothing there`, the numbers are formal only.

## How it was measured

1. **Pictures.** MeerKAT's public mosaics and LOFAR's third release. LOFAR's scale is too low by 5 to 45 in 100 here. It was corrected with the survey TGSS at nearly the same frequency.
2. **Hidden:** points, small double galaxies, listed gas clouds and known remnants. Then both pictures were blurred to 60 arcseconds.
3. **Fit:** inside 1.5 radii one ratio of the two pictures plus a tilted background, once in each direction. The error comes from leaving out one of 16 parts at a time, plus the error of the scale (at least 7 in 100).
4. **Wide ones:** for circles wider than 10 arcminutes, light wider than 12 arcminutes was first taken out of both pictures, because MeerKAT sees it only in part.
5. **Order.** The rule was worked out between longitude 40 and 61 degrees, without measuring a candidate there (except 13 with published slopes). It was fixed on 29 December 2026 at 16:41 UTC. The test between 30 and 40 degrees ran at 16:47, the candidates at 16:48. The comparison with published slopes, the shifted slopes and the neighbors were worked out later.

**The second measurement** ran after the answer was known, by rules written down before it. The pictures carried no names or places. "Agrees" means: the share of steep ones among the candidates is at most a quarter of that among the dimmed remnants.

## What the program doesn't calculate again

- The slopes and their limits. They need the pictures.
- The verdicts on single dimmed objects. Only their numbers are here.
- Which gas cloud lies beside a candidate. That comes from the WISE catalog (Anderson and others 2014).

## Data

- MeerKAT: SARAO MeerKAT Galactic Plane Survey (Goedhart and others 2024, arXiv 2312.07275, data doi 10.48479/3wfd-e270), CC BY-NC 4.0. No picture of it is copied here.
- LOFAR: LoTSS-DR3 (Shimwell and others 2026, arXiv 2602.15949). TGSS ADR1 (Intema and others 2017).
- Candidates: Anderson and others 2025 (arXiv 2409.16607), Green 2024, Tsalapatas and others 2024 (arXiv 2408.14605), Arias and others 2026 (arXiv 2609.07119). Slopes of others: Driessen and others 2018 (arXiv 1706.08826), Hurley-Walker and others 2019 (arXiv 1911.08126), Dokara and others 2023 (arXiv 2211.13811) and 2026 (arXiv 2610.28073).

Tables, chart and text: CC BY 4.0. Program: MIT.
