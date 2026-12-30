---
parent: gaia-dr3-1376763865657488512
id: galaxy-confirmation-checks
title: "Two surveys show a faint patch 3″ northeast of the M dwarf"
kind: audit
author: Tim Lehmann (@TiLe08)
date: 2026-12-10
summary: "The optical residual contains 5–9% of the star’s flux, compared with median residuals near zero for 14 control stars. A background galaxy could explain the infrared excess, but the patch has no measured redshift."
evidence:
  - label: Independent survey
    value: "Pan-STARRS1 gri stack (2010-2014) shows the same bluish extended source ~3 arcsec NE of the star: not a DECam/Legacy Survey processing artifact"
  - label: Residual flux vs controls
    value: "LS DR10 residual in a 1.6-7 arcsec annulus / star flux: +8.8% (g), +5.5% (r). 14 Tractor PSF stars, r = 14.6-16.0, within 0.4 deg: median -0.2% (g), +0.5% (r); the few high values are stars with visible neighbours"
  - label: Colour
    value: "Residual is bluer than the M dwarf (g/r residual fraction 1.6x), arguing against a PSF-model mismatch of the star itself"
  - label: Mid-IR position
    value: "AllWISE W3 light centroid offset 0.62 arcsec from W1, toward the east-north-east (brighter optical patch); atlas orientation checked (CDELT1 < 0)"
  - label: Catalogues
    value: "LS DR10 Tractor fitted only the star within 10 arcsec; no LS DR10 photo-z; no 2MASS XSC source within 30 arcsec; no SDSS DR17 primary galaxy. No redshift"
---

## Findings

The optical patch appears in Legacy Survey and Pan-STARRS1 images. Its colour and its strength relative to 14 comparison stars make a simple error in the stellar image model less likely.

The WISE position shifts toward the patch. This observation alone cannot identify the patch or separate its infrared flux from the star’s. A spectrum would test the galaxy interpretation. Higher resolution infrared imaging would show where the excess originates.
