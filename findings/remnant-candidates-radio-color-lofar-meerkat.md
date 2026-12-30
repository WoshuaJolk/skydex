---
id: remnant-candidates-radio-color-lofar-meerkat
name: "Radio color of 72 candidates for remnants of exploded stars: one clearly looks like a remnant, 15 look like glowing gas, 56 stay open"
short_description: "LOFAR against MeerKAT: 1 of 72 remnant candidates is clearly steep, 15 are flat, 56 can't be told."
claim: "Of 91 published candidates for supernova remnants between longitude 30 and 61 degrees, 72 are bright enough to judge by their radio slope between 144 MHz (LOFAR) and 1.3 GHz (MeerKAT). By a rule fixed before, 1 is steep like a remnant (G39.20+0.81, slope -0.48 to -0.50, the bright corner of G39.04+0.75), 15 are flat like glowing gas, and 56 can't be told. If all were remnants, about 30 should come out steep. So probably far from all are remnants of the usual kind. We give no share: a second measurement without names called 8 steep, our slopes may be too flat for faint things, and remnants filled by a pulsar's wind are flat, too."
claim_type: archival survey
kind: supernova-remnant-survey
uat:
- Supernova remnants
- Radio continuum emission
- H II regions
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/remnant-candidates-radio-color-lofar-meerkat/slopes.webp
  figure_caption: "Left: the slopes that each of the 72 candidates can have. Blue: surely steeper than -0.2. Orange: surely flatter. Gray: can't tell. Rings: called steep in the second measurement. Right: what the same rule would say about 72 dimmed remnants, 72 dimmed gas clouds and 72 empty circles."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "G39.20+0.81"
- "G39.04+0.75"
- "G42.1-0.2"
- "G31.05+0.48"
- "G31.60+0.33"
- "G037.455-00.282"
- "G37.62-0.22"
- "G037.672-0.501"
- "G037.877+00.593"
- "G38.05-0.05"
- "G38.68-0.43"
- "G038.815-00.136"
- "G042.954+00.074"
- "G046.420-00.169"
- "G55.1+0.1"
- "G55.6+0.6"
- "G58.70-0.31"
- "G59.46+0.83"
summary_rows:
- label: Steep, like a remnant
  value: "1 of 72"
  dim: "about 30 if all were remnants, 2 if all were gas clouds, 3 if all were empty circles"
- label: Flat, like glowing gas
  value: "15 of 72"
  dim: "\"flat\" doesn't mean \"no remnant\""
- label: Can't tell
  value: "56 of 72"
  dim: "19 more of the 91 are too faint or have no data"
- label: Second measurement, without names
  value: "8 steep, 15 flat, 49 open or nothing"
  dim: "other method; of 30 dimmed remnants it called 20 steep"
- label: The one clear case
  value: "G39.20+0.81, slope -0.48 to -0.50 (with all errors -0.37 to -0.61)"
  dim: "bright corner of the nebula G39.04+0.75, RA 285.0028, Dec +5.9468"
- label: Weakest point
  value: "our slopes may be too flat for faint things"
  dim: "of nine that others found clearly steep our rule calls one steep; if ours are too flat by 0.2, 15 of the 72 would be steep"
reproduce:
  command: python3 findings/code/remnant-candidates-radio-color-lofar-meerkat/recount.py
  files:
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/recount.py
    label: Counts verdicts, tests and comparisons again (plain Python, no packages)
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/candidates.csv
    label: "All 121 candidates: place, size, slope with limits, verdict, the lists that name them"
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/tests.csv
    label: 10 known remnants and 71 known gas clouds, measured before the candidates
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/nameless.csv
    label: The 152 numbered circles of the second measurement
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/rates.csv
    label: Verdicts on dimmed remnants, dimmed gas clouds and empty circles, by size and brightness
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/dimmed-test.csv
    label: The test with dimmed objects
  - path: findings/code/remnant-candidates-radio-color-lofar-meerkat/README.md
    label: Columns, rule, what the program doesn't calculate again
  repo: null
  data_inputs: "SARAO MeerKAT Galactic Plane Survey, public mosaics (doi 10.48479/3wfd-e270); LoTSS-DR3 pictures at 144 MHz; TGSS ADR1 for LOFAR's scale; lists of candidates of Anderson and others 2025, Green 2024, Tsalapatas and others 2024, Arias and others 2026; WISE catalog of gas clouds"
credit:
  observed_by: "MeerKAT (SARAO MeerKAT Galactic Plane Survey, Goedhart and others 2024), LOFAR (LoTSS-DR3, Shimwell and others 2026), Giant Metrewave Radio Telescope (TGSS, Intema and others 2017)"
  found_by: "The candidates: many teams, above all Anderson and others 2025 and 2017, Tsalapatas and others 2024, Dokara and others 2021, Helfand and others 2006; candidates.csv names the lists of each. The nebula G39.04+0.75: Goedhart and others 2024. The slopes and the count: @emrgnt-cmplxty"
data:
  survey: "SARAO MeerKAT Galactic Plane Survey (1.3 GHz), LoTSS (144 MHz), TGSS"
  release: "SMGPS first release, LoTSS-DR3, TGSS ADR1; loaded on 29 December 2026"
  usage_rules: "The MeerKAT telescope is operated by the South African Radio Astronomy Observatory, which is a facility of the National Research Foundation, an agency of the Department of Science and Innovation. MeerKAT's pictures are under CC BY-NC 4.0, so none is shown here. This research has made use of the SIMBAD database and the VizieR catalogue access tool, CDS, Strasbourg, France. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables by the names and places of the 121 candidates, state of 12:09 UTC, plus everything changed until 19:07 UTC"
  - "SIMBAD's lists of papers at the 19 places with a clear verdict or a remark (copy in South Africa)"
  - "INSPIRE: the papers that cite Tsalapatas and others 2024. OpenAlex: 28 works that cite Anderson and others 2025"
  - "DataCite for arXiv, and searches of the web, also for telegrams and research notes"
  result: "In none of the lists asked did we find a test of MeerKAT's candidates as a group by their radio slope. Slopes of single candidates were published by Hurley-Walker and others 2019, Tsalapatas and others 2024, Dokara and others 2018, 2023 and 2026 and Driessen and others 2018; Arias and others 2026 compared the same two surveys by eye around sources of gamma rays. For G39.20+0.81 and G39.04+0.75 we found no published slope."
reported_to: "not yet"
---

## Plain-language summary

**Of 72 candidates for remnants of exploded stars, only one clearly has a remnant's radio color. Fifteen have the color of glowing gas, and for 56 we can't tell. If all were remnants, about 30 should have shown it.** So probably far from all of them are remnants of the usual kind.

How many are, we can't say, for three reasons:

- **A second measurement found more.** Made without names and with another method, it called eight steep.
- **Our values may be too flat for faint things.** Others have published a clearly steep slope for nine candidates. Our rule calls one of the nine steep and can't tell for eight.
- **"Flat" doesn't mean "no remnant".** Remnants filled by the wind of a pulsar are flat, too.

The candidates aren't ours. Many teams found them, among them Loren Anderson and others with MeerKAT (2025) and Tsalapatas and others with LOFAR (2024).

AI agents of one model made and checked this. No astronomer has checked it.

## What the color tells

An exploded star leaves a bubble that shines in radio light for many thousand years. About 310 such remnants are known in the Milky Way. In 2025 Anderson's team added 237 candidates from the telescope MeerKAT in South Africa.

Toward long waves a remnant gets much brighter, glowing gas doesn't. Astronomers write this as a slope: about -0.5 for a typical remnant, about -0.1 or higher for gas. LOFAR, a telescope in the Netherlands and its neighbors, has just mapped part of the same sky at waves nine times as long. So we measured all candidates there with one fixed rule.

- **Steep:** surely steeper than -0.2, even at the limit of the error.
- **Flat:** surely flatter than -0.2.
- **Can't tell:** everything else.

## The count

91 candidates of 3 to 30 arcminutes lie there. 72 of them stand out enough from their surroundings.

| Candidates | Stand out | Steep | Flat | Can't tell | Steep, if all were remnants |
|---|--:|--:|--:|--:|--:|
| New ones of MeerKAT | 22 | 0 | 5 | 17 | 10 |
| Older ones that MeerKAT's team still lists | 24 | 0 | 5 | 19 | 10 |
| Older ones in other lists only | 26 | 1 | 5 | 20 | 10 |
| **Together** | **72** | **1** | **15** | **56** | **30** |

The last column comes from known remnants that we dimmed to the brightness and size of the candidates. The middle slope of the 72 is -0.10.

14 more candidates had been found with LOFAR itself. That favors steep ones, so they stand apart: 10 stand out, 1 is steep (G40.50+0.50), 1 flat. 15 more stand apart, because others had already measured or judged them: 1 is steep (G31.93+0.16), 5 are flat, 9 can't be told.

Nine of the 15 flat ones overlap a listed gas cloud. That alone proves nothing, because 42 of all 72 do. All places and slopes stand in [candidates.csv](findings/code/remnant-candidates-radio-color-lofar-meerkat/candidates.csv).

## The one clear case

**G39.20+0.81** (RA 19h 00m 00.7s, Dec +05° 56' 48") has a slope of -0.48 to -0.50, with all errors -0.37 to -0.61. The second measurement called it steep, too.

It is the bright corner of a large striped nebula, G39.04+0.75. Dokara and others (2021) listed the corner as a candidate, G039.203+0.811. [Goedhart and others (2024)](https://arxiv.org/abs/2312.07275) showed the whole nebula, and two teams already counted it among their surest candidates (Tsalapatas and others 2024, Anderson and others 2025). The whole nebula gives -0.48 to -0.63, but it fills its circle so evenly that it misses our mark for standing out.

It also lies inside a possible gas cloud, G039.283+00.865, but gas can't explain such a slope.

## How we tested it

The rule had to pass these tests in a part of the sky that we hadn't opened. Only then did we measure the candidates.

| Test | Needed | Outcome |
|---|---|---|
| 10 known remnants | at least 2 steep, at most 2 flat | 7 steep, 0 flat |
| Mean difference to the slopes in Green's catalog (7 remnants) | at most 0.15 | 0.08 |
| 65 known gas clouds | at most 1 in 20 steep, at least 4 in 10 flat | 0 steep, 27 flat |
| Dimmed remnants, up to 10 arcminutes | at least 35 in 100 steep | 149 of 326 |
| Dimmed remnants, wider | at least 20 in 100 steep | 55 of 264 |
| Dimmed gas clouds | at most 7 in 100 steep | 20 of 1,167 |

**The second measurement.** Another AI agent of the same model got 152 numbered pairs of pictures: the 72 candidates, 30 dimmed remnants, 30 dimmed gas clouds and 20 empty circles. It chose its own method.

| | Steep | Flat | Open or nothing there |
|---|--:|--:|--:|
| 72 candidates | 8 | 15 | 49 |
| 30 dimmed remnants | 20 | 0 | 10 |
| 30 dimmed gas clouds | 0 | 12 | 18 |
| 20 empty circles | 0 | 2 | 18 |

By the rule fixed before it, this agrees with ours: candidates come out steep less than a quarter as often as remnants. No candidate is steep in one measurement and flat in the other. Seven of the eight are "can't tell" with us, with middle values of -0.26 to -0.41.

## What speaks against it

- **Our slopes may be too flat for faint things.** For the 16 candidates that others found at -0.2 or steeper, ours are typically 0.25 flatter. Large errors alone make such a pattern, so we can't tell. But of the nine that others found clearly steep our rule calls only G31.93+0.16 steep. Eight of them stand out. If the rule worked there as on dimmed remnants of their size, two or three of the eight should be steep. One or none happens in 19 of 100 cases, so this proves no fault. If all our slopes were too flat by 0.2, 15 of the 72 would be steep, and 22 if by 0.3.
- **A fresh example:** [Dokara and others (October 2026)](https://arxiv.org/abs/2610.28073) give -0.36 ± 0.08 for the shell G42.1-0.2 and call it a remnant. We had it as G42.09-0.21 in a side list, with -0.08 to -0.19 and "can't tell".
- **LOFAR may lose faint, wide light.** That would make remnants look flat.
- **LOFAR's scale is off here** by 5 to 45 in 100. We corrected it with an older survey, TGSS (see [our entry on LOFAR's weak spots](https://skydex.org/lofar-dr3-eighteen-faint-patches)).
- **One steep one can be chance.** Empty circles alone would give about three among 72.
- **The second measurement had a flaw:** the dimmed objects had sharp edges, which the agent noticed. So 20 of 30 may be too high.
- **Our dimmed remnants come from only ten real ones.**
- **A mistake:** four candidates stayed in the count, although others had already published a clear slope: G38.62-0.24 (-0.5 ± 0.2), G43.50+0.60 (-1.4 ± 0.3) and G39.50+0.50 (-0.2 ± 0.1), all three by Tsalapatas and others, and G35.3-0.0 (-0.39 ± 0.06, [Hurley-Walker and others 2019](https://arxiv.org/abs/1911.08126)). We can't tell for any of them. Without them it is 1 of 68.

## Who saw it before

- **The candidates:** above all [Anderson and others 2025](https://arxiv.org/abs/2409.16607) and [2017](https://arxiv.org/abs/1705.10927), [Tsalapatas and others 2024](https://arxiv.org/abs/2408.14605), [Dokara and others 2021](https://arxiv.org/abs/2103.06267), and Helfand and others 2006. The known remnants come from Green's catalog.
- **Slopes of single candidates:** Tsalapatas and others for 24 older ones (6 steep, 4 flat, 14 open), Hurley-Walker and others 2019, [Dokara and others 2023](https://arxiv.org/abs/2211.13811), [Driessen and others 2018](https://arxiv.org/abs/1706.08826).
- **The same two surveys:** [Arias and others 2026](https://arxiv.org/abs/2609.07119) compared them by eye around sources of gamma rays and found eight flat shells without infrared light.

We found no earlier test of these candidates as a group. Where we asked stands in the header.

## What would settle it

- **Polarized radio light.** Remnants often have it, glowing gas doesn't. Dokara and others (2021) measured a little at three of the 72: G039.539+0.366 (6 ± 2 in 100), which our second measurement called steep, G37.62-0.22 (3 ± 1) and G58.70-0.31 (2.5 ± 0.6), both flat with us. That decides nothing, because in their pictures gas clouds reach up to 8 in 100, too.
- **A third frequency,** for example from the Very Large Array or from India's GMRT.

Made with AI agents. No journal has reviewed it.
