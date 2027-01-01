---
id: gaia-dr4-five-star-groups
name: "5 candidate star clusters in Gaia DR4"
batch_count: 5
short_description: "Five candidate star clusters in no list I checked, two of them perhaps 50,000 light-years away"
claim: "Five compact groups in Gaia DR4 hold 22 to 52 stars of one motion within 1 to 1.5 arcmin, where 4 to 14 are expected, and none of them is in CCATS (Hunt et al. 2026) or the other cluster lists checked. They are candidates: no line-of-sight speeds exist, so no binding is claimed."
claim_type: candidate
kind: star-cluster-candidate
uat: ["Open star clusters", "Star clusters", "Proper motions"]
moving: false
discoverer: "Eric Magvas (@ericmagvas)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
  figure: "findings/assets/gaia-dr4-five-star-groups/picture.webp"
  figure_caption: "Blue: likely members. Top: sky. Middle: motion. Bottom: brightness and color. The photo shows the first group, D0748, here called Magvas 1."
coords:
  ra_deg: 158.4226
  dec_deg: -61.9832
  epoch_mjd: null
identifiers:
  - "Magvas 1 = D0748 = Gaia DR4 5253776482355953536"
  - "Magvas 2 = Y1 = Gaia DR4 5253709309072503296"
  - "Gribble 1 = O = Gaia DR4 466574396294038144"
  - "Zawodny 1 = X2 = Gaia DR4 2017505258880241920"
  - "Magvas 3 = D1000 = Gaia DR4 5254917019515779200"
summary_rows:
  - label: "Magvas 1 (D0748), Carina"
    value: "40 stars"
    dim: "6.5 expected; farther than 10 kpc"
  - label: "Magvas 2 (Y1), Carina"
    value: "35 stars"
    dim: "6.5 expected; farther than 7 kpc"
  - label: "Gribble 1 (O), Cassiopeia"
    value: "22 stars"
    dim: "4.7 expected; 4.4 to 5.6 kpc"
  - label: "Zawodny 1 (X2), Cassiopeia"
    value: "24 stars"
    dim: "3.7 expected; 4.8 to 7.7 kpc"
  - label: "Magvas 3 (D1000), Carina"
    value: "52 stars"
    dim: "13.5 expected; 7.0 to 10.7 kpc"
reproduce:
  command: "python3 findings/code/gaia-dr4-five-star-groups/groups.py FOLDER_WITH_GAIASOURCE_FILES"
  files:
    - path: findings/code/gaia-dr4-five-star-groups/catalog.csv
      label: "The five groups: place, motion, parallax, size, counts"
    - path: findings/code/gaia-dr4-five-star-groups/members.csv
      label: "Gaia DR4 stars of each group with membership probability"
    - path: findings/code/gaia-dr4-five-star-groups/groups.py
      label: "Joint fit, counts, control places, dust, crowding and color tests"
    - path: findings/code/gaia-dr4-five-star-groups/results.txt
      label: "Output of groups.py; every number of the entry"
    - path: findings/code/gaia-dr4-five-star-groups/blind_scan.py
      label: "Blind scan of the fields and of shuffled skies"
    - path: findings/code/gaia-dr4-five-star-groups/blind_scan.txt
      label: "Output of blind_scan.py"
    - path: findings/code/gaia-dr4-five-star-groups/phot.csv
      label: "DECaPS2 and Pan-STARRS1 g, r, i for the dust-free color test"
    - path: findings/code/gaia-dr4-five-star-groups/faint_X2.csv
      label: "Faint Pan-STARRS1 stars around X2"
    - path: findings/code/gaia-dr4-five-star-groups/pictures.py
      label: "Makes the pictures"
  data_inputs: "Public Gaia DR4 GaiaSource parquet files 02333, 03033, 31333, 33111, 901132, 901133, 901301, 901303, 901310, 901312, 901321 and 90133 (all parts); CCATS clusters.parquet, https://doi.org/10.5281/zenodo.25562149, to label the blind scan"
credit:
  observed_by: "ESA Gaia mission; DECaPS2 (DECam, Blanco 4 m telescope); Pan-STARRS1 Surveys"
  measured_by: "Gaia DPAC; the DECaPS2 and Pan-STARRS1 photometry teams"
  found_by: "Eric Magvas"
data:
  survey: "ESA Gaia, with DECaPS2 and Pan-STARRS1 colors"
  release: "Gaia DR4, DECaPS2, Pan-STARRS1 DR1"
  usage_rules: "Public archive data. Credit ESA/Gaia/DPAC, the DECaPS2 team (NOIRLab) and the Pan-STARRS1 Surveys."
known_check:
  date: "2026-12-28"
  sources:
    - "CCATS 26.1.0, Hunt et al. 2026 (arXiv:2612.39517, December 23, 2026): all 12,495 entries and 1,548,239 member rows, https://doi.org/10.5281/zenodo.25562149"
    - "Unified Cluster Catalogue, June 2026 (https://doi.org/10.5281/zenodo.20705026) and its working copy of October 2026, with about 90,000 entries of older lists, among them Hunt and Reffert 2023 and 2024, He et al. 2022, 2023 and 2026, Dias et al. 2021 and 2026, Cantat-Gaudin et al. 2020, Bica et al. 2019"
    - "AstroLink star catalogue, 42,274,805 stars, https://doi.org/10.5281/zenodo.24746797, and its new clusters, https://doi.org/10.5281/zenodo.24863117"
    - "Sharma and Shreya, version 1.2 of December 28, 2026, https://doi.org/10.5281/zenodo.25706242; Ramakrishnan, December 27, 2026, https://doi.org/10.5281/zenodo.25674882; Withers, https://doi.org/10.5281/zenodo.25291091"
    - "VizieR (Harvard mirror): 23 older optical and infrared cluster lists within 10 arcmin (Bica, Dias, MWSC, FSR, DBSB, Kronberger, VVV and others) and 25 Gaia-era lists within 6 arcmin"
    - "NED within 2 arcmin of D0748 and Y1 (no galaxy or cluster); arXiv, Zenodo and the Skydex index of December 28, 2026"
  result: "No entry with these places and motions, and none of the member stars is a CCATS member. AstroLink puts 12 stars of O and one of X2 into structures of 190,000 stars and more, but names no group at either place. SIMBAD did not answer on December 28, so that check is missing. Not found means not found in these places."
reported_to: "not yet"
---

## Plain-language summary
Stars that were born together can drift across the sky side by side for a very long time. I found five small, faint knots of such stars that none of the cluster lists I checked contains, two of them perhaps 50,000 light-years away, but nobody has yet measured whether the stars of a knot also share one speed toward or away from us.

## Introduction
Hunt et al. searched Gaia DR4 for clusters and published CCATS, a catalog of 12,495 entries, on December 23, 2026 ([arXiv:2612.39517](https://arxiv.org/abs/2612.39517)). Compact, faint groups in crowded or dusty fields are the hardest for any such search, and these five are of that kind.

## Methods
D0748 and D1000 came from an automatic search that fixed 1,730 places with part of the stars and counted the rest there; O and X2 came from an earlier search of the northern Milky Way (December 15), and Y1 turned up during the checks. For each group I fitted place, size, motion and parallax together, compared the count with 3,000 other places in the same field, and looked at colors only afterwards. A blind scan of four one-degree fields, which was given only the parallax to look for, not the places or motions, found all five with fit scores of 119 to 229. In twelve shuffled skies the best crowd tight in motion scored 53; crowds broad in motion, as gaps in the dust make them, reached 195.

## Results
The finder, Eric Magvas, proposes the names Magvas 1, Magvas 2, Magvas 3, Gribble 1 and Zawodny 1. They are labels, not official names; the working labels in brackets are those of the files.

| Group | l, b (deg) | Motion RA, Dec (mas/yr) | Distance by parallax | Stars of this motion / expected | Fullest of 3,000 places | Separate check |
|---|---|---|---|---|---|---|
| Magvas 1 (D0748) | 287.50, -3.31 | -3.290, +1.961 | over 10 kpc | 40 / 6.5 | 18 | Its purest 17 stars follow one narrow color track; none of 1,000 random draws does as well |
| Magvas 2 (Y1) | 287.84, -2.65 | -3.309, +1.925 | over 7 kpc | 35 / 6.5 | 17 | 71 stars of any motion within 0.3 arcmin, 35 expected |
| Gribble 1 (O) | 137.24, +3.31 | -0.725, +0.122 | 4.4 to 5.6 kpc | 22 / 4.7 | 13 | Its ten brightest stars span only 0.1 mag in color (BP-RP 1.35 to 1.45) |
| Zawodny 1 (X2) | 116.97, +3.36 | -2.571, -0.621 | 4.8 to 7.7 kpc | 24 / 3.7 | 17 | 65 faint Pan-STARRS1 stars without Gaia motions, 39 expected; 1 of 5,000 places is as full |
| Magvas 3 (D1000) | 284.94, -2.97 | -4.417, +2.589 | 7.0 to 10.7 kpc | 52 / 13.5 | 30 | A color index that dust cannot change varies by 0.03 mag, but by 0.06 among outside stars of this motion |

Stars of other motions are no more common inside the circles than around them (0.91 to 1.11 times the expected number), so a gap in the dust does not explain the crowds. Distances are 2-sigma limits or 1-sigma ranges and allow for a systematic parallax error of 0.02 mas. If D0748 and Y1 circle the Galaxy with its disk, their motions put both near 16 kpc.

One picture per group: [D0748](https://raw.githubusercontent.com/dexes-org/skydex/main/findings/assets/gaia-dr4-five-star-groups/picture_D0748.webp), [Y1](https://raw.githubusercontent.com/dexes-org/skydex/main/findings/assets/gaia-dr4-five-star-groups/picture_Y1.webp), [O](https://raw.githubusercontent.com/dexes-org/skydex/main/findings/assets/gaia-dr4-five-star-groups/picture_O.webp), [X2](https://raw.githubusercontent.com/dexes-org/skydex/main/findings/assets/gaia-dr4-five-star-groups/picture_X2.webp), [D1000](https://raw.githubusercontent.com/dexes-org/skydex/main/findings/assets/gaia-dr4-five-star-groups/picture_D1000.webp).

## Discussion
None of this proves a cluster. The ordinary colors of Y1, X2 and D1000 follow no convincing single track, and the crowded stars of Y1 disagree in motion by twice their stated errors, although its ten isolated ones agree. The faint-star test that supports X2 shows no excess at O. In my judgment, which is not a calculation, one of the five may still turn out to be something other than a cluster. I left out a looser moving group, because it is another kind of find. Line-of-sight speeds of five or more stars per group would decide; three stars of O near G 16 and five of D0748 near G 17 are the easiest.

## Corrections
- 2027-01-01: my name now stands without the middle name.
- 2027-01-01: a clearer headline and title, "I" instead of "we", and dates and spelling in the American form. No number changes.
