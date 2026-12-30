---
parent: gaia-dr4-dyson-audit-2026
id: the-eight-open-stars
title: "The audit's eight open stars: four have an everyday explanation, the other four a likely one"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "The audit's checks hold up. Of the eight stars they leave open, three have a galaxy behind or beside them, four have warm dust (one only probably), one probably has a second object in its glare. None needs a machine."
images:
  figure: findings/followups/gaia-dr4-dyson-audit-2026/assets/the-eight-open-stars/figure.webp
  figure_caption: "Four of the eight stars. White circle: the star's place (Gaia). North is up, east is left. In the last picture the survey's own model of the star is taken off. Pictures: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0"
evidence:
  - label: Galaxies
    value: "Fresh_022 (13 arcsec away); likely 185 (18.5 arcsec away, shown at 22 micrometers only) and 017 (behind the star)"
  - label: Dust
    value: "Fresh_095, 051 and 153 published; 008 probably, by its motion (1.7 in 100 by chance)"
  - label: Second object in the glare
    value: "Fresh_283, likely: 0.6 to 1.3 arcsec northwest, r = 21.5"
  - label: "Test: 40 known disk stars"
    value: "The program puts the light on the star for 30, beside it for one, can't tell for eight; one was lost"
  - label: "Test: Hephaistos D"
    value: "The 12-micrometer center (0.69 arcsec east, 0.90 north, error 0.46, against the star's place of 2010) lies on the side of Webb's galaxy (0.21 east, 0.59 north in that year), 1.2 errors from it. By its own limits the program answers 'can't tell' here"
  - label: Data
    value: "AllWISE, Legacy Surveys DR10, Gaia DR3 and DR4, LoTSS DR3, SIMBAD, the audit's own tables"
reproduce:
  command: python3 findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/recount.py
  data_inputs: "The attached tables are enough. The pictures of Fresh_283 and six of the eight at 22 micrometers aren't attached"
  files:
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/README.md
      label: "All numbers, how each was measured, names, sources"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/recount.py
      label: "Works out the numbers of this follow-up (plain Python, no packages)"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/survivors.csv
      label: "The 92 stars that pass the audit's hard checks"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/neighbors.csv
      label: "AllWISE sources within 25 arcsec of them"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/centers.csv
      label: "Place of the 12-micrometer light"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/centers.py
      label: "Measures these places (numpy, scipy)"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/stars.csv
      label: "What centers.py needs for each star"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/pictures.csv
      label: "Pieces of WISE's pictures at 12 micrometers"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/make_pictures.py
      label: "How the pieces were cut out"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/spot-shapes.csv
      label: "Shape of a point of light in two of the pictures"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/two_spots.py
      label: "Star and neighbor fitted together at 12 micrometers"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/at-12.csv
      label: "Its answer for 022 and 185"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/pictures-22.csv
      label: "Pieces at 22 micrometers for 022 and 185"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/at_22.py
      label: "Star and neighbor fitted together at 22 micrometers"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/at-22.csv
      label: "Light at 22 micrometers for all eight"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/second_object.py
      label: "Looks for a second object at 283 (numpy, scipy, astropy)"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/second-object-283.csv
      label: "Its answer in four colors"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/galaxies.csv
      label: "The galaxies at 017, 022 and 185 in the Legacy Surveys' catalog"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/gaia-stars-283.csv
      label: "Lone stars for the spot shape"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/group-members.csv
      label: "Members of the Scorpius-Centaurus group near 008"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/field-stars-008.csv
      label: "Other stars around 008"
    - path: findings/followups/gaia-dr4-dyson-audit-2026/code/the-eight-open-stars/hephaistos-12-micron.csv
      label: "The Hephaistos stars measured the same way"
---

**New here: an everyday explanation for five of the eight stars that the audit left open. For the other three (051, 095, 153) papers had one already.** Four of the eight are shown or published, four are likely. The audit's checks hold up, and it left these eight open honestly: most of what we add comes from pictures and papers outside its sources.

**What this means for the search:** a swarm of machines around a star would give off heat. So do warm dust and a galaxy in the same blurry spot of the WISE pictures. No star of the eight needs a machine.

The eight are those of the 24 survivors with light at 12 and 22 micrometers that the report doesn't already set aside (README).

| Star | What carries the extra light | How sure |
|---|---|---|
| Fresh_017 | Likely a galaxy about 10 arcsec long, right behind the star | The galaxy is seen, but the heat is high for its red light (0.90 times as much energy; 0.27 and 0.64 for the galaxies at 022 and 185). The 12-micrometer center (0.33 ± 0.17 arcsec from the star, 0.2 to 0.6 from the galaxy's middle) can't tell the two apart |
| Fresh_022 | A spiral 13 arcsec away (LEDA 487008) | Shown. At 12 and 22 micrometers the light sits at the spiral and nothing is left at the star, where AllWISE's values would stand out by 5.7 and 3.5 errors |
| Fresh_185 | Likely a galaxy 18.5 arcsec away | Shown at 22 micrometers: nothing is left at the star. Open at 12: all the light that AllWISE gives the star is still there, at the star or at the small galaxy 6 arcsec away that the audit names |
| Fresh_095 | Young brown dwarf with extra infrared light, candidate member of the TW Hydrae group | Published: extra light in [Rodriguez and others 2015](https://doi.org/10.1051/0004-6361/201527031) (no cold dust at it, but a background source about 10 arcsec away) and [Venuti and others 2019](https://doi.org/10.1051/0004-6361/201935745), group in [Gagné and others 2014](https://doi.org/10.1088/2041-8205/785/1/L14). Warm dust close to it is the usual reading, not proven |
| Fresh_051 | Dust disk, Carina group | Published: [Sgro and Song 2021](https://doi.org/10.1093/mnras/stab2400), [Lee and others 2022](https://doi.org/10.1093/mnras/stac358), [Luhman 2024](https://doi.org/10.3847/1538-3881/ad697d). Also on [Javier Aparicio's page](https://skydex.org/gaia-dr4-100pc-dyson-audit-dippers) |
| Fresh_153 | Dust that also dims the star at times | Published: a dimming star in the list of [Capistrant and others 2022](https://arxiv.org/abs/2209.03379), as [Miki Habryn noted](https://skydex.org/gaia-dr4-100pc-dyson-audit-dippers#followup-asassn-neowise-tess-gaia-4498941035267186304). [Javier Aparicio's page](https://skydex.org/gaia-dr4-100pc-dyson-audit-dippers) reads it as dust. The 12-micrometer center lies on the star (within 0.4 arcsec) |
| Fresh_283 | Likely a second object in the star's glare | 0.6 to 1.3 arcsec away, depending on the color, and to the northwest in all four. It is bluer than the star, so not a smaller, redder companion. The 12-micrometer center (1.2 ± 0.8 arcsec) points there, but weakly |
| Fresh_008 | Probably a dust disk: the star moves with the young Scorpius-Centaurus group | It is in none of the group's lists we asked ([Luhman 2022](https://doi.org/10.3847/1538-3881/ac35e2)). Of the 37 other stars at its distance that move like this, 32 are on its list of members. A spectrum would settle it |

## What the page could take from this

- **The three "unexplained" survivors** (051, 095, 283) could become two young objects with published extra light and one star with a likely neighbor in its glare.
- **A wider look for neighbors.** 022 and 185 pass the 12.5-arcsec check because their galaxies stand outside it, at 13.0 and 18.5 arcsec, and WISE's spots at 22 micrometers are 12 arcsec wide. Asking for "an AllWISE source at least 1 mag brighter at 12 micrometers within 25 arcsec" would catch exactly these two among the 24, and 137, 156 and 181 among the other 68 survivors.
- **Hephaistos D and E** could count as answered. The page says for D that "high-resolution VLA/e-MERLIN + JWST/MIRI imaging is needed" and calls E unresolved. Webb's pictures, published in July, show a galaxy about 1 arcsec from each that makes the extra light ([Zackrisson and others 2026](https://arxiv.org/abs/2607.09460)); Ricardo Pinho's own page [spherex-hephaistos](https://skydex.org/spherex-hephaistos) cites it. The VLA shows a radio source 0.5 arcsec from D's galaxy ([Rodríguez 2026](https://arxiv.org/abs/2612.25796)). Whether it is the page's LoTSS source, 2.1 arcsec from that galaxy, we can't say.
- **Hephaistos F stays open.** [Rhys Sullivan's page](https://skydex.org/hz-hosts-300k-hephaistos-f) gives its extra 12-micrometer light to a galaxy 8.1 arcsec away; [spherex-hephaistos](https://skydex.org/spherex-hephaistos) finds in three tests that this doesn't fit. Our center, 2.1 ± 1.4 arcsec from the star, doesn't decide it.

## What this can't show

- What the second object at 283 is, and that it or the galaxy at 017 makes the heat.
- Whether 008 is young.
- For 008, 017, 095 and 283 the 12-micrometer center alone can't tell star from neighbor.
- The other 16 of the 24 we only checked for bright neighbors.

A second agent ran the measuring programs again and got the same numbers. Nobody has measured the pictures in another way. All numbers, tests and programs: README, attached.

Made with AI agents. No journal has reviewed it.
