---
id: shaya-olling-2011-wide-companions-gaia-dr4
name: "Gaia DR4 Finds 188 of 297 Likely Wide Companions From 2011 Close Together and Moving Alike"
short_description: "188 of 297 likely wide companions from 2011 are within 8 pc and 5 km/s; most of the widest fail"
claim: "Shaya and Olling (2011) searched Hipparcos for very wide companions within 100 pc and gave each candidate pair a probability. Of their 359 pairs with probability 0.9 or higher, Gaia DR4 can test 297: 188 are within 8 pc in space and 5 km/s in velocity, 54 are farther apart than 8 pc, and 55 differ in velocity by more than 5 km/s (in 21 of those, one star has a poor Gaia position fit, RUWE above 1.4). Pairs projected closer than 0.1 pc pass 109 times in 118; pairs projected 1 pc or more apart pass 34 times in 113, against 41 in 326 for listed pairs of the same width with a probability below 0.5."
claim_type: audit
kind: catalogue-test
uat:
  - "Wide binary stars"
  - "Proper motions"
  - "Stellar kinematics"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HIP 65477"
  - "HIP 65378"
  - "HIP 43970"
  - "HIP 44001"
summary_rows:
  - label: "Likely pairs that pass"
    value: "188 of 297"
    dim: "121 agree within 2 km/s"
  - label: "Projected closer than 0.1 pc"
    value: "109 of 118"
    dim: "0.1 to 1 pc: 45 of 66; 1 pc or more: 34 of 113"
  - label: "Farther apart than 8 pc"
    value: "54"
    dim: "55 more differ by over 5 km/s"
  - label: "Pairs given a probability below 0.5"
    value: "47 of 351"
    dim: "at 1 pc or more: 41 of 326, against 34 of 113 for likely pairs"
reproduce:
  command: "python3 findings/code/shaya-olling-2011-wide-companions-gaia-dr4/check.py"
  files:
    - path: findings/code/shaya-olling-2011-wide-companions-gaia-dr4/results.csv
      label: "Outcome for each of the 964 listed pairs"
    - path: findings/code/shaya-olling-2011-wide-companions-gaia-dr4/pairs_2011.csv
      label: "The 2011 pairs: probability, projected separation and radial velocities"
    - path: findings/code/shaya-olling-2011-wide-companions-gaia-dr4/dr4.csv
      label: "Gaia DR4 astrometry of the matched stars"
    - path: findings/code/shaya-olling-2011-wide-companions-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/shaya-olling-2011-wide-companions-gaia-dr4/check.py
      label: "Recomputes the separations, velocities and counts (Python with numpy, under a minute)"
  data_inputs: "VizieR J/ApJS/192/2, read at the IDIA mirror (vizier.idia.ac.za) on 2027-01-01; Gaia DR4 source table (ESA Gaia archive); HIP identifiers from SIMBAD"
credit:
  observed_by: "ESA Hipparcos and Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The pairs and probabilities are by Shaya and Olling (2011). Rescoring by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Hipparcos; Gaia DR4"
  release: "Hipparcos new reduction (2007); Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Shaya and Olling (2011, arXiv:1007.0425)"
    - "Gonzalez-Payo et al. (2023, arXiv:2301.01722) and their tables on VizieR J/A+A/670/A102"
    - "Kervella, Arenou and Thevenin (2022, arXiv:2109.10912) and their table of companions on VizieR J/A+A/657/A7"
    - "El-Badry, Rix and Heintz (2021, arXiv:2101.05282), text only"
    - "OpenAlex list of papers since May 2018 citing Shaya and Olling (titles read)"
    - "arXiv, Zenodo, web search and the Skydex index, 2027-01-01"
  result: "Much of the list has been tested before with Gaia EDR3 or DR3. Kervella et al. searched around Hipparcos stars out to 1 pc; 155 of our 297 testable pairs, all projected closer than 1 pc, are among their companions, and 136 of those pass here. Gonzalez-Payo et al. examined catalogued pairs wider than 1000 arcsec with Gaia DR3; their tables name the systems of 95 of our 297 testable pairs, and 158 of the 297 are that wide. El-Badry, Rix and Heintz (2021) catalogue Gaia pairs out to 1 pc; we did not cross-match it. We found no test of the whole list. We did not run Gaia DR3; for most pairs it would probably give similar numbers."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/shaya-olling-2011-wide-companions-gaia-dr4/chart.csv", "x": "projected_sep_pc", "y": ["velocity_difference_kms"], "by": "outcome", "log": "xy"}
    mode: "scatter"
    x_label: "Projected separation in 2011 (pc)"
    y_label: "Velocity difference with Gaia DR4 (km/s)"
    x_log: true
    y_log: true
    series:
      - label: "unclear"
        style: points
        points:
          [[6.29, 17.46], [3.5335, 19.29], [0.8023, 8.04], [3.2574, 6.9], [3.1359, 5.18], [4.2822, 17.35], [6.2577, 45.14], [1.281, 5.94],
           [0.0255, 9.32], [3.6186, 10.27], [0.0102, 24.63], [1.8525, 15.38], [0.4178, 22.12], [1.2717, 14.59], [0.3183, 14.41], [4.5585, 80.94],
           [0.0123, 14.34], [2.0824, 14.66], [3.1523, 15.8], [0.0238, 5.33], [1.707, 26.07]]
      - label: "wrong motion"
        style: points
        points:
          [[0.0207, 5.02], [5.9573, 25.85], [5.9586, 25.05], [1.1312, 7.06], [0.1108, 9.3], [2.4719, 8.07], [0.054, 12.78], [2.4216, 18.93],
           [4.3586, 13.5], [1.5086, 48.54], [1.3595, 29.99], [0.2409, 5.02], [3.2148, 25.98], [2.6831, 30.73], [0.0945, 5.77], [0.6397, 10.99],
           [5.0341, 17.61], [0.595, 7.86], [0.1822, 8.37], [2.6871, 6.77], [6.1577, 24.75], [0.0951, 5.04], [1.8039, 14.25], [0.0842, 9.5],
           [1.3487, 93.47], [0.9807, 22.64], [1.8743, 9.35], [1.2552, 19.49], [0.2895, 9.43], [1.5533, 32.52], [3.1676, 15.53], [1.9582, 6.71],
           [2.3399, 13.74], [0.2393, 5.21]]
      - label: "wrong distance"
        style: points
        points:
          [[6.7084, 13.73], [4.6375, 1.4], [0.1642, 25.62], [5.8017, 32.04], [0.9586, 8.48], [2.7386, 31.06], [3.367, 54.57], [0.7137, 24.86],
           [0.5261, 15.08], [0.5758, 15.18], [1.849, 280.51], [3.8401, 131.92], [1.6123, 40.48], [5.486, 6.05], [4.1732, 4.76], [1.3691, 18.99],
           [1.2623, 30.58], [0.7526, 8.06], [7.0484, 19.45], [0.6921, 18.3], [2.4171, 15.65], [6.0375, 44.31], [6.126, 36.5], [5.6815, 11.96],
           [6.276, 70.94], [2.7203, 30.27], [1.9632, 13.15], [0.8203, 21.69], [5.8275, 7.27], [5.4061, 1.77], [0.6304, 4.16], [2.5972, 6.58],
           [1.7648, 13.73], [1.4338, 29.6], [5.0594, 24.42], [1.3129, 9.35], [6.9932, 1.21], [1.0404, 18.3], [7.3934, 12.26], [6.4572, 33.49],
           [2.7346, 41.57], [4.1495, 20.67], [6.8215, 7.89], [6.4007, 7.77], [2.4306, 103.04], [2.1064, 12.15], [3.6203, 22.83], [1.4885, 13.26],
           [6.0085, 38.04], [7.1679, 10.26], [4.9607, 19], [6.2769, 8.17], [0.1087, 11.6], [1.9501, 47.34]]
      - label: "together"
        style: points
        points:
          [[0.018, 0.63], [0.0092, 0.51], [0.0066, 1.2], [0.0182, 0.19], [0.0493, 0.41], [2.3391, 1.52], [0.0058, 0.63], [5.7746, 0.61],
           [1.0193, 0.39], [0.8539, 3.58], [0.0836, 3.95], [0.0148, 1.22], [0.0661, 4.28], [2.089, 1.04], [1.8715, 2.09], [2.4863, 3.56],
           [2.1248, 4.75], [4.05, 3.42], [0.3689, 3.92], [0.0036, 0.9], [1.0114, 1.68], [0.0052, 4.49], [0.0132, 1.97], [0.0214, 0.26],
           [0.0096, 0.55], [0.0211, 0.65], [0.0507, 4.19], [0.9518, 2.32], [0.1032, 0.83], [1.5338, 0.33], [1.773, 1.02], [1.3915, 1.93],
           [0.908, 1.28], [0.9835, 2.55], [0.9258, 0.7], [0.0699, 0.55], [1.9869, 2.73], [0.0128, 0.64], [6.057, 3.57], [0.0884, 2.57],
           [0.0078, 2.98], [0.2256, 3.97], [0.0349, 0.96], [0.0436, 0.46], [0.0094, 2.35], [0.0111, 3.35], [0.0608, 3.06], [0.061, 4.7],
           [0.0256, 2.05], [0.0383, 2], [0.4182, 0.14], [0.0247, 2.25], [0.3968, 0.34], [0.3966, 0.58], [0.0078, 0.67], [0.7789, 3.11],
           [0.361, 2.78], [0.0457, 4.41], [0.2163, 2.25], [0.0118, 0.66], [0.0307, 1.48], [0.0216, 3.1], [0.0305, 0.23], [0.1174, 0.74],
           [2.4242, 4.33], [0.0518, 2.06], [0.0392, 0.57], [2.5071, 1.54], [0.0144, 0.32], [0.0465, 1.19], [0.7402, 1], [1.7331, 2.48],
           [0.7003, 0.45], [0.0678, 0.34], [0.0067, 0.37], [1.3691, 2.81], [0.0904, 3.4], [3.3713, 2.71], [3.6282, 1.67], [0.075, 0.22],
           [0.0135, 2.81], [0.0104, 0.33], [0.0421, 0.43], [0.019, 0.3], [0.3337, 0.48], [0.0138, 3.05], [0.3787, 1.19], [0.0292, 3.74],
           [0.0423, 0.52], [0.0091, 1.58], [0.0481, 4.5], [0.0814, 0.47], [0.0354, 0.6], [0.241, 0.51], [0.1371, 0.33], [0.0313, 1.81],
           [0.0073, 1.15], [0.0336, 0.29], [1.1158, 0.21], [0.1148, 1.34], [0.3693, 3.89], [0.0866, 1.45], [0.0313, 1.87], [0.0098, 1.55],
           [0.0247, 0.94], [0.0239, 2.36], [0.2308, 0.99], [0.6248, 0.12], [1.1909, 0.14], [0.0177, 0.93], [0.0133, 4.65], [0.1138, 0.84],
           [0.3762, 2.4], [0.0099, 0.59], [0.0623, 2.04], [0.988, 1.44], [0.01, 0.39], [2.1112, 2.38], [0.9884, 1.62], [1.8797, 1.06],
           [0.0207, 0.42], [0.02, 0.38], [0.1814, 2.8], [0.0636, 1.45], [0.0253, 0.39], [0.017, 1.28], [0.0177, 2.62], [0.5051, 1.34],
           [0.3102, 0.55], [0.2109, 0.51], [2.1103, 0.91], [2.8236, 0.86], [0.0069, 3], [0.0223, 0.59], [0.1745, 2.34], [0.3801, 1.02],
           [0.0135, 0.7], [0.0088, 1.7], [0.0758, 3.63], [0.1072, 2.44], [0.0072, 1.07], [2.5956, 3.95], [0.0104, 1.21], [2.6879, 1.75],
           [0.4189, 1.11], [0.0291, 1.8], [0.016, 0.21], [0.0123, 3.49], [0.0062, 0.86], [4.5958, 2.41], [0.1104, 1.04], [3.8132, 0.84],
           [0.0117, 1.47], [0.0103, 2.11], [2.7974, 2.07], [0.0239, 0.93], [0.0629, 1.94], [0.0112, 0.65], [0.0122, 1.34], [1.1484, 1.25],
           [0.0791, 0.23], [1.7506, 1.7], [0.0125, 1.19], [0.1097, 4.19], [0.0224, 1.97], [0.0304, 0.46], [0.0935, 2.08], [0.9952, 3.26],
           [0.0221, 0.69], [0.0137, 0.78], [0.1076, 0.62], [0.5091, 0.62], [0.0087, 0.5], [0.0338, 3.43], [0.1676, 3.9], [1.294, 2.81],
           [0.0128, 0.84], [0.0169, 0.4], [0.0662, 0.39], [0.1209, 2.25], [0.023, 1.16], [0.0238, 3.32], [0.0592, 1.79], [0.0172, 2.01],
           [0.1078, 3.79], [0.0699, 1.82], [0.0197, 2.71], [0.0234, 0.78]]
---

## Plain-language summary
Some stars travel through space together while being light-years apart. In 2011 astronomers searched for such pairs among nearby stars and said how likely each one was to be real. Gaia now gives the distance and motion of most of them much more precisely. The close pairs nearly all hold up. Most of the widest ones do not: the two stars are too far apart or are moving differently.

## Methods
A pair passes if the two stars are within 8 pc of each other in space and their velocities differ by 5 km/s or less. The rule was written down before matching, along with the condition that at least 70 per cent of the likely pairs must be testable; 83 per cent were. Velocity toward us came from Gaia DR4, or from the 2011 table where DR4 has none. Where only one star of a pair has it, we compared the motion across the sky after allowing for perspective. The written rule can also be read as using sky motion whenever DR4 lacks one of the two velocities; the counts are then 197 of 297 for likely pairs and 61 of 351 for the comparison, and the rule still passes.

"Likely" means a 2011 probability of 0.9 or higher. Pairs below 0.5 serve as a comparison.

## Results
Of 297 testable likely pairs, 188 pass, and 121 of them agree within 2 km/s. Of the 109 that fail, 54 are farther apart than 8 pc. Another 34 are close enough but move differently. The other 21 also move differently, but one of the two stars has a RUWE above 1.4. That means a poor fit to a single moving star, and a hidden companion is one possible cause; we call these unclear.

Of the 55 pairs that fail on velocity, 47 agree within 5 km/s in their motion across the sky and differ in the velocity toward us. A close companion can shift that velocity. This is likely for some of the nine failures closer than 0.1 pc, such as the known spectroscopic binary Zeta1 Lyrae.

The result depends strongly on the projected separation in 2011: 109 of 118 pairs closer than 0.1 pc pass, 45 of 66 between 0.1 and 1 pc, and 34 of 113 at 1 pc or more. Mizar and Alcor pass (0.34 pc apart, 3.4 km/s), as do 62 and 63 Cancri (0.25 pc, 2.3 km/s).

Pairs with probabilities from 0.5 to 0.9 pass 36 times in 152. Pairs below 0.5 pass 47 times in 351, or 13 per cent. The two headline rates, 63 and 13 per cent, should not be compared directly, because the comparison pairs are wider. None is closer than 0.1 pc. At equal width the rates are:

| Projected separation | Likely pairs | Comparison pairs |
|---|---|---|
| under 0.1 pc | 109 of 118 | none listed |
| 0.1 to 1 pc | 45 of 66 | 6 of 25 |
| 1 pc or more | 34 of 113 (30%) | 41 of 326 (13%) |

So some of the 34 widest pairs that pass may be unrelated neighbours or members of one moving group. Of the 47 comparison pairs that pass, 18 have velocities near those of the Ursa Major group, the Hyades or the young stars near the Sun, and only 4 are within 2 pc of each other. With 2 pc in place of 8, the counts are 148 of 297 for likely pairs and 4 of 351 for the comparison. That tighter rule was tried after the match and does not replace the first.

## Limits
- Passing means the stars are near each other and moving alike. It does not show that gravity holds them; pairs more than about 1 pc apart are unlikely to be bound and may be former companions or group members, as the 2011 authors discussed.
- 62 of the 359 likely pairs cannot be tested because DR4 gives no usable astrometry for one of the stars. They include pairs with very bright stars such as Capella and Fomalhaut.
- Orbital motion of pairs this wide is small beside 5 km/s: about 2 km/s for two Suns at the closest separation here. The pull of an unresolved third star can be larger. Some close pairs fail by little: Chi Ceti (HIP 8497) differs from HIP 8486 by 5.02 km/s.
- DR4 gives no RUWE for one of the stars in 16 of the 34 pairs counted as wrong motion, so a poor fit would go unnoticed there.
- We made no new search for companions that the 2011 work missed.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
