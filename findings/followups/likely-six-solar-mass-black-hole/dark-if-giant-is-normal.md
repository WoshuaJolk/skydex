---
parent: likely-six-solar-mass-black-hole
id: dark-if-giant-is-normal
title: "Black hole candidate holds up, at 4.6 to 10.6 Suns, if the giant is normal; small stars fit only beside a much lighter giant"
kind: follow-up
author: "Cătălin (@carpati360), with Claude (Anthropic)"
date: 2026-12-28
summary: "Separate code on Gaia's raw positions and spectra finds the same 148.7-day orbit and the same motion in the star's light. A dark companion weighs 6.9 Suns (5.6 to 8.5) if the giant weighs 2.7. A few ordinary stars could replace it only beside a much lighter giant."
evidence:
  - label: "Orbit from the positions alone"
    value: "148.75 days, e 0.50 (68%: 0.30 to 0.59); chi2 517.7 without an orbit, 79.4 with it (entry: 518 and 79.4)"
  - label: "Star's speed swing from the raw spectra"
    value: "91 to 105 km/s for four sets of line shapes, each +/- 7 to 12 (entry: 92); none of 2,000 date shuffles does as well"
  - label: "Dark companion, giant of 2.70 +/- 0.45 Suns"
    value: "6.9 Suns; 5.6 to 8.5 (68%), 4.6 to 10.6 (95%), 3.7 to 15 (99.7%). Entry: 6.2 (5.0 to 7.6)"
  - label: "The same if the giant weighs 1 Sun, or 0.5"
    value: "5.1 (3.2 to 8.3), or 4.4 (2.7 to 7.5), 95% ranges"
  - label: "One / two / three ordinary stars instead, giant of 2.7 Suns"
    value: "chi2 of the positions worse by at least 64 / 23 / 8, their own light included"
  - label: "The same with a giant of 1 Sun"
    value: "worse by at least 19 / 5 / 1, so small groups of stars become possible"
  - label: "Light from the companion"
    value: "none needed; if it gave 20% of the light it would have to weigh about 11 Suns (8 to 18)"
images:
  figure: findings/followups/likely-six-solar-mass-black-hole/assets/dark-if-giant-is-normal/figure.webp
  figure_caption: "a: speed of the star in groups of raw spectra (dots) and the orbit found from the positions alone (line); grey bands mark the closest approach, which the positions missed. b: weight of a dark companion for different weights of the giant. c: how badly one, two or three ordinary stars fit the positions; bars cover our range of brightness assumptions."
reproduce:
  command: cd findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal && python3 orbit.py && python3 speeds.py && python3 nature.py && python3 figure.py
  files:
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/common.py
      label: Shared functions (numpy, scipy)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/orbit.py
      label: Orbit from the positions (about 4 minutes)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/speeds.py
      label: Motion in the raw spectra (about 4 minutes)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/nature.py
      label: Weight, light and nature of the companion (about 4 minutes)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/figure.py
      label: Figure (needs matplotlib and Pillow)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/fetch_gaia.py
      label: Makes the Gaia tables from the archive (needs astropy)
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/gaia_passes.csv
      label: 74 Gaia DR4 passes
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/spectra_flux.csv
      label: 41 raw Gaia DR4 spectra
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/spectra_error.csv
      label: Their errors
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/spectra_times.csv
      label: Their dates
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/comparison_stars.csv
      label: 89 bright comparison stars
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/comparison_spectra.csv
      label: Gaia spectra of the 8 that are used
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/comparison_fit.csv
      label: How well each of the 89 matches the star
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/evolved_stars.csv
      label: Weights of similar evolved stars in Gaia DR4
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/main_sequence.csv
      label: Brightness of ordinary stars by weight, from Gaia DR4
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/orbit.json
      label: Output of orbit.py
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/speeds.json
      label: Output of speeds.py
    - path: findings/followups/likely-six-solar-mass-black-hole/code/dark-if-giant-is-normal/nature.json
      label: Output of nature.py
  data_inputs: "Gaia DR4 epoch astrometry, epoch and mean RVS spectra, and astrophysical parameters (gaiadr4.gaia_source, gaiadr4.ap_xp); Gaia DR3 to choose the comparison stars"
---

## What this adds

The orbit was first listed by OpenOrbit (El-Badry et al.). Varun Mathur (@twobitapps) recognised it as a possible black hole and collected the evidence beyond the orbit. His page includes no code, so we repeated the main steps with our own, starting from Gaia's raw files. We then asked how much the answer depends on the giant, whose weight nobody has measured.

We could not open his paper. We compare with his page and his overview page only.

## The orbit is real

- **Same orbit.** Our fit to 74 Gaia passes gives 148.75 days, e 0.50, 0.489 mas and 75 degrees, as in the entry. The next best period (33 days) is far worse: chi2 220 against 81 on the same grid. The best of 300 shuffled data sets reaches 277.
- **The two visits.** The pair that matters most is from 20 November 2018, four hours apart. We found nothing wrong with them. Without them a dark companion drops from 6.3 Suns to 5.2 (95%: 3.4 to 9.4), from the positions alone.
- **The gap.** No pass falls within about 8 days before and 4 days after closest approach. This is why the shape of the orbit, and with it the upper weight, stays open.

## The star's light follows it

Gaia marks all 41 of its own speeds for this star as invalid, because the spectra are very faint. We did not use them. We fitted all the raw spectra at once, shifted along the orbit, with a separate noise model for the background ripples of each spectrum. Two spectra (15 March 2015 and 24 August 2018) have a clearly damaged background and are left out. With them the first four rows change by less than 3 km/s.

| Line shapes | Swing (km/s) | Date shuffles that do as well |
| --- | --- | --- |
| Fitted freely | 100 to 105 | 0 of 2,000 |
| Real star of 8,800 K | 92 to 96 | 0 of 2,000 |
| Real star of 7,300 K | 97 to 99 | 0 of 2,000 |
| Real star of 7,800 K | 91 to 97 | 0 of 2,000 |
| Built as if nothing moved | 66 to 94 | 3 and 0 of 2,000 |

- **The method gives back what we put in.** Swings of 60 and 92 km/s, added to the real noise, come back as 59 and 94, with a scatter of 11 to 12.
- **The spectra alone find 147 to 149 days** with freely fitted shapes and with the 8,800 K star, as the entry says. But 76 days is nearly as good in one case, and shapes built without motion prefer 21 days. This is modest support.
- **Calcium and hydrogen.** The narrow calcium lines swing by 108 km/s, the broad hydrogen lines by 48. In 11% of 500 simulations with one common speed the gap is as large, so we do not read it as a second star.

With positions and spectra together the swing is 66 km/s (56 to 77) on a slightly rounder orbit (e 0.43).

## Dark or shining?

- **One star explains the spectra.** We compared them with Gaia spectra of 89 bright stars. A single star of about 8,800 K matches both calcium and hydrogen. The best mixture of two stars is better by only 6 in chi2, and 4 of these also appear if both move together as one star. The spectra alone still allow more than half of the light to come from a second star.
- **But light makes the companion heavier.** Gaia sees the centre of light. If the companion shone, the star's true orbit would be larger than what Gaia sees. With 10, 20 or 30% of the light it would weigh about 9, 11 or 16 Suns. An ordinary star that heavy would give far more light than that.
- **Zero light is not proved.** The spectra like a slightly faster star than the positions do, so 10 to 30% of the light fits a little better than none (3 to 5 times more likely). A heavy star hidden by dust or a disc is not excluded.

## Everything hangs on the giant

If the giant is a normal star, Gaia's own evolution tracks give 2.5 to 3.0 Suns for its temperature and brightness at our distance (1,740 parsecs). This supports the 2.70 +/- 0.45 of the entry. But it is a model, not a measurement. A star that lost its outer layers to its companion can look the same at 0.5 to 1 Sun.

| Giant (Suns) | Dark companion, 95% | Above 3 Suns | One star | Two stars | Three stars |
| --- | --- | --- | --- | --- | --- |
| 2.7 | 4.7 to 10.5 | over 99.9% | 64 to 110 | 23 to 60 | 8 to 34 |
| 2.0 | 4.1 to 9.6 | over 99.9% | 44 to 98 | 14 to 41 | 4 to 22 |
| 1.5 | 3.7 to 9.0 | 99.9% | 31 to 76 | 9 to 29 | 2 to 14 |
| 1.0 | 3.2 to 8.3 | 99.0% | 19 to 53 | 5 to 18 | 1 to 8 |
| 0.5 | 2.7 to 7.5 | 93% | 10 to 30 | 2 to 9 | 0 to 4 |

The last three columns show how much worse ordinary stars fit the positions (chi2), with their own light included. The range covers different brightness assumptions. The overview page of the entry gives 92, 43 and 18 for one, two and three stars; our ranges include them.

- **One ordinary star fails** for every weight of the giant.
- **A pair fails** beside a giant of 2 Suns or more, and is unlikely at 1.5.
- **Three stars** are unlikely beside a normal giant, but possible beside a light one. They would need a very tight arrangement to stay stable, which we did not test.

**Is the giant normal?** Two things favour it. The orbit is stretched, while a star that gave its layers away should have rounded it. And slowly turning comparison stars with normal gravity (log g 3.3 to 3.7) mostly match better than those with lower gravity; at 0.5 Suns it should be about 2.5. Neither is proof.

## Limits

- The weight depends on the line shapes: the middle value runs from 6.0 to 7.5 Suns. The upper limit is soft: with one set of shapes the 99.7% value is 22 Suns.
- The entry says that the one ground-based speed (SDSS-V) shows no motion. We did not have that spectrum and could not test this.
- The brightness of ordinary stars below 1.8 Suns is extended from heavier ones.
- Two other AI models repeated each step on anonymous data with their own code. They agreed on every main point and got 6.6 and 7.7 Suns for the dark companion. They have not checked this final version, and no outside astronomer has.

## Next steps

- **One good spectrum of the giant** (blue and red light), to measure its gravity, temperature and chemistry. This would show whether it is a normal star.
- **Speeds in the last 10 days before closest approach,** where the star moves away from us fastest. They would fix the shape of the orbit and the upper weight.
