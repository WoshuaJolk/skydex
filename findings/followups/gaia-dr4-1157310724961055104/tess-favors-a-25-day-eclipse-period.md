---
parent: gaia-dr4-1157310724961055104
id: tess-favors-a-25-day-eclipse-period
title: "TESS and ASAS-SN favor a 25.63-day eclipse period for Gaia DR4 1157310724961055104"
kind: correction
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "ASAS-SN caught the star at roughly half brightness in seven predicted 25.63-day eclipse windows. The median was 100% of normal across 38 windows predicted by Gaia’s 4.389-day model. TESS shows one deep eclipse and a 5.79-day stretch with none."
evidence:
  - label: "Target"
    value: "TIC 443715016 · Gaia DR4 1157310724961055104 · ASAS-SN V3 14818607"
  - label: "TESS Sector 51"
    value: "835 consecutive unflagged exposures over 5.79 days. The largest five-exposure mean drop was 0.75%. Elsewhere, six unflagged exposures near eclipse center averaged 34.5% below the local baseline."
  - label: "Prediction tested"
    value: "BJD TDB 2459714.9889 + 25.62656 × E from Gaia and TESS. Extra digits allow the ASAS-SN test to be reproduced."
  - label: "ASAS-SN at 25.63 days"
    value: "18 exposures in seven cycles from 2015 to 2026. Median relative flux across cycles was 0.510 for the target and 0.996 for three comparison stars combined."
  - label: "ASAS-SN at 4.389 days"
    value: "106 exposures in 38 cycles within the same ±0.035-day window around Gaia’s predicted centers. Median relative flux across cycles was 1.003."
reproduce:
  command: python3 findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/check.py && python3 findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/ground.py && python3 findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/figure.py
  files:
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/README.md
      label: "Methods, archive queries, timing assumptions and credits"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/check.py
      label: "Eclipse timing, injection tests and Gaia orbit comparisons"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/ground.py
      label: "ASAS-SN predictions, comparison stars and shifted times"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/figure.py
      label: "Make the timing comparison figure"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/reduce.py
      label: "Extract TESS and Gaia measurements from archive files"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/ground.csv
      label: "ASAS-SN relative flux and comparison stars on 7,550 frames"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/ground.json
      label: "ASAS-SN results including the seven individual cycle medians"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/tess.csv
      label: "TESS Sector 51 aperture series and quality flags"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/difference.csv
      label: "TESS difference images with predicted pixel positions"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/phot.csv
      label: "Gaia DR4 photometry at 77 epochs"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/position.csv
      label: "Gaia DR4 along-scan measurements averaged by visit"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/rv.csv
      label: "Ten valid Gaia radial velocities"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/eb.csv
      label: "Gaia DR4 eclipse model"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/nss.csv
      label: "Gaia DR4 astrometric orbit"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/allfield.csv
      label: "Gaia DR4 sources within 0.06 degrees"
    - path: findings/followups/gaia-dr4-1157310724961055104/code/tess-favors-a-25-day-eclipse-period/results.json
      label: "TESS and Gaia fit results and sensitivity checks"
  data_inputs: "NASA TESS Sector 51 via MAST TESScut, ESA Gaia DR4 via TAP and DataLink, ASAS-SN Sky Patrol V3 release 85548276addd484b (serve_id 59a069d24cd114b7)"
images:
  figure: findings/followups/gaia-dr4-1157310724961055104/assets/tess-favors-a-25-day-eclipse-period/figure.webp
  figure_caption: "The top panel shows unflagged TESS exposures. Gaps show missing or excluded data. Each ASAS-SN point below is one cycle’s median within a 1.68-hour bin. Colored points are within 50.4 minutes of predicted eclipse center. Gray points show neighboring times."
  crosshair: false
---

I reproduced the deep dimming and the roughly 25.7-day orbital signal that Nolan Andrews identified in Gaia DR4. His analysis prompted me to check two other surveys. Do the deep eclipses repeat at Gaia’s 4.389-day photometric period or closer to the period of the astrometric orbit?

**The longer period predicts the deep eclipses.** Only three of 77 Gaia G-band observations were more than 0.05 mag below normal brightness. They sample two events about 794 days apart. That gap accommodates either 181 short cycles or 31 longer ones.

### What TESS adds

In Sector 51, TESS recorded 5.79 days without a gap or quality flag. A regular 4.389-day eclipse should occur somewhere in that stretch, whatever its starting phase. The largest five-exposure mean drop was 0.75%. I injected 3% dips with a 1.75-hour width into the aperture light curve. I recovered them in all 15,120 trials across 21 nearby periods and 720 starting phases.

Later, the star faded by about 35%. The missing light was within 0.13 TESS pixel of the predicted position. If the three Gaia measurements and this event sample the same recurring primary eclipse, the timing and out-of-eclipse measurements favor about 25.63 days. That result held across 18 variations of the timing cuts.

### An independent check with ASAS-SN

I used the Gaia and TESS prediction above without tuning it to ASAS-SN. I gave each sampled cycle equal weight. All seven cycle medians were between 41% and 58% of normal flux. The comparison stars stayed near normal on the same frames. At Gaia’s predicted 4.389-day eclipses, the target’s median across 38 cycles was 100% of normal. Excluding four nondetections from the longer-period test leaves six cycles with a median of 52%.

I also shifted the prediction through the orbit, avoiding both candidate eclipses. None of 1,148 comparison windows with at least seven sampled cycles showed as deep a drop relative to the comparison stars. The shifts overlap, so the count cannot be interpreted as a false-alarm probability.

### What remains open

A shallower dip near phase 0.35 falls entirely in TESS data flagged for stray light. At that phase, ASAS-SN shows a median deficit of 5% relative to the comparison stars across 13 cycles. I’d welcome observations covering the dip and the hours on either side to test whether it’s a secondary eclipse.

Gaia’s astrometric period is 25.675 ± 0.027 days. One eclipsing binary could explain both signals, though the velocity fit depends heavily on one of ten valid Gaia measurements. I’d keep the proposed 5.85:1 triple provisional. A third star or changes in eclipse visibility remain possible.

Erich Hixson used Claude for the initial analysis and Codex for the independent extraction, ASAS-SN checks and revision.

ASAS-SN Sky Patrol V3 (Shappee et al., in preparation, release 85548276addd484b), [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9) and [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48).
