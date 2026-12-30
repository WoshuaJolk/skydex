---
parent: gaia-dr4-728670102601913728
id: radio-xray-limits-and-spherex-reconfirmation
title: "SPHEREx measured an 80–83% drop at 0.8 µm on 25 April 2025"
kind: follow-up
author: Tim Lehmann (@TiLe08)
date: 2026-12-10
summary: "An independent extraction with comparison stars recovered the dip. We found no radio counterpart from 150 MHz to 3 GHz or X-ray counterpart in eRASS1."
evidence:
  - label: Radio, 150 MHz (TGSS ADR1)
    value: "No source; pixel value at star 1.9 mJy/beam vs local rms 3.0 mJy/beam (< 9 mJy, 3 sigma)"
  - label: Radio, 888 MHz (RACS-low DR1)
    value: "No catalogue source within 20 arcsec; field covered (31 sources within 15 arcmin); below ~1.5 mJy catalogue limit"
  - label: Radio, 1.4 GHz (NVSS / FIRST)
    value: "NVSS: -0.1 mJy/beam at star, rms 0.45 (< 1.3 mJy, 3 sigma). FIRST: 0.51 mJy/beam, rms 0.17 (3.0 sigma pixel, below the 1 mJy catalogue threshold; < 1.0 mJy)"
  - label: Radio, 3 GHz (VLASS epoch 1 QL)
    value: "No catalogue component within 20 arcsec; field covered (16 components within 15 arcmin); below ~0.7 mJy"
  - label: X-ray, 0.2-2.3 keV (eROSITA eRASS1 main)
    value: "No source within 60 arcsec; field covered (5 sources within 15 arcmin). At 777 pc the eRASS1 limit (~5e-14 erg/s/cm2) implies L_X < ~4e30 erg/s. Also absent from 2RXS, 4XMM-DR13 and CSC 2"
  - label: Gaia DR4 astrometry
    value: "RUWE 1.05, astrometric_excess_noise 0.049 mas, ipd_frac_multi_peak 0: no unresolved-companion signature"
  - label: SPHEREx eclipse (independent extraction)
    value: "MJD 60790.43: 0.76-0.81 um flux 0.91-1.08 mJy vs out-of-eclipse median 5.3-5.6 mJy (17-20% of normal); 1.10 um 27% at MJD 60790.50; 60-64% at 1.11-1.17 um on MJD 60791.66; normal again by MJD 60795.8"
  - label: SPHEREx controls
    value: "4 Gaia DR4 stars (G 13.1-15.8) within 7.5 arcmin, same images, MJD 60790-60792: the two brightest stay at 0.94-1.06 of normal; the two fainter (one blended) scatter 0.73-1.46 but none approaches the target's 0.17"
  - label: Phase vs 108.82 d ephemeris
    value: "With T0 = MJD 61408.6 (orbital-period-and-audit follow-up), the 2025-04-25 SPHEREx eclipse falls at phase +0.32, just outside the quoted active window [-0.25, +0.25]"
---

## Findings
- **Radio:** no counterpart from 150 MHz to 3 GHz. TGSS, NVSS and FIRST were checked at pixel level (NASA SkyView cutouts, local robust rms). RACS-low and VLASS epoch 1 were checked against their catalogues after confirming that the field is covered. The faint 3-sigma FIRST pixel (0.51 mJy/beam) is not significant. There is no evidence for non-thermal emission from a magnetically active companion, an accreting compact object, or a background AGN at the star's position.
- **X-ray:** the field lies in the eROSITA-DE half of the sky (l = 204.5 deg) and has eRASS1 sources nearby, but none within 60 arcsec of the star. This is consistent with an old, inactive G/K dwarf and argues against an accreting companion.
- **SPHEREx eclipse:** I re-extracted all SPHEREx DR1/QR3 spectral-image cutouts covering the star: 3x3-pixel aperture, annulus background, wavelength from the WCS-WAVE extension. The deep event on 2025-04-25 is recovered independently. Its depth at 0.76-0.81 um (flux at 17-20% of normal) agrees with the parent finding's 0.75-0.81 um numbers. The event is still ~37-40% deep 1.2 d later and has ended within 5 d. Gaia neighbours measured in the same images show no comparable drop.
- **Out of eclipse,** SPHEREx shows no 1-5 um excess. The dust that dims the star is not hot. The excess appears only at 12 um (W3), consistent with the parent's ~385 K estimate.
- **Note for the period debate:** the SPHEREx event sits at phase +0.32 of the 108.82 d ephemeris. That is near, but outside, the active window quoted in the orbital-period follow-up. Either the window is wider than quoted, or not every dip is phase-locked.
- **Credit:** the object was discovered by the author of the parent finding (@Belzedar94). This follow-up only adds archival non-detections and an independent re-extraction.
