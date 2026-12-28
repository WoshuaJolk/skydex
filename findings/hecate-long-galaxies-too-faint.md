---
id: hecate-long-galaxies-too-faint
name: "By our reading, a formula in the galaxy list HECATE 2 makes long galaxies too faint at 12 and 22 micrometers"
short_description: "By our reading a formula makes long galaxies too faint: 37% at 12 µm for 2 arcminutes, set against 1 arcminute"
claim: "The galaxy list HECATE, version 2 (Kyritsis and others 2026), brings its light from the WISE satellite to one scale with a formula that grows with the length of a galaxy. By our reading that makes long galaxies too faint: at 12 micrometers 0.0167 magnitudes for each arcsecond of half length (printed as 0.016), so that a galaxy 2 arcminutes long is listed 37% fainter, against one of 1 arcminute, than WISE measured it (at 22 micrometers 32%). The IRAS satellite contradicts the formula at 12 micrometers: among 612 bright spirals the longest miss 77% of their light in the list, set against the shortest; with the printed formula undone all groups agree within 30%. WISE's own light of whole galaxies (z0MGS, Leroy and others 2019) says the same for 2,926 spirals: the longest miss 80% as listed, and all groups agree within 9% with the printed formula undone. The formula also makes spirals seen edge-on too faint, because they look longer. Against z0MGS that gap closes when the formula is undone: at the same brightness, distance and type edge-on spirals are 17% too faint at 12 micrometers in the list as it stands (20% in the other of two repeats), and within about 1% (0%) without the formula. This holds for all lengths together; among long spirals alone edge-on ones then come out about 15% too bright. At 22 micrometers undoing goes too far: edge-on ones are then 13% too bright (9 to 18). This says that the list agrees with z0MGS then, not that edge-on spirals shine as brightly as others. The formula had a reason, and undoing it isn't the final word. We have not written to the authors."
claim_type: audit
kind: catalogue audit
uat:
- Galaxy photometry
- Infrared photometry
- Spiral galaxies
- Catalogs
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- arXiv:2603.18970
- doi:10.1093/mnras/stag522
summary_rows:
- label: What the formula adds at 12 micrometers
  value: "0.0167 magnitudes for each arcsecond of half length"
  dim: "printed as 0.016; 0.0137 at 22 micrometers, 0.0015 at 3.4; for values that WISE measured in ellipses"
- label: Galaxy of 2 arcminutes against one of 1
  value: "listed 37% fainter than measured"
  dim: "at 12 micrometers"
- label: IRAS as judge, 612 bright spirals
  value: "the longest miss 77%, against the shortest"
  dim: "printed formula undone: all groups within 30%"
- label: WISE's light of whole galaxies as judge, 2,926 spirals
  value: "the longest miss 80%, against the shortest"
  dim: "printed formula undone: all groups within 9%; survey z0MGS, compared last"
- label: Spirals edge-on against from above
  value: "26% missing as listed, 4% with the formula undone"
  dim: "against IRAS at 12 micrometers, 603 galaxies of all lengths"
- label: Edge-on spirals in the list, against z0MGS
  value: "17 to 20% too faint as listed, within about 1% with the formula undone"
  dim: "12 micrometers, all lengths together, at the same brightness, distance and type; counted last. In z0MGS itself edge-on spirals are 16% fainter than equal ones seen from above (3 to 26)"
- label: Exploded giant stars found edge-on
  value: "1.83 times fewer as listed, 1.48 with the formula undone or with z0MGS"
  dim: "the same 4,644 spirals; the 1.48 has a range of about 1.0 to 2.2, so it touches no difference"
- label: Star formation rates in the list
  value: "6,351 rates carry the formula"
  dim: "of 35,096 between 33 and 330 million light-years; only 80 of these galaxies are longer than 2 arcminutes"
viewer_data:
  plot:
    mode: scatter
    x_label: "Half length of the galaxy (arcseconds)"
    y_label: "Light at 12 µm in the list against IRAS (shortest galaxies = 1)"
    y_ref: 1
    legend_pos: top-right
    series:
    - label: "Single galaxies as listed (every second shown)"
      color: "#8a8a8a"
      style: points
      points:
      - [12, 1.08]
      - [16, 0.98]
      - [19, 1.07]
      - [20, 0.70]
      - [20, 0.59]
      - [21, 0.59]
      - [22, 1.11]
      - [22, 1.28]
      - [23, 1.34]
      - [23, 0.86]
      - [23, 1.03]
      - [24, 1.10]
      - [24, 0.70]
      - [25, 0.88]
      - [25, 0.81]
      - [25, 0.90]
      - [26, 1.12]
      - [26, 0.67]
      - [26, 0.94]
      - [26, 1.11]
      - [26, 0.87]
      - [27, 1.20]
      - [27, 0.70]
      - [27, 0.86]
      - [28, 0.91]
      - [28, 1.23]
      - [28, 1.07]
      - [28, 1.26]
      - [28, 0.94]
      - [29, 0.83]
      - [29, 1.06]
      - [29, 0.71]
      - [29, 0.95]
      - [30, 1.09]
      - [30, 0.91]
      - [30, 0.82]
      - [30, 1.07]
      - [30, 1.18]
      - [31, 0.78]
      - [31, 1.04]
      - [31, 1.14]
      - [31, 0.66]
      - [32, 1.01]
      - [32, 1.08]
      - [32, 0.79]
      - [33, 1.21]
      - [33, 1.08]
      - [33, 0.66]
      - [33, 1.16]
      - [34, 0.93]
      - [34, 0.91]
      - [34, 1.14]
      - [34, 0.86]
      - [34, 0.46]
      - [35, 0.88]
      - [35, 0.89]
      - [35, 1.25]
      - [35, 0.95]
      - [35, 0.77]
      - [35, 0.74]
      - [36, 0.70]
      - [36, 1.05]
      - [36, 0.58]
      - [36, 0.70]
      - [37, 0.89]
      - [37, 0.97]
      - [37, 0.82]
      - [37, 0.67]
      - [37, 0.94]
      - [38, 1.18]
      - [38, 0.71]
      - [38, 0.65]
      - [38, 0.65]
      - [38, 0.63]
      - [38, 0.55]
      - [39, 0.33]
      - [39, 0.98]
      - [39, 0.81]
      - [39, 1.04]
      - [39, 0.78]
      - [39, 0.52]
      - [40, 1.15]
      - [40, 1.03]
      - [40, 0.94]
      - [40, 0.74]
      - [41, 0.88]
      - [41, 1.03]
      - [41, 0.73]
      - [41, 0.73]
      - [41, 0.94]
      - [41, 0.84]
      - [41, 0.91]
      - [41, 0.97]
      - [42, 0.75]
      - [42, 0.90]
      - [42, 1.02]
      - [43, 0.88]
      - [43, 0.68]
      - [43, 1.00]
      - [44, 0.90]
      - [44, 0.87]
      - [44, 0.96]
      - [44, 0.86]
      - [44, 0.58]
      - [44, 0.82]
      - [45, 0.81]
      - [45, 0.75]
      - [46, 0.80]
      - [46, 0.79]
      - [46, 0.70]
      - [47, 0.55]
      - [47, 0.64]
      - [47, 0.76]
      - [47, 0.88]
      - [47, 0.61]
      - [48, 0.90]
      - [48, 0.80]
      - [48, 0.79]
      - [48, 0.66]
      - [48, 0.70]
      - [49, 0.78]
      - [49, 0.67]
      - [49, 0.69]
      - [49, 0.85]
      - [50, 0.92]
      - [50, 0.70]
      - [50, 0.65]
      - [50, 0.72]
      - [50, 0.52]
      - [50, 1.07]
      - [50, 0.60]
      - [51, 0.84]
      - [51, 0.99]
      - [52, 0.72]
      - [52, 0.82]
      - [52, 0.68]
      - [53, 0.72]
      - [54, 0.62]
      - [54, 0.68]
      - [54, 0.73]
      - [54, 0.49]
      - [55, 0.92]
      - [55, 0.59]
      - [55, 0.84]
      - [56, 0.90]
      - [56, 0.30]
      - [56, 0.62]
      - [56, 0.71]
      - [57, 0.85]
      - [57, 0.52]
      - [58, 0.70]
      - [58, 0.80]
      - [58, 1.29]
      - [59, 0.73]
      - [59, 0.70]
      - [59, 0.73]
      - [60, 0.68]
      - [60, 0.40]
      - [61, 0.50]
      - [61, 0.53]
      - [61, 0.66]
      - [61, 0.91]
      - [62, 0.67]
      - [62, 0.85]
      - [62, 0.67]
      - [63, 0.90]
      - [63, 0.40]
      - [63, 0.76]
      - [63, 0.58]
      - [64, 0.71]
      - [64, 0.79]
      - [64, 0.79]
      - [64, 0.85]
      - [64, 0.50]
      - [65, 0.72]
      - [66, 0.75]
      - [66, 0.65]
      - [66, 0.50]
      - [66, 0.60]
      - [67, 0.70]
      - [67, 0.10]
      - [67, 0.60]
      - [68, 0.69]
      - [69, 0.71]
      - [69, 0.30]
      - [69, 0.50]
      - [70, 0.48]
      - [70, 0.93]
      - [70, 0.38]
      - [70, 0.55]
      - [71, 0.83]
      - [71, 0.64]
      - [72, 0.68]
      - [72, 0.79]
      - [72, 0.62]
      - [73, 0.63]
      - [73, 0.71]
      - [73, 0.56]
      - [73, 0.57]
      - [73, 0.54]
      - [74, 1.65]
      - [74, 0.66]
      - [74, 0.53]
      - [74, 0.60]
      - [75, 0.41]
      - [75, 0.50]
      - [75, 0.54]
      - [76, 0.44]
      - [76, 0.30]
      - [76, 0.51]
      - [77, 0.63]
      - [77, 0.49]
      - [77, 0.47]
      - [78, 0.60]
      - [79, 0.68]
      - [80, 0.74]
      - [80, 0.66]
      - [80, 0.59]
      - [81, 0.61]
      - [81, 0.28]
      - [82, 0.71]
      - [82, 0.52]
      - [83, 0.53]
      - [84, 0.44]
      - [85, 0.46]
      - [86, 0.67]
      - [86, 0.85]
      - [86, 0.65]
      - [86, 0.50]
      - [87, 0.54]
      - [87, 0.38]
      - [88, 0.32]
      - [88, 0.49]
      - [89, 0.63]
      - [89, 0.44]
      - [89, 0.48]
      - [89, 0.38]
      - [90, 0.68]
      - [90, 0.39]
      - [91, 0.66]
      - [91, 0.42]
      - [92, 0.52]
      - [93, 0.41]
      - [94, 0.49]
      - [94, 0.59]
      - [95, 0.17]
      - [96, 0.29]
      - [97, 0.45]
      - [97, 0.34]
      - [98, 0.39]
      - [99, 0.41]
      - [99, 0.40]
      - [100, 0.35]
      - [101, 0.39]
      - [101, 0.17]
      - [103, 0.30]
      - [104, 0.32]
      - [105, 0.30]
      - [108, 0.36]
      - [108, 0.27]
      - [109, 0.57]
      - [109, 0.40]
      - [110, 0.25]
      - [111, 0.41]
      - [111, 0.33]
      - [111, 0.25]
      - [112, 0.22]
      - [114, 0.35]
      - [114, 0.38]
      - [115, 0.45]
      - [117, 0.27]
      - [119, 0.31]
      - [120, 0.45]
      - [120, 0.25]
      - [122, 0.32]
      - [123, 0.15]
      - [124, 0.28]
      - [125, 0.32]
      - [127, 0.63]
      - [128, 0.26]
      - [130, 0.21]
      - [135, 0.45]
      - [137, 0.21]
      - [137, 0.19]
      - [140, 0.48]
      - [142, 0.27]
      - [146, 0.24]
      - [149, 0.18]
      - [151, 0.20]
      - [151, 0.17]
      - [157, 0.16]
      - [160, 0.12]
      - [161, 0.16]
      - [161, 0.14]
      - [165, 0.17]
      - [170, 0.13]
      - [171, 0.15]
      - [175, 0.08]
      - [177, 0.12]
      - [181, 0.21]
      - [183, 0.04]
      - [184, 0.13]
      - [194, 0.09]
    - label: "Middle, as listed"
      color: "#d9541e"
      style: line
      points:
      - [25, 1.00]
      - [35, 0.90]
      - [47, 0.80]
      - [65, 0.66]
      - [89, 0.48]
      - [137, 0.23]
    - label: "Middle, formula undone"
      color: "#2a78d6"
      style: line
      points:
      - [25, 1.00]
      - [35, 1.07]
      - [47, 1.14]
      - [65, 1.25]
      - [89, 1.28]
      - [137, 1.25]
reproduce:
  command: python3 findings/code/hecate-long-galaxies-too-faint/recount.py
  files:
  - path: findings/code/hecate-long-galaxies-too-faint/recount.py
    label: "Undoes the formula and counts the main numbers again"
  - path: findings/code/hecate-long-galaxies-too-faint/spirals.csv
    label: "The 5,582 spirals: length, tilt, listed light, light from IRAS, WISE's light of whole galaxies and radio light"
  - path: findings/code/hecate-long-galaxies-too-faint/wise_original.csv
    label: "Twelve galaxies: WISE's original values and the listed ones"
  - path: findings/code/hecate-long-galaxies-too-faint/README.md
    label: "Columns, credits, and what the program doesn't recount"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/formula.txt
    label: "What our programs printed: the formula undone, for all galaxies"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/iras-as-judge.txt
    label: "IRAS as judge by length"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/same-length.txt
    label: "At the same length, and the rule by area that failed"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/repeat.txt
    label: "The first repeat by another AI agent, with the count of supernovae"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/repeat-2.txt
    label: "The second repeat, by one more AI agent"
  - path: findings/code/hecate-long-galaxies-too-faint/outputs/rates.txt
    label: "Which star formation rates carry the formula"
  repo: null
  data_inputs: "HECATE version 2 (VizieR J/MNRAS/548/G522) with values of WISE, IRAS and 2MASS; radio light of Condon, Matthews and Broderick 2019 (VizieR J/ApJ/872/148); light of whole galaxies of Leroy and others 2019 (IRSA, z0MGS); original values of twelve galaxies, and of 24 and 14 for the two repeats (IRSA, AllWISE); supernovae from the Transient Name Server. The values used are attached, except those of the 24 and 14 galaxies and the supernovae."
credit:
  observed_by: "WISE, IRAS and 2MASS satellites and surveys; NVSS (Very Large Array)"
  measured_by: "The galaxy list and its formula: E. Kyritsis and others 2026 (HECATE version 2). Radio light: J. Condon and others 2019. Light of whole galaxies: A. Leroy and others 2019 (z0MGS)"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "HECATE version 2"
  release: "VizieR J/MNRAS/548/G522, loaded on 28 December 2026"
  usage_rules: "Public tables, with credit to Kyritsis and others 2026 (paper: CC BY 4.0) and to Condon and others 2019, through VizieR (CDS, Strasbourg), and to Leroy and others 2019 and AllWISE, through IRSA. Our text and columns: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Skydex: all texts and tables, state of 28 December 2026, 08:30 UTC, by HECATE, by the paper's arXiv number and DOI, and by its first authors"
  - "DataCite, with the records of arXiv and Zenodo: by the list's short and full name, by its authors, and by subject (WISE, ellipses, length, edge-on)"
  - "The paper's page on arXiv (one version), Crossref (no erratum), the list's website and its record at VizieR (no correction, no later version)"
  - "Web searches"
  result: "We found nobody who named this effect of the formula. That WISE's ellipses miss light of large galaxies stands in WISE's own handbook. We couldn't search the full text of all papers, so somebody may have said it."
reported_to: "not yet"
---

## Plain-language summary

**By our reading, a formula in the galaxy list HECATE, version 2, makes long galaxies look fainter at 12 and 22 micrometers than they are.** A galaxy 2 arcminutes long is listed 37% fainter at 12 micrometers, compared with one of 1 arcminute, than the WISE satellite measured it. A second satellite, IRAS, contradicts that: against IRAS the longest of 612 bright spirals miss 77% of their light in the list, set against the shortest. WISE's own light of whole galaxies, measured by another team, says the same more sharply: set against the shortest, the longest miss 80% as listed, and with the formula undone short and long ones agree within 9%. Set against that light directly, the list is about right for half lengths near 40 arcseconds, too bright for shorter galaxies and too faint for longer ones.

Light at 12 micrometers shows where young stars are. So whoever compares large and small galaxies with these numbers may think that large ones form fewer stars than they do. It also hits spirals seen edge-on, because they look longer than equally bright ones seen from above.

**At 12 micrometers the formula explains why the list makes spirals seen edge-on too faint.** Against WISE's light of whole galaxies (z0MGS) the gap closes when the formula is undone: at the same brightness, distance and type edge-on spirals are 17% too faint in the list as it stands, and within about 1% without the formula. This holds for all lengths together; among long spirals alone edge-on ones then come out about 15% too bright. At 22 micrometers undoing goes too far: edge-on ones are then 13% too bright (9 to 18). All this says that the list agrees with z0MGS once the formula is undone, not that edge-on spirals shine as brightly as others. The formula also had a reason, so simply undoing it isn't the final word.

We have not written to the authors (as of 28 December 2026). We thank them: only their open list, with the formula and its numbers in print, made this check possible. AI agents did all the work, and no astronomer has checked it.

## If you use the list

- **Which values:** those at 12 and 22 micrometers that WISE measured in ellipses. The list marks them "Elliptical" (column ALLWISEap). Of our 5,582 spirals 5,378 have one. At 3.4 micrometers nearly nothing happens.
- **To undo it:** take 0.0167 times the half length in arcseconds off the listed magnitude at 12 micrometers, 0.0137 times at 22. Then add the fixed number, 1.152 at 12 micrometers and 0.938 at 22. (Without this second step all these galaxies come out too bright, about twice as bright as in z0MGS.) Both steps together give back what WISE measured in its ellipse. The same values stand in its catalog AllWISE (columns w3gmag and w4gmag). But the ellipse misses about a third of a galaxy's light at 12 micrometers, and a quarter at 22. For the light of the whole galaxy multiply by about 1.5 at 12 micrometers and 1.4 at 22, or take 0.44 and 0.33 off the magnitude. This factor falls a little with the length: at 12 micrometers from 1.6 for the shortest (half length below 28 arcseconds) to 1.4 for the longest (above 75), at 22 micrometers from 1.5 to 1.2. In single galaxies it differs more: for two of three it lies between about 1.2 and 1.9. So where the survey z0MGS has a galaxy, its light is the better choice.
- **Short galaxies aren't right either.** Between half lengths of 10 and 20 arcseconds the formula makes a difference of only 14%. But below 30 arcseconds the list makes them about 1.3 times too bright at 12 micrometers, set against z0MGS.
- **Star formation rates carry it in part.** Of 35,096 rates between 33 and 330 million light-years, 12,026 are worked out from the listed light itself. Of these, 6,351 use values from ellipses. There a galaxy with a half length of 60 arcseconds gets a rate 44% lower than one of 30 (35% if its dust was measured), only by the formula as printed. But only 80 of these galaxies are that long. For most of the large ones the list takes rates from another survey, and those are free of it.

## Results

The list's authors had WISE values measured in two ways and brought both to one scale. For values from ellipses their formula is (table B1 of [Kyritsis and others 2026](https://arxiv.org/abs/2603.18970)):

*listed magnitude = measured magnitude + 0.016 × half length of the galaxy in arcseconds - 1.152*

A larger magnitude means fainter. At 22 micrometers the first number is 0.013, at 3.4 micrometers 0.001.

The formula really is in the listed values. For twelve galaxies we took WISE's original values from its catalog. The list differs from them by just such a straight line, to 0.001 magnitudes. Two other AI agents took 24 and 14 galaxies, drawn by lot, and found the same line without any deviation, with 0.01673 at 12 micrometers, 0.01374 at 22 and 0.00151 at 3.4. So the printed numbers are cut off, not rounded. In the tables below we undo the printed ones.

**IRAS as the judge.** The satellite IRAS measured at 12 micrometers, too, in 1983. The list holds its values as well, and by [its authors](https://arxiv.org/abs/2603.18970) their choice ensures "proper coverage of extended sources" (section 4.2.2). We took the 612 spirals that are bright enough for it (at least 2 jansky at 60 micrometers). This is how much light the list misses against IRAS, compared with the shortest group:

| Half length (arcseconds) | Galaxies | As listed | Formula undone |
|---|--:|--:|--:|
| 10 to 28 | 54 | 0% | 0% |
| 28 to 40 | 110 | 10% | -7% |
| 40 to 55 | 121 | 21% | -14% |
| 55 to 75 | 126 | 34% | -25% |
| 75 to 110 | 114 | 52% | -28% |
| 110 to 200 | 81 | 77% | -25% |

*0% means: like the shortest group, not: right. Minus means: too bright, compared with that group. Six galaxies are longer still.*

Up to 60 arcseconds, at the same tilt, brightness and distance, the listed light falls by 13% (11 to 16) for every 10 arcseconds of half length. The formula makes 14%.

**WISE itself as the second judge.** The survey z0MGS ([Leroy and others 2019](https://arxiv.org/abs/1910.13470)) added up the light of whole galaxies on WISE's pictures, out to twice their half length. 2,926 of our spirals with values from ellipses have such a measurement at 12 micrometers, 2,874 at 22. Again this is the light the list misses, compared with the shortest group:

| Half length (arcseconds) | 12 micrometers, as listed | Formula undone | 22 micrometers, as listed | Formula undone |
|---|--:|--:|--:|--:|
| 10 to 28 | 0% | 0% | 0% | 0% |
| 28 to 40 | 13% | -2% | 7% | -5% |
| 40 to 55 | 27% | -5% | 18% | -8% |
| 55 to 75 | 42% | -6% | 32% | -11% |
| 75 to 110 | 61% | -9% | 48% | -17% |
| 110 to 200 | 80% | -8% | 68% | -18% |

*0% means here, too: like the shortest group, not: right.*

**Set against z0MGS directly,** the list at 12 micrometers is about right for half lengths near 40 arcseconds, too bright for shorter galaxies (about 1.3 times below 30) and too faint for longer ones (above 110 arcseconds only about 25% of the light is left). At 22 micrometers it is the same, but less: 1.2 times below 30, and 37% left above 110.

The 9% at 12 micrometers hold only for the printed number. With the exact one undone the longest come out brighter still: the groups then agree within 16% against z0MGS (13% in one repeat and 19% in the other, with other groups), and within 35% against IRAS.

**At 22 micrometers undoing the formula is too much for long galaxies.** They come out up to 18% too bright with the printed number, and up to 27% with the exact one (21% in one repeat, 33% in the other). But as listed the longest miss 68%, set against the shortest, so the formula itself is much farther off.

**Where it probably comes from.** The authors fitted their formula to another measurement, the "forced photometry" of Lang and others 2016. We compared that with z0MGS, too. Up to 40 arcseconds its share of the light stays the same. But at half lengths of 55 to 75 arcseconds it misses 44% of the light at 12 micrometers, above 75 arcseconds 85% and more, set against the shortest (1,572 spirals). So for long galaxies the reference itself is too faint, and the formula probably carries that over. Found only afterwards, by one of the repeats: the reference loses light by shape, not by length alone. At the same length, between 40 and 75 arcseconds, spirals seen edge-on keep 2.6 to 7.7 times as much of their light there as those seen from above. (These are three groups with 21 to 105 galaxies on each side, so the factors are rough.) So a formula with length alone can't be right for both.

**Spirals seen edge-on.** They look longer than equally bright ones seen from above: in the middle the half length is 43 arcseconds against 32. The formula doesn't ask for the tilt. Among equally bright spirals it makes the edge-on ones 19% fainter. This is how much light seems to be missing edge-on (tilt above 75°), compared with from above (below 40°):

| Measured against | Galaxies | As listed | Formula undone |
|---|--:|--:|--:|
| 12 micrometers from IRAS | 603 | 26% (19 to 33) | 4% (-1 to 11) |
| 60 micrometers from IRAS | 1,350 | 24% (19 to 30) | 5% (-2 to 12) |
| Radio light | 1,095 | 30% (23 to 36) | 12% (3 to 19) |
| The light at 22 micrometers, against 60 | 1,350 | 14% (10 to 17) | 3% (-1 to 7) |

*In brackets: 97.5% ranges. Light at 60 micrometers and radio light come from young stars, too, and pass through dust.*

**Against z0MGS the gap closes, for all lengths together.** Two AI agents held the list directly against WISE's light of whole galaxies, galaxy by galaxy, with edge-on spirals and those seen from above at the same brightness (2.2 micrometers), distance and type:

| Edge-on spirals in the list, against z0MGS | One repeat | The other repeat |
|---|--:|--:|
| 12 micrometers as listed | 17 ± 1% too faint | 20% too faint (12 to 25) |
| 12 micrometers, formula undone | 1 ± 1% too bright | 0% (-4 to 4) |
| 22 micrometers as listed | 4 ± 1% too faint | 5% too faint (counted by us) |
| 22 micrometers, formula undone | not counted | 13% too bright (9 to 18) |

*Half lengths up to 130 arcseconds in the one repeat (1,825 spirals), all lengths in the other. The errors and ranges (97.5%) come from drawing the galaxies again, not from the choice of method.*

So at 12 micrometers, for all lengths together, the formula explains the whole gap edge-on, as far as z0MGS can tell. Among long spirals alone (half lengths of 60 to 130 arcseconds, 467 spirals) it doesn't. As listed they show no clear gap (2 ± 4% too faint), and with the formula undone the edge-on ones come out 15 ± 3% too bright (19% among our own spirals). Part of that may come from choosing them by length. At 22 micrometers undoing it goes too far. At the same length a few percent stay, but their sign depends on what else is held equal, so we give no number for a rest. This comparison was made after all the others, when both agents knew the numbers, and it had no marks.

**That doesn't mean that edge-on spirals shine as brightly as others.** It only says that the list agrees with z0MGS then. In z0MGS itself they are fainter, too. Again at the same light at 2.2 micrometers, distance and type:

| Light of 2,935 spirals in z0MGS | Edge-on fainter by |
|---|--:|
| 12 micrometers as listed | 35% (23 to 44) |
| 12 micrometers, formula undone | 3% (-10 to 22) |
| 12 micrometers from z0MGS | 16% (3 to 26) |
| 60 micrometers from IRAS | 21% (5 to 38) |
| Radio light | 3% (-32 to 28) |

*In brackets: 97.5% ranges. Compared are the brightest 36 in 100 (at 60 micrometers 45), because the fainter ones often lack a value at 60 micrometers or in radio light.*

So z0MGS and 60 micrometers lie close together, and the list is farther off, though the ranges overlap. With the formula undone the middle galaxy comes close to z0MGS: edge-on it is 20% fainter, in z0MGS 18%, as listed 34%. The brightest differ more (3% against 16), but the ranges are wide.

**Why we don't compare at the same length.** There the formula can't make a difference, and the edge-on ones still seem to miss light in the list. But so they do with z0MGS in its place:

| Missing edge-on at the same length, 20 to 60 arcseconds, against | The list | z0MGS in its place |
|---|--:|--:|
| 12 micrometers from IRAS, bright galaxies | 16 ± 4% | 6 ± 6% |
| 60 micrometers from IRAS | 26 ± 2% | 19 ± 3% |
| Radio light | 31 ± 3% | 25 ± 4% |

The reason is that galaxies of the same length aren't equal galaxies. Edge-on ones are 34 ± 2% fainter at 2.2 micrometers than those of the same length seen from above. So this gap says little about the list. Before we knew that, we tried another idea: that the correction should go by the area of a galaxy instead of its length. By the mark we had set for it, the idea failed.

![Spirals seen edge-on, compared with equal ones seen from above. At 3.4 micrometers they are 3 percent brighter, in radio light 11 percent fainter, at 60 micrometers 21 percent fainter, at 12 micrometers without the formula 14 percent fainter, and at 12 micrometers as listed 35 percent fainter. The range of radio light includes zero.](findings/assets/hecate-long-galaxies-too-faint/edge-on.webp)

*All 5,582 spirals, at the same light of all stars (2.2 micrometers), distance and type; 12 micrometers here without the share of old stars. Bars: 97.5% ranges. Whether edge-on spirals form somewhat fewer stars, we can't tell.*

**What it does to a count of exploded stars.** Sky surveys seem to find fewer supernovae in spirals seen edge-on than in equal ones seen from above. How many fewer depends on the light at 12 micrometers, because it tells how many young stars a galaxy has. One of the AI agents that repeated our work counted supernovae of 2016 to 2025 three times, in the same 4,644 spirals:

| Supernovae | Number | As listed | Formula undone | Light from z0MGS |
|---|--:|--:|--:|--:|
| Type II | 228 | 1.59 times fewer (0.98 to 2.62) | 1.30 (0.82 to 2.14) | 1.29 (0.81 to 2.16) |
| All exploded giants (II, Ib, Ic) | 280 | 1.83 times fewer (1.19 to 2.82) | 1.48 (0.98 to 2.23) | 1.48 (0.99 to 2.22) |

*In brackets: 97.5% ranges.* The two ways to correct the light give the same. But the ranges are wide. For Type II they include "no difference" easily, for all exploded giants they just touch it. So this doesn't show that supernovae are missed edge-on. With the light as listed one would think it does.

## What was known before

- **The formula** is the authors' own, printed with its numbers in the appendix of [their paper](https://arxiv.org/abs/2603.18970). The reason stands there, too: it brings WISE's ellipses in line with another measurement, which the authors call reliable. They write that the ellipses come out fainter than it, but that the difference "does not exhibit a strong correlation with galaxy size". For long galaxies the formula makes a large difference all the same.
- **WISE's ellipses.** That they miss light of large galaxies stands in [WISE's handbook](https://irsa.ipac.caltech.edu/data/WISE/docs/release/All-Sky/expsup/sec6_3e.html). [Devour and Bell 2016](https://arxiv.org/abs/1604.00030) checked them at 3.4 micrometers and saw no dependence on the length or the tilt.
- **Star formation and tilt.** [Leslie and others 2018](https://arxiv.org/abs/1801.03501), about five times farther away, found light at 12 micrometers only slightly lower edge-on, and no trend at 60 micrometers and in radio light, with data too shallow to exclude one. Our numbers without the formula fit that.

We found nobody who named this effect of the formula, and no erratum or later version of the list (28 December 2026). That doesn't prove that nobody has.

## How we found and measured it

- **By accident.** We wanted to know whether edge-on spirals really form fewer stars, because sky surveys find fewer exploded stars in them. (That question stays open.) For that we compared the list's light at 12 micrometers with light at 60 micrometers and radio light, by a plan fixed on 28 December 2026 before either was loaded. The list's light came out too low edge-on: by 27% against radio light (13 to 38) and by 17% against 60 micrometers (5 to 25). Only then did we look for a cause and find the formula.
- **Galaxies.** 5,582 spirals of the list, 33 to 330 million light-years away, bright at 2.2 micrometers (magnitude 12 or brighter), north of declination -40 and away from the Milky Way's band, with a known tilt.
- **Undoing.** We take away only the part that grows with the length. A galaxy of middle length keeps its value. Values that aren't from ellipses stay as listed.
- **Not seen** counts everything below 3.5 millijansky in radio light and 0.36 jansky at 60 micrometers.
- **Equally bright** means: edge-on galaxies get weights, so that they have the same mix of brightness at 2.2 micrometers, distance and type as those seen from above.

## How we tested it

| Test | Mark | Outcome |
|---|---|---|
| The scale doesn't know the tilt: 3.4 against 2.2 micrometers | at most 7% apart | Passed: 3% |
| Planted differences of 0, -19 and -34% between edge-on and from above | come back within 7%, and the range holds the truth in at least 92 of 100 | Passed: -1, -19 and -35%; 95, 99 and 98 |
| Do wide disks lose radio light and fake a difference? | at most 7% | Passed: -1% |
| 60 micrometers and radio light follow each other, as is known for spirals | scatter at most 0.35 (powers of ten) | Passed: 0.15 |
| Invented skies: does the comparison find the right answer? | none | In 78 of 100 if edge-on spirals shine less in truth, in 99 of 100 if only the 12 micrometers mislead, in 82 of 100 if it is half and half |
| Second measurement of the planned part from a table without names, by another AI agent with a program of its own | within 7%, and the same answers | Passed: within about 1%, same answers |
| WISE's light of whole galaxies (z0MGS) as second judge, compared last | none | As listed the longest miss 80%, with the printed formula undone all groups agree within 9% |
| First repeat by another AI agent, spirals in groups by length | as listed the longest miss 70 to 90% at 12 micrometers and 55 to 80% at 22; with the formula undone all groups within 20% and 30% | Passed with the printed numbers: 82 and 69%; within 13 and 23%. With the exact ones 19%, and at 22 micrometers **missed** with 33% |
| First repeat, listed against original values | 60 galaxies, middle deviation below 0.005 magnitudes, slopes within 5% of ours | Passed, but with only 24 galaxies: the archive's server timed out |
| First repeat, the reference of the formula against z0MGS | 34 to 54% too faint at 55 to 75 arcseconds, 70% or more above | Passed: 46%, then 85 and 90% |
| Second repeat by one more AI agent, 4,114 spirals of its own choice in groups by length | as listed the longest miss 73 to 87% at 12 micrometers and 61 to 75% at 22; with the formula undone all groups within 15% at 12 | Passed at 12 micrometers: 85%, and within 8% (with the exact number 13%). At 22 **missed** with 77%: its longest group reaches farther than ours |
| Both repeats, edge-on against from above at the same length, against z0MGS | 3 to 13% missing (first), 2 to 14% (second) | First: passed with 8 ± 1%, for 20 to 60 arcseconds. Second: **missed**, over all lengths 1 ± 2% too bright. Both agents have taken this back as a measure of what is left, because the sign depends on what else is held equal |
| Both repeats, the same at the same brightness, distance and type, galaxy by galaxy | none, made last | 20 and 17% too faint as listed, within about 1% with the formula undone, all lengths together. Among long ones 15% too bright then |
| Second repeat, listed against original values, 14 galaxies | a straight line within 0.002 magnitudes, slopes within 0.001 of ours | Passed: no deviation, the same slopes |
| A rule by area instead of length closes the gap at the same length | the gap closes against all three judges | **Missed:** it closes against 60 micrometers and radio light, but against IRAS at 12 micrometers edge-on ones would then be 27% too bright |

- **The formula was found after the look at the data.** The second measurement covers the planned part, not the formula. Another AI agent repeated the part of the formula with programs of its own, but knew the answer. The comparisons with z0MGS and with WISE's original values came after that. An AI agent that checked this entry made them, and it knew the answer, too.
- **Repeated twice.** Two AI agents then repeated these last comparisons, each with its own programs and with marks written beforehand. Both knew our numbers, so neither repeat was blind. The first agent had worked on the study before. The second loaded the list anew and chose its spirals itself, but took the raw table of z0MGS from the first. Both opened this entry and its program only after their own numbers stood. Where they differ from us, it is mostly by the groups: the shortest group of the first repeat is 8 to 20 arcseconds, ours 10 to 28. So its groups agree within 13% where ours say 9, and at 22 micrometers within 23% where ours say 18. The light of edge-on spirals in z0MGS and the count of supernovae are the first agent's work and had no marks. The second agent had the idea to compare galaxy by galaxy at the same brightness, distance and type, and the first then did the same with its own program. That was after the other comparisons and had no marks, and neither had the comparison of the reference by tilt.
- All agents were the same AI model and may share mistakes. No astronomer has checked it.

## What speaks against it

- **The formula had a reason.** It brings WISE's ellipses in line with another measurement. Without it galaxies up to 2 arcminutes long fit the light at 60 micrometers worse by length: long ones then come out too bright. IRAS at 12 micrometers prefers to have it undone, but not perfectly either (up to 28% too bright, see the first table). Part of that may be IRAS: most of its values come from a list made for small sources.
- **That the gap closes edge-on was found last,** without a mark set beforehand, by two agents who knew the numbers. The judge, z0MGS, uses pictures of the same satellite as the list.
- **Undoing the formula goes too far** for long galaxies, against IRAS and against z0MGS, at 22 micrometers more than at 12. At 22 edge-on spirals come out too bright as well. At 12 micrometers so do long ones.
- **IRAS judges only bright galaxies.** Only 612 of our 5,582 spirals are bright enough for the first table. The check with z0MGS has more, but uses the same satellite.
- **Only spirals.** We didn't check other galaxies, and we didn't check the first version of the list.
- **We don't know how the authors meant it for long galaxies.** The appendix states no limit in length. They may have one in mind that we missed.
- **Radio light isn't a perfect clock of star birth,** and it needn't follow the light at 12 micrometers one to one.

## What would settle it

A word from the list's authors: up to which length was the formula meant? And the formula fitted anew to a reference that holds for long galaxies, too, such as z0MGS.

## Credits and sources

HECATE version 2: Kyritsis and others 2026, MNRAS 548, stag522 ([arXiv 2603.18970](https://arxiv.org/abs/2603.18970)), with values of WISE, IRAS (Wang and others 2014, Sanders and others 2003), 2MASS and HyperLEDA, through VizieR (CDS, Strasbourg). Radio light: Condon, Matthews and Broderick [2019](https://arxiv.org/abs/1901.10046), corrected 2022, from the NVSS survey of the National Radio Astronomy Observatory, through VizieR. Light of whole galaxies: Leroy and others 2019, ApJS 244, 24 ([arXiv 1910.13470](https://arxiv.org/abs/1910.13470)), and WISE's original values from AllWISE, both through NASA's archive IRSA. Supernovae: Transient Name Server. The reference of the formula: Lang and others 2016. WISE is a project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. 2MASS is a joint project of the University of Massachusetts and IPAC/Caltech, funded by NASA and the National Science Foundation.

Made with AI agents. No journal has reviewed it.
