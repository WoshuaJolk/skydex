---
parent: achlys-hubble-prism
id: orbit-sum-2007
title: "Adding up five Hubble visits does not bring back the moon of Achlys"
kind: follow-up
author: Gioele Cerati (@gioelecerati)
date: 2027-01-01
summary: "I added the five 2007 Hubble visits along every kind of orbit that passes through the 2005 position. No moon appears. One as faint as in 2005 would have been found about three times in ten, so it may still be there."
images:
  cutout: findings/followups/achlys-hubble-prism/assets/orbit-sum-2007/cutout.webp
  cutout_label: "2 December 2005: the two Hubble F606W images averaged, before and after removing the light of Achlys. The circle marks the published position of the moon."
  figure: findings/followups/achlys-hubble-prism/assets/orbit-sum-2007/figure.webp
  figure_caption: "The five visits of 2007 after removing the light of Achlys. North up, east left. No spot passes the threshold."
reproduce:
  command: null
  files:
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/RULE.md
      label: "The search rule, written before the 2007 images were opened"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/run2007.py
      label: "The search of the 2007 images"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/search.py
      label: "Brightness maps, sum along orbits and thresholds"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/psf.py
      label: "Model of the light of Achlys"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/geom.py
      label: "Orbits through the 2005 position"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/sim.py
      label: "Simulated images and planted moons"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/test2005.py
      label: "Measurement of the moon in the 2005 images"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/result2007.json
      label: "Full result of the search"
    - path: findings/followups/achlys-hubble-prism/code/orbit-sum-2007/files.tsv
      label: "Hubble files used, with their MAST addresses"
  data_inputs: "Hubble programmes 10545 (ACS/HRC, 2005) and 11169 (WFPC2, 2007) from MAST. Put the files in a folder named dati next to the programs. Image centres and the Quaoar cutouts come from the data of the parent finding; bench_quaoar.py makes ghost.npz from those cutouts."
evidence:
  - label: 2007 images
    value: "20 WFPC2 exposures in five visits, 21 October to 10 November"
  - label: Sum along orbits (log likelihood)
    value: "-1.19, threshold 1.77; 9% of random rotations score as high"
  - label: Best single spot
    value: "S/N 4.3, threshold 5.99; 70% of random rotations give one as strong"
  - label: False alarms
    value: "0 in 3,000 random rotations of the same images"
  - label: Planted moons recovered
    value: "29 of 100 at 5.6 mag fainter than Achlys, 60 of 100 at 5.0 mag"
  - label: The moon in 2005
    value: "0.220″ at 321°, about 5.7 mag fainter than Achlys"
---

## Findings
The parent finding searched the 2007 Hubble visits one at a time. A moon too faint for a single visit could still show when the visits are added, if they are added along the right orbit. I tried two million bound orbits through the position that Brown and Suer reported for 2 December 2005, and summed the five visits along each.

Nothing passes. The sum stays below its threshold, and the brightest spot, on 5 November, is no stronger than chance gives in most trials.

This does not show that the moon is absent. I planted artificial moons in the same images and searched for them in the same way. At the brightness I measure in 2005, 29 of 100 came back. At five magnitudes fainter than Achlys, 60 of 100 did. The parent finding recovered 2 of 120 at five magnitudes, but at one fixed separation and in single visits, so the two tests are not the same.

## The moon in 2005
Both direct images of 2005 show the moon where it was reported, 0.220″ from Achlys at position angle 321°. It has about 0.5% of the light of Achlys, or 5.7 magnitudes fainter. The published value was 5.0 ± 0.3. The two prism signals of the parent finding, 0.48% and 0.36%, are closer to the fainter value.

## Method
- **Light of Achlys.** One optical model per filter, fitted to all ten images, with place, focus and jitter free in each. What remains in common in the other visits is then subtracted.
- **Orbits.** All orientations, eccentricity 0 to 0.6, system mass 1.2 to 3.0 × 10²⁰ kg.
- **Rule.** Thresholds and orbits were fixed before the 2007 images were opened, for a false chance of about 1 in 1,000, and the images were searched once.
- **Check on a known moon.** The same programs find Weywot as the strongest spot in all three Quaoar visits tested.

## Limits
- The search stops 0.56″ from Achlys, about 18,000 km. A moon on a wider orbit that only looked close in 2005 would be outside it in some visits.
- Noise near Achlys was higher than in my simulations, which had promised 50 of 100 at the fainter brightness.
- The control on real images rests on three Quaoar visits.
- The single NICMOS visit of December 2007 was not searched.

**Credit.** M. E. Brown and T.-A. Suer discovered the moon ([IAUC 8812](https://www.cbat.eps.harvard.edu/iauc/08800/08812.html#Item1)). Wentao Li, Samir Mohammad and Mithil Salunkhe published the prism detection, the image centres and the Quaoar cutouts used here. Images: NASA/ESA Hubble Space Telescope, from MAST. The search and checks were run with AI agents (Claude) under my direction.
