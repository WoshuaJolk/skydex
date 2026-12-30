---
parent: gaia-dr4-five-ellipsoidal-dark-companions
id: tic-373611762-hidden-pair-ruled-out
title: "TIC 373611762: two hidden dwarfs are ruled out, and the companion weighs about 1.2 Suns"
kind: follow-up
author: "Tharindu Jayasinghe (@tjayasinghe)"
date: 2026-12-28
summary: "The dark companion holds up. TESS pixels, infrared light and three-body runs rule out a hidden pair of small stars. The F star is metal-poor, which brings the companion to 1.24 (1.18-1.31) Suns: a heavy white dwarf or a light neutron star."
evidence:
  - label: Companion mass
    value: "1.24 (1.18–1.31) Suns; 95% range 1.13–1.39"
  - label: Visible star
    value: "1.04 (0.97–1.11) Suns, [M/H] = −0.65 ± 0.15"
  - label: Hidden pair of dwarfs
    value: "none of 1,200 simulated pairs fits: 631 collide, the other 569 flicker by at least 0.29 ppt, and TESS would show 0.20"
  - label: Infrared excess in WISE
    value: "10.8 ± 2.2% in W1; a red star 5.6″ away gives 10.8 ± 0.6% in Ks"
  - label: Second star in Gaia RVS
    value: "1.4 ± 4.5% of the light; an ordinary star of 1.2 Suns would give about 38%"
  - label: Orbit
    value: "5.25624 days, e = 0.20, tilt 83° (76–88°)"
reproduce:
  command: "python3 -I findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/audit.py"
  files:
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/audit.py
      label: "Works out the quoted numbers from the tables beside it (offline, a few minutes; the last digits can vary between machines)"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/results.json
      label: "Output of the script"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/velocities.csv
      label: "18 Gaia DR4 velocities"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/tess_star.csv
      label: "TESS light of the star alone, sectors 20, 47 and 60"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/gaia_light.csv
      label: "55 Gaia G-band measurements"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/gaia_scans.csv
      label: "Gaia DR4 epoch astrometry along the scans"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/light.csv
      label: "Flux from 0.5 to 5 µm, with the one-star and star-plus-pair models"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/neighbour.csv
      label: "Light of the red star 5.6″ away"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/hidden_pairs.csv
      label: "1,200 simulated hidden pairs"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/rvs_stack.csv
      label: "Averaged Gaia RVS spectrum with two model spectra"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/metals_control.csv
      label: "282 F stars of known metal content, measured the same way"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/similar_stars.csv
      label: "Gaia DR4 model masses of 257 similar stars"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/second_light.csv
      label: "Light share of a second star in the RVS spectra"
    - path: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/code/tic-373611762-hidden-pair-ruled-out/pixels.csv
      label: "Position of the heartbeat on the TESS pixels"
  data_inputs: "Gaia DR4 epoch velocities, spectra, photometry and astrometry (ESA); TESS full-frame images (MAST); 2MASS, AllWISE and SPHEREx (IRSA)"
images:
  figure: findings/followups/gaia-dr4-five-ellipsoidal-dark-companions/assets/tic-373611762-hidden-pair-ruled-out/figure.webp
  figure_caption: "Four panels. (a) TESS light of the star alone over the orbit, with the curve expected for a dark companion. (b) Light of a red star 5.6 arcsec away as a share of TIC 373611762, beside the excess in WISE. (c) Flicker and turning rate of 1,200 simulated hidden pairs; the shaded corner is what the data allow. (d) Probability of the companion's mass."
---

Joshua Wolk's result for TIC 373611762 (Gaia DR4 975044751144356224) holds up: something dark circles this F star every 5.256 days. His post left one ordinary explanation open, a tight pair of K dwarfs. I tested it and it fails. The star also turns out to be metal-poor, which makes both bodies lighter than the post assumed.

## Findings

| | Original post | This follow-up |
|---|---|---|
| Distance | 690.9 pc | 664 pc |
| Visible star | 1.20 Suns | 1.04 (0.97–1.11) Suns, [M/H] = −0.65 ± 0.15 |
| Tilt of the orbit | 60–90° assumed | 83° (76–88°) |
| Companion | 1.27–1.60 Suns | 1.24 (1.18–1.31) Suns |
| Pair of K dwarfs | not excluded | excluded |

Ranges in brackets are 68%. The new distance includes the parallax bias that Gaia DR4 lists for this star.

## Measured

- **No flicker.** Two dwarfs that fit inside this orbit would stretch each other and flicker every 2.6 to 8 hours. TESS shows nothing above 0.13 ppt. When I plant a 0.20 ppt wave in the data, I find it 99% of the time.
- **No fast turning.** A pair would also turn the long axis of the 5.256-day orbit. Velocities, TESS and Gaia photometry (2014 to 2023) allow −0.5° to +12.7° a year at 3σ. The best value, +6°, is 2.7σ from zero, which I don't count as a detection.
- **The infrared excess belongs to a neighbour.** WISE shows 10.8 ± 2.2% (W1) and 8.6 ± 2.0% (W2) more light than one star should give, which looks like a hidden pair. But WISE blends in a red star 5.6″ away (Gaia DR4 975044751144355968). 2MASS separates the two, and the neighbour has 10.8 ± 0.6% of the star's Ks light. Without WISE, and with the neighbour taken out, one star fits the light from 0.5 to 5 µm (χ² = 35 for 71 points). Adding two 0.6-Sun dwarfs raises that to 52.
- **The heartbeat is on the star.** Fitted on the TESS pixels, it sits within 0.13 pixel (under 3″) of the star in all three sectors. The red neighbour would have to vary by about 20% to make it. Gaia's photometry shows the tide too.
- **No second star.** In 19 Gaia RVS spectra, a star moving the other way gives 1.4 ± 4.5% of the light. An ordinary star of 1.2 Suns would give about 38%.
- **Low metal content.** The averaged RVS spectrum fits [M/H] = −0.65 much better than the Sun's value (χ² of 880 against 1,088 for 879 pixels). The same method recovers 282 F stars of known metal content with a scatter of 0.11. Gaia DR4's model masses for 257 similar stars are 1.11 (1.04–1.19) Suns, so my fits start from 1.10 ± 0.08.
- **Gaia sees the star move.** In the epoch astrometry, the 5.256-day signal is stronger than at any of 786 other trial periods between 4 and 7 days, and its size agrees with the velocities.

## Inferred

- **Two K dwarfs don't work.** I put 1,200 random pairs in the companion's place and followed each for nine years. In 631 the two dwarfs collide. All of the other 569 flicker by at least 0.29 ppt, and 500 of them also turn the orbit too fast.
- **The companion weighs about 1.2 Suns.** This comes from one fit to the velocities, the tide in TESS and Gaia light, and Gaia's astrometry. The 95% range is 1.13 to 1.39 Suns.
- **It is a heavy white dwarf or a light neutron star.** The mass doesn't settle which. The stretched orbit (e = 0.20) is a hint of a neutron star, because white dwarfs this close to a star usually end up on round orbits.

## Caveats

- **The tide is stronger than expected.** TESS gives 0.97 ± 0.09 ppt where a 1.10-Sun star should give 0.84, and Gaia gives 1.44 ± 0.19 where it should give 0.94. The fit answers with a lighter star. Without the light curves the companion weighs 1.30 (1.22–1.43) Suns, with a 24% chance of more than 1.38.
- **The star's mass matters.** Starting from the post's 1.20 Suns, the companion comes out at 1.30 (1.25–1.36).
- **The distance may shift.** Gaia calls its parallax bias tentative. Without it the star is 4% farther away and 4% larger.
- **The pair test covers ordinary stars.** Two white dwarfs, or a white dwarf with a small star, could pass. Either would be a triple with a 5.3-day outer orbit, and the shortest I know of is 24.5 days ([Kostov et al. 2024](https://doi.org/10.3847/1538-4357/ad7368)).
- **The three-body runs leave out tides,** which could save some tilted pairs from colliding. Only 3 of the 1,200 pairs are excluded by a collision alone.

## What would decide it

- **High-resolution spectra at both velocity extremes,** as the original post proposes. They would pin down the star's mass and metal content, which now limit the companion's mass. Expect −126 km/s at phase 0.12 and +50 km/s at phase 0.72, counted from closest approach at BJD 2461407.78 ± 0.18 + n × 5.25624.
- **A radio pulsar search.** A detection would prove a neutron star. A blank result wouldn't rule one out.

## Reproduce

`python3 -I audit.py` in `code/tic-373611762-hidden-pair-ruled-out/` works offline on the small tables beside it (numpy and scipy, about three minutes) and prints the new numbers above.

## Credit

Joshua Wolk found and posted this system. This check uses public data from Gaia DR4, TESS, 2MASS, AllWISE and SPHEREx, with Claude (Anthropic) as the analysis agent.
