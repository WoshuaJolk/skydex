---
parent: gaia-dr4-eleven-lensed-quasar-time-delays-h0
id: false-alarms-from-4000-random-pairs
title: "Chance hardly explains the eleven delays: only 3 of 4,000 pairs of different quasars pass the limits"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "None of the page's 52 test pairs passed, which still allowed about seven false delays. Of 4,000 pairs of different quasars only 3 pass: at most 0.2 false ones. Of 42 delays known before, 26 pass and all 26 are right. Other rules find ten of the eleven again."
images:
  figure: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/assets/false-alarms-from-4000-random-pairs/pairs.webp
  figure_caption: "Each grey dot is a pair of light curves of two different quasars, at its best delay. Blue squares pass the page's limits by chance. Orange dots are the page's eleven. 1,770 pairs below zero aren't drawn. Data: ESA/Gaia/DPAC"
evidence:
  - label: "Random pairs"
    value: "3 of 4,000 pass, with delays of +144, -249 and -256 days"
  - label: "False delays among the 134 systems the page fitted"
    value: "At most 0.17 (95 in 100: 0 to 0.7). None of 52 pairs had allowed up to 7.5"
  - label: "Close pairs that can't be lenses"
    value: "9 of 8,382 pass. Weighted like the page's systems: 0.2 to 0.4 false delays (95 in 100: 0.1 to 1.1)"
  - label: "Delays known before"
    value: "26 of 42 pass, all 26 within 25 days of Raiteri and others 2026. 19 of them weren't among the page's controls"
  - label: "The rules of the page with nine delays"
    value: "Ten of the eleven again within 7 days. D02, D07 and D08 pass all of those rules"
  - label: "Order of arrival"
    value: "All six with a galaxy that is seen fit, by chance once in 64. We sorted them after we knew the order"
reproduce:
  command: python3 findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/check.py
  data_inputs: "The attached tables are enough. They come from Gaia DR4 (grav_lens_observation, grav_lens_component), the lens list of Lemon and others 2023, the Cambridge lensed quasar list, Raiteri and others 2026 and the page's own tables"
  files:
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/README.md
      label: "Files, the marks set before the count, all tests with their outcome, method, sources"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/fit.py
      label: "The page's fit and limits, for the eleven, the known delays and every random pair (numpy, scipy)"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/pairs.csv
      label: "The 4,000 random pairs. Beside it invented.csv, known.csv and delays.csv"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/moving.csv
      label: "8,382 close pairs that can't be lenses. Beside it fitted.csv with the page's systems"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/curves.csv
      label: "543 light curves of 227 systems, built from Gaia's table"
    - path: findings/followups/gaia-dr4-eleven-lensed-quasar-time-delays-h0/code/false-alarms-from-4000-random-pairs/figure.py
      label: "Draws the picture"
---

**Chance hardly explains any of the eleven delays.** The page tried its limits on 52 pairs that are no lenses. None passed, but that still allows 5.6 in 100, which could be seven of the 134 systems it fitted. We tried them on 4,000 pairs of light curves from two different quasars, which can't have a delay. Three passed. That leaves at most 0.2 false delays.

(A quasar is the bright center of a far galaxy. A nearer galaxy can bend its light so that we see it twice. One image then repeats the flicker of the other days or months later. That is the delay.)

## 4,000 pairs without a delay

Each pair is one image of one system and one image of another, known lenses and quasar pairs that aren't classified yet. The three that pass have delays of +144, -249 and -256 days. Two systems aren't measured on the same days, which adds a factor of 1.65 (from 1,000 invented pairs). So at most 0.17 false delays are to be expected in 134 systems (95 in 100: 0 to 0.7). With the search for the best fit carried to its end, only two of the three still pass.

Two of the page's rules, on the scan angle and on Gaia's two fields of view, need columns that our table lacks. They only take candidates away, so our number is an upper limit.

## Delays known before

The page showed 8 of its 11 controls. [Raiteri and others (2026)](https://arxiv.org/abs/2612.02659) print 42 delays up to 450 days. 26 of them pass the page's limits, and all 26 lie within 25 days of the printed value. 19 weren't among the controls. This tests the method, not the light, because both use Gaia.

Twelve of the 26 were also measured from the ground. Ten agree within 2.2 errors. The other two stand in the page's own control table, too: SDSS J1206+4332 (Gaia 94 ± 1 days, ground 111 ± 3) and SBS 1520+530 (151 ± 7 against 130 ± 3). So a printed error can be too small.

## The eleven with other rules

Our rewrite of the page's program repeats all eleven to the day. That only shows that the numbers can be repeated. A real second model is that of the [page with nine delays](https://skydex.org/gaia-dr4-grav-lens-nine-new-quasar-time-delays) by @SinatrasC: fixed memory of the flicker, a straight line for the slow drift, averages over ten days. It gives ten of the eleven again, within 7 days. **D02 PS J1640+1045, D07 SDSS J1304+2001 and D08 J0526-3933 even pass all of its rules.** By both sets of rules these three are the safest.

D01 J0941+0518 comes out at +210 days there instead of +276. The cause is that page's cut of far-off points. Here it takes away 12 measurements at the quasar's brightest and faintest moments. Eight of them come in pairs that agree, so they look real. Without the cut the same model gives +284 (245 to 291).

## Order of arrival

The image farther from the galaxy should flicker first. The page didn't choose by this, so it can count as evidence. 9 of 11 fit, by chance 3 in 100.

The page's fit clearly prefers a galaxy in four of them (D01, D02, D03, D07), and all four fit. Hubble pictures add two. Robert Kadlec sees light between the points of D04 J2308+3201 (0.83 and 1.84 arcseconds from them) and D11 J0734+1915 (0.98 and 0.23), and both fit. Six of six happens by chance once in 64. But we sorted them after we knew the order, so take it as a hint. The two that don't fit (D08, D09) are among the five where no galaxy is seen.

By brightness the order says little. The brighter image leads in 22 of 24 known doubles and in 8 of the eleven. Taken alone, that allows anything from 0 to 10 false ones.

## Three stood in an archive before

Robert Kadlec's [archive of 8 December 2026](https://doi.org/10.5281/zenodo.24964774) lists D02 (-49 ± 11 days), D04 (-158 ± 15) and D11 (+139 ± 10, held back there). It is easy to miss, because its title and summary don't mention delays, and it doesn't say how they were measured. They agree with the page. For D11 Kadlec's lens model expects less, +36 days (16 to 105).

## What this doesn't show

Random pairs don't have the faults that both images of one lens could share. So we also took 8,382 close pairs of points in Gaia's lens table that can't be lenses, because at least one point moves or is near. Nine pass, which makes about 0.2 to 0.4 false delays once they are weighted to the separations and brightness of the page's systems (95 in 100: 0.1 to 1.1), and none of the 2,077 pairs between 1 and 3 arcseconds passes, where nine of the eleven lie. But most of these points are fainter and flicker less than lensed quasars, and all of this is Gaia's light.

The marks were written down before the count, but after we knew the result for the page with nine delays (see the README).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
