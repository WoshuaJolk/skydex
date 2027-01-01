---
parent: j162109-394632-red-giant-at-1600-km-per-s-hendrik
id: tdss-selection-and-calcium-line-checks
title: "SDSS selected J1621+3946 for variability. Its +1,600 km/s signal survives pixel and exposure checks"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk), with OpenAI Codex"
date: "2027-01-01"
summary: "SDSS targeted this star for changes in brightness. The calcium lines give +1,599 km/s, or +1,600 after removing all flagged pixels. Omitting each exposure in turn gives +1,595 to +1,610 km/s. All four exposures come from one night."
evidence:
  - label: "SDSS DR17"
    value: "Plate 10730, MJD 58244, fiber 850 · TDSS_B"
  - label: "All 52 weighted pixels"
    value: "+1,599 km/s (formal ±10 km/s)"
  - label: "40 unflagged pixels"
    value: "+1,600 km/s (formal ±13 km/s)"
  - label: "DESI DR1 main/dark, pixel 9809"
    value: "Nearest target 102.77 arcsec away"
reproduce:
  command: "uv run findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/tdss-selection-and-calcium-line-checks/audit.py"
  files:
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/tdss-selection-and-calcium-line-checks/audit.py
      label: "Check the SDSS flags, fit the calcium lines and search the DESI field"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/tdss-selection-and-calcium-line-checks/profiles.csv
      label: "Velocity profiles for the two pixel selections"
  data_inputs: "SDSS DR17 and DESI DR1 spectra tables verified by SHA-256. Gaia DR4 catalog values quoted in the text and script."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/tdss-selection-and-calcium-line-checks/profiles.csv", "x": "kms", "line": ["all_pixels", "unflagged"]}
    mode: "scatter"
    x_label: "Heliocentric velocity (km/s)"
    y_label: "Increase in chi-square from each minimum"
    series:
      - label: "52 weighted pixels"
        style: line
        points:
          [[1500, 65.71], [1504, 62.23], [1510, 56.87], [1516, 51.39], [1530, 38.48], [1536, 33.06], [1540, 29.54], [1546, 24.46],
           [1550, 21.23], [1554, 18.16], [1556, 16.69], [1560, 13.89], [1564, 11.3], [1566, 10.09], [1570, 7.85], [1574, 5.87],
           [1576, 4.97], [1578, 4.15], [1580, 3.4], [1582, 2.71], [1584, 2.11], [1586, 1.57], [1588, 1.12], [1590, 0.74],
           [1592, 0.44], [1594, 0.21], [1596, 0.07], [1598, 0], [1600, 0.02], [1602, 0.11], [1604, 0.28], [1606, 0.54],
           [1608, 0.87], [1610, 1.27], [1612, 1.76], [1614, 2.32], [1616, 2.96], [1618, 3.67], [1620, 4.45], [1622, 5.3],
           [1624, 6.22], [1626, 7.21], [1630, 9.37], [1632, 10.55], [1636, 13.07], [1640, 15.8], [1644, 18.73], [1648, 21.81],
           [1654, 26.71], [1658, 30.11], [1662, 33.59], [1680, 49.65], [1686, 54.93], [1690, 58.37], [1694, 61.74], [1700, 66.62]]
      - label: "40 unflagged pixels"
        style: line
        points:
          [[1500, 37.9], [1530, 22.64], [1536, 19.64], [1542, 16.72], [1548, 13.91], [1554, 11.25], [1560, 8.77], [1564, 7.24],
           [1568, 5.83], [1570, 5.17], [1574, 3.95], [1578, 2.87], [1580, 2.39], [1584, 1.55], [1588, 0.88], [1590, 0.62],
           [1592, 0.4], [1594, 0.22], [1596, 0.1], [1598, 0.02], [1600, 0], [1602, 0.03], [1604, 0.1], [1606, 0.23],
           [1608, 0.41], [1610, 0.64], [1612, 0.93], [1614, 1.27], [1616, 1.66], [1618, 2.1], [1620, 2.59], [1622, 3.13],
           [1624, 3.72], [1626, 4.37], [1628, 5.05], [1630, 5.79], [1634, 7.4], [1636, 8.27], [1640, 10.13], [1644, 12.14],
           [1648, 14.29], [1652, 16.57], [1658, 20.16], [1662, 22.65], [1666, 25.2], [1682, 35.64], [1688, 39.5], [1694, 43.27],
           [1700, 46.89]]
---

## Why did SDSS observe this star?

[Hendrik](https://github.com/dexes-org/skydex/pull/6015) reported the high speed and [Avi Agola](https://github.com/dexes-org/skydex/pull/6067) recovered it from the same observation. The [full SDSS spectrum](https://dev-mirror.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/full/10730/spec-10730-58244-0850.fits) also records why the star got a fiber.

Only two [eBOSS target bits](https://www.sdss4.org/dr17/algorithms/bitmasks/) are set. They are `TDSS_TARGET` (mask 1, bit 30) and `TDSS_B` (mask 2, bit 26). The [Time Domain Spectroscopic Survey](https://www.sdss4.org/dr17/algorithms/eboss-target-selection/tdss-target-selection/) selected this sample using changes in brightness in SDSS and Pan-STARRS1 imaging. The record gives no indication of a Director’s Discretionary Time request to investigate the star’s velocity.

## Could flagged pixels or one exposure drive the result?

I fit the three Ca II lines at vacuum wavelengths 8500.36, 8544.44 and 8664.52 Å. Each had its own linear continuum and Gaussian absorption depth, with a fixed width of σ = 2.6 Å and a shared Doppler shift. I used inverse variance weights in fixed ±17 Å windows around the positions predicted at +1,600 km/s. This tests the reported velocity locally.

| Pixels in the combined spectrum | Heliocentric velocity | Formal Δχ² = 1 interval |
|---|---:|---:|
| All 52 with positive weight | +1,599 km/s | 1,589–1,609 km/s |
| 40 with `OR_MASK = 0` | +1,600 km/s | 1,587–1,612 km/s |

The chart shows the increase in χ² from each fit’s minimum. The intervals omit calibration and line-model uncertainties. The cut removes eight pixels flagged for bright sky around the first line and four with extraction flags around the third. **All 17 pixels around the middle line survive.** That line dominates the stricter fit. The outer pair alone shifts from +1,589 to +1,515 km/s after masking.

The eight camera records pair blue and red spectra from four exposures (268105–268108) at Apache Point on 6 May 2018. Fitting the four red spectra jointly gives +1,599 km/s. Leaving out one exposure at a time gives +1,595, +1,595, +1,610 and +1,598 km/s in exposure order.

## Can the parallax distinguish 96 from 400 kpc?

For Gaia DR4 source `1380513883206452736`, GSP-Phot gives 95.8 kpc (16th–84th percentiles 89.4–98.8 kpc in `gaiadr4.ap_xp`). Its [distance prior](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrophysical_parameters/ssec_dm_ap_xp.html) excludes distances above 100 kpc. The parallaxes predicted at 95.8 and 400 kpc differ by only 0.0079 mas, or 0.036 times the reported parallax uncertainty of 0.2233 mas. Parallax alone cannot separate them. The cutoff also means the catalog fit never tested 400 kpc.

## Is there another night?

The earlier follow-up left DESI open. I compared the SDSS fiber position with all 931 target positions in [DESI DR1 main/dark HEALPix 9809](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/dark/98/9809/). The nearest lies 102.77 arcseconds away. This file provides no second epoch. A new spectrum could test whether the velocity persists. These checks leave the distance and birthplace open.
