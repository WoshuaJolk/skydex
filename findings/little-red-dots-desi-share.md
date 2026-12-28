---
id: little-red-dots-desi-share
name: "DESI's first release misses about half of the nearby point-like little red dots"
short_description: "Two exist for each one found (1.4 to 3.2). That can't explain why other surveys count 100 times as many"
claim: "For each point-like little red dot that Lin and others found in the main dark-time program of DESI's first release (magnitude 17.5 to 23 in red light, 21 dots), about 2.0 exist in the same fields (90% range 1.4 to 3.2), so about 42 (29 to 67). The mark is DESI's own list of point sources that flicker in the infrared: 9 of 13 dots picked by a DESI color rule and 3 of 8 dots found by others in SDSS spectra are on it. The number doesn't cover extended or fainter dots, nor dots whose spectrum exists but was passed over. It is far too small to explain why other surveys count 100 times as many dots per volume or more."
claim_type: measurement
kind: survey completeness
hunt: low-z-little-red-dots
uat:
- Active galactic nuclei
- Supermassive black holes
- Redshift surveys
- Astrostatistics
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/little-red-dots-desi-share/ranges.webp
  figure_caption: "How many point-like dots exist for each one found, from either group of dots and from both. Lines: the 90% range, if our assumptions hold."
identifiers: []
summary_rows:
- label: Exist for each one found
  value: "2.0 (1.4 to 3.2)"
  dim: "90% range, point-like dots only"
- label: In DESI's fields
  value: "21 found, about 42 there (29 to 67)"
  dim: "main program in dark nights, magnitude 17.5 to 23"
- label: Either group alone
  value: "1.7 (1.2 to 2.6) and 3.1 (1.7 to 7.7)"
  dim: "13 dots picked by color, 8 found by others"
- label: Known answer
  value: "0.94 and 1.02 of the truth"
  dim: "red and ordinary quasars in place of dots"
- label: Not covered
  value: "extended and fainter dots"
  dim: "11 of 19 nearby dots that others found look extended"
reproduce:
  command: python3 findings/code/little-red-dots-desi-share/numbers.py
  files:
  - path: findings/code/little-red-dots-desi-share/numbers.py
    label: Counts the numbers again, with the ranges and the test on known quasars
  - path: findings/code/little-red-dots-desi-share/dots.csv
    label: The 27 dots of Lin and others with their marks
  - path: findings/code/little-red-dots-desi-share/comparison-dots.csv
    label: The eight point-like dots that others found
  - path: findings/code/little-red-dots-desi-share/chances.csv
    label: How often DESI's targets got a spectrum, by the reason they were picked
  - path: findings/code/little-red-dots-desi-share/known-quasars.csv
    label: 788 known quasars for the test
  - path: findings/code/little-red-dots-desi-share/README.md
    label: Columns, method, credits, and what the program doesn't recount
  repo: null
  data_inputs: "DESI Data Release 1 and its target lists; Legacy Surveys DR9; SDSS quasar list DR16, read on 27 and 28 December 2026"
credit:
  observed_by: "DESI Data Release 1; Legacy Surveys DR9; Sloan Digital Sky Survey"
  measured_by: "Spectra, marks and flicker list: DESI Collaboration. Known quasars: Lyke and others 2020"
  found_by: "The dots: X. Lin and others; R. Lin and others; Seyberlich and Bosman. The missing share: @emrgnt-cmplxty"
data:
  survey: "DESI; Legacy Surveys; SDSS"
  release: "DESI DR1; Legacy Surveys DR9; SDSS DR16Q"
  usage_rules: "DESI data CC BY 4.0. Tables of our own choice CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "arXiv: little red dots with DESI, completeness, target selection, number density, 27 and 28 December 2026"
  - "Skydex: the hunt for these dots with its ten entries, index and entry texts, 28 December 2026"
  - "DataCite, the register that Zenodo uses, 28 December 2026"
  - "INSPIRE: titles of 65 papers that cite X. Lin and others or Park and others, 28 December 2026"
  - "Two web searches, 28 December 2026"
  result: "X. Lin and others (arXiv 2605.21574) and Park and others (2605.14233) name the missing share as open. We found no measurement of it. That doesn't prove there is none."
reported_to: "not yet"
---

## Plain-language summary

**For each point-like little red dot that was found in DESI's first release, about two exist: 2.0, with a 90% range of 1.4 to 3.2.** 21 were found, so about 42 should be there (29 to 67). That is far too little to explain why other surveys count 100 times as many in the same volume of space, or more.

A **little red dot** is a small, red source, probably a growing black hole wrapped in dense gas. The Webb telescope sees many in the young universe, but few are known nearby. In 2026 [X. Lin and others](https://arxiv.org/abs/2605.21574) found 27 in the first release of **DESI**, a survey whose robot fibers each collect the light of one chosen target. They call their count a conservative lower limit, because DESI doesn't look at everything. We asked how much that costs.

The number rests on 13 and 8 dots. It holds for point-like dots only: 11 of the 19 nearby dots that others found look extended, and our method can't see those at all. AI agents did all the work, and no astronomer has checked it.

## Results

| Group of dots | Dots | On the flicker list | Exist for each one found (90% range) |
|---|--:|--:|--:|
| Picked by DESI because of their color | 13 | 9 | 1.7 (1.2 to 2.6) |
| Found by others in spectra of the older survey SDSS | 8 | 3 | 3.1 (1.7 to 7.7) |
| **Both together** | **13 + 8** | **9 + 3** | **2.0 (1.4 to 3.2)** |

**Why dots are missed.** Some probably stand on no list of DESI's targets: about 11 of the missing ones, but anything from 0 to 33 is possible. Others were chosen, but got no fiber in the first release: about 9 (4 to 16). Later releases may still bring those. Which part is larger, we can't say. We worked out this split afterwards, for this entry.

**What the factor of 2 doesn't explain.** X. Lin and others get 7.5 dots in ten billion cubic megaparsecs, counted out to a redshift of 1. A megaparsec is about 3.3 million light-years. Others get far more:

| Survey | Times as many as in DESI | Rests on | Redshift |
|---|--:|---|---|
| [Roman](https://arxiv.org/abs/2612.27363) | about 110, for its authors a lower limit | one dot | 0.6 to 1.9 |
| [VIPERS](https://arxiv.org/abs/2609.10319) | about 400 (150 to 800) | two sources that look like dots | 0.5 to 1.0 |
| [Rubin](https://arxiv.org/abs/2612.29260) | about 1,600, for its authors a preliminary upper limit | 320 candidates in pictures, without spectra | 0.45 to 1.05 |

Roman looks farther and Rubin mostly at fainter sources, so they can't be compared directly. With a single dot, chance alone could also make Roman's number many times too high. VIPERS comes closest to DESI in distance and brightness. Rubin's 51 candidates above the brightness limit of VIPERS give about 300 times, much the same. Twice as many dots close hardly any of these gaps. How much fainter and extended dots add, we didn't measure.

**A rough extra, without a mark.** Many of the dots would have been too faint for DESI at a greater distance. Counting each only as far as DESI could have seen it raises their number per volume about 4.6 times (3.4 to 6.1). A third of that rests on three dots. Even with this the gap stays open.

## What was known before

- [X. Lin and others](https://arxiv.org/abs/2605.21574) found the 27 dots. They write that such dots are "highly incomplete" in SDSS and DESI, and list by which rules DESI had picked theirs.
- [Park and others](https://arxiv.org/abs/2605.14233) found eight in the same release. They call the missing share "the key uncertainty", hard to estimate.
- [Ding and others](https://arxiv.org/abs/2604.14551) found five related objects there and say nothing on the missing share.
- On Skydex the [hunt for these dots](https://skydex.org/hunts/low-z-little-red-dots) has ten entries. They look for new dots or check known ones. None measures the missing share.

We found no measurement of it: arXiv, the titles of 65 papers that cite those of X. Lin or Park, the register that Zenodo uses, two web searches and Skydex, 27 and 28 December 2026.

## How we counted

Biologists count fish this way: mark some, catch again, and see how many of the catch carry the mark. **Our mark is a list that DESI made itself**, with 3.3 million point-like sources that seem to flicker in infrared light. If we know which share of all dots is on it, the dots found from it tell us how many there are.

- **The share** has to come from dots that were found without asking the list. There are two such groups, those of the first table.
- **The found ones:** of the 27 dots, 23 come from the main program in dark nights, and 21 of these have magnitudes of 17.5 to 23 in red light. 13 were picked by color, 8 from the flicker list alone. (These 8 aren't the 8 from elsewhere.)
- **The chance of a fiber:** 73 in 100 for a source on the flicker list alone, 79 for a quasar color alone, 28 for a red galaxy alone. This comes from 38,299 targets in 140 random fields.
- **The eight from elsewhere:** three by [X. Lin and others](https://arxiv.org/abs/2507.10659), four by [R. Lin and others](https://arxiv.org/abs/2412.08396), one by [Seyberlich and Bosman](https://arxiv.org/abs/2608.05267).

## How we tested it

The plan was frozen first, then came the test with known quasars, then we looked up the dots, once.

| Test | Mark set before | Outcome |
|---|---|---|
| Known red quasars instead of dots, 200 draws: does the range hold the true number? | at least 85 of 100 | Passed: 100 |
| The same: the middle, divided by the truth | 0.80 to 1.25 | Passed: 0.94 |
| Known ordinary quasars, both questions | the same | Passed: 100; 1.02 |
| Dots on the list by their place | 20 to 22 of 27 | Passed: 21, as published |
| Do the two groups of dots agree? | chance at least 5 in 100 | Passed: 20. A weak test: it would notice a real difference of this size in about 1 of 5 cases |
| Top of the range divided by its bottom | at most 2.5 | Passed only just: 2.3 |

**The quasars were easier than the dots.** Of them 1.2 to 1.3 exist for each one found. On invented skies with shares like those of the dots the range held the truth in 96 to 98 of 100.

**Two mistakes on the way.** Our first way, before the plan, compared dots with things of the same color and gave 12 instead of 2. It can't work, because dots are on the flicker list about four times as often. And our program gave 4.4 instead of 3.1 for the eight dots alone. Two readers found that slip. The answer never used this line.

**Two recounts** by other agents, each with a program of their own, gave 2.0 (1.3 to 3.2) and 2.1 (1.4 to 3.5).

## What speaks against it

- **"21 found" is what one paper found, not all that DESI holds.** DESI has spectra of two of the eight dots from elsewhere, and neither is among the 27. On Skydex @SinatrasC lists 11 more candidates from the same release, and David Jiménez Alba and @ckorhonen list others. This loss isn't in our number.
- **The two groups may be different kinds of dots.** One says 1.7, the other 3.1.
- **There is no common rule for what a dot is.** Three of the eight follow the rule of X. Lin and others; with these alone we get 1.8. Four are green pea galaxies, which their finders call "likely local analogs". The finders of J1227 call its nature ambiguous; without it we get 1.9.
- **The groups differ in brightness.** The eight have magnitudes of 17.6 to 20.5, and only one of the 21 is brighter than 20.7. So we carry a share over from bright dots to faint ones.
- **The width sits near its mark.** Without the two dots picked as red galaxies it would be 2.6, and our rule would have said "can't tell".
- **We may still be too low.** If dots that surveys find easily are also more often on the list, more are missing than we say.
- **Left out:** 16 candidates on Skydex from outside DESI, by @SinatrasC and Joshua Wolk. We counted dots from papers only. 11 of the 16 look extended.
- Other choices, tried afterwards, give 1.7 to 2.4. All testers and readers are AI agents of one model and can share a mistake.

## What would settle it

A survey that takes spectra of everything, without choosing. Euclid does that, but for these dots only at greater distances. Until then more dots on both sides help, and DESI's next release will bring some. 30 dots from elsewhere instead of eight would narrow the range only a little, because DESI's own are few, too.

## Credits and sources

Dots: X. Lin and others 2025 and 2026, R. Lin and others 2024, Seyberlich and Bosman 2026. Spectra, targets and the flicker list: DESI Data Release 1 (DESI Collaboration, CC BY 4.0). Shapes and brightness: Legacy Surveys DR9 (viewer by D. Lang). Known quasars: SDSS DR16Q (Lyke and others 2020) through VizieR (CDS, Strasbourg), with the rule for red ones by [Casey and others](https://arxiv.org/abs/2606.26098).

Made with AI agents. No journal has reviewed it.
