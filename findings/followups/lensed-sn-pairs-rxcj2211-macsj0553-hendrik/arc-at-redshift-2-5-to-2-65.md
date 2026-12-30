---
parent: lensed-sn-pairs-rxcj2211-macsj0553-hendrik
id: arc-at-redshift-2-5-to-2-65
title: "MACS J0553: the arc is at redshift 2.5 to 2.65, and B's mirror image is missing at 3.2 micrometers"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "A strong oxygen line in both end knots puts the arc at redshift 2.50 to 2.65, not at the lens model's 3.25. On this arc the model behind the pair is off by twice the gap between A and B. If the arc is mirrored, B should appear twice, but doesn't in F322W2."
evidence:
  - label: Redshift of the arc
    value: "2.50 to 2.65 for each end knot on its own, best 2.58, from ten Webb filters against 11,846 real Webb spectra. No spectrum of the arc itself"
  - label: Known answers
    value: "The true redshift lay inside the range for 128 of 132 test spectra, and for three of four sources in the same pictures"
  - label: Lens model glafic v2 at 2.58
    value: "A and B 0.15 arcseconds apart in the far galaxy, the two end knots 0.31, though they should be one spot"
  - label: B's mirror place, F322W2
    value: "88.36963 -33.70557, good to 0.3 arcseconds: at most 9 nJy, B has 117. 20 of 20 planted points as bright as B came back"
  - label: B's mirror place, F150W2
    value: "Can't tell: a point of 14 nJy, but only 10 of 14 planted points came back in the same test (mark: 11)"
  - label: Data
    value: "Webb programs 5594 (31 October 2024) and 6882 (29 December 2025); RELICS (Hubble pictures; lens models by Masamune Oguri and Guillaume Mahler); DAWN JWST Archive; for the Hubble Ultra Deep Field MUSE redshifts (Bacon and others 2023) and light (Rafelski and others 2015)"
images:
  figure: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/assets/arc-at-redshift-2-5-to-2-65/arc-distance.webp
  figure_caption: "Left: a line brightens F200W but not F210M, as at redshift 2.50 to 2.65. Right: Hubble's blue light says the same"
reproduce:
  command: python3 findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/recount.py
  data_inputs: "The attached tables are enough. They were made from public Webb and Hubble pictures, spectra of the DAWN JWST Archive and the public lens models of RELICS"
  files:
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/README.md
      label: "Notes: what each program does, limits, lens models, what changed"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/recount.py
      label: "Counts the numbers of this follow-up again (plain Python, no packages)"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/arc_distance.py
      label: "Measures the end knots, compares them with real spectra, runs the tests"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/knots.csv
      label: "Light of both end knots, Webb 2025 and 2024, Hubble"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/spectra_colors_1.csv
      label: "Real Webb spectra as the filters would see them, first half (5,923 galaxies)"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/spectra_colors_2.csv
      label: "The second half (5,923 galaxies)"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/spectra_test.csv
      label: "The test on 132 spectra with a strong line"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/known_sources.csv
      label: "The test on four sources with a measured redshift, eleven images"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/udf_colors.csv
      label: "Galaxies of the Hubble Ultra Deep Field: redshift and F435W/F606W"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/lens_check.py
      label: "Places in the far galaxy, images and delays from the public lens models"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/far_galaxy.csv
      label: "How far apart A and B, and the end knots, lie in the far galaxy"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/images.csv
      label: "Images of A, B and the end knots in the lens models"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/delays.csv
      label: "Delays between them"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/twin_check.py
      label: "Subtracts the pictures and looks for points on the southern half"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/points.csv
      label: "Light at A, B, the mirror place, the knots, empty places and planted points"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/scan.csv
      label: "Brightest point at each height of the southern half"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/offsets.csv
      label: "How far the pictures of 2025 lie from those of 2024"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/outer_check.py
      label: "Looks for a point where glafic v2 itself puts B's twin"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/outer_check.csv
      label: "Its result"
    - path: findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/code/arc-at-redshift-2-5-to-2-65/f150w2_test.csv
      label: "The test in F150W2: planted points and what was found"
---

The arc with points A and B is at redshift 2.50 to 2.65: a strong oxygen line shows in Webb's filters. The page has about 2 to 3.2 from colors and 3.25 from a published lens model.

Both points hold. They are there in 2024 and gone in 2025 in our measurement, too, B with 0.29 of A's light at 3.2 micrometers (F322W2; page: 0.30).

## 1. The arc is at redshift 2.50 to 2.65

Both end knots are 2.6 and 3.1 times brighter in F200W than in F210M, though F210M lies inside F200W.

| December 2025, nJy | F150W | F200W | F210M | F277W | F300M |
|---|--:|--:|--:|--:|--:|
| Northern end knot | 101 | 181 | 70 | 59 | 58 |
| Southern end knot | 155 | 281 | 90 | 81 | 72 |

So a strong line stands between 1.76 and 1.99 micrometers. Oxygen (500.7 nanometers) stands there at redshift 2.50 to 2.98. Hydrogen's red line doesn't show in F277W, which needs less than 2.69. At 3.25 oxygen would brighten F210M most of all.

- **All ten filters against 11,846 real Webb spectra:** 2.50 to 2.65 for each knot on its own, best 2.58. Only 20 of these spectra have so strong a line, all between 2.52 and 2.94.
- **Known answers:** for 128 of 132 test spectra with a strong line (10 percent scatter added) the true redshift lay inside the range. Of four sources in the same pictures with a measured redshift, three came out right. The fourth is red and has no strong line.
- **Webb's F150W2 picture of 2024, not used above:** measured 124 and 175 nJy. The best spectra at 2.50 to 2.65 predict 130 and 205, those at 3.0 to 3.5 only 80 and 109.
- **Hubble, not used above:** F435W over F606W is 0.67 and 0.68. In the Hubble Ultra Deep Field 13 of 19 similar galaxies at 2.50 to 2.65 reach 0.64, but only 1 of 44 at 3.2 to 3.5.

The 3.25 is a result of the lens model of SLICE (Catherine Cerny and others, arXiv 2503.17498), who first listed the end knots as one doubled galaxy. They name no spectrum, and we found none.

## 2. The lens model can't decide about the pair

At 2.58 glafic v2 puts A and B 0.15 arcseconds apart in the far galaxy. But it puts the two end knots 0.31 apart, and they should be one spot. At 3.25 it is 0.11 and 0.26. So its error on this arc is at least twice the gap between A and B.

## 3. B's mirror image is missing in F322W2

If the arc is one galaxy seen twice and mirrored, B needs a twin on the southern half, near 88.36963 -33.70557 (good to 0.3 arcseconds).

![F322W2. Left: the arc. Right: what was there in 2024 and gone in 2025. Orange: about where B's twin would be](findings/followups/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/assets/arc-at-redshift-2-5-to-2-65/arc-and-difference.webp)

- **Limit:** B has 117 nJy, the southern half at most 9 (at its end knot up to 18 could hide). Points as bright as B, planted at 20 places, all came back. We lined up the pictures only after a first look.
- **Delay:** in two public lens models the twin runs 8.5 to 11 days behind B, 2.4 to 3.0 in the galaxy's own time. It can be this faint only if B was younger than about 3 to 5 days (if light grows with the square of time). Supernovae that young are mostly hot and blue. B is as red as a body of 4,700 degrees.
- **Another place in the model:** at 2.58 glafic v2 puts B's twin beyond the southern end knot, 35 to 47 days later. There we see at most 9 nJy, too, but B could then be up to 14 to 20 days old. The model misplaces the end knot's own mirror image in the same way, so we go by the arc.

By our reading this speaks against two unrelated supernovae: B alone would already need its twin. One supernova fits if A is B's twin, shifted by the red galaxy beside A, as the page suspects. Or B is no supernova in the doubled part of the galaxy.

**In F150W2 we can't tell.** An AI agent that didn't know the place found A, B and a point of 14 nJy at B's mirror place, and no false vanished point in 18 other cutouts. But only 10 of 14 planted points of similar brightness came back (11 were needed), and this point was among those it trusted least: a dark spot as strong lies 0.2 arcseconds away. A steady gas cloud isn't excluded either: hydrogen's red line falls inside F150W2, but between the filters of 2025. Such a cloud would have to give hardly any oxygen light, unlike the end knots.

## What we can't show

- **The redshift comes from filters.** A spectrum should show oxygen near 1.79 and hydrogen near 2.35 micrometers.
- **What A and B are.** A small unseen mass could also dim the twin.

**What would settle it:** a lens model at redshift 2.58 with both end knots and the red galaxy in it. Can A and B be one pair there? Two newer models of the cluster (arXiv 2611.08630 and 2611.33142) may hold their own redshift for this arc, but their maps and lists of images aren't public yet.

Made with AI agents. No journal has reviewed it.
