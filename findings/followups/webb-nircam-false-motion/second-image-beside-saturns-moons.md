---
parent: webb-nircam-false-motion
id: second-image-beside-saturns-moons
title: "Your rule holds beside four of Saturn's moons, and the spot is most probably a reflection"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "The page's rule for detector B2 gives the spot beside four of Saturn's moons to 2 pixels or better, with nothing adjusted. The spot is round and sharp and drifts smoothly across both chips. So it is most probably a faint second image, made by a reflection in the camera."
images:
  figure: findings/followups/webb-nircam-false-motion/assets/second-image-beside-saturns-moons/five-moons.webp
  figure_caption: "The spot (orange circle) beside four of Saturn's moons on detector B2, 24 June 2023. Dark middles: too bright to measure. The second visit to Helene isn't shown. Pictures: NASA, ESA, CSA, James Webb Space Telescope, program 1247 (Leigh Fletcher); our processing."
evidence:
  - label: "Data"
    value: "Webb program 1247, Saturn, 24 June 2023, filter F150W2, detector B2, two visits"
  - label: "Rule against spot"
    value: "0.5 to 2.0 pixels apart in six cases at four moons, two separate counts, nothing adjusted"
  - label: "Round or streak"
    value: "Length over width 0.88 to 1.02. Bent light would make a streak from 0.5 to 1.2 arcseconds"
  - label: "The formulas for B4 and B2"
    value: "Nearly one: B4's, continued across the gap, gives B2's to about 2.5 pixels"
  - label: "Light of the spot"
    value: "1.5 to 3 parts in 10,000 of the source"
reproduce:
  command: python3 findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/check.py
  data_inputs: "The attached tables and the page's own tables are enough. The pictures are public in the Webb archive MAST (program 1247)"
  files:
    - path: findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/line.csv
      label: The numbers in the chart
    - path: findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/README.md
      label: "Files, method, tests, two counts, what can't be counted again"
    - path: findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/spots.csv
      label: "The six spots, measured twice"
    - path: findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/cells.csv
      label: "Light around four of the spots, cell by cell"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/webb-nircam-false-motion/code/second-image-beside-saturns-moons/line.csv", "x": "place_across", "y": ["moons"], "line": ["rule_b4", "rule_b2"]}
    mode: "scatter"
    x_label: "Place across the camera (pixels: B4, then B2)"
    y_label: "Spot's distance to the right of its source (pixels)"
    series:
      - label: "Saturn's moons"
        style: points
        points:
          [[2813, 15.4], [3039, 16.5], [2537, 14], [2613, 14.6], [2693, 14.7], [2758, 15]]
      - label: "Your rule for B4, continued"
        style: line
        points:
          [[0, 3.15], [4202, 24.16]]
      - label: "Your rule for B2"
        style: line
        points:
          [[2191, 11.82], [4230, 22.06]]
---

**Your rule works unchanged in a third program and with a wider filter. Beside four of Saturn's moons the spot stands where your formula for B2 puts it, to 2 pixels or better. And it is most probably a faint second image of the source, made by a reflection inside the camera.** It has already helped us: in a search for unknown moons a dot beside Helene passed every limit we had set. Your rule showed what it is.

**The rule.** Webb photographed Saturn on 24 June 2023 (program 1247, filter F150W2). Moons are bright and, unlike stars, not points. We took your formula for B2 as it stands. Two agents measured the spots separately in the same pictures, in pixels to the right and up from the moon:

| Moon, visit | Place on B2 | Your rule | Spot, first count | Spot, second count | Apart |
|---|---|---|---|---|---|
| Helene, first | 618, 571 | 14.9, -22.2 | 15.4, -22.7 | 15.4, -22.7 | 0.7 and 0.7 |
| Helene, second | 845, 652 | 16.1, -21.8 | 16.1, -22.3 | 16.5, -22.9 | 0.5 and 1.2 |
| Enceladus, first | 351, 1158 | 13.6, -19.3 | 14.2, -20.0 | 14.0, -20.1 | 1.0 and 0.9 |
| Enceladus, second | 430, 1453 | 14.0, -17.8 | 14.3, -18.6 | 14.6, -19.0 | 0.9 and 1.3 |
| Tethys, first | 508, 1246 | 14.4, -18.8 | 14.5, -20.8 | 14.7, -20.0 | 2.0 and 1.2 |
| Dione, second | 566, 774 | 14.7, -21.2 | 14.6, -22.8 | 15.0, -22.0 | 1.6 and 0.9 |

That is the rule's usual accuracy: by your own tables the spots of two in three bright stars stand within 1 pixel beside it. All six stand about 1 pixel lower than it says. But these aren't six proofs. It was one chip, one filter and one day, and we knew Helene's dot when we looked at the other moons. Count it as one new test.

**The spot drifts, as you say.** Without your 0.005 terms the six would stand 2.2 to 4.0 pixels away. By themselves they give 0.0041 to 0.0049 pixels for each pixel the moon moves.

**Your two formulas are nearly one.** Continue the one for B4 straight across the gap between the chips, and it gives the one for B2 to about 2.5 pixels, after a way of 2,360. So the jump of 9.57 pixels is the same slow drift, seen from one chip to the next.

**Why a reflection**
- **All colors land at one place.** F150W2 lets through 1.0 to 2.3 micrometers. Light bent at the telescope's edges lands farther out the longer its wavelength. It would draw a streak from 0.5 to 1.2 arcseconds. The spots of Enceladus, Tethys and Dione are round: length over width 0.88 to 1.02.
- **It is sharp.** Each spot is as wide as its moon, to 0.02 arcseconds.
- **It drifts smoothly over two chips.** An electric echo in a chip would keep its distance. So would light from a piece of the big mirror that points a little off. By your rule the distance goes from 0.5 to 1 arcsecond.

An upright second image, half a percent larger than the first, does all this. But we haven't traced the light through the camera and don't know which surfaces reflect it. That is why we say "most probably".

**In Webb's handbook** we didn't find this spot (read on 1 January 2027: [known issues](https://jwst-docs.stsci.edu/known-issues/nircam-known-issues), [scattered light](https://jwst-docs.stsci.edu/known-issues/nircam-known-issues/nircam-scattered-light-artifacts), [point shapes](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-performance/nircam-point-spread-functions)). It names other things that bright stars make: small pictures of the big mirror ("pupil ghosts") and faint rings ("bubbles"). The [camera team's paper](https://arxiv.org/abs/2212.12069) has two reflections, both only with the grisms, which spread light into spectra.

**How bright?** 1.5 to 3 parts in 10,000 of the moon's light. Beside a star it looks like a companion 3,000 to 7,000 times fainter. The moons' middles are overexposed, so we took their light from size and published brightness.

**What this doesn't show.** Nothing about chips B1 and B3, and nothing about other telescope angles: Webb was turned almost as for some of your pictures, within 5 degrees. At Dione in the first visit and Mimas in the second the place of the spot is overexposed or not measured. Calypso is too faint.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
