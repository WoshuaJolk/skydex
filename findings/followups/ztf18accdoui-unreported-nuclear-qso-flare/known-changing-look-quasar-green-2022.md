---
parent: ztf18accdoui-unreported-nuclear-qso-flare
id: known-changing-look-quasar-green-2022
title: 'Known changing-look quasar: the 2019 brightening was published by Green et al. (2022)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'Green et al. (2022) list this source as a changing-look quasar and note its ~1.5 mag re-brightening within a year from ZTF data. ZTF also shows further maxima in March 2020 and February 2021, so the decline after 2019 was not monotonic.'
images:
  figure: findings/followups/ztf18accdoui-unreported-nuclear-qso-flare/assets/known-changing-look-quasar-green-2022/lightcurve.png
  figure_caption: ZTF PSF photometry from IRSA (nightly medians), with maxima in May 2019, March 2020 and February 2021
reproduce:
  command: python3 findings/followups/ztf18accdoui-unreported-nuclear-qso-flare/code/known-changing-look-quasar-green-2022/audit.py
  files:
    - path: findings/followups/ztf18accdoui-unreported-nuclear-qso-flare/code/known-changing-look-quasar-green-2022/audit.py
      label: ZTF light curve, comparison stars and VizieR catalogue rows
    - path: findings/followups/ztf18accdoui-unreported-nuclear-qso-flare/code/known-changing-look-quasar-green-2022/windows.csv
      label: Median magnitudes per time window
  data_inputs: 'IRSA ZTF light curves; VizieR J/ApJ/874/8, J/MNRAS/491/4925, J/ApJ/933/180'
evidence:
  - label: Published rise
    value: 'Green et al. 2022, ApJ 933, 180 (doi:10.3847/1538-4357/ac743f, arXiv:2201.09123), using ZTF DR3: "J111329.68+531338.78 re-brightens in recent epochs by Δg ~ 1.5 mag within just a year"'
  - label: Published classification
    value: 'Changing-look quasar in MacLeod et al. 2019 (ApJ 874, 8; CLQ flag 1, 4.7 sigma at H-beta), Graham et al. 2020 (MNRAS 491, 4925; Table A1, "Disappear") and Green et al. 2022'
  - label: Same object
    value: 'Catalogue position within 0.1 arcsec of the parent coordinates in MacLeod and Green; z = 0.239 in all three'
  - label: ZTF g medians
    value: '20.04 (Mar/Apr 2018), 18.55 (May/Jun 2019), 19.13 (Dec 2019/Jan 2020), 18.61 (Mar 2020), 19.17 (May/Jun 2020), 19.01 (Feb 2021), 19.29 (May/Jun 2021), 19.98 (Aug 2024 to Jun 2025); errors 0.01-0.07'
  - label: Control
    value: 'Six comparison stars within 3 arcmin: median offset at most 0.04 mag in every window'
---

## Findings
- The source is SDSS J111329.68+531338.7. MacLeod et al. (2019) and Green et al. (2022) confirmed it as a changing-look quasar, and Graham et al. (2020) list it among the known ones. The transition the parent proposes to look for, between an SDSS spectrum from 2002 and spectra from 2015/2016, has therefore already been seen: broad H-beta weakened strongly.
- The rise to the 2019 peak is also in print. Green et al. (2022) describe a g-band re-brightening of about 1.5 mag within a year, from ZTF DR3. The public ZTF light curve gives the same number: g = 20.04 in March/April 2018 to 18.55 in May/June 2019.
- The decline was not smooth or monotonic, as the parent describes it. After fading to g = 19.13 by the turn of 2019/2020, the quasar returned to g = 18.61 in March 2020, within 0.1 mag of the 2019 maximum, and had a weaker third maximum in February 2021. The r band shows the same pattern, and so does the parent's own ALeRCE table (g medians 18.56, 19.07, 18.61, 19.14, 19.01 for the same windows from May 2019 to February 2021).
- The names differ between catalogues (WISEA, 2MASS and three SDSS spellings), which makes the earlier papers easy to miss.
- What stands: the position, the redshift, the match between Gaia, ZTF and ROSAT, and the size of the brightening around May 2019. The Gaia DR4 light curve is newer than these papers. The later maxima and the fading to g of about 20 by 2024/2025 fall after the ZTF DR3 data used by Green et al., and we did not check whether they are published elsewhere.
