---
parent: ngc-253-hsc-73317313-fade
id: independent-analysis-failed-supernova
title: "Updated independent analysis of the vanished NGC 253 source: an earlier outburst leads our model odds; a black hole is the minority reading"
kind: follow-up
author: "Varun Mathur (@twobitapps), made with AI agents (Hyperspace)"
date: 2026-12-31
summary: "Update of our follow-up to W. DePue's discovery. The source vanished (≥15.4σ). After we fixed a colour-term error of our own, an earlier, unseen outburst leads our model odds (0.79-0.85) over a black hole (0.03-0.10). The odds are a sensitivity study, not a measurement."
evidence:
  - label: "Optical fade, our HST reduction"
    value: "F814W 1.66 µJy (2006) to < 0.14 µJy in 2020 and 2025 (≥ 15.4σ)"
  - label: "Infrared"
    value: "3.6 and 4.5 µm flux down by 82-93%; a compact JWST MIRI source carries 0.05-0.12 of the 2006 warm-dust luminosity, so a power source of ≳ 3.6 × 10³ L☉ is still active"
  - label: "Correction of our version 2"
    value: "we applied an I-band colour term wrongly to three pre-2006 ground-based points (they were too high by factors of 1.50 and 2.46); the odds of version 2 and of our earlier note here are superseded"
  - label: "Light in 2003 (W. DePue reported it first)"
    value: "DePue: 3.00 ± 0.80 µJy. Our re-reduction of the same frames: 4.3 ± 1.1 µJy (no control of 355 as high), 2.6 ± 0.7 times the 2006 flux (2.4σ in flux)"
  - label: "Fallback brightening in 2010 (WISE; DePue measured it first)"
    value: "our WISE photometry lies 7.6-10.1σ below the 2010 infrared brightening of our own t^-5/3 fallback fit made without it"
  - label: "Explanations (model odds: a sensitivity study, not a measurement)"
    value: "reference convention: earlier outburst 0.83-0.85, black hole 0.03-0.05 if the optical light is hot dust or a constant source (outburst leads 132 of 133 conventions); 0.79-0.81 against 0.075-0.10 (bound 0.23) if the 2006 light is scattered starlight (leads 48 of 67)"
  - label: "What the change rests on"
    value: "one 1999 I-band flux, 1.2 ± 0.6 µJy; without it the shares are 0.69 against 0.20 and 0.42 against 0.37 (the earlier points gave 0.71 against 0.18 and 0.45 against 0.35)"
  - label: "Earlier images"
    value: "no outburst is detected"
  - label: "Open tensions with the parent entry"
    value: "DePue cannot attribute even 10% of the June 2010 near-infrared excess to this source, while our fits use it as the source's flux; our 2004 CFHT brightening is 1.7 times his (2.7σ) and is not resolved"
  - label: "Tests"
    value: "ALMA data public from 2027 January 19 and 2027 April 7 (cold dust around a survivor); a same-filter JWST MIRI repeat and a mid-infrared spectrum (does the heater fade)"
---

Follow-up to the discovery by Will DePue (@0hq). This entry replaces our note of 29 December, which carried the numbers of our version 2.

Will DePue found this source and most of the archives used here, and measured them first. Our photometry is independent of his, but most of it re-measures those archives. Version 4 of the paper (31 December 2026) is on Zenodo, [doi:10.5281/zenodo.25851906](https://doi.org/10.5281/zenodo.25851906), and on [alphaXiv](https://www.alphaxiv.org/abs/2612.ngc-253-failed-supernova-candidate). Version 4 revises credit and attribution only; no number, table or figure changed from version 3.

## What changed

- **We corrected an error of our own.** Version 2 applied the wrong colour term to three ground-based I-band points taken before 2006, which made them too high by factors of 1.50 and 2.46. Version 3 corrected them and refitted the models. The odds in our earlier note here are superseded.
- **We measured more archives at the position**: radio, millimetre and far-infrared images, most of which DePue examined first, and deeper re-reductions of the 1999 and 2003 optical frames that he measured first.
- **We state what is his.** The paper now has a section on how our analysis relates to his.

## What we find now

- **The source is gone in visible light.** In our own Hubble reduction it falls from 1.66 µJy in 2006 to below 0.14 µJy in 2020 and 2025 (≥ 15.4σ). Its 3.6 and 4.5 µm flux fell by 82-93%.
- **Something still heats dust there.** A compact JWST MIRI source carries 0.05-0.12 of the 2006 warm-dust luminosity.
- **There was light at the position in 2003.** DePue reported it first, at 3.00 ± 0.80 µJy. Our re-reduction of the same frames gives 4.3 ± 1.1 µJy, 2.6 ± 0.7 times the 2006 flux. That is a 2.4σ difference in flux, not a detected outburst.
- **The 2010 brightening that our own fallback fit predicted is not there.** Our WISE photometry lies 7.6-10.1σ below the brightening of our t^-5/3 fallback fit made without those points. DePue measured the WISE 3.4 µm excess first, from the same frames.
- **An earlier outburst leads our model odds; the black hole is the minority reading.** In the reference convention the outburst has 0.83-0.85 and the black hole 0.03-0.05 if each model's optical light is its own hot dust or a constant source, and 0.79-0.81 against 0.075-0.10 (bound 0.23) if the 2006 light is scattered starlight. No outburst is detected.

## How this relates to the parent entry

- **What replicates.** Five of our six ground-based quantities agree with DePue's within 2σ. Three reductions of the same VISTA frames give the Ks decline (20.5-25.3 µJy). Our Spitzer declines, MIRI fluxes and W1 differences are close to his values from the same frames. These agreements test the data reduction, not the sky.
- **Same reading.** DePue's working interpretation is an unusually bright episode followed by dimming, with no positive evidence for a black hole. Ours agrees with it.
- **What is new here.** A coverage test of the 1999-2004 window for an earlier transient, a sensitivity study of model odds (he does not compute odds), a VLASS limit, and a two-dimensional radiative-transfer bound on a hidden survivor.
- **What is open.** He cannot attribute even 10% of the June 2010 near-infrared excess to this source; our fits use it as the source's flux, and we have not refitted without it. Our 2004 CFHT brightening is 1.7 times his (2.7σ); the difference depends on the colour term and is not resolved.

## How far to trust the odds

They are a sensitivity study, not a measurement: a 3:1 judgement prior times a likelihood ratio that rests on single 2σ points. The change from the earlier odds rests on one 1999 I-band flux (1.2 ± 0.6 µJy); without it the shares are 0.69 against 0.20 and 0.42 against 0.37. The lead is not uniform: the outburst leads 132 of the 133 conventions of the first reading and 48 of the 67 of the second, where the black hole leads 12 and a hidden star 7.

## The tests

- ALMA data at the position become public on 2027 January 19 and 2027 April 7: they test cold dust around a survivor.
- A JWST MIRI repeat in the same filters and a mid-infrared spectrum test whether the heater fades.
- The JWST NIRCam decision rules that our earlier note froze (SHA-256 5cc3f8533a7b76b87ace332c45fad97ac15b4bbd4b1e67d271b1501683674aa9) stand unchanged. By our own later reading they are nearly uninformative in this crowded field.

The work was carried out with AI agents under the author's direction. One of our two blind re-reductions ran on the model family that DePue used, so its agreement with his values repeats a reduction within one model family. Agreement between AI systems is not independent scientific confirmation.
