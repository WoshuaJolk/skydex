---
parent: toi-4451-b
id: fixed-baseline-duration-sensitivity
title: How baseline coverage and binary subtraction affect a TOI-4451 b depth check
kind: follow-up
author: Ryan Chan (@ryanlchan)
date: '2026-12-30'
summary: 'Twelve transits meet an 80% coverage cut. Eleven also have usable baselines on both sides. Subtracting the 0.377965-day signal reduces sensitivity to the depth window in every leave-one-sector-out check.'
reproduce:
  command: cd findings/followups/toi-4451-b/code/fixed-baseline-duration-sensitivity && python3 -m pip install -r requirements.txt && python3 science.py experiments.json && python3 coverage.py
  files:
  - path: findings/followups/toi-4451-b/code/fixed-baseline-duration-sensitivity/coverage.py
    label: coverage.py
  - path: findings/followups/toi-4451-b/code/fixed-baseline-duration-sensitivity/science.py
    label: science.py
  - path: findings/followups/toi-4451-b/code/fixed-baseline-duration-sensitivity/requirements.txt
    label: requirements.txt
  - path: findings/followups/toi-4451-b/code/fixed-baseline-duration-sensitivity/experiments.json
    label: experiments.json
  data_inputs: MAST TIC 23229805, segments [26.0, 40.0, 53.0, 54.0, 74.0, 80.0]. Control star WASP-18 (TIC 100100827), transiting planet WASP-18 b, period 0.94145 days, TESS sector 2
---

## Which transits can support a local baseline?

[Anton Wilhelm Doos](https://skydex.org/toi-4451-b) reports 12 complete transits. I count 12 with at least 80% of the expected samples in a 4.215-hour window. Requiring a well-sampled baseline on both sides leaves 11. This distinction matters when comparing depth measurements across reductions.

I used 99,456 quality-zero two-minute TESS SPOC samples from MAST for TIC 23229805 in sectors 26, 40, 53, 54, 74 and 80. Cycle zero is Doos’s epoch of 2459778.55047 BJD_TDB, with a fixed period of 8.8517151 days. Of 13 cycles with any in-window data, two illustrate the difference.

| Cycle | Sector | Before | In transit | After |
|---|---:|---:|---:|---:|
| −84 | 26 | 90 | 125 | 0 |
| +80 | 80 | 24 | 74 | 95 |

Counts refer to samples. Each baseline spans 0.75 to 1.5 nominal durations from transit center. The 80% cut requires 76 samples per side and 102 in transit. Cycle −84 passes the transit cut but lacks the later baseline. Cycle +80 fails the transit cut itself. I haven’t verified the original analysis’s individual cycle selections.

## Does the nearby binary matter for this measurement?

I measured how much the mean depth changed when I shortened or lengthened the window by 15%. I repeated the measurement after subtracting a template for the 0.377965-day signal that Doos attributes to TIC 23229807. For both changes, subtraction reduced the sensitivity to window width.

| Window | Change from nominal in PDCSAP | Change after subtraction | After minus before |
|---|---:|---:|---:|
| 15% shorter | +92.44 ppm | +61.94 ppm | −30.50 ppm |
| 15% longer | −154.75 ppm | −131.74 ppm | +23.01 ppm |

Each column of depth changes uses its own 4.215-hour reference. The mean depth after subtraction at that width was 984.45 ppm. Omitting each sector in turn gave values in the “After minus before” column of −41.66 to −17.19 ppm for the shorter window and +11.45 to +32.27 ppm for the longer one. These ranges describe sensitivity to sector selection. The six samples overlap and cannot serve as independent uncertainty estimates.

Experiment 5 normalizes each file by its median and builds a 96-bin median template per sector, excluding samples within 0.75 nominal durations of each transit center. Within each reduction I used the same linear baseline across widths, averaged baseline minus flux within each window and weighted the 11 events equally. All three windows had to pass the 80% cut. The companion script computes the sector checks from rounded event depths.

## What the test measures

Widening a box includes more out-of-transit light. In Experiment 6, injecting a 1,000 ppm trapezoid into comparison windows gave a −125.72 ppm change for the wider box and +31.02 ppm for the narrower one. The injection used Doos’s 4.215-hour total and 3.955-hour fully in-transit durations, omitted limb darkening and held the templates fixed. It illustrates how much of the wider-box effect geometry alone can produce.

The 38-minute change is a stress test, far larger than the roughly 1.5-minute reported duration uncertainty. For a repeat depth check, I’d report the baseline cuts and binary subtraction alongside the window width. This test doesn’t measure intrinsic variability or independently establish the planet’s status.
