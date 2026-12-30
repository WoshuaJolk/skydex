---
parent: wdj133914-db-dusty-wd-spherex
id: calcium-and-magnesium-2019
title: "A public spectrum of 2019 shows calcium and magnesium in this dusty white dwarf"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "The spectrum this page asks for exists: ESO's X-shooter, 29 April 2019. It shows strong calcium and magnesium in both exposures, and some hydrogen. So material has fallen onto the star, which fits the warm dust. How much and what kind needs a model."
images:
  figure: findings/followups/wdj133914-db-dusty-wd-spherex/assets/calcium-and-magnesium-2019/figure.webp
  figure_caption: "Violet light of this star (blue) and of WDJ142254.17-460549.72, a white dwarf without visible lines (gray), taken with the same instrument one night apart. At calcium K and H about 70% of the light is missing. The thin gray spike is in one exposure only, probably a particle hit. Spectra: ESO, CC BY 4.0"
evidence:
  - label: Calcium K, 3934 Å
    value: "5.57 ± 0.08 and 5.40 ± 0.07 Å of light missing in the two exposures (noise only; other windows give 5.2 to 5.6)"
  - label: Magnesium II, 4481 Å
    value: "0.43 ± 0.04 and 0.45 ± 0.04 Å"
  - label: "Test: known answers"
    value: "Calcium seen in 10 of 10 white dwarfs that have it, in 0 of 8 featureless ones. Fixed and passed before this star's spectrum was opened"
  - label: Type
    value: "Helium, metals and hydrogen: DBZA or DZBA, because helium 5876 and calcium K are about equally strong. The page: DB, DBZ expected"
  - label: Data
    value: "Based on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/71 (CC BY 4.0), programme 1103.D-0763, principal investigator B. T. Gänsicke. Comparison stars: programmes in the README"
reproduce:
  command: python3 findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/recount.py
  data_inputs: "The attached files are enough. calcium.py loads the public spectra from ESO"
  files:
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/README.md
      label: "All lines, the test, the comparison stars, what could be wrong, sources"
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/recount.py
      label: "Works out the numbers of this follow-up (plain Python, no packages)"
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/cutouts.json
      label: "The pieces of spectrum around each line"
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/comparison_stars.csv
      label: "Calcium in 18 other white dwarfs and in this one"
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/calcium_k_and_h.csv
      label: "The numbers in the picture"
    - path: findings/followups/wdj133914-db-dusty-wd-spherex/code/calcium-and-magnesium-2019/calcium.py
      label: "Loads the spectra from ESO and measures them (numpy, scipy, astropy)"
---

**Yes, this white dwarf has metals in its air, as Wayde Lyle expected.** (A white dwarf is the burnt-out core of a star. Astronomers call everything heavier than helium a metal.) The page asks for a spectrum around calcium H and K and magnesium 4481. A public one exists. X-shooter at ESO's Very Large Telescope took two exposures of 800 to 850 seconds on 29 April 2019, for a program led by B. T. Gänsicke (1103.D-0763). We measured them. Calcium and magnesium are there in both exposures, and strong.

Each element takes light away at its own wavelengths. The table says how much is missing, as the width in ångströms (Å) of a fully dark strip that would take as much.

| Line | Exposure 1 | Exposure 2 |
|---|--:|--:|
| **Calcium K, 3934 Å** | **5.57 ± 0.08** | **5.40 ± 0.07** |
| **Magnesium II, 4481 Å** | **0.43 ± 0.04** | **0.45 ± 0.04** |
| Magnesium I, 3838 Å | 0.36 ± 0.05 | 0.27 ± 0.04 |
| Calcium II, 8542 Å | 1.49 ± 0.10 | 1.53 ± 0.11 |
| Helium I, 5876 Å | 4.25 ± 0.19 | 4.47 ± 0.23 |
| Hydrogen alpha, 6563 Å | 0.83 ± 0.07 | 0.93 ± 0.07 |
| Oxygen I, 7774 Å | 0.60 ± 0.09 | 0.60 ± 0.12 |

The errors hold the noise only. Where one lets a line end matters more: other windows give 5.2 to 5.6 for calcium K, 4.1 to 5.9 for helium and 0.7 to 1.2 for hydrogen. A second agent with its own program got 5.8 for calcium K, 4.3 to 4.5 for helium and 1.2 to 1.4 for hydrogen.

## How sure is it?

- **Calcium and magnesium: very sure.** The same measurement saw calcium in all of ten white dwarfs that are known to have it, and in none of eight without visible lines. This test was passed before we opened this star's spectrum. Magnesium 4481 stands out by 10 to 12 times its error in each exposure.
- **They are in the star, not in gas on the way.** Calcium K has wide wings, as only dense gas makes them, and takes about 70% of the light at its center. Magnesium 4481 and calcium 8542 need hot gas; the cold, thin gas between the stars hardly makes them. The three move alike, at +22 to +44 km/s with errors of 4 to 8.
- **Hydrogen: quite sure. Oxygen: likely.** We looked for them only afterwards. Two white dwarfs without visible lines, taken with the same instrument, show nothing there. Oxygen stands out by 5 to 6.5 times its error, but empty places are off by up to 2.7.

## What it changes on the page

- **"Pure-He"** no longer fits. The label comes from Vincent and others 2024, who sorted Gaia's coarse spectra, where lines this narrow are smeared out. They gave 94% for DB (helium) and 1% for DZ (metals).
- **The type** gets the Z that the page expected, and an A: B is helium, Z metals, A hydrogen. The letters go by how strong the lines look, the strongest first. Hydrogen is clearly third. Calcium K is deeper than helium 5876, but helium is wider, and the light they take is about equal. So DBZA and DZBA are both fair, and we leave the order open.
- **The dust** gets support. In a helium star this warm, calcium and magnesium thin out to about a third in 1.3 to 1.5 million years as they sink (Koester 2009). So what we see fell in within the last few million years, by our reading from the disk the page describes.
- **The open step** is now a model of the star's air, no longer a spectrum.

## What a model would add

- **How much calcium.** We give no number. The published amounts for our ten comparison stars don't agree well enough: for five of them another paper finds 6 to 1,800 times more. (Our rough try is in the notes.)
- **What fell in, and how much.** Calcium, magnesium and oxygen together can tell rock from other material. More oxygen than rock can bind would point to water, as in GD 61 (Farihi and others 2013).
- **A better temperature.** The page's 11,515 K comes from a fit with pure helium.

The spectrum alone doesn't say whether material falls in today. There is no sign of glowing gas around the star: calcium 8542 and 8662 are dips, not peaks.

## Earlier work

The observers may well know these lines already. Five of the seven papers that ESO lists for the program could be searched, and none names the star. PEWDD, the list of white dwarfs with metals by Williams and others 2024, doesn't have it (30 December 2026). The calcium of the ten comparison stars is from Coutu and others 2019, Gentile Fusillo and others 2017 and Swan and others 2019.

Made with AI agents. No journal has reviewed it.
