---
parent: sixty-stars-pattern-przybylskis-star
id: two-hundred-thirty-one-more-stars
title: "Another 231 stars with the line pattern of Przybylski's Star, from a search of 20.7 million Gaia spectra"
kind: follow-up
author: "Misha Sychoff (@misha-sychoff)"
date: 2027-01-01
summary: "A separate search of 20.7 million Gaia spectra finds 264 stars with the pattern: 22 from this record's tables, with nearly the same strength, 8 from other Skydex records, 3 of probably another kind, and 231 new to Skydex. The new ones keep close to the plane of the Milky Way."
reproduce:
  command: cd findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars && python3 measure.py && python3 height.py
  files:
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/stars-264.csv
      label: "All 264 stars: positions, strengths, names, pulsations, where Skydex already has them"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/measure.py
      label: "Measures the strength again for 20 stars"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/measure.txt
      label: "Its output"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/spectra-21.csv
      label: "Gaia spectra of HD 101065, 20 stars and an ordinary star"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/height.py
      label: "Compares the distance from the plane of the Milky Way"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/height.txt
      label: "Its output"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/ordinary-3000.csv
      label: "3,000 random Gaia stars of the same range"
    - path: findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/two-searches.csv
      label: "The numbers in the chart"
  data_inputs: "Gaia DR4 low-resolution color spectra (BP/RP), averaged high-resolution spectra (RVS) and source table (ESA); Gaia DR3 source table for the comparison stars; TESS light curves (QLP); SIMBAD"
evidence:
  - label: "Spectra searched"
    value: "20,730,575 color spectra, then 2,130 high-resolution spectra"
  - label: "Stars with the pattern"
    value: "264; three of them are probably another kind"
  - label: "Ordinary stars that pass the same test"
    value: "0 of 9,458"
  - label: "In the tables of this record"
    value: "22 (17 of the 60, 5 of the 199); our strength is lower by 0.05 in the middle, scatter 0.07"
  - label: "In other Skydex records"
    value: "8"
  - label: "New to Skydex"
    value: "231, 141 of them with a strength of 0.6 or more"
  - label: "Not in SIMBAD under their Gaia number"
    value: "188 of 264"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/sixty-stars-pattern-przybylskis-star/code/two-hundred-thirty-one-more-stars/two-searches.csv", "x": "strength_sixty_stars_record", "y": ["strength_this_search"], "line": ["equal"]}
    mode: "scatter"
    x_label: "Strength in this record's tables"
    y_label: "Strength in our search"
    series:
      - label: "22 stars found by both searches"
        style: points
        points:
          [[0.428, 0.41], [0.442, 0.48], [0.504, 0.48], [0.534, 0.49], [0.587, 0.44], [0.643, 0.58], [0.664, 0.65], [0.682, 0.75],
           [0.737, 0.66], [0.738, 0.76], [0.741, 0.68], [0.783, 0.74], [0.822, 0.79], [0.888, 0.68], [0.916, 0.86], [0.932, 0.86],
           [0.94, 0.9], [0.961, 0.91], [1.075, 1.02], [1.093, 1.04], [1.294, 1.27], [1.4, 1.14]]
      - label: "equal strength"
        style: line
        points:
          [[0.428, 0.428], [1.4, 1.4]]
---

## Plain-language summary

**We post this list so that nobody has to search for these stars twice.** We looked for twins of Przybylski's Star on 23 December 2026, before this record appeared, and took another way. We didn't start from stars that ESA's programs misread. We went through the Gaia DR4 color spectra of all 20.7 million stars brighter than magnitude 14 in red light that have a clean spectrum and aren't extremely blue or red.

**264 stars show the pattern:**

- 22 are in this record's tables: 17 of the 60 and 5 of the 199 weaker ones. Both searches measure nearly the same strength.
- 8 are in other Skydex records.
- 3 are probably another kind of star. The full table says which.
- **231 are new to Skydex.** 141 of them have a strength of 0.6 or more, the limit of this record's main list.

**They are probably natural:** magnetic stars with a calm surface, where the star's own light lifts rare metals to the top. They aren't gathered in groups. Gaia gives a distance for 204 of the new ones. 74% of these lie within 10 degrees of the plane of the Milky Way, and half are closer to it than 128 parsecs. For ordinary stars with the same observed brightness, color and luminosity it is 55% and 166 parsecs. So most of them are probably fairly young.

## The ten strongest new stars with a clear spectrum

| Name | Gaia DR4 | RA, Dec (degrees) | G magnitude | Strength | Likeness | Missing blue light |
|---|---|---|--:|--:|--:|--:|
| – | 5600401341250825728 | 118.7684 -28.7099 | 13.1 | 1.67 | 0.74 | 0.87 |
| – | 3054053941708961920 | 114.3383 -7.7363 | 12.8 | 1.61 | 0.69 | 1.15 |
| – | 5608154822362005504 | 103.2240 -30.7031 | 12.6 | 1.51 | 0.51 | 0.37 |
| – | 872022367048225792 | 114.1852 +26.3315 | 12.4 | 1.33 | 0.74 | 0.66 |
| TYC 8599-832-1 | 5356787394618346880 | 152.6363 -53.0583 | 12.4 | 1.33 | 0.68 | 0.96 |
| TYC 8313-1079-1 | 5987542580872401920 | 237.7656 -47.9141 | 11.1 | 1.15 | 0.76 | 0.54 |
| – | 3057304132438236928 | 114.2697 -4.0577 | 12.2 | 1.13 | 0.67 | 0.70 |
| – | 3349554460540179072 | 88.6911 +15.8084 | 12.6 | 1.13 | 0.59 | 0.99 |
| TYC 8701-1391-1 | 5836603411371079936 | 239.8588 -55.1550 | 11.7 | 1.12 | 0.72 | 0.53 |
| Pul -3 250011 | 432361747664562816 | 45.2535 +42.3216 | 12.6 | 1.04 | 0.68 | 0.90 |

*Przybylski's Star has 1 in the last three columns. Clear: in the high-resolution spectrum the star's light is at least 20 times the noise. Positions are for the middle of 2017, as Gaia DR4 gives them. All 264 stars are in `stars-264.csv`.*

## How we searched

1. **Missing blue light.** Przybylski's Star lacks about a quarter of the light that an ordinary star of its color gives between 395 and 420 nm. We compared every color spectrum with ordinary stars of the same color and brightness, and of similar luminosity where the distance is known. 2,130 stars lack blue light in a similar way, at least about a fifth as much as Przybylski's Star.
2. **The small dips.** Gaia also has averaged high-resolution spectra from 846 to 870 nm. In this band we compared the dips of the 2,130 stars with those of Przybylski's Star. *Strength* says how deep the extra dips are (1: as deep as in Przybylski's Star). *Likeness* says how well the pattern agrees (1: exactly). A star counts if its strength is above 0.4, its likeness above 0.25, and the whole pattern stands out from the noise more than 8 times.

None of 9,458 ordinary stars passes the second step. We had looked at them before we set the limits, so this zero is no independent test.

## Weak points

- **We miss 43 of this record's 60 stars.** None of them got through our first step, which needs a clean color spectrum and a clear lack of blue light. Neither search is complete.
- **We didn't measure any element.** Other strongly magnetic stars look similar in this band.
- **38 of the 231 stars have a noisy high-resolution spectrum** (light below 15 times the noise). Trust them less.
- **New to Skydex doesn't mean unknown.** At least six of the 231 are already listed as chemically odd stars, such as HD 42075 and HD 258048. We asked SIMBAD and four catalogs (Renson and Manfroid, LAMOST, Skiff, VSX), and did no full literature search.

## Fast pulsations

17 of the 264 stars seem to pulse every 8 to 21 minutes in TESS images taken every 200 seconds. Three were already known, and a fourth is among the 11 in [this record](https://skydex.org/przybylski-pattern-stars-that-flicker). The other 13 are candidates. Light of a neighbor can mix in. And with only 432 images a day, a star that pulses n times a day looks the same as one that pulses 432 − n times.
