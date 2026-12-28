---
parent: gaia-dr4-substellar-orbits-velocity-test
id: orbits-that-are-not-there
title: "314,149 Gaia orbits tested with velocities: 14,431 are not there, and the catalogue holds warning signs"
kind: follow-up
author: Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)
date: 2026-12-27
summary: "The velocity test now covers 314,149 Gaia DR4 orbits: 255,573 are real, 14,431 false. Under 3 days 89% are false, at 300 to 1,000 days 2%. Warning signs without velocities work on bright stars but fail on APOGEE-only ones. 140 dark companions confirmed."
images:
  figure: findings/followups/gaia-dr4-substellar-orbits-velocity-test/assets/orbits-that-are-not-there/hero.webp
  figure_caption: >-
    Measured speed divided by the speed the orbit demands, for 314,149 Gaia DR4 orbits. Blue orbits are real and gather near 1.
    Orange orbits are false. They dominate under 3 days, stand in columns at the rhythms of Gaia's scanning (25, 47 and 92 days),
    and pile up near 1,800 days.
reproduce:
  command: python3 findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/velocity_check.py 4373465352415301632 6752708562445074560
  files:
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/velocity_check.py
      label: "Test any Gaia DR4 orbit from its source ID, straight from the Gaia archive"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/pipeline.py
      label: "The whole analysis, from the bulk files to every number here"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/plan.md
      label: "Test rules written before the run, and every later change with its reason"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/refuted.csv
      label: "The 10,572 false orbits of the precise sample"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/refuted_wider.csv
      label: "The other 3,859 false orbits"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/dark_companions.csv
      label: "The 140 confirmed dark companions"
    - path: findings/followups/gaia-dr4-substellar-orbits-velocity-test/code/orbits-that-are-not-there/results.json
      label: "Counts by orbit type, period, star type and companion mass"
  data_inputs: >-
    Gaia DR4 bulk files NssTwoBodyOrbit, NssMasses, SpuriousSignal, GaiaSourceWithRv and RvsEpochParametersSingle; SDSS DR20
    APOGEE visit velocities (MADGICS and the standard pipeline); GAMS catalogue (tap.gams-triage.org)
evidence:
  - label: Orbits tested
    value: "314,149 (6,585 in the entry): 255,573 real, 14,431 false, 44,145 undecided"
  - label: Controls
    value: "Orbits that Gaia fitted with velocities: 99.7% real. Orbits borrowed from other stars: 3.4% real"
  - label: False below 80 Jupiter masses
    value: "33%; 9% if the tilt is known to 4.3 degrees or better, 45% if not"
  - label: Warning signs, ranking score
    value: "0.948 on stars kept aside, 0.958 below 80 Jupiter masses, 0.745 on APOGEE-only stars (our limit was 0.85, so this one fails)"
  - label: Dark companions
    value: "213 testable, 140 confirmed, 2 refuted, about 4 confirmed by chance"
  - label: Effect on the entry
    value: "None of the 183 confirmed companions fails. Two refuted giants do move, only slower than claimed"
---

## Plain-language summary
Gaia has published millions of orbits of stars that seem to wobble around an unseen partner. We checked 314,149 of them against how fast the stars really move: most are right, 14,431 are not there, and the false ones leave fingerprints that help to spot them even when no speed was measured.

## Methods
An orbit on the sky predicts the star's velocity curve. Of the 4.1 million orbits fitted to positions alone, we took those with at least 8 single-visit Gaia velocities, drew 128 versions of each within the published errors and compared them with the velocities. An orbit is **real** if the star moves in step with it at more than half the demanded speed, and **false** if the star moves at less than half the demanded speed and falls more than 4 sigma short of it. An orbit counts as testable if the velocity errors would allow a verdict, judged before looking at the outcome. The "precise" sample uses errors half as large.

Two controls: orbits that Gaia fitted to positions and velocities together come out 99.7% real and 0.2% false, and orbits borrowed from other stars come out 3.4% real.

For the warning signs we trained a model on 70% of the stars, using only columns that contain no spectra. We then scored it on the other 30% and on companions below 80 Jupiter masses, which it had never seen.

![Sweep through the claimed period: how fast the stars move compared with what their orbits demand](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/gaia-dr4-substellar-orbits-velocity-test/assets/orbits-that-are-not-there/sweep.webp)

## Results
**Where the false orbits are** (precise sample, share of decided orbits):

| Claimed period (days) | Real | False | False share |
|---|---|---|---|
| under 3 | 453 | 3,777 | 89% |
| 3 to 10 | 1,843 | 1,029 | 36% |
| 10 to 30 | 11,981 | 1,348 | 10% |
| 30 to 100 | 14,197 | 1,029 | 6.8% |
| 100 to 300 | 17,036 | 531 | 3.0% |
| 300 to 1,000 | 33,605 | 753 | 2.2% |
| 1,000 to 1,500 | 13,124 | 202 | 1.5% |
| 1,500 to 2,200 | 12,007 | 1,568 | 12% |
| over 2,200 | 14,407 | 335 | 2.3% |

- **Solution type matters.** False shares are 5.3% for Orbital, 5.1% for OrbitalPoorlyConstrained and 18% for OrbitalAlternative.
- **False orbits follow Gaia's scanning.** They peak at 25, 47 and 92 days, where 16 to 24% are false (wider sample).
- **The pile-up near 1,800 days is mostly a problem of giants.** At 1,600 to 1,900 days 18% of giants fail, against 1 of 591 dwarfs. The failing giants show about a quarter of the demanded speed, typically 1 km/s, which their own pulsations could cause.

![4.5 million velocities of the precise sample against the predicted velocity](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/gaia-dr4-substellar-orbits-velocity-test/assets/orbits-that-are-not-there/stack.webp)

**Warning signs without velocities.** The model ranks a real orbit above a false one 94.8 ± 0.2% of the time on stars kept aside (81% with the period alone) and 95.8 ± 0.6% for companions below 80 Jupiter masses (85%). A few single columns already do much of the work:

![Share of false orbits for each warning sign](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/gaia-dr4-substellar-orbits-velocity-test/assets/orbits-that-are-not-there/signs.webp)

- **Tilt error** is the most useful single cut. If the inclination is known to 4.3 degrees or better, 1% of orbits are false, or 9% for light companions.
- **A low RUWE is a bad sign.** Only 1.4% of the orbits come with a RUWE at all. Where it is given and is 1.11 or less, 81% are false.
- **Two of our preset goals failed.** For light companions the model's probabilities are too optimistic (off by 0.09 on average, limit 0.05). On stars that only APOGEE can check it reaches 0.745, below the limit of 0.85. We therefore publish no reliability score for stars without velocities.

**Heavy dark companions.** GAMS lists orbits whose partner is too heavy for the light it gives off. Of 213 that velocities can test, 140 match the full predicted speed, also with any single visit left out; about 4 would do so by chance. Twin stars blended together can imitate a dark companion by widening the lines in step with the orbit; none of the 38 stars with enough line widths to check does this. Most are of white dwarf mass, and 28 exceed 1.25 Suns, including the black hole Gaia BH1. Five of those 28 were not found discussed individually before:

| Gaia DR4 | Companion mass if dark (Suns) | Period (days) | Measured / demanded speed |
|---|---|---|---|
| 5550704790052293248 | 1.39 | 78.3 | 0.92 ± 0.11 |
| 5343513746648136192 | 1.39 | 313.4 | 1.00 ± 0.14 |
| 5584827927264902400 | 1.33 | 7,794 | 1.07 ± 0.12 |
| 2061293691732075264 | 1.32 | 1,450 | 0.80 ± 0.13 |
| 3091265538355830144 | 1.26 | 1,459 | 1.12 ± 0.15 |

These masses fit either a very heavy white dwarf or a light neutron star, and they scale with the assumed mass of the visible star. Two candidates fail: 6752708562445074560 and 6675421450584118656 (22.9 days, 0.18 ± 0.16 of the demanded speed).

## Prior work
[OpenOrbit](https://arxiv.org/abs/2612.30798) tested its own, separate orbit catalogue with Gaia velocities in a similar way (92% of testable orbits confirmed), and Gaia's [processing paper](https://arxiv.org/abs/2612.04623) and [arXiv:2612.27324](https://arxiv.org/abs/2612.27324) already warn of false orbits at certain periods. We found no velocity test of Gaia's published orbit table as a whole and no warning signs calibrated on it. All 140 dark companions are candidates of the [GAMS catalogue](https://arxiv.org/abs/2612.15890), so none is claimed as a discovery: 53 are also discussed individually elsewhere, and 87 were not found discussed. The refuted 6752708562445074560 was refuted before in Zenodo 25331595. Two Zenodo records on such tests (25422450 and 25331595) could be found but not opened.

## Caveats
- **"False" means that the published orbit is wrong, not that the star is single.** APOGEE agrees with 203 of 282 false verdicts it can test, but sees 47 of those stars moving in step, where about 25 are expected by chance. So perhaps 8% of the false verdicts are real pairs, probably with blended light that hides the motion in Gaia's spectra.
- **The shares apply to orbits that velocities can test**: brighter stars and faster motions. The APOGEE-only result shows that they cannot simply be carried over to fainter stars.
- **The rules changed during the work.** The first rule left 37% of the orbits undecided and was harder on real orbits with a poorly known size, so we replaced it after trial runs. It gives the same pattern with 8.1% false overall, 94% below 3 days and 3.2% at 300 to 1,000 days. The first model also used a mass column that indirectly revealed whether Gaia had its own velocity orbit. We removed it and scored the kept-aside stars a second time. plan.md lists every change.
- **The entry holds.** None of its 183 confirmed companions fails here. Of its 236 refuted orbits, two giants (2567389307606743168 and 539931922310179072) do move in step, only slower than claimed.
- **Next test.** Gaia's raw positions of the false orbits near 1,800 days would show whether the wobble itself is false or belongs to another period.
