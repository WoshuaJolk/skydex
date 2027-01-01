---
parent: iras-r16489-3452-infrared-light-of-september-1983
id: star-like-light-on-4-august-1983
title: "A star-like light stood there on 4 August 1983, seven weeks before the infrared glow"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Three of Harvard's photographs by two cameras show a star-like light at the place on 4 August 1983, blue magnitude 12.2, yellow about 10.1. On 5 July it was dark. It may have been a nova, but it was redder than expected, and there is one night only. We know of no spectrum."
images:
  figure: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/assets/star-like-light-on-4-august-1983/figure.webp
  figure_caption: "What was seen at the place from 1982 to 1984. Top: Harvard's photographs; larger magnitudes are fainter. Bottom: the satellite IRAS. Our own chart, drawn from the attached tables"
evidence:
- label: 5 July 1983, blue
  value: "dark: no light brighter than 13.4"
- label: "4 August 1983, 09:00, blue"
  value: "a light of 12.2 (second measurement 12.4 to 12.5), 19 times the scatter of the grain"
- label: "4 August 1983, 09:47, yellow"
  value: "a light of about 10.1 (second measurement 10.0 to 10.5), 21 times the scatter of the grain"
- label: "4 August 1983, 09:05, yellow"
  value: "the light, too, but the picture lies crooked in the archive: it missed a mark and doesn't count"
- label: Judged without names
  value: "light on 4 August, none on 5 July; 7 of 7 known stars seen, 0 of 12 empty places"
- label: What it was
  value: "open. By our fixed rule too bright in yellow for a nova, by a little"
reproduce:
  command: python3 findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/check.py
  files:
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/check.py
    label: "Counts place, strength, brightness, days and the judge's answers again (plain Python, no packages)"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/README.md
    label: "Columns, the tests in full, and what the programs don't count again"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/photographs.csv
    label: "The photographs we looked at, with number, camera, time and word, and some of those we haven't"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/measured.csv
    label: "The light, known stars and 300 empty places on each of the four photographs"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/judge.csv
    label: "The judge's 23 answers with the key"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/infrared.csv
    label: "The satellite's four visits, from the entry"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/measure.py
    label: "Measures the photographs (needs Harvard's pictures, which aren't attached)"
  - path: findings/followups/iras-r16489-3452-infrared-light-of-september-1983/code/star-like-light-on-4-august-1983/chart.py
    label: "Draws the chart"
  data_inputs: "Harvard's photographic plates, DASCH data release 7, plates dsb00878 to dsb01391 and dsr00625, dsr00626 as listed in photographs.csv; Gaia DR3; 2MASS; VSX; SkyBoT; dust map of Schlafly and Finkbeiner 2011. All public."
---

**On 4 August 1983 a star-like light stood at the place. On 5 July it was dark. On 25 September the satellite saw the infrared glow.** It may have been a nova that wrapped itself in dust. That isn't shown: we have one night only, we know of no spectrum, and the light was redder than expected.

Harvard's patrol cameras in New Zealand, two on one mount, photographed this sky.

| Photograph | Camera | What it shows |
|---|---|---|
| Four nights of 1982, 4 June 1983 | blue | dark |
| 5 July 1983 | blue | dark |
| **4 August 1983, 09:00 UT** | blue | **a light of magnitude 12.2** |
| **4 August 1983, 09:05** | yellow | **a light**, but the picture lies crooked in the archive and doesn't count |
| **4 August 1983, 09:47** | yellow | **a light of about 10.1** |
| 3 April (two), 10 April, 3 May, 27 May 1984 | blue | dark |
| 6 June, 4 and 18 July 1984 | blue | dark |

*Larger magnitudes are fainter. "Dark" means no light brighter than 13.4. A blue photograph of 12 June 1983 isn't fit to say. Harvard files the second camera as "red"; its stars fitted yellow light best.*

- **A star's image,** drawn out like the stars beside it. The last photograph was begun after the blue one had ended. So it was no speck and no short flash.
- **The same place:** 16h 52m 10.9s, -34° 57′ 49″, good to about 10 arcseconds, inside the satellite's error. Today's stars there are together about 100 times fainter.
- **So the infrared light was hardly a false signal.** That would have no reason to lie where a star-like light had stood 52 days before.

## How we tested it

The marks were fixed before we looked. The blue camera's rule recognized three of three known novae with two bright nights and found no light in 202 looks at empty places.

The yellow camera's first program failed in practice. Program and marks were rewritten before the exam. Then 3 in 1,000 empty places passed the bar. The picture of 09:05 missed a mark: it is shifted by 58 arcseconds in one direction, 45 were allowed.

Two more AI agents of the same model measured the light with programs of their own. Both found it on all three photographs.

## What speaks against a nova, and what else it could be

- **The color.** Blue minus yellow is about 2. Behind the dust on the map a nova would have about 1. By our fixed rule the light is a little too bright in yellow. But our yellow scale is rough, and there may be more dust.
- **By color alone a pulsating red giant would fit better.** It would still be there, as an infrared star of magnitude 1 to 4. The brightest within 30 arcseconds has 11.6 (2MASS).
- **An asteroid** is unlikely: none is known there for that hour, and the color doesn't fit.

We know of no report. Asked on 1 January 2027: 476 circulars of the astronomers' Central Bureau (spring 1983 to October 1986), the star lists VSX and GCVS, and Skydex. Harvard's own list holds the light, tied to a faint star 25 arcseconds beside it.

## What would settle it

The two British photographs named in the entry. Five of Harvard's blue photographs of April and May 1984 have been looked at since: dark on all four nights, so less than half of the light was left, if any.

## Sources

[Matt's entry](https://skydex.org/harvard-star-clock-and-site-errors) shows that the yellow photographs' times are right and their listed observatory is wrong. [Elijah Chen's](https://skydex.org/harvard-plate-colours) and [Alex Dowlen's](https://github.com/adowlen/dasch-haze) lists raise no doubt about color or night.

This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
