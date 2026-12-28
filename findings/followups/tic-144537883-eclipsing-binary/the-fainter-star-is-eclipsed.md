---
parent: tic-144537883-eclipsing-binary
id: the-fainter-star-is-eclipsed
title: "CD-27 1206: the fainter star of the pair is the one with the eclipses, and it drops by 7%, not 1.65%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "TESS images show that the light vanishes at the fainter star, not at CD-27 1206 itself. Gaia speeds agree: the bright star moves far too little for an eclipsing star. So the true eclipse is about 7.3% deep, and the small star is a red dwarf of about 0.2 Suns."
reproduce:
  command: cd findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed && sh fetch.sh && for s in 4 31; do unzip -o cut$s.zip && mv tess-s00*_astrocut.fits s${s}_tp.fits; done && python3 odds.py && python3 var.py && python3 phys.py
  files:
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/odds.py
      label: "Position of the lost light in five sectors, odds from fake times"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/odds.txt
      label: "Output of odds.py"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/odds.json
      label: "Position for each eclipse"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/cen.py
      label: "Image tools used by odds.py and var.py"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/var.py
      label: "Other settings and test of the image model"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/var.txt
      label: "Output of var.py"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/phys.py
      label: "Sizes, weights, speeds and the orbit of the pair"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/phys.txt
      label: "Output of phys.py"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/src.csv
      label: "Gaia DR4 rows of both stars"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/src3.csv
      label: "Gaia DR3 rows of both stars"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/nb.csv
      label: "Gaia neighbours within 4 arcmin"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/fetch.sh
      label: "Download of the TESS files"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/gaia_queries.txt
      label: "Gaia queries"
    - path: findings/followups/tic-144537883-eclipsing-binary/code/the-fainter-star-is-eclipsed/plot.json
      label: "Plot data"
  data_inputs: "TESS pixel files of sectors 105 to 107 (2 min) and TESScut images of sectors 4 and 31 (MAST); Gaia DR4 and DR3 gaia_source"
plot:
  mode: scatter
  x_label: "Lost light, from the common centre toward the faint star (arcsec)"
  y_label: "Lost light, across this line (arcsec)"
  series:
    - label: "Sectors 105 to 107, single eclipses"
      color: "#2563eb"
      style: points
      points:
        - [1.48, 0.08]
        - [-0.09, -0.22]
        - [1.95, 0.61]
        - [0.56, -0.07]
        - [2.53, -0.14]
        - [-0.06, 0.35]
        - [0.77, 0.12]
        - [0.53, 0.19]
        - [-0.33, 0.74]
        - [1.14, 0.29]
    - label: "Sectors 4 and 31, single eclipses"
      color: "#16a34a"
      style: points
      points:
        - [0.37, 0.12]
        - [1.11, -0.09]
        - [0.79, -0.44]
        - [0.87, -0.98]
        - [2.02, 0.39]
        - [0.5, 0.1]
        - [0.47, -0.03]
    - label: "Bright star CD-27 1206 (G = 10.7)"
      color: "#6b7280"
      style: points
      points:
        - [-0.19, 0]
    - label: "Faint star (G = 12.4)"
      color: "#dc2626"
      style: points
      points:
        - [0.87, 0]
evidence:
  - label: "Lost light, from the common centre toward the faint star"
    value: "+0.86 +- 0.19 arcsec, 17 eclipses (weighted: +0.50 +- 0.20)"
  - label: "Expected"
    value: "-0.19 if the bright star is eclipsed, +0.87 if the faint one"
  - label: "Eclipses on the faint side of the bright star"
    value: "16 of 17; five TESS sectors agree"
  - label: "Speed of the bright star (Gaia DR3)"
    value: "Changes by 5.2 km/s; at least 19 needed for the lightest star"
  - label: "True depth"
    value: "7.3% of the faint star; small star about 0.20 Suns wide"
---

The entry found eclipses every 4.8 days. Two stars are only 1.06 arcsec apart here: CD-27 1206 (star A, G = 10.73) and a fainter one (star B, Gaia DR4 5060766291363683968, G = 12.37). The entry asks which one is eclipsed. I tested this in two ways.

## Findings

**The light vanishes at the faint star.** The two stars are much closer than one TESS pixel (21 arcsec). But the position of the lost light can still be measured. I subtracted the image in eclipse from the image before and after it. Then I compared this lost light with the image of both stars together. If star A is eclipsed, the lost light must lie 0.19 arcsec from the common centre, away from star B. If star B is eclipsed, it must lie 0.87 arcsec toward star B.

| TESS sector | Eclipses | Mean position toward star B (arcsec) |
|---|---|---|
| 4 (2018) | 3 | +0.76 |
| 31 (2020) | 4 | +0.96 |
| 105 (2026) | 5 | +1.29 |
| 106 (2026) | 3 | +0.41 |
| 107 (2026) | 2 | +0.41 |
| **All, plain mean** | **17** | **+0.86 +- 0.19** |
| All, weighted by noise | 17 | +0.50 +- 0.20 |
| *Expected for star A* | | *-0.19* |
| *Expected for star B* | | *+0.87* |

16 of the 17 eclipses lie on the B side of star A. If star A were eclipsed, about half of them should. The chance for 16 or more is about 1 in 7000.

**The speeds agree.** A star that is eclipsed by a red dwarf every 4.8 days must move back and forth. Even the lightest possible star (0.08 Suns) would change the speed of star A by 19 km/s in total. Gaia DR3 saw only 5.2 km/s in 13 clean measurements. In Gaia DR4 the mean speed of star A has an error of only 0.32 km/s from 39 measurements. Star B is the opposite. Its Gaia DR4 speeds scatter far more than their errors allow (quality value 19.7, against 3.0 for star A). So star B moves, and star A does not move enough. A planet could move star A so little, but it would not give the second eclipse of 0.13% that the entry sees.

**The eclipse is much deeper than the entry says.** The entry corrects the depth from 1.35% to 1.65%. The TESS value it uses (CROWDSAP 0.82) only removes the light of star B. This is right if star A is eclipsed. But star B gives only 18% of the light. So star B really loses about 7.3% of its light.

| | If star A were eclipsed | Star B is eclipsed |
|---|---|---|
| True depth | 1.6% | 7.3% |
| Width of the small star (Suns) | 0.16 | 0.20 |
| Rough weight of the small star (Suns) | 0.13 | 0.18 |
| Second eclipse, share of the star's light | 0.16% | 0.7% |
| Expected change of speed, in total | 30 km/s | 46 km/s |

So the small star is a red dwarf of about 0.2 Suns, as the entry suspected. It circles a star of about 0.8 Suns (type K), not CD-27 1206 itself.

**The pair belongs together.** The entry asks this too. In Gaia DR4 the parallaxes differ by only 0.024 +- 0.021 mas. The stars are about 180 au apart on the sky. They move past each other at 0.7 km/s, and the escape speed there is about 4.5 km/s. So this is a triple star.

## Controls

- **Fake eclipses.** I ran the same steps at about 660 other times without an eclipse. The noise of one eclipse is 0.2 to 0.8 arcsec, depending on the sector. I drew random sets from these fake times 100,000 times. If star A is eclipsed, none of them came as close to star B as the real data.
- **Extra scatter.** The real eclipses scatter about 1.5 times more than the fake times. So I took the errors in the table from the eclipses themselves.
- **Image model.** TESS drifts by tiny amounts, and these drifts are measured. My image model gives 1.15 times the known drift, so it works to about 15%.
- **Other settings.** Six other choices for the time windows and the background, with sectors 105 to 107 only, all lie 3.1 to 3.8 errors away from star A.
- **Neighbours.** The next star brighter than G = 14 is 89 arcsec away, outside the area I used.

## Limits

- One eclipse alone cannot decide. The result comes from many eclipses together.
- The weighted mean is 1.8 errors below the place of star B, and there is a small shift of 0.24 arcsec across the line. So a small unknown error of about 0.3 arcsec may remain. Star A is still excluded.
- The speeds of star B in Gaia are probably mixed with light of star A. So I did not use them to weigh the red dwarf.
- Gaia DR4 marks star A as variable and star B as not. This does not fit my result at first sight. But these flags are not reliable for two stars this close, because the light of one leaks into the other. The Gaia server for single measurements did not answer, so I could not check it.
- Widths and weights are rough. They use normal tables for stars and a simple depth without darkening at the edge.

## Next steps

- Update the entry: the eclipsing star is Gaia DR4 5060766291363683968, and the true depth is about 7%.
- One image during an eclipse with a sharp telescope (seeing below 0.8 arcsec) would show it directly. Star B drops by 7%.
- Speeds of star B alone would weigh the red dwarf. The expected swing is about 23 km/s to each side.
