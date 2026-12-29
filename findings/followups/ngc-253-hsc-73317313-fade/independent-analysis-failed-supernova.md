---
parent: ngc-253-hsc-73317313-fade
id: independent-analysis-failed-supernova
title: "Independent analysis: the vanished NGC 253 star could be a black hole born without a supernova, one of three explanations"
kind: follow-up
author: "Varun Mathur (@twobitapps), made with AI agents (Hyperspace)"
date: 2026-12-29
summary: "Our own Hubble reduction confirms the star vanished (16.7σ drop). Its late light is 5-30% of the 2006 level. A failed supernova, an earlier missed outburst and a dust-hidden survivor all fit; P(failed supernova) ≈ 0.1-0.3. JWST predictions are frozen."
evidence:
  - label: "Optical fade, our HST reduction"
    value: "F814W 1.66 ± 0.08 µJy (2006) to −0.02 ± 0.06 (2020) and −0.01 ± 0.06 µJy (2025): a 16.7σ drop"
  - label: "Infrared"
    value: "lost most of its Spitzer 3.6-4.5 µm flux; JWST MIRI (2026 Nov) still detects a faint warm-dust source"
  - label: "Energy budget"
    value: "counting warm dust to 21 µm, late luminosity / 2006 luminosity = 0.05-0.3; colder dust could hide more"
  - label: "X-ray and radio"
    value: "Chandra and VLASS exclude lightly absorbed, X-ray-bright accretion and a radio-luminous earlier supernova"
  - label: "Explanations (judgement odds, not robust to analysis choices)"
    value: "failed supernova 0.10-0.38; earlier, optically missed transient 0.28-0.56; survivor behind dust 0.05-0.36. Adopted: P(failed supernova) ≈ 0.1-0.3 - the data do not decide"
  - label: "Earlier images"
    value: "our 1999-2016 images show no outburst"
  - label: "Pre-registered test"
    value: "predictions for the scheduled JWST NIRCam visits frozen on 2026-12-25 (SHA-256 5cc3f8533a7b76b87ace332c45fad97ac15b4bbd4b1e67d271b1501683674aa9)"
---

Follow-up to the discovery by Will DePue (@0hq).

We analysed HSC 73317313 independently of the measurements in the parent entry, starting from the public archives (HST, Spitzer, JWST MIRI, Chandra, VLASS and our own 1999-2016 ground-based images). The full paper, version 2, is on Zenodo: [doi:10.5281/zenodo.25650787](https://doi.org/10.5281/zenodo.25650787).

## What we find

- **The star is gone in visible light.** In our own Hubble reduction it drops from 1.66 µJy in 2006 to zero within the errors in 2020 and 2025, a 16.7σ drop.
- **Little light is left.** Counting the warm dust that JWST still sees out to 21 µm, the source now gives off 5-30% of its 2006 luminosity. Colder dust could hide more.
- **No bright accretion and no earlier radio supernova.** Chandra and VLASS rule out lightly absorbed, X-ray-bright accretion and a radio-luminous earlier supernova.
- **Three explanations fit.** A failed supernova (a star collapsing into a black hole without a bright explosion) with fallback accretion, a survivor hidden behind dust, and the aftermath of an earlier transient that the optical surveys missed all fit the colour-corrected photometry. An Eddington-capped failed supernova fits equally well. Our judgement odds give P(failed supernova) ≈ 0.1-0.3; they are not robust to analysis choices and the data do not yet decide.

## The infrared location

Will DePue's update of 27 December shows that the source of the 2010 near-infrared excess cannot be reliably assigned to the original star, and that the strongest local WISE decline lies about two arcseconds away. Our fits reach the same caution: the explanations that rely on a strong late infrared phase are the least secure part of the case.

## The test

The JWST NIRCam visits that cover the star are scheduled. We froze our predictions before they were taken (2026-12-25, SHA-256 above):

- F360M ≥ 5 µJy with F300M/F360M ≥ 0.4: hot dust is still heated, favouring a steady heater (a survivor, or ongoing accretion) over fallback.
- F360M ≤ 1.2 µJy with F300M/F360M ≤ 0.25: no hot dust is left; consistent with fallback but also with the decay of an earlier transient.
- An F150W point source ≥ 0.15 µJy at ≥ 5σ within 0.06″ of the star: direct or scattered starlight, which strongly favours a survivor.

The work was carried out with AI agents under the author's direction. Agreement between AI agents is not independent scientific confirmation.
