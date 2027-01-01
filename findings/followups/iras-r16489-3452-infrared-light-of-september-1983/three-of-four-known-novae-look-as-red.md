---
parent: iras-r16489-3452-infrared-light-of-september-1983
id: three-of-four-known-novae-look-as-red
title: "Three of four known novae look as red as the light of August 1983, if it stood far away"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "On Harvard's red cameras three of four known novae are 1.0 to 1.4 magnitudes brighter than ordinary stars. The star-like light is 1.3, if all the dust of the map lies in front of it. So its color speaks less against a nova. Our dust test was missed: the color decides nothing."
images:
  figure: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/assets/three-of-four-known-novae-look-as-red/figure.webp
  figure_caption: "How much brighter in red than an ordinary star. Full dots count, rings don't. Below, the light of 4 August 1983 with no dust to much dust in front of it. Our own chart, drawn from the attached table"
evidence:
- label: "V1668 Cygni, days 42 and 51 after the outburst"
  value: "1.3 and 1.4 magnitudes brighter in red than an ordinary star"
- label: "V400 Persei, day 92; GQ Muscae, day 79"
  value: "1.2; 1.0"
- label: "V1500 Cygni, day 96"
  value: "-0.15, so not every nova does this"
- label: "The light of 4 August 1983, at most 30 days old"
  value: "1.3 ± 0.3 with all the dust of the map in front, 1.9 with half of it, 2.5 without any, 0.1 with twice as much"
- label: Our own measure of the dust
  value: "missed its test: scatter 0.142 at 15 places, 0.12 allowed"
- label: Did the star shine in other years?
  value: "not known: that test was missed, too, and we didn't look at the place then. We did later, see the entry"
reproduce:
  command: python3 findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/three-of-four-known-novae-look-as-red/check.py
  files:
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/three-of-four-known-novae-look-as-red/check.py
    label: "Counts the numbers and the marks again from the table (plain Python, no packages)"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/three-of-four-known-novae-look-as-red/lines.csv
    label: "Eleven photographs of six novae and the light: brightness, lines through the ordinary stars, scatter, and which ones count"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/three-of-four-known-novae-look-as-red/README.md
    label: "Columns, the tests in full, and what isn't counted again"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/three-of-four-known-novae-look-as-red/chart.py
    label: "Draws the chart"
  data_inputs: "Harvard's photographic plates, DASCH data release 7 (plates in lines.csv); Tycho-2; APASS; light curves of Strope and others 2010; dust of the novae from Schaefer 2022; dust map of Schlafly and Finkbeiner 2011. All public."
---

**We had called the star-like light of 4 August 1983 redder than expected for a nova. Now we measured known novae on the same kind of camera: three of four look as red, if our light stood far away. By our own rules the color still decides nothing.** The light may have been a nova. But there is one night only, and we know of no spectrum.

The camera is the "yellow" one of the last follow-up; Harvard files it as "red". Novae glow in the red light of hydrogen, and the camera seems to record it.

| | Days after the outburst | Brighter in red than an ordinary star |
|---|---|---|
| V1668 Cygni | 42 and 51 | 1.3 and 1.4 magnitudes |
| V400 Persei | 92 | 1.2 |
| GQ Muscae | 79 | 1.0 |
| V1500 Cygni | 96 | -0.15, so not brighter |
| **The light, all dust of the map in front** | at most 30 | **1.3** |
| The light, half of that dust | | 1.9 |
| The light, no dust | | 2.5 |

*Each value is good to about 0.3. The ordinary star has the same blue brightness and the color of a nova behind its dust.*

- **It fits if the star stood far away.** Then nearly all the dust in that direction lies in front of it and reddens it.
- **It doesn't if the star stood near.** With half the dust the light was redder than all four, by half a magnitude.
- **With twice the dust,** as for a star cluster beside it, it needs no extra red light at all.

## Two tests we missed

- **Dust.** We wanted to measure it ourselves, from the colors of the stars around. At 15 test places our values scattered by 0.142, and 0.12 was allowed. So we took the map's value, and by our rules the color decides nothing.
- **Other years.** Did the star shine at another time? Our test should have recognized two known red giants in Harvard's lists and found one. So we didn't look at our place. Later we did, after another test: see the entry.

## What speaks against reading more into it

- **Few novae.** Five photographs of four novae are the least our rules allowed. A nova can look like this; how many do, we can't say.
- **None was near its peak.** Our light was at most 30 days old: on 5 July it was still fainter than 13.4. Five photographs of days 20 to 35 show 0.6 to 1.5, but missed a mark.
- **The practice nova,** LW Serpentis, shows only 0.5. It doesn't count: our first program failed on it and was changed, before the rules were fixed.
- **The camera.** Of those that count, only GQ Muscae was taken with the same one, the others with its northern sister.
- **Any star with strong hydrogen light** would look like this.

A program chose the photographs from Harvard's lists, before any was measured.

## A trap in Harvard's lists

The final brightness (`magcal_magdep`) is a blue one, even on red plates: the color of the listed star is added. A new light has none and gets a neighbor's. We used `magcal_iso`, the plate's own. That is our reading, from 24 stars; we know of no document that says so.

## Sources

Dust of the novae: [Schaefer 2022](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/517/6150). [Elijah Chen's list](https://skydex.org/harvard-plate-colours) agrees that the plates are red.

This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
