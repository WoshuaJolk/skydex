---
id: gaia-dr4-nineteen-star-groups
name: "Nineteen candidate star clusters in Gaia DR4"
batch_count: 19
short_description: "Nineteen small knots of faint stars, each drifting as one, that none of the cluster lists we checked contains"
claim: "Nineteen compact groups in Gaia DR4 hold 17 to 68 stars of one motion within 0.7 to 1.5 arcmin, where 0.9 to 22 are expected, and none of them is in CCATS (Hunt et al. 2026) or the other cluster lists checked. They are candidates: too few line-of-sight speeds exist to claim that any group is bound."
claim_type: candidate
kind: star-cluster-candidate
uat: ["Open star clusters", "Star clusters", "Proper motions"]
moving: false
discoverer: "Eric Magvas (@ericmagvas)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
  figure: "findings/assets/gaia-dr4-nineteen-star-groups/picture.webp"
  figure_caption: "Each map shows only stars that share the motion of one group. Blue: likely members. The photo shows Eric Michael Magvas 1."
coords:
  ra_deg: 292.1824
  dec_deg: 21.0261
  epoch_mjd: null
identifiers:
  - "Magvas 4 = S4-01 = Gaia DR4 5975506982964962176"
  - "Magvas 5 = S4-02 = Gaia DR4 5311727518326360448"
  - "Magvas 6 = S4-03 = Gaia DR4 3107004291398683264"
  - "Magvas 7 = S4-04 = Gaia DR4 2197839188920585600"
  - "Magvas 8 = S4-05 = Gaia DR4 2199801228749022080"
  - "Magvas 9 = S4-06 = Gaia DR4 4319222217584071552"
  - "Magvas 10 = S4-07 = Gaia DR4 5240459442376545920"
  - "Magvas 11 = S4-08 = Gaia DR4 4519969951060863744"
  - "Magvas 12 = S4-10 = Gaia DR4 5878337707282915328"
  - "Magvas 13 = S4-11 = Gaia DR4 5586961563943036288"
  - "Magvas 14 = S4-12 = Gaia DR4 5534582822862305024"
  - "Magvas 15 = S4-13 = Gaia DR4 1825492114493485056"
  - "Eric Michael Magvas 1 = S4-14 = Gaia DR4 2017964103154750592"
  - "Magvas 16 = S4-15 = Gaia DR4 5616740221467075712"
  - "Magvas 17 = S4-16 = Gaia DR4 5305282176844119680"
  - "Magvas 18 = S4-17 = Gaia DR4 4320826920448592896"
  - "Magvas 19 = S4-18 = Gaia DR4 2030626044704589696"
  - "Magvas 20 = S4-19 = Gaia DR4 2070026700254960768"
  - "Magvas 21 = S4-20 = Gaia DR4 3049421596140393728"
summary_rows:
  - label: "Stars of one motion per group"
    value: "17 to 68"
    dim: "0.9 to 22 expected"
  - label: "Other places as full"
    value: "none"
    dim: "3,000 tried in each field"
  - label: "Fit scores"
    value: "134 to 237"
    dim: "best of 152 shuffled skies: 86"
  - label: "Distance by parallax"
    value: "2.7 to over 10 kpc"
    dim: "9,000 to over 35,000 light-years"
  - label: "One speed"
    value: "four stars"
    dim: "-81 to -91 km/s, in Eric Michael Magvas 1"
reproduce:
  command: "python3 findings/code/gaia-dr4-nineteen-star-groups/groups.py FOLDER_WITH_GAIASOURCE_FILES"
  files:
    - path: findings/code/gaia-dr4-nineteen-star-groups/catalog.csv
      label: "The nineteen groups: place, motion, parallax, distance, size, counts, tests"
    - path: findings/code/gaia-dr4-nineteen-star-groups/members.csv
      label: "Gaia DR4 stars of each group with membership probability"
    - path: findings/code/gaia-dr4-nineteen-star-groups/groups.py
      label: "Joint fit, counts, control places, halves, crowding, color and faint-star tests"
    - path: findings/code/gaia-dr4-nineteen-star-groups/results.txt
      label: "Output of groups.py, group by group"
    - path: findings/code/gaia-dr4-nineteen-star-groups/shuffled_skies.py
      label: "The same scan of the real fields and of shuffled skies"
    - path: findings/code/gaia-dr4-nineteen-star-groups/shuffled_skies.txt
      label: "Output of shuffled_skies.py"
    - path: findings/code/gaia-dr4-nineteen-star-groups/faint_ps1.csv
      label: "Faint Pan-STARRS1 stars around twelve groups"
    - path: findings/code/gaia-dr4-nineteen-star-groups/faint_other.csv
      label: "Faint VPHAS+, VHS and VVV stars around four southern groups"
    - path: findings/code/gaia-dr4-nineteen-star-groups/pictures.py
      label: "Makes the pictures"
  data_inputs: "Public Gaia DR4 GaiaSource parquet files, the 48 regions named at the end of results.txt (all parts), https://cdn.gea.esac.esa.int/Gaia/gdr4/GaiaSource/"
credit:
  observed_by: "ESA Gaia mission; Pan-STARRS1 Surveys; ESO surveys VPHAS+, VHS and VVV"
  measured_by: "Gaia DPAC; the Pan-STARRS1, VPHAS+, VHS and VVV photometry teams; tables from VizieR"
  found_by: "Eric Magvas, with AI tools: Claude (Anthropic) found all nineteen in a blind search on 28 December 2026, tested them with separate programs and wrote this entry. Nine already stood, unreported, on lists of our earlier searches: seven on Claude's of 16 December, six on that of Codex (OpenAI) of 27 December, four of them on both"
data:
  survey: "ESA Gaia, with faint stars from Pan-STARRS1, VPHAS+, VHS and VVV"
  release: "Gaia DR4; Pan-STARRS1 DR1; VPHAS+ DR3; VHS DR5; VVV DR4.2"
  usage_rules: "Public archive data. Credit ESA/Gaia/DPAC, the Pan-STARRS1 Surveys, ESO and VizieR (CDS)."
known_check:
  date: "2026-12-28"
  sources:
    - "CCATS 26.1.0, Hunt et al. 2026 (arXiv:2612.39517, 23 December 2026): all 12,495 entries and 1,548,239 member rows, https://doi.org/10.5281/zenodo.25562149"
    - "Unified Cluster Catalogue, June 2026 (https://doi.org/10.5281/zenodo.20705026) and its working copy of October 2026, with about 90,000 entries of older lists, among them Hunt and Reffert 2023 and 2024, He et al. 2022, 2023 and 2026, Dias et al. 2021 and 2026, Cantat-Gaudin et al. 2020, Bica et al. 2019"
    - "AstroLink star catalogue, 42,274,805 stars, https://doi.org/10.5281/zenodo.24746797, and its new clusters, https://doi.org/10.5281/zenodo.24863117"
    - "Sharma and Shreya, version 1.2 of 28 December 2026, https://doi.org/10.5281/zenodo.25706242; Ramakrishnan, version 0.2 of 28 December 2026, https://doi.org/10.5281/zenodo.25713032; Withers, https://doi.org/10.5281/zenodo.25291091"
    - "VizieR (Harvard mirror): 28 older optical and infrared cluster lists and 25 Gaia-era lists asked within 4 arcmin of every place"
    - "arXiv since 2 December, new Zenodo records since 14 December and the Skydex index of 28 December 2026"
  result: "No entry with these places and motions, and none of the member stars is a CCATS member. The rows that VizieR's lists hold within 2 arcmin are stars of other clusters and groups, and the center of Theia 4936 near Magvas 15. AstroLink puts 65 of the member stars into structures of 10,000 stars and more, but names no group at these places. SIMBAD and NED did not answer on 28 December, so those checks are missing; SIMBAD was read on 16 December for Magvas 7 and Magvas 20 only and shows no cluster within 19 arcmin of them. Not found means not found in these places."
reported_to: "not yet"
---

## Plain-language summary
Stars born together can drift across the sky side by side for billions of years. We found nineteen small, faint knots of such stars, some 9,000 to more than 35,000 light-years away, that no cluster list we checked contains; few of their stars have a measured speed toward or away from us yet.

## Introduction
Hunt et al. searched Gaia DR4 for clusters and published CCATS, a catalogue of 12,495 entries, on 23 December 2026 ([arXiv:2612.39517](https://arxiv.org/abs/2612.39517)). Compact, faint groups in crowded or dusty fields are the hardest to find. These nineteen are of that kind, like [five we posted before](https://skydex.org/gaia-dr4-five-star-groups).

## Methods
A program looked for small crowds of one motion, without using color, in the third of the band within 15 degrees of the Milky Way's plane that our Gaia files cover. Of its twenty strongest crowds that no list held we dropped one, a clump beside NGC 7380. Separate programs then judged all twenty blind, mixed with five listed clusters and five chance crowds, and got all ten controls right. They fit place, size, motion and parallax together and count the stars against 3,000 other places of the same field. In 152 shuffled skies (312 square degrees in all), searched in a window around each group's motion and parallax, no chance crowd scored above 86; the nineteen score 134 to 237.

## Results
No other place is as full as the group of its field. The finder, Eric Michael Magvas, proposes the names. They are labels, not official; the files keep the S4 labels listed under identifiers.

|Group|l, b (deg)|Motion RA, Dec (mas/yr)|Distance by parallax (kpc)|Stars of this motion / expected|Also|
|---|---|---|---|---|---|
|Magvas 4|350.88, +1.31|-2.31, -4.52|3.0–4.1|24 / 1.7|C|
|Magvas 5|273.53, -3.44|-1.92, +1.83|8.1–13.5|40 / 2.1|none|
|Magvas 6|213.67, -2.36|-0.58, +0.14|6.9–10.3|37 / 5.5|C, F|
|Magvas 7|100.08, -0.02|-1.90, -2.36|4.1–5.0|36 / 4.8|C|
|Magvas 8|102.47, +2.78|-2.91, -1.85|6.3–9.4|41 / 6.2|C|
|Magvas 9|48.34, -0.15|-2.21, -4.90|4.4–6.2|35 / 7.5|C|
|Magvas 10|291.20, -3.74|-4.04, +1.74|over 8|43 / 5.3|C|
|Magvas 11|54.59, +4.52|-2.04, -4.04|over 10|33 / 2.2|C|
|Magvas 12|314.60, -1.03|-6.76, -2.76|8.0–14.2|37 / 7.3|C|
|Magvas 13|251.14, -6.65|-0.78, +1.74|8.2–12.7|24 / 2.1|none|
|Magvas 14|256.44, -4.51|-1.15, +2.03|7.4–11.2|36 / 4.2|C|
|Magvas 15|55.13, +0.33|-2.24, -4.57|4.5–6.2|64 / 21.6|C|
|Eric Michael Magvas 1|55.79, +1.66|-2.03, -3.62|7.0–11.2|27 / 2.4|V|
|Magvas 16|239.00, -3.22|-0.65, +1.19|4.9–8.2|24 / 1.1|C, F|
|Magvas 17|280.72, -5.59|-2.70, +2.12|8.2–14.6|31 / 5.1|C|
|Magvas 18|50.46, +0.20|-2.73, -7.28|2.9–3.8|20 / 1.4|C, F|
|Magvas 19|68.49, -0.49|-2.85, -5.80|4.6–6.4|68 / 13.9|C|
|Magvas 20|83.63, +1.16|-2.97, -4.78|2.7–3.1|27 / 2.7|C, F|
|Magvas 21|222.67, -3.20|-0.10, +1.19|5.1–6.7|17 / 0.9|none|

Distances are 1-sigma ranges with 0.02 mas allowed for systematic error, or 2-sigma lower limits. **C**: in color and brightness the stars differ from those of the same motion around them more than 95% of places without a crowd do (15 of 19 groups; luck alone would give one). **F**: another survey shows extra faint stars that have no Gaia motion (4 of 16 groups tested, chance 1.4% or less each). **V**: four stars share one speed within their errors, -81 to -91 km/s. In every group the brighter half of the stars predicts place and motion of the fainter half (chance 1 in 7,000 at most), and the reverse.

Pictures: [1](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-nineteen-star-groups/picture_1.webp), [2](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-nineteen-star-groups/picture_2.webp), [3](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-nineteen-star-groups/picture_3.webp), [4](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-nineteen-star-groups/picture_4.webp).

## Discussion
None of this proves a cluster. Gaia's motions and parallaxes picked the members; only colors, faint stars and a few speeds test them from outside, and Magvas 5, 13 and 21 have no such support. Magvas 12 is the weakest: stars of every motion are 1.5 times denser there than around it, its isolated stars scatter in motion by twice their errors, and its three speeds disagree. Magvas 11, 16, 19 and Eric Michael Magvas 1 also stand in richer spots (1.3 to 1.4 times), but their own excess is 5 to 22 times, too much for a gap in the dust. Known neighbors move differently: HSC 406, 5.5 arcmin from Magvas 9, by 0.75 mas/yr; Theia 4936, 1 arcmin from Magvas 15 but less than half as far from us, by 1.1; CCATS_2691, 15 arcmin from Magvas 13, by 0.23. In our judgment, not a calculation, one or two may turn out not to be clusters. Speeds of five or more stars per group would decide; the giants of Magvas 6, 13 and Eric Michael Magvas 1 are the easiest.
