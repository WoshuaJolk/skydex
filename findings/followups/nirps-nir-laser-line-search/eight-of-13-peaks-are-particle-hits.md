---
parent: nirps-nir-laser-line-search
id: eight-of-13-peaks-are-particle-hits
title: "Eight of the 13 open laser peaks are particle hits: ESO's raw pictures show it"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Ten of the 13 open peaks have public raw pictures. Eight are particle hits on the camera, shown by their shape and by a jump in time. One can't be told, one we can't reproduce, and three raw pictures aren't public yet. The page's limits don't change."
images:
  figure: findings/followups/nirps-nir-laser-line-search/assets/eight-of-13-peaks-are-particle-hits/particle-hits.webp
  figure_caption: "Raw pictures with the star taken away, 27 by 14 pixels, color runs upward. Dashed: the strip where light from the fiber lands. Top row, how light looks: a night-sky line in three pictures and a made-up laser line. Below: the eight peaks. Dark blue is the brightest in each picture. In 10718.94 three full pixels show white. Data: ESO/NIRPS"
evidence:
  - label: "Eight particle hits"
    value: "Barnard's Star 10365.51, 12609.76 and 16534.98 Å, GJ 581 12186.46 and 16597.25 Å, Proxima 10718.94, 11978.01 and 16453.05 Å"
  - label: "Shape"
    value: "At most 4 of the strip's about 17 pixels in any row. Four of the eight run over the edge of the strip"
  - label: "Time"
    value: "In each hit the pixels jump at one moment. The jump is 10 to 270 times its error"
  - label: "Real light as a control"
    value: "194 measurements of about 80 night-sky lines. With shape and jump together 1 of 147 looked like a particle"
  - label: "Still open"
    value: "GJ 581 12038.96 (can't tell) and 14025.87 Å (not reproduced), Proxima 10596.61 and 10668.58 Å and GJ 317 15627.44 Å (raw pictures not public)"
  - label: "Data"
    value: "Based on observations collected at the European Southern Observatory under ESO programmes 111.251P.001, 112.25NZ.001 and 112.25NZ.002, and on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/92 (CC BY 4.0)"
reproduce:
  command: python3 findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/check.py
  data_inputs: "The attached tables are enough. The other programs need ten public raw pictures of NIRPS (340 MB each) and finished spectra from the ESO Science Archive"
  files:
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/README.md
      label: "Files, method, how the rule came about, what can't be counted again from here, thanks"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/peaks.csv
      label: "All 13 open peaks: exposure, ESO file names, verdict, hit, tests"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/stamps.csv
      label: "The eight places pixel by pixel, for the verdicts. Beside it stamps.json, and pictures.csv for the figure"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/untouched-first.csv
      label: "Light in the pixels the hit didn't touch, first program. Beside it untouched-second.csv"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/night-sky-lines.csv
      label: "194 measurements of real light"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/gj581-14025.csv
      label: "GJ 581 14025.87 Å in 171 exposures. Beside it gj581_14025.py, which runs the page's own functions"
    - path: findings/followups/nirps-nir-laser-line-search/code/eight-of-13-peaks-are-particle-hits/second_look.py
      label: "Second program, works on ESO's files. Beside it figure.py and the first programs in raw/"
---

**Eight of your 13 open peaks are particle hits on the camera, not light.** One can't be told, one we can't reproduce, and three have no public raw picture yet. So five stay open. Your limits don't change.

Your page asks: "Do the raw detector ramps of ADP.2025-09-03T12:22:28.220 (Proxima, 10596.6 Å) and the 13344.4 Å exposure show a charge event?" Neither of those two raw pictures is public yet. But ten others are, so we put your question to them.

**How to tell.** Light from the star, or from a laser beside it, comes through a glass fiber. It fills a strip about 17 pixels wide and adds up steadily. A charged particle leaves a spot or a thin streak, all at one moment. ESO's raw file doesn't hold the single readings of a pixel, but a straight line through them. A sudden jump shifts the start of that line. Steady light doesn't.

| Peak | S′ on your page | When it struck | Pixels hit | Light in them (your peak = 1) | S′ left without them |
|---|--:|---|--:|--:|--:|
| Barnard's Star 10365.51 Å | 8.7 | after about 150 of 240 s | 6 | 4.1 | 0.7 |
| Barnard's Star 12609.76 Å | 9.2 | in the last 30 of 123 s | 9 | 0.96 | 1.7 |
| Barnard's Star 16534.98 Å | 7.1 | in the first 6 of 123 s | 15 | 1.3 | 3.6 |
| GJ 581 12186.46 Å | 7.6 | after about 65 of 451 s | 16 | 2.9 | 0.8 |
| GJ 581 16597.25 Å | 10.8 | in the last third of 451 s | 12 | 0.69 | 3.5 |
| Proxima 10718.94 Å | 9.5 | after about 130 of 201 s | 15 | 55 | −1.1 |
| Proxima 11978.01 Å | 7.5 | after about 145 of 201 s | 18 | 5.8 | 0.8 |
| Proxima 16453.05 Å | 9.2 | after about 15 of 201 s | 7 | 0.63 | 3.3 |

- **Shape.** No hit covers more than 4 of the 17 pixels in a row. Four run over the edge of the strip, where hardly any starlight lands.
- **Last column.** This check came later, without marks set before. It asks how much of your peak is left in the pixels that the hit didn't touch. Each value is the mean of two programs. Single values reach 5.2, uncertain by 1 to 3. Your threshold is 7.

## The other five

- **GJ 581 12038.96 Å: can't tell.** Its file missed our own test, so we didn't open the peak.
- **GJ 581 14025.87 Å (S′ 22): we can't reproduce it and don't know why.** We ran your unchanged functions (`techno/core.py`) on all 171 exposures, but only on this small piece of the spectrum and on none of your other peaks. In exposure 78, by your list ADP.2025-04-16T12:59:30.403, we get S′ 0.5, and at most 1.8 within 5 pixels. The highest of all exposures there is 3.4. You count 25 positive and 20 negative re-detections, we get 2 and 7. A line of 4%, the height you list, would reach only about 2 with the errors in that file. So by our reading your run had other numbers at this place than ours. Perhaps its input can tell.
- **Raw pictures not public:** Proxima 10596.61 and 10668.58 Å, GJ 317 15627.44 Å. The other ten opened two years after their night. That would be 23 May, 13 July and 5 February 2027. The same test can be run then.

## How we tested the rule

- **Particle** means: the pixels that stand out from their row by more than 4 errors hold at least 0.4 of your peak's light, centered within 2 rows, and jump by at least 5 errors. We wrote this after seeing GJ 581 12186.46 and 16597.25, because our earlier rules didn't fit streaks. The other six were opened after it, once each.
- **Made-up signals.** In each of the eight files at least 93 of 100 made-up hits came out right, and 82 to 89 of 100 made-up lines.
- **Real light.** Night-sky lines come through the same fiber. Of 194 measurements 146 came out as light by shape, 33 in between and 15 as particle. With the jump as well it was 1 of 147.
- **Chance.** At 2,400 untouched places, 2 in 100 looked like a particle in both ways.

## What this doesn't show

- A weak real line under a hit can't be excluded. Barnard 16534.98 is the weakest case: one program excludes your full peak in the untouched pixels by 4 errors or more, the other only by 1 to 2.
- A laser flash of a few seconds would jump, too. But it would fill the strip.
- We didn't look at the 36 peaks you rejected by their shape or the 1,990 set aside.

Thanks to Sam Shapley, whose files name every peak and exposure, and to the NIRPS consortium.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
