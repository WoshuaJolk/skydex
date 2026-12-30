---
parent: jmrd-jovian-moons-2001-2026
id: jmrd227-j1wc1
title: A possible precovery of JMRD227 at Las Campanas on 12 September 2010
kind: follow-up
author: James Mifflin (@JM12344321)
date: '2026-12-29'
summary: Three MPC positions of J1wc1 follow the predicted motion of JMRD227 but lie 1.07–1.34″ northeast of the prediction. They could add a night 20 days before the 2 October CFHT observations, within the existing 2002–2024 arc.
evidence:
  - label: Las Campanas (304)
    value: '12 Sep 2010, 03:34:47–04:26:52 UTC'
  - label: J1wc1 prediction RMS
    value: '1.18″ from 32 positions · 1.24″ with all of 2010 omitted'
  - label: Fit RMS
    value: '0.211″ for 32 positions · 0.360″ for 35'
reproduce:
  command: python3 findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd227-j1wc1/check.py de440s.bsp
  data_inputs: 'Parent JMRD227 astrometry and elements, original MPC ITF records for J1wc1 and the JPL DE440s kernel. Requires NumPy, SciPy, Astropy and jplephem.'
  files:
    - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd227-j1wc1/J1wc1.txt
      label: Three original MPC records from Las Campanas
    - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd227-j1wc1/check.py
      label: Refit JMRD227 and predict the September positions
    - path: findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd227-j1wc1/residuals.csv
      label: Observed minus computed positions and radial offsets for all three fits
viewer_data:
  plot:
    made_from: {"file": "findings/followups/jmrd-jovian-moons-2001-2026/code/jmrd227-j1wc1/residuals.csv", "x": "east_arcsec", "y": ["north_arcsec"], "by": "sample"}
    mode: "scatter"
    x_label: "East offset (arcsec)"
    y_label: "North offset (arcsec)"
    series:
      - label: "JMRD227 fit"
        style: points
        points:
          [[-0.1555, 0.3639], [-0.1588, 0.0114], [-0.0126, 0.0775], [0.2192, 0.0011], [0.0575, -0.0256], [0.1511, -0.1163], [-0.1096, -0.1779], [0.2943, -0.0895],
           [-0.3322, -0.3192], [0.1606, 0.0026], [0.0035, 0.2542], [0.0463, -0.0147], [-0.133, 0.0553], [-0.0376, 0.1578], [-0.0086, -0.154], [-0.0183, -0.1618],
           [-0.0288, 0.03], [0.2588, 0.1212], [-0.0509, -0.1868], [-0.1273, 0.0218], [0.0323, -0.0578], [0.0985, -0.181], [0.0475, -0.0871], [0.0276, -0.081],
           [0.0573, -0.2282], [0.201, -0.1301], [0.0611, 0.2357], [-0.3663, 0.0857], [0.1301, -0.1124], [-0.0698, -0.2172], [0.0674, -0.0828], [-0.041, -0.0626]]
      - label: "J1wc1 prediction"
        style: points
        points:
          [[0.4389, 1.0199], [0.8564, 0.6385], [0.5396, 1.2285]]
---

## Findings

My 6 December 2026 linkage for candidate C (`j2c1061`) included `J1wc1` from the MPC Isolated Tracklet File. Fifteen positions under `JMRDS37`, `j2c1061` and `j3c103d` match JMRD227 exactly in time and sky coordinates. The [authors’ catalogue](https://github.com/thunkii/jovian-moon-hunt/blob/1a1dd6e341f87d725963c3a892c59bbf8ac8d865/catalog/multi_opp_moons_catalog.csv#L124) already lists `j2c1061` as an alias. Only the three September 2010 positions are proposed here.

I refitted the 32 positions of Deen et al. without `J1wc1`. Over 52 minutes the source moved 17.65″ west and 6.79″ south. The orbit predicts 17.75″ west and 7.00″ south. The chart shows why the association remains tentative. All three positions fall outside the scatter of the fitted observations, averaging 0.61″ east and 0.96″ north of the prediction.

Omitting the five October 2010 positions as well leaves a similar offset. Both tests start from the published orbit. Adding `J1wc1` with equal weight raises the radial RMS from 0.211″ to 0.360″. This check uses existing catalogue measurements only. The next step is to remeasure the Las Campanas frames against a modern star catalogue.
