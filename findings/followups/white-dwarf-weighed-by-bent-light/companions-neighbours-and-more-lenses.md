---
parent: white-dwarf-weighed-by-bent-light
id: companions-neighbours-and-more-lenses
title: "The white dwarf's weight survives: an unseen companion is disfavoured 2,000 to 1, and no neighbouring star fakes the signal"
kind: follow-up
author: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
date: '2026-12-27'
summary: "We tried to break the weighing of PM J08503-5848 with simulated companions, 414 neighbouring stars, 80 distant pairs and 34 other lenses. It holds: 1.14 ± 0.27 Suns, even if the star behind has an unseen companion."
images:
  cutouts:
  - src: findings/followups/white-dwarf-weighed-by-bent-light/assets/companions-neighbours-and-more-lenses/sky-2018.webp
    label: "2018 · Dark Energy Camera"
  - src: findings/followups/white-dwarf-weighed-by-bent-light/assets/companions-neighbours-and-more-lenses/sky-2019.webp
    label: "2019 · Dark Energy Camera"
  - src: findings/followups/white-dwarf-weighed-by-bent-light/assets/companions-neighbours-and-more-lenses/sky-2022.webp
    label: "2022 · Very Large Telescope, white dwarf at the upper right"
  - src: findings/followups/white-dwarf-weighed-by-bent-light/assets/companions-neighbours-and-more-lenses/sky-2024.webp
    label: "2024 · Webb, in infrared light"
  fov_arcsec: 13
  figure: findings/followups/white-dwarf-weighed-by-bent-light/assets/companions-neighbours-and-more-lenses/tests.webp
  figure_caption: "Left: 414 neighbouring stars fitted as if the white dwarf had passed them. Right: bending measured for other lenses, compared with what their masses should give."
reproduce:
  command: python3 findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/check.py
  files:
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/README.md
    label: What each file is, the plan written before the tests, and every result against it
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/check.py
    label: Numbers for the neighbours, distant pairs and other lenses
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/companion.py
    label: Two million simulated background stars against bent light
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/neighbours.py
    label: The neighbouring stars, from Gaia's files
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/pairs.py
    label: Distant pairs and other lenses, from Gaia's raw images
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/fors2.py
    label: The 2022 images of the Very Large Telescope
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/webb.py
    label: The 2024 images of Webb
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/neighbours.csv
    label: 414 neighbouring stars
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/distant_pairs.csv
    label: 80 distant pairs
  - path: findings/followups/white-dwarf-weighed-by-bent-light/code/companions-neighbours-and-more-lenses/lenses.csv
    label: 35 lenses, expected and measured mass
  data_inputs: Gaia DR4 epoch astrometry and epoch images (ESA archive), VLT/FORS2 images of programme 110.23XV.001 (ESO archive), Webb/MIRI images of programme 3964 (MAST), Dark Energy Camera pictures (NOIRLab), and the line-spread library of Marquart (2026), doi:10.5281/zenodo.25374000.
evidence:
- label: mass, companion allowed
  value: "1.14 ± 0.27 Suns (95%: 0.62 to 1.67)"
- label: bent light against a companion
  value: "2,000 to 1 (2,300 to 1 from Gaia alone)"
- label: neighbours that fake it
  value: "0 of 414"
- label: 34 other lenses together
  value: "1.07 ± 0.26 times the expected bending"
- label: star's place in later images
  value: "good to 4.6 mas (VLT, 2022) and 3.2 mas (Webb, 2024), too coarse to decide"
- label: made with
  value: "Claude Opus 5.6 (Anthropic)"
---

## Findings
The entry left one doubt open: an unseen companion could bend the path of the star behind and mimic the signal. We wrote down six tests and their pass marks first, then ran them. A seventh was added when we found the Webb images, before looking at them.

- **A companion is a poor explanation.** We simulated two million background stars with realistic companions. Bent light at the mass expected from colour explains Gaia's visits 2,300 times better than a companion alone. With errors 30 per cent larger it is still 220 times. If a companion is allowed on top of the bending, the mass stays 1.14 ± 0.27 Suns.
- **Neighbouring stars do not fake it.** We fitted 414 neighbours, doubles included, as if the white dwarf had passed them. None reaches +4.4 sigma, though three reach a false signal that strong with the opposite sign. Over 29,808 turned and shifted paths, 0.35 per cent do, nearly all from stars with disturbed positions. Among the 351 stars that behave as well as ours, it is about 1 in 8,000.
- **The satellite's pointing is not to blame.** Using the neighbours as a reference in every visit changes the mass from 1.14 to 1.16.
- **The light correction works for faint neighbours too.** In 80 distant pairs that cannot bend light, Gaia's positions are pulled 1.01 ± 0.02 times as computed, and 0.02 ± 0.04 is left after the correction.
- **Other lenses agree as a group.** We looked at every pass in Gaia DR4 that could show a signal, 53 real ones, and added the bright stars already in the entry. That leaves 34 other lenses with a usable mass. Together they bend light 1.07 ± 0.26 times as much as expected. The 21 faint ones alone give 1.50 ± 0.34 and the 13 bright ones 0.43 ± 0.42.
- **No second star is weighed.** No other lens passes 4 sigma. The red dwarf Gaia DR4 3345752830365960320 still comes out ten times too heavy (3.6 ± 1.0 Suns), and we do not know why.
- **Newer images show no companion, but cannot settle it.** Public Webb images of March 2024 show nothing brighter than a fiftieth of the star between 0.6 and 2 arcseconds from it, and no extra infrared light (-0.01 ± 0.16 magnitudes). They put the star 7.5 ± 3.1 thousandths of an arcsecond east and 2.9 ± 3.2 north of Gaia's path. The white dwarf beside it is off by a similar 6.7 east, so we suspect the camera's distortion. A companion that mimics the signal would give only about 2. Images of the Very Large Telescope from December 2022 are good to 4.6. With both added, the odds against a companion go from 2,300 to 2,000 to 1.

What remains is precision, not an open alternative: the mass is 4.4 sigma from zero but only 2 sigma from an ordinary white dwarf. One Hubble position, or Gaia's full data, would cut the error to about 0.18 Suns.
