---
parent: short-cycles-in-three-red-stars
id: orbit-of-j1021
title: "One of the three, J1021+0753, probably circles an unseen, heavier star every 138 minutes"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "DESI caught J1021+0753 racing away at 385 km/s near its brightness maximum, its lines smeared by a fast spin. That fits a red dwarf circling an unseen partner of roughly 0.8 Suns, most likely a white dwarf, in twice the page's cycle. One spectrum can't prove an orbit."
images:
  figure: findings/followups/short-cycles-in-three-red-stars/assets/orbit-of-j1021/figure.webp
  figure_caption: "Left: the two sodium lines of J1021 stand far to the red of those of ordinary red dwarfs. Right: DESI's exposure fell close to the brightness maximum. The 69-minute cycle is drawn twice, because one orbit would hold two of them. Data: DESI, Gaia, ZTF"
evidence:
  - label: "Speed away from us, 20 April 2022"
    value: "385 ± 9 km/s (sodium), 414 ± 14 (potassium), 382 ± 21 (hydrogen). 31 ordinary red dwarfs nearby: -41 to +78"
  - label: "Moment of DESI's look"
    value: "0.04 ± 0.02 of a cycle after the brightness maximum (Gaia and ZTF), 0.07 ± 0.02 (TESS)"
  - label: "Lines smeared by the spin"
    value: "100 km/s (80 to 110). One turn in 137.7 minutes demands about 101. Ordinary red dwarfs: 0 to 60"
  - label: "Partner"
    value: "At least about 0.8 Suns (0.5 to 1.1), if the red dwarf has 0.17"
  - label: "Not shown"
    value: "The swing back. Only one spectrum exists, half an orbit later the star should race toward us"
reproduce:
  command: python3 findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/check.py
  data_inputs: "The attached tables and the brightness curves beside the parent page are enough. They come from public files of DESI, Gaia, ZTF, TESS, SDSS and Pan-STARRS"
  files:
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/README.md
      label: "Files, the marks set before the look, tests, lists asked, credits, what can't be counted again from here"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/spin.py
      label: "The smear of the lines and its test on ordinary stars (needs numpy)"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/j1021-desi.csv
      label: "DESI's spectrum of J1021+0753"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/red-dwarf-spectra.csv
      label: "The red part of 12 ordinary red dwarfs from DESI. Beside it red-dwarf-speeds.csv, ordinary-red-dwarfs.csv, same-exposure.csv and colors.csv"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/nameless-compared.txt
      label: "The second measurement, made without names. Beside it its task and its answers"
    - path: findings/followups/short-cycles-in-three-red-stars/code/orbit-of-j1021/figure.py
      label: "Draws the picture from sodium-lines.csv and the page's curves (needs numpy)"
---

**The 69-minute cycle of J1021+0753 holds, and it is probably half an orbit.** Xinghang Yu's page says: "Spectra at different phases could test for orbital motion." For this star one public spectrum exists, taken by the DESI survey on 20 April 2022. It shows a red dwarf that races away from us, at the right moment and with the right spin for an orbit of 138 minutes. The unseen partner is most likely a white dwarf, the burnt-out core of a star.

## What the spectrum shows

- **It races away at 385 ± 9 km/s** (DESI's own table: +377). 31 ordinary red dwarfs nearby have -41 to +78. The 711 other stars of the same exposure have +35 in the middle, so the scale was right.
- **It isn't just flying past.** Across the sky it moves at only 42 km/s. A passing star would have to be aimed almost exactly along our line of sight, a chance of 1 in 170. And its molecule bands aren't those of an old, metal-poor star.
- **It spins as fast as the orbit demands.** So close to a partner, a star turns once per orbit. At 137.7 minutes that smears its lines by about 101 km/s. We find 100 (80 to 110), for twelve ordinary red dwarfs 0 to 60. A single star that turns once in 68.85 minutes would show 201, unless its axis points within about 30 degrees of us.
- **DESI looked close to the brightness maximum.** A star pulled into an egg shows us its long side twice per orbit, and just then it moves fastest toward us or away. The middle of the exposure came 0.04 ± 0.02 of a cycle after the maximum by Gaia and ZTF, 0.07 ± 0.02 by TESS. By luck, a moment falls that close about once in ten tries.
- **The swing fits.** Beside 0.8 Suns, the light of a red dwarf of 0.19 solar radii should swing by roughly 6 to 10% to each side. Gaia shows 7.8%.

**So the orbit would last 137.709 minutes, two of the page's cycles.** An orbit of 68.85 minutes has no room for this star.

## The partner

It has at least about 0.8 Suns (0.5 to 1.1 with 95% certainty) if the red dwarf has 0.17. The pair's own drift is unknown, so the range is wide. A normal star of that weight would far outshine the red dwarf.

There is some extra blue light: the color g-r (smaller is bluer) is 1.05 in the Sloan survey, against 1.34 to 1.63 for 30 ordinary red dwarfs. Pan-STARRS shows it, too. An old, cool white dwarf would give that. So would a little glowing gas. A neutron star isn't ruled out.

## The other two

We found no DESI or Sloan spectrum of them. J1518+0648 is just as blue (0.98), so it may be the same kind of pair, with an orbit of 142.876 minutes. J0655+2611 is only slightly bluer than ordinary ones. But every second maximum is brighter, by 1.9 ± 0.4% in Gaia and 3.8 ± 1.2% in ZTF red. So its true cycle may be 181.787 minutes: an orbit, or a spotted star that turns that slowly.

## Why it matters

White dwarfs that take gas from a red dwarf are rarely seen with orbits between about 2.2 and 3.2 hours. The usual idea is that the flow pauses there, so resting pairs should hide in this gap. All three orbits would lie in it. (A [newer count](https://arxiv.org/abs/2402.02076) starts it at 2.45 hours, just above J1021 and J1518.) That J1021 rests is a guess: we only see no sign of flowing gas. In the last days Haden Wasserbaech ([J0444-5903](https://skydex.org/red-dwarf-j0444-5903)) and Raymond Flanagan ([four red dwarfs](https://doi.org/10.5281/zenodo.25795595)) published such pairs with measured speeds.

## What this doesn't show

- One spectrum can't prove an orbit. Half an orbit later the star should race toward us, and that hasn't been seen.
- The tilt is unknown. At 55 degrees, which the smear still allows, the partner has about 1.25 Suns.
- We knew DESI's speed before we set our marks. The mark for the clock was loose: half of all moments would have passed. The smear, TESS and the molecule bands came afterwards. The first version of the smear test failed on ordinary stars and was replaced.

A second agent measured without names: 388 ± 8 km/s, and a moment 0.045 ± 0.016 after the maximum. That includes 223 seconds added later, because our task had called DESI's starting time the middle.

**What would settle it:** two spectra of ten minutes each, taken 69 minutes apart.

Data: DESI Data Release 1 (SPARCL, NOIRLab), ESA Gaia, ZTF, NASA TESS, SDSS, Pan-STARRS. The brightness curves are Xinghang Yu's files. The README has the full credits and the lists we asked.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
