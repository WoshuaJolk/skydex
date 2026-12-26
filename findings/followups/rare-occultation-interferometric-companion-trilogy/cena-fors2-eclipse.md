---
parent: rare-occultation-interferometric-companion-trilogy
id: cena-fors2-eclipse
title: "The missing optical eclipse turns up in four VLT frames from 2011"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "Four FORS2 images from 5 August 2011 show system A at about 4–5% of its normal V flux. The third event previously had only January WISE data. All five past cycles now have optical evidence of deep dimming."
images:
  figure: findings/followups/rare-occultation-interferometric-companion-trilogy/assets/cena-fors2-eclipse/cena-fors2.png
  figure_caption: "VLT/VIMOS before eclipse, then the mean of four FORS2 exposures. Both panels span 10″ and use the same scale in fractions of the star's baseline flux per square arcsecond. The northern galaxy is 4.4″ away."
  crosshair: false
evidence:
  - label: New optical epoch
    value: "Four 128 s VLT/FORS2 v_HIGH pre-images on 5 August 2011, MJD 55778.000–55778.006."
  - label: Flux relative to two VIMOS V references
    value: "4.59% median with a fitted stellar profile. Eight frame comparisons span 4.32–4.93%, all from the same observing visit."
  - label: Field check
    value: "35 control stars at 88–118% and the northern neighbour at 91% in median flux. No sky position out of 245 reached the target signal."
  - label: Detector check
    value: "Nearest masked pixel 1.44″ away. Both 0.7″ and 1.0″ apertures recover deep dimming."
reproduce:
  command: python3 findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/audit.py
  files:
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/audit.py
      label: Offline forced photometry, alternate apertures, sky and injection checks and parent predictions
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/archive.py
      label: Optional original-pixel reconstruction using a cache folder and --fetch
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/figure.py
      label: Regenerate the figure with audit.py --plot
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/manifest.csv
      label: ESO archive identifiers, dates and file digests for 16 FITS files
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/gaia-dr3.csv
      label: Gaia DR3 astrometry and colours from VizieR
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/stars.csv
      label: Calibrated 17 by 17 pixel stamps for the star, its northern neighbour and 35 controls in each frame
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/sky.csv
      label: 245 comparison positions on the mean of the four FORS2 frames
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-fors2-eclipse/field.csv
      label: Wider VLT cutouts in native pixels with masked detector defects
  data_inputs: "ESO VLT programmes 088.B-0743(A), 072.B-0622(A) and 074.B-0587(A), associated FORS2 calibrations, Gaia DR3 via VizieR I/355 and Brian Jordan's published system A models."
---

## A visible-light check on eclipse 3

Brian Jordan's third eclipse of **VHS J132435.56−425103.4** had just one WISE visit in January 2011. I found the star again in four VLT/FORS2 pre-images taken **5 August 2011**, 189 days later. It had faded to about **4–5% of its usual V light**. With this addition, all five historical cycles have optical evidence for deep dimming.

The published periodic and shifted models both predict 3.6% at this epoch. The frames confirm a deep faint state but cannot time the onset, measure the exact floor or distinguish the two forecasts for 2027.

## Measurements

I compared the four 128-second v_HIGH exposures with VLT/VIMOS V images from 18 February 2004 and 2 April 2005. The references agree to 0.2% after calibration. I tied each 2011 image to 147–148 Gaia DR3 stars, excluding the target, and fitted a stellar profile at its predicted position against a local background. Free centroids landed within 0.10″ of the prediction.

I calibrated each frame pair separately with a linear colour term from 35 field stars. The scale factor absorbs the different exposure times. The target's Gaia BP−RP of 2.61 extends slightly past the reddest control at 2.54. The eight comparisons give a median **4.59%**. Dropping the colour term gives 4.73% and using a quadratic gives 4.55%. Each comparison star was left out of its own calibration. Their median ratios range from 88% to 118%.

Field position also matters. Including linear detector coordinates reduces the in-sample scatter of control ratios from 6.8% to 2.4% and raises the target estimate to **4.90%**. Restricting the colour fit to 19 controls within 100″ gives 4.74%.

## What limits the precision

- **Detector and background.** All four exposures use nearly identical pixels. I subtracted a median of five biases and divided by a normalized twilight flat from five exposures. The nearest masked pixel lies 1.44″ away. Apertures of radius 0.7″ and 1.0″ give medians of 3.69–4.95% depending on the sky annulus. The galaxy 4.4″ north retains 91% by profile fitting.
- **Sensitivity.** None of 245 nearby positions clear of Gaia sources reached the star's fitted signal. Adding a red comparison star at 4% of the target's expected brightness recovered 3.57% using the comparison star's predicted brightness or 3.96% using its measured brightness. The spread across reductions matters more than the formal errors. An unresolved blend could contribute to the residual flux.

Based on [ESO archive](https://archive.eso.org/) observations under programmes 088.B-0743(A), 072.B-0622(A) and 074.B-0587(A), with [Gaia DR3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/355/gaiadr3) from ESA and DPAC. OpenAI Codex performed the analysis and prepared this text for @uson1x. The offline check uses NumPy, pandas and SciPy. Optional plotting requires Matplotlib and full re-extraction requires Astropy.
