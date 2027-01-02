---
id: oppenheimer-2001-white-dwarfs-gaia-dr4
name: "Gaia DR4 Finds 28 of 38 White Dwarfs Listed as Halo Stars in 2001 Fast Enough for That List"
short_description: "Gaia distances keep 28 of 38 fast white dwarfs above the 2001 limit; 14 move faster than 200 km/s"
claim: "Oppenheimer et al. (2001) listed 38 cool white dwarfs as members of the Galactic halo, using distances estimated from colour. With Gaia DR4 distances and proper motions and the same method, 28 of the 38 still move faster than their limit of 94 km/s in the plane of the Galaxy, 10 do not, and 14 move faster than 200 km/s. Passing 94 km/s does not by itself mark a halo star: in our model, stars of the thick disc picked the same way in 2001 would give 25 to 31 of 38 above 94 km/s, but at most about 1 above 200 km/s."
claim_type: audit
kind: catalogue-test
batch_count: 38
uat:
  - "White dwarf stars"
  - "Stellar kinematics"
  - "Proper motions"
  - "Milky Way stellar halo"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Gaia DR4 5006232026455470848"
summary_rows:
  - label: "Above 94 km/s"
    value: "28 of 38"
    dim: "36 of 38 with the 2001 distances and motions, by our code"
  - label: "Above 200 km/s"
    value: "14"
    dim: "thick-disc stars alone would give about 1 or none"
  - label: "Above 94 km/s whatever the radial velocity"
    value: "17"
    dim: "any value from -300 to +300 km/s"
  - label: "Distance, Gaia over 2001"
    value: "0.95 median"
    dim: "0.76 to 1.09 for the middle 68 per cent"
reproduce:
  command: "python3 findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/check.py"
  files:
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/listed.csv
      label: "The 38 stars: 2001 position, motion and distance, and Gaia DR4 values"
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/control.csv
      label: "142 other white dwarfs in the same part of the sky with the same motion limit"
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/rv_salim2004.csv
      label: "13 radial velocities from Salim et al. (2004)"
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/parallax_ducourant2007.csv
      label: "10 parallaxes from Ducourant et al. (2007)"
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/check.py
      label: "Recomputes the speeds and counts (Python with numpy, under a minute)"
  data_inputs: "Table 1 of Oppenheimer et al. (arXiv:astro-ph/0104293); Gaia DR4 source table (ESA Gaia archive); white dwarf catalogue of Gentile Fusillo et al. (2021) for the comparison stars"
credit:
  observed_by: "ESA Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The 38 stars and the speed test are by Oppenheimer et al. (2001). Rescoring by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Text of Oppenheimer et al. (2001), Salim et al. (2004, arXiv:astro-ph/0308126), Ducourant et al. (2007, arXiv:0704.0355) Bergeron et al. (2005, arXiv:astro-ph/0502350) and Kim et al. (2020, arXiv:2007.05153)"
    - "Torres et al. (2019, arXiv:1903.07362) and their tables on VizieR J/MNRAS/485/5573"
    - "OpenAlex list of papers since May 2018 citing Oppenheimer et al. (19 records, titles read)"
    - "arXiv, Zenodo, web search and the Skydex index, 2027-01-01"
  result: "Much of the list has been tested before. Torres et al. classified the white dwarfs within 100 pc from Gaia DR2; 29 of the 38 are in their table, 7 as halo, 19 as thick disc and 3 as thin disc. Ducourant et al. measured parallaxes for 15 of the stars, confirmed halo membership for 6, and with recalibrated distances kept 16 of the 38 as halo candidates. Salim et al. added radial velocities and photometry. Bergeron et al. argued that most are too warm to be called halo stars without an age. Kim et al. recover some of the stars in a Gaia DR2 halo sample. We found no paper that scores all 38 on the 2001 test with Gaia distances. Gaia DR3 gives the same outcome as DR4 for every star, so the counts could have been made from DR3."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/oppenheimer-2001-white-dwarfs-gaia-dr4/chart.csv", "x": "speed_2001", "y": ["speed_dr4"], "line": ["limit"]}
    mode: "scatter"
    x_label: "Speed with 2001 distance (km/s)"
    y_label: "Speed with Gaia DR4 (km/s)"
    series:
      - label: "Speed with Gaia DR4 (km/s)"
        style: points
        points:
          [[83.9, 86.8], [92.5, 86.5], [99.3, 101.6], [100.4, 88.2], [100.4, 107.9], [102.7, 98.2], [109.2, 95.6], [113.1, 82.6],
           [116, 77.3], [116.9, 81.9], [117.4, 80.4], [119.5, 115.6], [123.3, 75.2], [124.4, 111.5], [131.3, 118.5], [132.8, 109.7],
           [134.9, 109.6], [136.9, 204], [145, 295], [148, 212.3], [155.5, 142.6], [156.6, 45], [159.3, 163.3], [168.4, 84.6],
           [171.5, 127.2], [182.4, 299.6], [196.9, 220.5], [202.6, 304.9], [209, 95.8], [210.1, 173.2], [211.3, 207], [258.6, 311.8],
           [295.2, 311.3], [309.7, 328.8], [325.9, 277.8], [332.8, 358.7], [356.2, 395.8], [396.4, 327.9]]
      - label: "Limit of 94 km/s"
        style: line
        points:
          [[83.9, 94], [396.4, 94]]
---

## Plain-language summary
In 2001 astronomers found 38 faint dead stars moving quickly across the southern sky and proposed that they belong to the halo, the old, loose cloud of stars around the Galaxy. That mattered because such stars might make up part of the dark matter. Their distances were guesses from colour. Gaia has now measured them. Most of the stars are still fast. Fourteen are faster than almost any disc star; for the rest, speed alone does not decide.

## Methods
We used the 2001 recipe. The 2001 authors had no speeds toward us for these stars, so each was assumed to have no motion out of the plane of the Galaxy, and its speed in the plane was measured from 35 km/s behind circular rotation. The limit of 94 km/s is the authors' own: twice the spread of old disc stars, chosen to exclude 95 per cent of them. We used their solar motion (10.0, 5.25, 7.17 km/s). With their distances and motions our code puts 36 of the 38 above the limit.

The 38 were matched to Gaia DR4 by carrying each Gaia position back to the 2001 epoch. All have parallaxes, with a median error of 0.7 per cent, and none has a RUWE above 1.4. The rule, set before matching, was that the test counts if DR4 answers for at least 30 stars.

## Results
28 stars are above 94 km/s and 10 are below: WD0227-444, WD0100-645, WD0125-043, WD2259-465, LHS 1402, LHS 1274, WD2214-390, WD0045-061, WD2348-548 and LP 651-74.

As a comparison we took 142 other white dwarfs from the same part of the sky with the same lower limit on motion across the sky. 41 of them, 29 per cent, are above 94 km/s, against 74 per cent of the listed stars. The comparison is a weak one, since it draws on the stars left over after the 2001 selection.

A stronger one, added after the first match, is a model of a pure thick disc. It uses the same limit on motion, the same way of scoring, and the 2001 selection itself: a star is listed only if its speed is above 94 km/s when its distance is off by a random 20 or 30 per cent.

| Speed above | Gaia DR4 | Thick disc, selected as in 2001 | Thick disc, no speed selection |
|---|---|---|---|
| 94 km/s | 28 | 25 to 31 | 16 to 20 |
| 150 km/s | 16 | 3 to 7 | 2 to 4 |
| 200 km/s | 14 | about 1 or none | fewer than 1 |

So 28 of 38 is what a list of thick-disc stars would also give. The excess is at high speed, where the thick disc falls far short of the 14 stars above 200 km/s. This agrees with the DR2 work of Torres et al.: of the 29 stars in their table, the five above 200 km/s are all classed as halo, and only 2 of the other 24 are.

The assumption about the missing speed matters less than might be feared. For 17 of the 28, the speed stays above 94 km/s for any radial velocity from -300 to +300 km/s. Salim et al. measured radial velocities for 13 of the 38; using them, 10 of those 13 are above the limit, the same stars as without them. Taking 30 km/s off for the gravity of the white dwarf changes no outcome.

Ten parallaxes measured from the ground by Ducourant et al. agree with Gaia within 3 of their errors.

## Limits
- A high speed is not proof of halo birth. Age and composition are separate tests, and we made none.
- We make no statement about the density of such stars or about dark matter. The 2001 sample was chosen by motion, colour and brightness, and the 10 stars that fall out would change the count used for a density.
- The thick-disc numbers depend on the velocity spread assumed. Three choices are in the script, two published and one rounded. The model leaves out the 2001 colour cut and assumes the stars fill space evenly.
- Except for the 13 stars above, the speeds rest on the assumption of no motion out of the plane.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 38, the number of objects that carry the finding. Nothing else changed.
