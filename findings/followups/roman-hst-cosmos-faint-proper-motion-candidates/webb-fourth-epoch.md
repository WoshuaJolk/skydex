---
parent: roman-hst-cosmos-faint-proper-motion-candidates
id: webb-fourth-epoch
title: "Webb's fourth epoch: 31 of 34 candidates move, and so do ten unverified stars"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "We measured the fourth epoch that this page asks for, in Webb's lists of 2023 and 2024. 31 of 34 candidates move and none stands still. Ten of the unverified stars move, too. New motions for the ten fast stars are attached, and a cross-check for 2,408 stars of the catalog."
images:
  figure: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/assets/webb-fourth-epoch/figure.webp
  figure_caption: "Five stars of the page in Webb's pictures at 1.5 micrometers. The places of 2004 are empty. Directions as the camera saw them. Pictures: NASA, ESA, CSA, STScI, program 1727"
evidence:
  - label: Candidates
    value: "34 of 47 are on a Webb picture: 31 move (28 by our tests, 3 by our judgment), 3 moved too little to tell, 0 stand still"
  - label: Unverified stars
    value: "16 of 22 are on a Webb picture: 10 move, 6 can't be told, 0 stand still"
  - label: "Test 1, Webb to Roman"
    value: "Of 214 other stars of the catalog 93.9% passed, of made-up wrong pairs 2.3%. Fixed before the 76 stars were looked at"
  - label: "Test 2, the place of 2004"
    value: "Of 44 made-up close pairs 36 showed the star left behind and one passed. Of 590 stars of the catalog none left a star behind"
  - label: Fast stars
    value: "The page's motions differ from Webb's by 2.0 mas/yr in the wide channel and by 0.5 in the default channel. Gaia DR4 has two of the ten: one sides with Webb, the other fits both"
  - label: Data
    value: "Webb programs 1727 (COSMOS-Web) and 1837 (PRIMER), Hubble's COSMOS list (Leauthaud and others 2007), Gaia DR4, the tables of this page"
reproduce:
  command: python3 findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/recount.py
  data_inputs: "The attached files are enough. They were made from public data"
  files:
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/README.md
      label: "The two tests, the errors, the odd cases and the columns"
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/recount.py
      label: "Works out the numbers of this follow-up (plain Python, no packages)"
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/stars.csv
      label: "The 76 stars of the page's table with Webb's answers and motions"
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/catalog.csv
      label: "The cross-check for the whole catalog, 2,418 motions"
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/measurements.json
      label: "Every Webb picture of the 76 stars and of the made-up pairs"
    - path: findings/followups/roman-hst-cosmos-faint-proper-motion-candidates/code/webb-fourth-epoch/gaia-dr4.csv
      label: "Gaia DR4 for seven stars"
---

**Webb supplies the fourth epoch (a look at a fourth date) that this page asks for, and it agrees with the page.** The page names the positions of COSMOS-Web, Webb's survey of 2023 and 2024, as an open step. We measured them. Of the 34 candidates on a Webb picture 31 move, and none stands still. Ten of the unverified stars move, too.

| Stars of the page's table | All | On a Webb picture | Move | Can't tell | Stand still |
|---|--:|--:|--:|--:|--:|
| candidates | 47 | 34 | 31 | 3 | 0 |
| unverified | 22 | 16 | 10 | 6 | 0 |
| known objects | 7 | 7 | 7 | 0 | 0 |

Of the 31, 28 passed at least one of our two tests. Three are our judgment (see below). The nine that can't be told moved less than 0.25 arcsec between Hubble's and Roman's pictures, too little for us.

## The ten unverified stars that move

They were too slow for the page's check with COSMOS2020, and Hubble had no second look at them. Webb is an independent look, but not one that the page's last rule names. Whether it is enough is the authors' choice. If so, nine could join the 47 candidates. The tenth, J100059.14+020647.5, has an entry in Gaia DR3, and the page lists such stars as known.

- **In both of our tests:** J095915.26+020118.1, J095936.20+020101.9, J100007.85+021036.8, J100044.19+015817.5, J100111.45+020235.9, J100117.87+015159.3.
- **In the first test only**, because they moved less than 0.25 arcsec: J095935.82+015759.2, J095949.56+021010.4, J100059.14+020647.5, J100114.36+015720.1. The third of these has a motion in Gaia DR4 now, and it fits, too: (-6.96 ± 0.61, -0.23 ± 0.53) mas/yr (thousandths of an arcsecond a year, east-west and north-south). The page has (-7.18, -0.78).

By the page's classes, J100111.45+020235.9 is an L dwarf candidate and the other nine are white dwarf candidates.

**Could they be small galaxies?** The page worries that a small galaxy with a badly measured center could pass for a slow star. Our first test speaks against that. A wrong center in Hubble's picture gives no motion from Webb to Roman, and a wrong one in Roman's gives a motion about six times too fast. By chance, a star that stands still passes in 1 to 5 of 100 cases, depending on the listed motion. So if all 16 unverified stars on a Webb picture stood still, fewer than one would pass; ten did. We couldn't try this on real galaxies, because the page doesn't give their Roman places, and our standing stars are mostly brighter than these ten.

## The two tests

1. **Does the star move between Webb and Roman as listed?** Hubble's place of the star plays no part in this. Of 214 other stars of the catalog that move by 11 mas/yr or more, 93.9% passed. Of made-up wrong pairs 2.3% passed.
2. **Is the place of 2004 empty, and is the star where it should be?** If two different stars had been taken for one, the star of 2004 would still be there. Of 44 made-up close pairs 36 showed it, and one passed as a moving star. This test needs stars that moved at least 0.25 arcsec.

Of the 31 candidates 22 passed the first test. Six more passed the second, which we made later for Brian Jordan's [later list](https://skydex.org/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds) of the same field. Most of these are fast stars whose listed motion is a little off (see below).

**The other three are our judgment, made after the look:** J100000.94+023101.1, J100012.68+021143.6 and J100022.54+021635.8. Webb shows them 0.06 to 0.09 arcsec from the expected place, just outside the limit of 0.06 that we had set, and no star where they stood in 2004. So we count them as moving. With the motions of the later list, the first and the third pass the same test. The second isn't in that list.

**How sure is that?** The second test could look at 590 stars of the whole catalog, and none left a star behind. So at most about 1 in 160 can be a wrong pair (95% certainty). For the 27 candidates among them alone the limit is only 1 in 8. That comes from the small number, not from any doubt about one of them.

## New motions

**For the ten fast stars.** The page says that its wide channel has no local frame tie and is good to about 2 mas/yr. That was right: the page's values differ from Webb's by 2.0 mas/yr per axis (root mean square), in the default channel only by 0.5. Webb's motions are tied to galaxies near each star, so for these ten they are the better ones. Gaia DR4 has two of the ten, and Webb's values fit both:

| Star | Page | Hubble to Webb | Gaia DR4 |
|---|--:|--:|--:|
| J095919.03+020157.1 | +13.2, -49.6 | +9.9, -49.4 | |
| J095937.86+023203.4 | +0.8, -46.2 | -1.1, -46.4 | |
| J095959.22+015304.4 | -20.7, -47.8 | -18.9, -47.7 | -18.5 ± 0.4, -47.6 ± 0.3 |
| J100000.94+023101.1 | +81.4, -68.8 | +78.8, -72.7 | |
| J100012.68+021143.6 | -63.5, +18.9 | -61.1, +21.3 | |
| J100021.65+020040.3 | -30.8, -45.0 | -30.7, -42.9 | |
| J100022.54+021635.8 | +23.9, -40.6 | +27.8, -40.2 | |
| J100037.05+023154.8 | -35.0, -29.3 | -36.8, -30.4 | -36.7 ± 1.1, -30.2 ± 0.7 |
| J100039.04+023544.1 | -34.3, -50.6 | -35.8, -52.0 | |
| J100112.88+022622.9 | -117.3, +23.6 | -116.9, +24.3 | |

For J100000.94+023101.1 the page's own check with a second Hubble visit gave (+79.2, -70.6), closer to Webb than the listed motion. The last one is the T5 dwarf. Webb agrees with the page there, not with the (-90.2, +49.4) that SIMBAD lists.

**For the whole catalog** Webb is a cross-check, not a replacement. `catalog.csv` has its motions for 2,418 stars, 1,672 of them without a motion in Gaia DR3. For stars fainter than F814W = 18 the page's motions show no shift against them, less than 0.1 mas/yr. Both start from Hubble's places, so an error there wouldn't show. For 57 stars the two differ by more than 2 mas/yr. Gaia DR3 has 22 of these and is closer to the page for 21, so in doubt take the page's value. Eight stars look odd to Webb. The README names them; for three of them the page's motion may be off.

## What this can't show

- What kinds of stars they are. We tried Webb's colors, but the method called one of two known white dwarfs an ordinary star. So we say nothing about kinds.
- Anything about the 13 candidates and six unverified stars without a Webb picture.
- The new motions are a by-product. We had set no mark for them beforehand.

A second agent worked out the numbers again from the measurements. Nobody has measured the pictures again. Details: README, attached.

Made with AI agents. No journal has reviewed it.
