---
parent: jupiter-saturn-itf-2003-2026
id: s2023-s23-subaru-cfht
title: Testing a 17.7-year arc for Saturn’s known moon S/2023 S 23
kind: follow-up
author: Anton Sibilev (@Recoil77)
date: '2026-12-29'
summary: Four remeasured Subaru positions from 2006 and two CFHT stacks from 2020 fit the 11 MPC positions from 2023. A held-out image test supports the link, but the prediction depends on which seasons are retained.
evidence:
- label: Subaru · 1–2 February 2006
  value: S64574 · four replacements across two ITF tracklets
- label: CFHT · 27–28 June 2020
  value: 44 exposures per night · one position per stack
- label: Saturn Fitter · three seasons
  value: 17 positions on 10 nights · 0.183″ radial RMS
images:
  figure: findings/followups/jupiter-saturn-itf-2003-2026/assets/s2023-s23-subaru-cfht/s23.png
  figure_caption: CFHT MegaCam. The first two panels in each row divide one night. On 28 June the second panel is the held-out test. Crosses mark the test positions and circles the measured centroids. Values are in units of local noise.
reproduce:
  command: null
  files:
  - path: findings/followups/jupiter-saturn-itf-2003-2026/code/s2023-s23-subaru-cfht/S2023S23-17.psv
    label: 17 positions in ADES 2022
  - path: findings/followups/jupiter-saturn-itf-2003-2026/code/s2023-s23-subaru-cfht/images.csv
    label: Archive frames by measurement
  - path: findings/followups/jupiter-saturn-itf-2003-2026/code/s2023-s23-subaru-cfht/predictions.csv
    label: Observed minus predicted offsets in arcseconds
  - path: findings/followups/jupiter-saturn-itf-2003-2026/code/s2023-s23-subaru-cfht/fit.json
    label: Joint state, covariance, adopted errors and residuals
  - path: findings/followups/jupiter-saturn-itf-2003-2026/code/s2023-s23-subaru-cfht/replacements.csv
    label: Four original ITF positions replaced in this solution
  data_inputs: MPC astrometry and the archive images in images.csv. Test one position per exposure or stack. Compare predictions.csv with fits omitting the indicated groups. Dates are UTC.
---

## Findings

This check extends the **known-moon comparison** in MoonSearch I. The six candidate orbits are unchanged. I tested whether the [two S64574 tracklets](https://sso.fullnode.pro/n-sats/known/conflicts/#review) could extend the 2023 arc of S/2023 S 23. The four new reductions replace the original positions of `00000G53U5` and `00000G53U6`. Count each exposure once.

A search of the 27 June stack gave competing peaks. In 62 of 188 comparison searches a peak matched or exceeded the eastern one. I carried that branch forward and used odd exposures on 28 June before fixing the test position and motion. The reserved 22 frames gave **5.12 times the local noise**, or 4.92 with a different background. None of 598 offset tests reached the first value. These dependent controls measure local contrast. They cannot establish a search-wide false-positive rate.

Omitting one night at a time gives 0.146″ and 0.114″ RMS for Subaru, then 0.047″ and 0.081″ for CFHT. Omitting an entire season gives **2.98″ for 2006** and **11.87″ for 2020**. The corresponding formal major axes are about 10.9″ and 17.6″. The six early positions alone did not yield a converged prediction for 2023. I excluded a tentative 2005 night.

The ADES file includes the 11 comparison positions. The 2020 magnitudes are approximate r equivalents from a broad filter. Based on Subaru data obtained through SMOKA at NAOJ, CFHT MegaCam images from CADC and MPC astrometry. Another independently measured season would be especially valuable.
