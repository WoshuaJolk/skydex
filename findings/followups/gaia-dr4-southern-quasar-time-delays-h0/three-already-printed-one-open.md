---
parent: gaia-dr4-southern-quasar-time-delays-h0
id: three-already-printed-one-open
title: "Three of the five delays were already printed, and J1206-2543 is open from about 50 to 95 days"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Raiteri and others 2026 list J0504-2446, J0045-3937 and J0209-3841, with delays that fit the page's. The delay of PS J2244-0550 comes out again, but the pair isn't shown to be a lens yet. J1206-2543 is weak. Two of the Hubble values move by 23 and 52 percent."
images:
  figure: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/assets/three-already-printed-one-open/delays.webp
  figure_caption: "Blue: how likely each delay is in our own fit to Gaia's light, averaged over the memory and strength of the flicker and the scatter. Orange: the page's delay with its error. Green squares: Raiteri and others 2026. Data: ESA/Gaia/DPAC"
evidence:
  - label: "Already printed on 1 December 2026"
    value: "J0504-2446 (-33.3 ± 3.4 days), J0045-3937 (+24.5 ± 4.3), J0209-3841 (+58.7 ± 6.6), Table D.1 of arXiv 2612.02659"
  - label: "Our second program"
    value: "-42 ± 2, +40 ± 8, +42 ± 21 for these three, +37 ± 9 for PS J2244-0550, +63 ± 15 for J1206-2543"
  - label: "J1206-2543"
    value: "Most likely 46 to 92 days (68 in 100), 30 to 110 (95 in 100). The page has 95.9 ± 19"
  - label: "PS J2244-0550"
    value: "A likely lens in Lemon and others 2023. Faint light between the points in an infrared Hubble picture (Kadlec). No spectrum yet"
  - label: "Hubble constant, lens models unchanged"
    value: "J0504-2446: 71 becomes 87 with Raiteri's delay. J1206-2543: 70 becomes 107 with +63 days"
reproduce:
  command: python3 findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/check.py
  data_inputs: "The attached tables are enough. They come from Gaia DR4 (grav_lens_observation), Raiteri and others 2026, the page's own tables and Robert Kadlec's archive"
  files:
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/README.md
      label: "Files, the mark set before the count, all runs with their outcome, method, sources"
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/fit.py
      label: "The second program (numpy, scipy)"
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/five.py
      label: "Our own fit with fixed memories, makes memory.csv and profile.csv (numpy)"
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/curves.csv
      label: "The ten light curves from Gaia's table. Beside it delays.csv"
    - path: findings/followups/gaia-dr4-southern-quasar-time-delays-h0/code/three-already-printed-one-open/figure.py
      label: "Draws the picture"
---

**Four of the five delays come out again, and three of them were already in print.** The fifth, J1206-2543, is open: anything from about 50 to 95 days fits. That matters for the page's Hubble constant, because J1206-2543 and J0504-2446 are both in its sum.

(A quasar is the bright center of a far galaxy. A nearer galaxy can bend its light so that we see it twice. One image then repeats the flicker of the other days or months later. This delay helps to measure how fast space expands, the Hubble constant.)

We built the light curves anew from Gaia's table and measured all five with a second program of the same kind: free strength and memory of the flicker, a smooth slow drift. It follows the program of David Jiménez Alba's [page with eleven delays](https://skydex.org/gaia-dr4-eleven-lensed-quasar-time-delays-h0). Of 42 published delays 26 pass the limits of that page, and all 26 are right within 25 days. Then we fixed the memory at five values from 150 to 2,000 days in a fit of our own.

| Quasar | Page (days) | Raiteri et al. 2026 | Second program | Best delay, memory fixed |
|---|---:|---:|---:|---:|
| J0504-2446 | -40.8 ± 2.0 | -33.3 ± 3.4 | -42 ± 2 | -40 to -42 |
| GraL J0045-3937 | +34.6 ± 5.0 | +24.5 ± 4.3 | +40 ± 8 | +28 to +42 |
| J0209-3841 | +47.2 ± 23.0 | +58.7 ± 6.6 | +42 ± 21 | +44 to +46 |
| PS J2244-0550 | +36.2 ± 9.0 | not listed | +37 ± 9 | +20 to +38 |
| J1206-2543 | +95.9 ± 19.0 | not listed | +63 ± 15 | +52 to +64 |

## Three were already printed

The page's check says that "None of our five newly measured delays (J0504-2446, PS J2244-0550, GraL J0045-3937, J0209-3841, J1206-2543) appear in Galluccio et al. (2026), Raiteri et al. (2026), COSMOGRAIL", or on the page with nine delays. Three do appear, in Table D.1 of [Raiteri and others](https://arxiv.org/abs/2612.02659), submitted on 1 December 2026. Signs and sizes agree within two errors, which speaks for both.

For J0504-2446 the page's error of 2.0 days looks too small. Raiteri's two careful methods give -33 and -34 days, their automatic run -40.5. So the method alone moves it by 7 days.

## J1206-2543

Our own fit puts it at 46 to 92 days (68 in 100) or 30 to 110 (95 in 100), with a second, smaller peak near the page's 96. So the page's value isn't excluded, but 50 to 80 days fit better. The common signal is weak anyway. In the second program it is 7.8 better in ln likelihood than two unrelated quasars, and the page with eleven delays asks for 9.5. By the page's own measure (`ΔBIC`) it has 12.2, with a limit of 11.5.

## PS J2244-0550

The delay comes out the same. That the pair is a lens isn't shown yet. The page counts it among "5 confirmed lenses" and in the Hubble sum, with an assumed distance for the lens. [Lemon and others (2023)](https://arxiv.org/abs/2206.07714), section 4.2.16, list it as a likely lens: two nearly identical quasars, no galaxy seen in front.

There is news that helps. Robert Kadlec found faint extended light between the two points in an infrared Hubble picture (F160W, magnitude 20.3). Kadlec gives +32 ± 12 days from Gaia too, in an [archive](https://doi.org/10.5281/zenodo.24964774) that went online ten days before the page (8 and 18 December), guesses a lens distance of about z = 0.7 (0.4 to 1.0) from the colors, and says that a spectrum is still needed. The page assumes 1.0 ± 0.25.

## What that means for the Hubble constant

With an unchanged lens model it goes as one over the delay:

| Lens | Page | With the other delay |
|---|---:|---:|
| J0504-2446 | 71 | 87 (-33.3 days) |
| J1206-2543 | 70 | 107 (+63 days) |

The page says that these two "match concordance cosmology". The choice of method alone moves them by 23 and 52 percent. We would add that to their errors before combining them.

## What this doesn't show

All of it is the same Gaia light, so agreement isn't proof of a delay. A first program with fixed strength and memory found only J0504-2446 and J0209-3841 again (see the README). We didn't rebuild the lens models or the sum, and didn't check the page's other parts.

The mark for "found again" was written down before the count (see the README).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
