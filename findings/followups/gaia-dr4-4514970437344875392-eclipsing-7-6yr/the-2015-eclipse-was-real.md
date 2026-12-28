---
parent: gaia-dr4-4514970437344875392-eclipsing-7-6yr
id: the-2015-eclipse-was-real
title: "Gaia DR4 4514970437344875392: WISE saw the eclipse of October 2015 too, so the period of 7.6 years holds"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry has one full eclipse (2023) and one faint Gaia visit (2015). WISE saw it 0.18 mag too faint two days after that visit, as in 2023. None of 127 neighbours does this. If the two eclipses are alike, the period is 2,754 to 2,772 days, with the next one in November 2030."
reproduce:
  command: cd findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real && sh fetch.sh && python3 neigh.py && python3 per.py
  files:
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/neigh.py
      label: "WISE light of the star and 127 neighbours"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/neigh.txt
      label: "Output of neigh.py"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/per.py
      label: "Period from both eclipses; test of two plain stars"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/per.txt
      label: "Output of per.py"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/wise.tbl
      label: "WISE measurements of the star"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/gaia_visits.csv
      label: "Gaia DR4 visits in G, BP and RP"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/gphot.py
      label: "Reads the Gaia visits from the bulk files"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/quad.py
      label: "Sky cell of a Gaia number"
    - path: findings/followups/gaia-dr4-4514970437344875392-eclipsing-7-6yr/code/the-2015-eclipse-was-real/fetch.sh
      label: "Downloads"
  data_inputs: "ZTF DR24 measurements attached to the entry; NEOWISE single exposures (IRSA); Gaia DR4 epoch photometry (ESA, bulk files)"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse (2015 moved by 2,769 days)"
  y_label: "Fading (mag)"
  series:
    - label: "ZTF r, 2023"
      color: "#dc2626"
      style: points
      points:
        - [-43.59, 0.016]
        - [-38.63, -0.013]
        - [-27.65, 0.033]
        - [-17.63, 0.255]
        - [-14.65, 0.291]
        - [-10.62, 0.386]
        - [-8.64, 0.39]
        - [-5.62, 0.392]
        - [-3.62, 0.392]
        - [-1.64, 0.385]
        - [0.36, 0.405]
        - [2.37, 0.379]
        - [4.35, 0.391]
        - [12.34, 0.368]
        - [16.35, 0.272]
        - [18.34, 0.241]
        - [21.31, 0.168]
        - [21.36, 0.179]
        - [28.3, 0.023]
        - [30.35, -0.014]
        - [33.3, -0.009]
        - [34.36, 0.012]
        - [38.3, 0.012]
        - [40.18, -0.009]
        - [42.35, 0.0]
        - [44.28, 0.006]
        - [49.36, 0.01]
        - [55.24, 0.001]
        - [58.28, -0.008]
    - label: "WISE 3.4 microns, 2023"
      color: "#2563eb"
      style: points
      points:
        - [-13.080000000001746, 0.159]
        - [-9.769999999996799, 0.202]
    - label: "WISE 3.4 microns, 2015"
      color: "#111827"
      style: points
      points:
        - [13.56, 0.186]
    - label: "Gaia G, 2015"
      color: "#16a34a"
      style: points
      points:
        - [11.08, 0.189]
        - [42.81, -0.011]
    - label: "Gaia BP, 2015"
      color: "#7c3aed"
      style: points
      points:
        - [11.08, 0.555]
        - [42.81, -0.019]
    - label: "Gaia RP, 2015"
      color: "#f59e0b"
      style: points
      points:
        - [11.08, 0.184]
        - [42.81, -0.0]
evidence:
  - label: "Fade in October 2015, WISE 3.4 and 4.6 microns"
    value: "0.186 +- 0.009 and 0.175 +- 0.004 mag"
  - label: "The same in the full eclipse of 2023"
    value: "0.202 +- 0.003 and 0.219 +- 0.006 mag"
  - label: "Gaia on 7 October 2015"
    value: "BP 0.56 +- 0.06, G 0.189, RP 0.184 mag"
  - label: "Period, if both eclipses have the same shape"
    value: "2,754 to 2,772 days; best 2,769 (entry: 2,754 to 2,780)"
---

The entry shows one complete eclipse of 59 days in spring 2023. Its period of about 7.6 years rests on one faint Gaia visit on 7 October 2015. One visit can be an error. So I looked for a second witness.

## Findings

**The eclipse of 2015 was real.** The space telescope WISE looked at the star on 9 and 10 October 2015, two days after Gaia. It took 15 exposures. The star was faint in both infrared bands:

| WISE visit | 3.4 microns | 4.6 microns |
|---|---|---|
| **October 2015** | **0.186 +- 0.009 mag** | **0.175 +- 0.004 mag** |
| April 2023, first part (star still fading in r) | 0.159 +- 0.012 | 0.181 +- 0.009 |
| April 2023, second part (full eclipse in r) | 0.202 +- 0.003 | 0.219 +- 0.006 |
| 19 other visits, 2014 to 2024 | within 0.014 | within 0.014 |

WISE saw the star in eclipse only these two times. The depths are nearly the same. This supports the entry: the two eclipses are of the same kind.

**The period.** I fitted one eclipse shape to 2015 and 2023. The Gaia visit of 7 November 2015 is normal, which excludes the beginning of the eclipse in October. WISE excludes the later part of the end. Together they allow 2,754 to 2,772 days. The best value is 2,769 days, because the star was slightly less faint in 2015 than in full eclipse. The entry gives 2,754 to 2,780. The next eclipse has its middle between 9 and 27 November 2030.

**The colours are strange.** The entry says only that Gaia saw more fading in blue than in red light. The Gaia values are:

| Light | Full depth | Light that was hidden |
|---|---|---|
| Gaia BP (2015) | 0.56 +- 0.06 mag | 40% |
| ZTF r (2023) | 0.39 | 30% |
| Gaia G (2015) | 0.19 | 16% |
| Gaia RP (2015) | 0.18 | 16% |
| WISE 3.4 microns | 0.20 | 17% |
| WISE 4.6 microns | 0.21 | 18% |

The entry explains the eclipse with a red giant that hides a smaller, hotter star. Then the depth should fall all the way into the infrared. But it falls only from r to RP, and then it stays the same or rises a little. Two stars with plain spectra (black bodies) do not fit this at all (chi2 97 for 5 values, with errors of 8%). Two ideas:

- The front star has strong dark bands in its red light, as very cool giants and carbon stars have. Then the hidden star looks brighter in r and BP than it should.
- The hidden star has warm dust around it, which adds infrared light.

I cannot decide between them with these data. A spectrum can.

## Controls

- **Neighbours.** I measured 127 steady stars within 7 arcmin in the same WISE visits. In October 2015 they scatter by 0.010 mag. None is as faint as the target, at 3.4 microns.
- **Same night.** The 15 exposures of 2015 span 1.2 days, and all of them are faint.
- **Gaia.** The faint visit has 8 good G measurements and is faint in G, BP and RP. So it is not one bad detector reading.

## Limits

- Only two eclipses are known. The period needs that both have the same shape and the same length.
- The best value of 2,769 days rests on a small difference between the WISE depths of 2015 and 2023. I trust the range more than the best value.
- The BP and RP depths come from one visit, in 2015. The r depth comes from 2023. If the eclipses differ, the colour table mixes two things. BP is faint and noisy.
- The star has a lot of dust in front of it. This moves the mean colour of the wide Gaia bands to the red.

## Next steps

- Take a spectrum now, and look for dark bands of a cool giant or of a carbon star. Take another one in the eclipse of November 2030. The difference is the spectrum of the hidden star.
- Measure the speed of the giant over some years. This gives the shape of the orbit.
