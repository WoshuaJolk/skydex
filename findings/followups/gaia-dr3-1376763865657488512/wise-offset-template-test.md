---
parent: gaia-dr3-1376763865657488512
id: wise-offset-template-test
title: "WISE places the 12 µm centroid 1.38″ from the M dwarf toward a faint optical source"
kind: follow-up
author: Tim Lehmann (@TiLe08)
date: 2026-12-17
summary: "A model with two sources assigns 40% of the W3 light to the patch. A single elongated source fits better, so WISE alone cannot determine the flux split."
evidence:
  - label: Optical position
    value: "Legacy g residual peak 3.17″ from the star at 51.7° east of north. Pan-STARRS1 g, r and i peaks at 3.34–3.37″."
  - label: Infrared displacement
    value: "AllWISE W3 relative to W1 after local registration, 1.04″ east and 0.91″ north (1.38″ at 48.7°). Eleven field references."
  - label: Conditional W3 share
    value: "40.3% at the optical patch assuming two compact sources. Alternative fit settings give 38.5–49.6%. This range describes model sensitivity."
  - label: Alternative explanation
    value: "A single freely centered elliptical profile also describes the image. No redshift or resolved mid-infrared identification."
images:
  figure: findings/followups/gaia-dr3-1376763865657488512/assets/wise-offset-template-test/offset.webp
  figure_caption: "Legacy g residual, Pan-STARRS1 g after half-turn subtraction and field-registered WISE offsets. The optical panels span 13.6″ each. North is up and east is left."
  crosshair: false
reproduce:
  command: python3 findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/audit.py --out j1549-run
  files:
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/audit.py
      label: "Measure the optical positions, compare W3 models and generate the figure"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/fetch.py
      label: "Retrieve and validate the six public survey images"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/README.md
      label: "Reproduction steps, assumptions and table definitions"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/optical.csv
      label: "Optical peak positions and Legacy residual fluxes"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/field.csv
      label: "WISE field sources, selection and raw offsets"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/fits.csv
      label: "Six image models across 18 aperture, background and position combinations"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/controls.csv
      label: "Signed fractions at the target and comparison positions"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/leaveout.csv
      label: "Sensitivity to omitting each reference source"
    - path: findings/followups/gaia-dr3-1376763865657488512/code/wise-offset-template-test/directions.csv
      label: "Position angle scan at the Legacy g separation"
  data_inputs: "Legacy Surveys DR10 viewer residuals, Pan-STARRS1 skycell 2132.070 gri stacks and AllWISE Atlas W1/W3 tile 2380p393_ac51."
---

## Findings

The center of the 12 μm light from AllWISE J154900.14+385924.1 shifts away from the red dwarf toward a faint northeastern patch. A background galaxy remains plausible, but the images leave its identity and share of the infrared excess uncertain.

Ricardo Pinho’s [scorecard](https://skydex.org/technosignature-claims-scorecard-2026) found no contaminant with its preset catalog tests. His subsequent image inspection identified the uncataloged patch. I tested whether the infrared light shifts toward that position independently of the catalog model.

### Where the light falls

I recovered the northeastern feature in Legacy Surveys g and r residuals and in Pan-STARRS1 g, r and i after subtracting each image rotated 180° around the star. The Legacy g peak lies 3.17″ away at 51.7° east of north.

I measured the 12 μm (W3) and 3.4 μm (W1) centers with Gaussian fits and removed the median displacement of 11 field references. The resulting shift is **1.38″ at 48.7°**. The earlier 0.62″ estimate used a smaller aperture and a different centroid estimator. The direction is more robust than the distance.

### How much light could the patch supply?

I aligned the references on W1 and stacked their W3 profiles. With one copy of this empirical profile at the star and another at the Legacy g peak, the offset component accounts for **40.3% of total W3**, or roughly 1.1 mJy using the parent’s catalog flux. That is comparable to the inferred excess. Omitting each reference in turn gives 39.8–40.6%. Applying the same test to the references gives signed fractions of −2.8% to +5.0%.

| W3 model | Residual RMS in image units |
|---|---:|
| Compact source fixed at W1 | 0.428 |
| Elliptical profile fixed at W1 | 0.373 |
| Compact source at a free position | 0.175 |
| Circularly broadened source at a free position | 0.142 |
| Two compact sources at the optical positions | 0.128 |
| Elliptical profile at a free position | 0.089 |

All rows use the same 12″ fitting radius and sloping background. The last model has more freedom and can mimic a blend. Correlated pixels limit the interpretation of these residuals.

The evidence favors displaced emission. The two-source fraction depends on assumed morphology, and some circumstellar emission remains possible. Spatially resolved mid-infrared imaging could measure the split directly. A spectrum of the patch could establish whether it is a background galaxy.
