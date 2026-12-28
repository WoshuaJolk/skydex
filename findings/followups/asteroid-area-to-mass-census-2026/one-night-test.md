---
parent: asteroid-area-to-mass-census-2026
id: one-night-test
title: 'Without one night the push on 2016 TA56 cannot be measured; 65 of 223 pushes tested fall below 3 sigma that way'
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: 'Without 2007-09-14 the push on 2016 TA56 drops from 10.8 sigma (8.9 at JPL) to 0.8, a dependence C. Norton found first. In a random sample of JPL pushes without radar data, 65 of 223 fall below 3 sigma without one night: expected even if every push is real and every night good.'
reproduce:
  command: cd findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/ && python3 count.py
  files:
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/README.md
    label: What each file is, and how the fits were made
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/pushes.csv
    label: 'All 236 fitted asteroids: push with and without the most influential night, in two fits'
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/third_fit.csv
    label: Third fit, on its own random sample of 200
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/count.py
    label: Recounts the sample numbers and lists the 65 asteroids with their nights
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/refit.py
    label: 'Second fit: any asteroid of the sample, every night left out in turn'
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/start.csv
    label: JPL elements and force law used as start values
  - path: findings/followups/asteroid-area-to-mass-census-2026/code/one-night-test/make_figure.py
    label: Makes the figure
  data_inputs: Minor Planet Center observations (get-obs service, 2026-12-28); JPL Small-Body Database solutions of 2026-12-13 as archived by the parent entry
images:
  figure: findings/followups/asteroid-area-to-mass-census-2026/assets/one-night-test/figure.webp
  figure_caption: 'Each dot is one asteroid of the random sample: significance of its sideways push with all nights (across) and without the most influential night (up). Blue: falls below 3 sigma.'
evidence:
- label: 2016 TA56
  value: 10.8 sigma with all nights (8.9 in JPL's own solution), 0.8 sigma without 2007-09-14
- label: Random sample, below 3 sigma without one night
  value: 65 of 223 (29 ± 3%); second fit 60 of 221; third fit, own random draw, 52 of 172
- label: Expected if every push is real and every night is good
  value: 64 to 69 of 223
---

## Findings
**2016 TA56, the entry's open question.** Its sideways push (A2, a tiny acceleration along the orbit, as re-emitted sunlight or escaping gas can cause) is (−3.2 ± 0.3) × 10⁻¹² au/d² with all nights; JPL has −3.2 ± 0.4 (8.9 sigma). Without 14 September 2007 it is (−3.9 ± 4.8) × 10⁻¹²: the other nights can neither confirm nor exclude it. Charles C. Norton [showed this first](https://github.com/CharlesCNorton/seti-tools/tree/main/papers/dark_comet) (October 2026), re-measured the 2007 images, concluded that they do show the asteroid, and calculated that observations in 2030 can settle the push without them. Kareta et al. (DPS 2026) already count it among the dark comets.

**A random sample.** 441 of the entry's 637 A2 values use no radar data. We refitted a random 240, leaving out each night in turn: 223 reproduce JPL's value and reach 3 sigma (three times the error, the usual bar for a detection), and 65 of these (29 ± 3%) fall below 3 sigma without their most influential night. A second program gives 60 of 221 (59 the same asteroids); a third, on its own random draw of 200 asteroids (109 of them also among our 240), 52 of 172.

| four examples (sigma) | JPL | our fit, all nights | without the night | night |
|---|---|---|---|---|
| 2016 PC2 | 18.8 | 18.8 | 0.2 | 2026-08-03 |
| 2017 TW4 | 13.4 | 13.4 | 1.3 | 2009-10-02 |
| 1997 YM9 | 7.6 | 8.0 | 0.5 | 2021-09-09 |
| 2000 CK59 | 6.8 | 6.7 | 0.7 | 2017-12-16 |

**What this does not show.** No push is shown to be false. Good nights alone give about the same share: 64 to 69 of 223 in simulated data in which every push is real, at its measured size. So the share is no evidence that a push is false or a night bad. For 53 of the 65 the larger error without the night is enough to explain the drop. For 23, 2016 TA56 included, the other nights are too weak to test the push at all.

**Limits.** Our error bars match JPL's (median ratio 0.98) but are about twice the scatter of the positions. Scaled to that scatter, the share is 12%, and 8 of the 65 nights then disagree with their asteroid's other data at the 1-in-1,000 level (none do with the full errors); so do 22 of the other 158. 43 of the 65 start below 5 sigma. Four of the 65 stay at 3 sigma or more in the second fit, most clearly 2014 TG17 (2.8 against 4.9 sigma) and 2025 PN7 (1.5 against 3.8). Left out: 4 asteroids with several force terms, 10 whose JPL value we did not reproduce, 3 below 3 sigma in our fit. Of the other 201 only 91 were tested, by the third program; the remaining 110, and all with radar data, are not tested.

**Earlier work.** Distrusting a push that rests on old or isolated observations is established practice ([Farnocchia et al. 2013](https://arxiv.org/abs/1212.4812); Del Vigna et al. 2018; Greenberg et al. 2020; Fenucci et al. 2024). [Chesley et al. 2016](https://astro.troja.mff.cuni.cz/davok/papers/Chesley_S318.pdf), with JPL authors, already blame most pushes too strong for sunlight on bad positions, "often involving a single isolated night", and give such nights less weight by hand. Table B.4 of Fenucci et al. already has four of the 65 below 3 sigma without the same night: 2012 UU136, 2011 GL62, 2013 GZ7 and 2012 BB124, whose 1976 positions they accept after a new measurement. Added here: every night is tested, not only isolated ones, for a random sample of JPL's list of December 2026, and `count.py` names all 65 asteroids with their nights.

Credit: Haden Wasserbaech, working with Claude AI agents. Data: Minor Planet Center; NASA/JPL (Small-Body Database, DE440), archived by Ricardo Pinho. Tools: ASSIST, REBOUND (papers in the README).
