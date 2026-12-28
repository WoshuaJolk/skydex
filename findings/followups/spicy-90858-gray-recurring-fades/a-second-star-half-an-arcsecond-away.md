---
parent: spicy-90858-gray-recurring-fades
id: a-second-star-half-an-arcsecond-away
title: "SPICY 90858 has a hidden neighbour half an arcsecond away: the fades are deeper than measured, and still almost grey"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "When SPICY 90858 fades, the centre of its light moves up to 0.18 arcsec west. A constant star of about r = 20 sits about 0.5 arcsec away. In the deepest state it gives over a third of the r light. Without it the star fades to about 1/30, not 1/18. The fades stay almost grey."
reproduce:
  command: cd findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away && sh fetch.sh && python3 slope.py && python3 two.py && python3 joint.py && python3 check.py && python3 halpha.py && python3 chance.py
  files:
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/fetch.sh
      label: "Gets the images and tables"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/two.py
      label: "One-star and two-star fits of the VPHAS+ images, with field stars"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/two.txt
      label: "Output of two.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/two.json
      label: "Fit values read by the next scripts"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/joint.py
      label: "Neighbour from the Pan-STARRS shift; corrected depth and colour"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/joint.txt
      label: "Output of joint.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/check.py
      label: "Shift against field stars, bright-state colour, effect of the distance"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/check.txt
      label: "Output of check.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/halpha.py
      label: "H-alpha against r"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/halpha.txt
      label: "Output of halpha.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/slope.py
      label: "Measured colour slopes; Gaia BP and RP against G"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/slope.txt
      label: "Output of slope.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/chance.py
      label: "Chance of an unrelated star; Gaia BP and RP excess"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/chance.txt
      label: "Output of chance.py"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/det.csv
      label: "Pan-STARRS detections"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/field.tbl
      label: "Gaia DR3 field stars"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/gaia_visits.csv
      label: "Gaia DR4 visits"
    - path: findings/followups/spicy-90858-gray-recurring-fades/code/a-second-star-half-an-arcsecond-away/e_photometry.csv
      label: "Photometry of the entry, used again"
  data_inputs: "VPHAS+ images (ESO archive); Pan-STARRS DR2 detections (MAST); Gaia DR3 (IRSA copy) and DR4 epoch photometry (ESA, bulk files); photometry of the entry"
plot:
  mode: scatter
  x_label: "Brightness on that image (mag)"
  y_label: "Centre of the light, arcsec west of the Gaia position"
  series:
    - label: "Pan-STARRS g"
      color: "#16a34a"
      style: points
      points:
        - [17.817, 0.012]
        - [17.826, -0.005]
        - [17.919, 0.001]
        - [17.938, 0.012]
        - [17.942, 0.008]
        - [18.059, -0.018]
        - [19.203, 0.053]
        - [19.244, 0.074]
        - [19.273, 0.072]
        - [19.278, 0.025]
        - [19.858, 0.204]
        - [19.901, 0.113]
        - [19.959, 0.206]
        - [19.982, 0.115]
        - [20.045, 0.124]
    - label: "Pan-STARRS r"
      color: "#dc2626"
      style: points
      points:
        - [16.271, 0.012]
        - [16.275, 0.03]
        - [16.276, 0.019]
        - [16.284, 0.015]
        - [16.545, 0.008]
        - [16.548, 0.021]
        - [16.566, 0.002]
        - [17.906, 0.043]
        - [17.953, 0.051]
        - [17.966, 0.065]
        - [18.407, 0.08]
        - [18.414, 0.1]
        - [18.631, 0.159]
    - label: "Pan-STARRS i"
      color: "#7c3aed"
      style: points
      points:
        - [15.51, 0.017]
        - [15.52, 0.018]
        - [15.741, 0.028]
        - [17.789, 0.143]
        - [17.843, 0.119]
        - [17.869, -0.007]
        - [17.871, -0.009]
        - [17.896, 0.157]
        - [17.93, 0.145]
    - label: "Pan-STARRS z"
      color: "#ca8a04"
      style: points
      points:
        - [15.095, 0.026]
        - [15.186, 0.003]
        - [15.283, 0.024]
        - [15.293, 0.013]
        - [15.297, 0.012]
        - [17.488, 0.028]
        - [17.521, 0.112]
        - [17.539, 0.079]
        - [17.54, 0.13]
        - [17.556, 0.088]
evidence:
  - label: "Shift of the light centre, June 2018 (faint)"
    value: "0.18 arcsec west; field stars at most 0.05"
  - label: "Neighbour, distance"
    value: "about 0.48 arcsec west (0.4 to 0.6)"
  - label: "Neighbour, brightness"
    value: "g 21.1, r 20.1, z 19.5 mag (+- 0.3)"
  - label: "Its share of the r light, June 2018"
    value: "0.36 (0.29 to 0.43)"
  - label: "Deepest fade in r"
    value: "1/30 of the light (entry: 1/18)"
  - label: "Colour slope dg/dr, r brighter than 17.5"
    value: "1.05 measured, 1.08 +- 0.03 without the neighbour"
  - label: "H-alpha, June 2018"
    value: "no extra light seen"
---

The entry shows that this star fades again and again to 1/18 of its light, with almost no change of colour. I asked if all of this light comes from one star. **It does not. A second star sits about half an arcsecond west. It hides part of each fade. The star itself drops to about 1/30. The colour result of the entry holds: the fades are still almost grey.**

## Findings

**1. The light centre moves when the star fades.** This must happen if a constant star sits close by. When the main star is bright, it wins. When it is faint, the neighbour pulls the centre over.

| Images | State | Centre moves west by (arcsec) |
|---|---|---|
| Pan-STARRS r, 2012 to 2013 | bright (16.3 to 16.6 mag) | 0.00 to 0.03 |
| Pan-STARRS r, 2009 to 2010 | faint (18.4 to 18.7 mag) | 0.08 to 0.16 |
| VPHAS+ r, July 2017 | about 17.8 mag | 0.05 |
| VPHAS+ r and i, June 2018 | faint (r about 18.95) | 0.17 to 0.18 |

It goes back to zero when the star is bright, so it is not a motion of the star itself.

**2. The neighbour.** I fitted two stars to the five VPHAS+ images in r and i. The seeing was 0.64 arcsec in the best ones. The second star is 0.48 arcsec west on average (0.39 to 0.59 in single images).

| Band | Neighbour (mag) | 95% range |
|---|---|---|
| g | 21.1 | 20.7 to 21.4 |
| r | 20.1 | 19.8 to 20.5 |
| z | 19.5 | 19.1 to 20.1 |

These come from the Pan-STARRS shifts, for a distance of 0.48 arcsec. In i and y the shift is too noisy.

**3. The fades are deeper.**

| | As measured | Star alone |
|---|---|---|
| Brightest r | 15.92 | 15.95 |
| Typical faint level 2018 to 2019 | 18.90 | 19.36 (19.2 to 19.6) |
| Faintest r | 19.08 | about 19.65 |
| Faintest against brightest | 1/18 | about 1/30 (1/27 to 1/35) |

**4. The fades are still almost grey.** Above r = 17.5 the neighbour gives less than 10% of the light. There the slope dg/dr is 1.05 as measured, and 1.08 +- 0.03 without the neighbour. Over the full range it is 1.01 as measured, and 1.13 +- 0.09 without the neighbour. Normal fine dust gives about 1.4. So the entry is right that such dust does not fit. But "exactly 1.01 +- 0.02" is too precise for the star alone.

**5. No H-alpha light seen in the faint state.** VPHAS+ took H-alpha and r on the same night in June 2018. Against the field stars our star is 0.06 mag *fainter* in H-alpha, and the field stars scatter by 0.03. Strong infall on a young star usually makes H-alpha bright. This speaks against strong infall at that time. It does not exclude a young star.

## Controls

- **Field stars, same images, same fit.** Up to 9 stars fainter than G 15.5 per image. Their centres are off by 0.01 arcsec (middle value), and by 0.047 at most. Ours is off by 0.17 to 0.18 in r and i in the faint state.
- **One star or two.** In the two sharp r images a second star improves the misfit by 65 and 82. For field stars the middle values are 10 and 19. One of these field stars improves by 105 in one image, so I rely on the shift more than on this test.
- **Different telescopes agree.** Pan-STARRS (2009 to 2014) and VPHAS+ (2017, 2018) give the same direction and the same size.
- **Gaia agrees.** Gaia DR4 saw two peaks in 60% of its passes. BP plus RP light, compared with G, rises from about 1.6 to 2.5 when the star is faint. BP and RP use a wide window and take in neighbours. So Gaia BP and RP should not be used for the colour of the faint state.

## Limits

- Distance and brightness depend on each other. At 0.4 arcsec the neighbour has r = 19.9, at 0.6 arcsec 20.3.
- I assume that the neighbour is constant.
- I cannot say if the two stars belong together. An unrelated star this close is unlikely but possible: the field gives a chance of about 2 to 5%.
- The type of the star is still open. I did not test the infrared data, where the neighbour may also add light.

## Next steps

- A sharp image (adaptive optics or Hubble) would show both stars directly.
- A spectrum should be taken when the star is bright. In a faint state up to 40% of the red light would come from the neighbour.
- Use the shift as a tool: the more the centre moves, the deeper the true fade.
