---
parent: roman-desi-dr1-spec-lenses-dual-agn
id: eight-filters-on-j162107
title: "The brighter component of J162107.2+554114 switches between Roman F106 and F184"
kind: follow-up
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "B is brighter in F106 and A in F184 on all six detectors with usable fits in both bands. The median change is 0.83 mag. B’s colors favor a foreground star, but a separate spectrum is needed to test the lens interpretation."
evidence:
  - label: "Roman WFI program 1009"
    value: "288 exposures in eight filters on 28 October 2026. Both sources pass the fit and warning cuts in 237."
  - label: "F106 to F184"
    value: "The change in A − B spans 0.70–0.88 mag across six detectors. Direct 0.30″ radius apertures give a median of 0.79 mag."
  - label: "DESI DR1 39633332836764409"
    value: "Quasar at z = 1.6656 ± 0.0004. The mean fiber center is 0.09″ from A and 2.14″ from B."
  - label: "Comparison spectra"
    value: "107 stars and 23 quasars with four or more usable Roman measurements per band, including eight quasars at 1.55 ≤ z ≤ 1.85."
  - label: "Geometry"
    value: "A and B are 2.13″ apart. G lies 1.16″ off the line joining them."
images:
  fov_arcsec: 5.555
  cutouts:
    - src: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/assets/eight-filters-on-j162107/f106.png
      label: "Roman WFI F106, 36 exposures centered on A, north up and east left"
    - src: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/assets/eight-filters-on-j162107/f158.png
      label: "Roman WFI F158, 36 exposures centered on A, north up and east left"
    - src: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/assets/eight-filters-on-j162107/f184.png
      label: "Roman WFI F184, 36 exposures centered on A, north up and east left"
reproduce:
  command: python3 findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/check.py
  files:
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/check.py
      label: "Recalculate the measurements and verify the chart offline"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/README.md
      label: "Methods, selection, archive queries and limitations"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/pair.csv
      label: "Roman positions, fluxes and flags for 288 exposures"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/apertures.csv
      label: "Direct photometry of the three image bands and comparison apertures"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/controls.csv
      label: "Roman colors of DESI reference objects before the minimum count cut"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/fiber.csv
      label: "DESI DR1 spectrum position and redshift fit"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/optical.csv
      label: "Legacy DR9 photometry of the pair and three comparison objects"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/parent.csv
      label: "Original eight-filter fit from the parent finding"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/chart.csv
      label: "Band summaries for the interactive chart"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/fetch.py
      label: "Optional download of the Roman catalogues"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/extract.py
      label: "Build the pair and comparison tables from Roman and DESI"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/pixels.py
      label: "Optional retrieval of L2 science and quality strips"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/photometry.py
      label: "Native aperture measurements and registered stacks"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/cutouts.py
      label: "Display the three median grids with common scaling"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/f106.csv
      label: "F106 median grid in nJy per square arcsecond"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/f158.csv
      label: "F158 median grid in nJy per square arcsecond"
    - path: findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/f184.csv
      label: "F184 median grid in nJy per square arcsecond"
  data_inputs: "STScI Roman WFI 1009 L4 source catalogs and L2 calibrated images, DESI DR1 zpix and Legacy Surveys DR9 Tractor via NOIRLab, plus the original eight-band fit."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-desi-dr1-spec-lenses-dual-agn/code/eight-filters-on-j162107/chart.csv", "x": "nominal", "y": ["psf", "parent", "pixels"]}
    mode: "scatter"
    x_label: "Nominal wavelength (µm)"
    y_label: "A minus B (mag)"
    series:
      - label: "Roman catalog fits"
        style: points
        points:
          [[0.62, 0.2329], [0.87, 0.5247], [1.06, 0.5821], [1.29, 0.4795], [1.46, 0.3047], [1.58, 0.1712], [1.84, -0.1987], [2.13, -0.1703]]
      - label: "Original table"
        style: points
        points:
          [[0.62, 0.176], [0.87, 0.287], [1.06, 0.802], [1.29, 0.535], [1.46, 0.073], [1.58, 0.209], [1.84, -0.315], [2.13, -0.191]]
      - label: "Image apertures (0.30″)"
        style: points
        points:
          [[1.06, 0.4677], [1.58, 0.0524], [1.84, -0.2954]]
---

## What changes across the eight filters?

Thanks to @pmcao, Anna Cao and Alex Cao for sharing their [eight-filter measurements](https://github.com/macrogrants/skydex/blob/ef264d2f56afd2c143a88ddf93a41b52826db238/findings/code/roman-desi-dr1-spec-lenses-dual-agn/flagship_j1621_8band_sed.csv) of J162107.2+554114. I reproduce the close F062 − F158 color match they reported. A and B differ by just 0.033 mag in that color. Using the same table, I find a larger difference of **1.117 mag** in F106 − F184.

In the Roman cutouts, A is at the center, B is at upper left and the extended source G is at upper right.

I checked whether the result depends on which frames we use. I measured A − B in each exposure, keeping only those where both sources had clear PSF and warning flags. B is brighter in F106 and A in F184 on every detector with usable measurements in both bands. Taking the change on each detector before combining them gives a **median of 0.83 mag**. Direct measurements on the same images give 0.77–0.82 mag for aperture radii of 0.20″ to 0.40″.

## What could B be?

DESI measured a quasar close to A. The spectrum does not give a separate redshift for B. After allowing one constant brightness offset, nine DESI K stars match B within 0.04 mag RMS across eight filters. The closest of eight quasars near A’s redshift differs by 0.16 mag RMS. The star selected using only F062 through F129 predicts the four remaining magnitudes of B to 0.024 mag RMS. This comparison was exploratory, and the stellar sample is larger and generally brighter.

The images also show faint F106 light at G’s position. In each of 20 usable exposures, a 0.40″ radius aperture there contained more light than the median of three apertures equally far from A. The median excess was 2.67 µJy. Nearby sources can contribute light, so this aperture measurement cannot replace a fit to G’s total brightness.

**I’d prioritize a resolved spectrum of B.** The colors favor a foreground star, but [microlensing](https://link.springer.com/article/10.1007/s11214-024-01043-8), differential extinction, blending and variability across a lens time delay can all change image colors. Stellar absorption features would support the foreground interpretation. Broad lines at A’s redshift would keep both lensing and two distinct quasars in play. This check covers J162107.2+554114 alone.

Erich Hixson used Claude for the initial analysis and Codex for the independent measurements and revision.
