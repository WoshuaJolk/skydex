---
parent: jmrd-jovian-moons-2001-2026
id: jmrd265-j1wc5-hsc
title: Two additional nights for S/2021 J 8 (JMRD265)
kind: follow-up
author: Anton Sibilev (@Recoil77)
date: '2026-12-29'
summary: The 28 positions in Jovian Moon Hunt predict three ITF positions from 12 September 2010 to 0.183″ RMS and two new Subaru measurements from 24 February 2017 to 0.110″ RMS. Both nights fall inside the known arc.
evidence:
- label: Las Campanas · 304
  value: J1wc5 · 00000FtVCm · 3 ITF positions
- label: Subaru · T09
  value: 2 HSC r2 exposures · r ≈ 23.94 and 23.96
- label: Joint fit
  value: 33 positions on 17 nights · 0.312″ radial RMS
images:
  figure: findings/followups/jmrd-jovian-moons-2001-2026/assets/jmrd265-j1wc5-hsc/j8.png
  figure_caption: Subaru HSC, 24 February 2017. Blue marks the search position before adding HSC. Gold marks the free centroid. The two responses are 13.2 and 8.4 times the local noise.
reproduce:
  command: null
  files:
  - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd265-j1wc5-hsc/S2021J8-five-additions.psv
    label: The five additional positions in ADES 2022
  - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd265-j1wc5-hsc/images.csv
    label: Archive frames by measurement
  - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd265-j1wc5-hsc/predictions.csv
    label: Observed minus predicted offsets in arcseconds
  - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd265-j1wc5-hsc/fit.json
    label: Joint state, covariance, adopted errors and residuals
  data_inputs: Use the 28 published SK21J080 positions linked below plus the five positions here. Omit both additions for the first prediction test. Dates are UTC.
---

## Findings

The parent study identifies JMRD265 with the known satellite **S/2021 J 8**. I used the [28 SK21J080 positions from Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt/blob/1a1dd6e341f87d725963c3a892c59bbf8ac8d865/catalog/multi_opp_moons_astrometry.mpc#L11705-L11732) as the comparison arc. They already include 11 September. The attached ADES file contains only the five additions.

I kept the original MPC astrometry for 12 September and measured the two HSC centroids freely. For the prediction test I withheld **both** new nights. After adding them, the radial RMS falls from 0.332″ to 0.312″. This adds two nights within the 2002–2021 span.

The Las Campanas result depends on weighting. I used 0.65″ per coordinate on both 2010 nights and 0.35″ on the other comparison positions in Jupiter Fitter. Giving all comparison positions 0.35″ changes the two prediction errors to 0.367″ and 0.102″. With all of 2010 omitted from the expanded fit, 12 September gives 0.223″ against 0.987″ for 11 September. I would check the earlier night separately.

The image centres reflect a search that included the September addition. They differ slightly from the 28-position test in the table. Based in part on data collected at Subaru Telescope and obtained from SMOKA, operated by the Astronomy Data Center, NAOJ. I welcome independent measurements of both nights.
