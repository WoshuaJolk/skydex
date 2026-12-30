---
id: lofar-dr3-eighteen-faint-patches
name: "LOFAR's third data release lists its radio sources too faint in 18 patches of sky, at 37 to 60 percent of their usual brightness"
short_description: "LoTSS-DR3 lists sources in 18 small patches at 37 to 60 percent of their usual brightness. Leave these places out."
claim: "The source list of LOFAR's third release (LoTSS-DR3, version 1.0, February 2026) gives its radio sources only 37 to 60 percent of their usual brightness in 18 small patches of sky. Together they cover about 85 square degrees, half a percent of the release. Whoever looks for sources that faded, or for steep or otherwise unusual radio spectra, should leave these patches out, or correct with care. We found them by comparison with the survey TGSS. The survey NVSS sides against LOFAR's list in all 18, by a rule fixed before. Besides NVSS, a second survey (GLEAM, Texas or VLSSr) backs the verdict in 14 of the 16 patches where one can speak. In the other two it sees less (0.70 and 0.80 of the usual brightness). Two more patches are too bright, and 13 more look faint but stay undecided. The cause is unknown. By our reading, the makers' paper gives a random error of 6 percent, measured on pieces of sky some 3.7 degrees wide, and neither the paper nor the page of the release names patches. We haven't told the LOFAR team yet."
claim_type: correction
kind: correction
uat:
- Radio source catalogs
- Flux calibration
- Sky surveys
- Radio continuum emission
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/lofar-dr3-eighteen-faint-patches/map.webp
  figure_caption: "The northern sky, pole in the middle. Each dot is a cell of 0.84 square degrees. Its color tells how bright LOFAR's sources are there beside the same sources in TGSS. Rings: the 18 patches where NVSS, too, finds LOFAR's list too faint (dark blue), and two where it finds it too bright (dark red). Pale colors are smaller differences, and we didn't ask which survey makes them."
summary_rows:
- label: What to do
  value: "leave these patches out, or correct with care"
  dim: "when looking for faded sources or for steep and unusual spectra; places in verdicts.csv"
- label: Too faint in LOFAR's list
  value: "18 patches, about 85 square degrees, half a percent of the release"
  dim: "the largest, 28 square degrees, lies around 06h15m +15.1"
- label: Listed brightness there
  value: "37 to 60 percent of the usual"
  dim: "middle source of each patch, against NVSS; not the factor of a single source"
- label: Other surveys
  value: "NVSS names LOFAR's list in 18 of 18 patches; GLEAM, Texas or VLSSr back it in 14 of the 16 where one can speak"
  dim: "one can speak where it has five sources or more; it backs the verdict if it puts LOFAR below 0.6 of the usual"
- label: Undecided
  value: "13 more patches look faint, about 29 square degrees"
  dim: "we can't tell whether LOFAR or TGSS is wrong there; leave them out, too"
- label: Too bright in LOFAR's list
  value: "2 patches, 1.85 and 2.70 times the usual"
  dim: "06h45m +15.7 and 06h31m +19.5"
- label: Cause
  value: "unknown"
- label: LOFAR team
  value: "not told yet"
reproduce:
  command: python3 findings/code/lofar-dr3-eighteen-faint-patches/recount.py
  files:
  - path: findings/code/lofar-dr3-eighteen-faint-patches/recount.py
    label: Counts cells, patches and verdicts again, and looks up any place on the sky
  - path: findings/code/lofar-dr3-eighteen-faint-patches/verdicts.csv
    label: "All 45 marked patches: place, size, factors against NVSS with a 90 percent range, verdict"
  - path: findings/code/lofar-dr3-eighteen-faint-patches/cells-south.csv
    label: LOFAR beside TGSS for each cell of sky south of +30 degrees
  - path: findings/code/lofar-dr3-eighteen-faint-patches/cells-north.csv
    label: The same north of +30 degrees
  - path: findings/code/lofar-dr3-eighteen-faint-patches/other-surveys.csv
    label: What GLEAM, Texas and VLSSr say about the patches
  - path: findings/code/lofar-dr3-eighteen-faint-patches/README.md
    label: Columns, rules, tests, and what the program does not calculate again
  repo: null
  data_inputs: "LoTSS-DR3 source list, version 1.0, and TGSS ADR1 through ASTRON's table service. Through VizieR: NVSS (VIII/65), GLEAM (VIII/100), Texas (VIII/42), VLSSr (VIII/97). Loaded on 29 December 2026."
credit:
  observed_by: "LOFAR (LoTSS-DR3), Giant Metrewave Radio Telescope (TGSS), Very Large Array (NVSS, VLSSr), Murchison Widefield Array (GLEAM), University of Texas Radio Astronomy Observatory (Texas survey)"
  found_by: "The list of patches: @emrgnt-cmplxty. A lower brightness or fewer sources low in the sky were noted before by the makers, Shimwell and others 2026"
data:
  survey: "LoTSS, TGSS, NVSS, GLEAM, Texas, VLSSr"
  release: "LoTSS-DR3 version 1.0, TGSS ADR1; all public"
  usage_rules: "LoTSS-DR3: Shimwell and others 2026 (arXiv 2602.15949). TGSS ADR1: Intema and others 2017. NVSS: Condon and others 1998. GLEAM: Hurley-Walker and others 2017. Texas: Douglas and others 1996. VLSSr: Lane and others 2014. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France. Our tables, map and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Shimwell and others 2026, The LOFAR Two-metre Sky Survey VII: Third Data Release (arXiv 2602.15949), sections 3 and 4"
  - "Page of the release (lofar-surveys.org), list version 1.0"
  - "Skydex, all entries that use LoTSS"
  - "A short search of the web, of papers and of DataCite"
  result: "The makers note fewer sources or a lower brightness scale low in the sky and extreme values near the Milky Way, but name no patches. We found nobody who does."
reported_to: "not yet"
---

## Plain-language summary

**In 18 small patches of sky, LOFAR's newest list gives its radio sources only 37 to 60 percent of their usual brightness. If you look for sources that faded, or for steep and other unusual radio spectra, leave these patches out, or correct with care.**

LOFAR is a radio telescope spread over Europe. Its third release (LoTSS-DR3, February 2026) lists 13.7 million sources over 88 percent of the northern sky. The 18 patches cover about 85 square degrees, half a percent of it. We found them by comparison with TGSS, an Indian survey at nearly the same wavelength. NVSS, an American survey, sides against LOFAR's list in all 18. Besides NVSS, a second survey backs the verdict in 14 of the 16 patches where one can speak.

**We don't know the cause.** Two more patches are too bright. Another 13 look faint, but we can't tell which of the two surveys is off there. We haven't told the LOFAR team yet, and we know of nobody who has. AI agents of one model made and checked this, no astronomer has.

## What to do with the list

- **Leave out the 18 patches, the two bright ones and the 13 undecided ones** when you look for changes or odd spectra. All are in `verdicts.csv`.
- **What goes wrong there:** a steady source looks as if it had faded. Against surveys at shorter wavelengths, such as NVSS, its spectrum looks too flat (the spectral index is off by 0.22 to 0.44), so real steep sources get lost. Against surveys at longer wavelengths it looks too steep. In the two bright patches it is the other way around.
- **If you correct, do it with care.** The factors hold for the middle source of a patch, not for each single one. Asking another survey about your source is safer.
- **To look up a place,** run `python3 recount.py RA DEC` in degrees. It gives the ratio of the nearest cell of sky and says whether the cell lies in a marked patch.

## The 18 patches

All numbers are parts of the usual brightness (1 = usual). A dash means that the survey has fewer than five sources there or doesn't reach.

| Middle of the patch | Square degrees, rounded | LOFAR by NVSS (90 percent range) | TGSS by NVSS | LOFAR by GLEAM | by Texas | by VLSSr |
|---|--:|---|--:|--:|--:|--:|
| 06h15m +15.1 | 28 | **0.37** (0.33 to 0.41) | 1.20 | - | 0.35 | 0.40 |
| 17h21m +1.6 | 8 | **0.54** (0.44 to 0.58) | 1.27 | 0.38 | 0.38 | 0.48 |
| 18h32m +18.6 | 7 | **0.43** (0.41 to 0.54) | 1.05 | 0.55 | 0.56 | 0.46 |
| 17h25m -2.7 | 7 | **0.55** (0.48 to 0.63) | 1.19 | 0.46 | 0.50 | 0.61 |
| 19h32m +13.5 | 6 | **0.52** (0.46 to 0.66) | 1.31 | - | 0.59 | 0.56 |
| 05h06m +5.7 | 5 | **0.50** (0.39 to 0.58) | 1.15 | 0.43 | 0.48 | 0.59 |
| 10h31m -0.9 | 5 | **0.54** (0.43 to 0.62) | 1.09 | 0.51 | - | - |
| 08h38m +8.4 | 3 | **0.60** (0.54 to 0.66) | 1.05 | 0.47 | 0.47 | 0.41 |
| 13h11m +0.2 | 3 | **0.48** (0.40 to 0.58) | 1.01 | 0.56 | 0.60 | 0.59 |
| 11h28m -0.6 | 3 | **0.45** (0.36 to 0.53) | 0.88 | 0.45 | 0.74 | 0.46 |
| 15h19m +12.6 | 3 | **0.48** (0.43 to 0.58) | 0.84 | 0.45 | 0.47 | 0.54 |
| 01h54m +0.9 | 2 | **0.48** (0.38 to 0.55) | 0.87 | 0.47 | - | - |
| 04h58m +15.7 | 2 | **0.55** (0.46 to 0.62) | 1.06 | - | 0.46 | - |
| 19h09m -1.5 | 2 | **0.59** (0.53 to 0.74) | 1.23 | - | 0.70 | - |
| 20h49m +21.4 | 1 | **0.59** (0.46 to 0.94) | 1.04 | - | - | - |
| 23h04m -1.8 | 1 | **0.47** (0.40 to 0.65) | 0.82 | 0.58 | - | - |
| 10h33m +10.8 | 1 | **0.55** (0.45 to 0.76) | 1.12 | - | - | - |
| 18h34m +22.7 | 1 | **0.52** (0.43 to 0.66) | 0.89 | - | - | 0.80 |

Too bright in LOFAR's list are 06h45m +15.7 (2 square degrees, **1.85**, range 1.73 to 2.27) and 06h31m +19.5 (3 square degrees, **2.70**, 1.91 to 3.28).

## How we know that it is LOFAR's list

Comparing LOFAR with TGSS cell by cell gave 31 patches that seem too faint and 14 that seem too bright. That alone doesn't tell which of the two is wrong. So we asked NVSS, which was made at a shorter wavelength, by a rule fixed before.

| Test, fixed before NVSS was asked | Outcome |
|---|---|
| 100 ordinary cells: NVSS finds both surveys normal (needed: 90 in 100) | 96 of the 99 that could be used |
| LOFAR's light halved there: NVSS names LOFAR (needed: 75 in 100, TGSS at most 3) | 86 and 0 in 100 |
| TGSS's light halved there: NVSS names TGSS (needed: 75 in 100, LOFAR at most 3) | 80 and 0 in 100 |
| Of the faint patches that NVSS can decide, it names LOFAR's list (needed: 8 in 10) | **18 of 18** |

- **NVSS is no stranger to either side.** LOFAR's makers set their brightness scale with it. So if NVSS leans to one side, it leans to LOFAR's. TGSS used it only for a first rough model of the sky.
- **Odd colors can't explain it.** NVSS works at another wavelength, so unusual sources could mislead it, above all near the Milky Way. But they would shift TGSS and LOFAR alike, because both look at nearly the same wavelength. TGSS comes out usual in all 18 by our rule (0.82 to 1.31), and only LOFAR doesn't.
- **GLEAM, Texas and VLSSr** were asked as well, the last two only after the verdict. At least one of them can speak in 16 of the 18 patches. In 14 of these at least one puts LOFAR below 0.6, too, so it backs the verdict. In the other two it sees less: 0.80 at 18h34m and 0.70 at 19h09m. By GLEAM, TGSS is normal in all 11 (0.83 to 1.12).
- **Luck doesn't make such patches.** With the same ratios dealt out anew, 0.3 faint cells appear in the whole sky on average. There are 135.
- **Fresh sources agree on the whole.** Fainter sources had no part in choosing the patches. In 13 of the 18 they come out at 0.62 or less. The patch at 17h25m is milder (0.70, range 0.54 to 1.11), and the other four have only 4 to 6 such sources (0.78 to 0.84).

## What the makers say, by our reading

- **How they set the scale:** field by field with NVSS. [Their paper](https://arxiv.org/abs/2602.15949) gives a random error of 6 percent and a systematic one within 2, and [the page of the release](https://lofar-surveys.org/dr3.html) repeats both.
- **We don't dispute the 6 percent.** It was measured on pieces of sky some 3.7 degrees wide with more than 100 matched sources each. Seventeen of our patches are smaller than such a piece, and a patch that is far too faint has few sources left for such a test. The largest one is bigger, but it lies in the plane of the Milky Way, where the paper itself notes extreme values.
- **They saw a trace.** They report "fewer sources/a lower flux density scale at low declination", which means low in the sky, and extreme values near the Milky Way. They put it down to missing faint sources and to small numbers.
- **Neither the paper nor the page names patches** (list version 1.0, read on 29 December 2026). The page says that updated versions will follow as necessary.

This is no reproach. The makers gave away millions of sources, and only that makes such a check possible.

## What speaks against it

- **The cause is open.** The makers cut out failed pieces of single pictures and write that some are obvious, but "in other cases identifying them is more challenging". Perhaps some stayed in. That is a guess. Low height in the sky may play a part: all 18 patches lie south of +23 degrees. But 98 in 100 of the cells there aren't marked.
- **We had seen part of it before the plan.** The patches came from comparing LOFAR with TGSS, and GLEAM had already sided with TGSS in five. Without these five it is 13 of 13.
- **Four small patches are weakly shown,** together 4 square degrees. 20h49m +21.4 and 10h33m +10.8 rest on NVSS and TGSS alone, with 17 and 14 sources. 18h34m +22.7 and 19h09m -1.5 aren't backed by the second survey: VLSSr sees little at the first (0.80), and Texas is milder at the other (0.70) and finds TGSS too bright there (1.42). At 23h04m GLEAM backs the verdict (0.58), but Texas and VLSSr have only four sources each and see little (0.72 and 0.90).
- **The Milky Way is hard for every survey.** Three patches, among them the largest, lie within 5 degrees of its plane (35 of the 85 square degrees).
- **The undecided 13:** three have too few sources, two look normal to NVSS, and eight lie between the marks. GLEAM would call three of these eight too faint in LOFAR, too (0.49 to 0.53). Of the 14 bright patches NVSS names TGSS in one, and 11 stay open. They deserve care as well.
- **A place that isn't marked needn't be right.** Patches below about half a degree and faults below a factor of 1.7 don't show up here, and 2,029 of the 22,625 cells have too few sources to tell.

TGSS has faults of its own: [Hurley-Walker 2017](https://arxiv.org/abs/1703.06635) corrected its list south of +30 degrees, but not within 10 degrees of the Milky Way's plane, where three of our patches lie.

## What would settle it

The makers have the single pictures and can see which pieces are weak. A new version of the list would end the question.

Made with AI agents. No journal has reviewed it.
