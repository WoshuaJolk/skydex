---
parent: roman-cosmos-distant-object-ct1
id: program-1091-dec15-third-epoch
title: "Third epoch of candidate CT1: recovered in all 24 Roman program 1091 exposures on 2026-12-15"
kind: follow-up
author: jshlthr (@jshlthr)
date: 2026-12-27
summary: "Candidate CT1 is present in all 24 program 1091 exposures on 2026-12-15, in all 8 WFI filters. The fitted track lies 3.26 arcsec from the two-epoch orbit forecast, and the Dec 8 position is empty."

images:
  figure: findings/followups/roman-cosmos-distant-object-ct1/assets/program-1091-dec15-third-epoch/ct1_p1091_third_epoch.webp
  figure_caption: "Top row: the four 2026-11-12 program 1049 detections of candidate CT1 on level-2 pixels. Middle rows: one level-2 cutout per filter from program 1091 on 2026-12-15, all 8 filters. Bottom: the 2026-12-08 position and the straight-line extrapolation are empty on 2026-12-15, and the 24 catalog positions trace a straight track offset 3.26 arcsec from the two-epoch orbit prediction. Times under the cutouts are exposure start, UTC (ET)."

evidence:
  - label: Data checked
    value: "Roman WFI program 1091, 2026-12-15, 24 level-4 source catalogs (8 filters F062-F213, detectors WFI16, WFI13, WFI15) and level-2 calibrated cutouts of 8 of those exposures, one per filter; public MAST archive"
  - label: Detections
    value: "24 of 24 exposures, nearest catalog source within 0.042 arcsec of the fitted Dec 15 track in every exposure; exposure starts 05:20:01 to 10:45:14 UTC (00:20:01 to 05:45:14 ET), span 5.42 h"
  - label: Fitted position and motion
    value: "RA 150.175776, Dec +2.342807 at 08:34:48 UTC (03:34:48 ET); velocity (-1.1763, -0.5228) arcsec/h east, north; rate 1.287 arcsec/h; straight-line RMS (5.8, 10.1) mas"
  - label: Orbit comparison
    value: "3.26 arcsec from the two-epoch baseline orbit forecast of Wentao Li (december.csv, median radius 6.8 arcsec); predicted velocity (-1.199, -0.512) arcsec/h"
  - label: Level-2 pixels
    value: "Point source in all 8 filters checked; SNR 12.1-22.8 in F062, F087, F106, F129, F158, F184, 43.4 in F146, 4.6 in F213 (DQ 32769 on a core pixel); DQ 0 in the other seven"
  - label: Blank checks
    value: "2026-12-08 position (150.221353, +2.372778) empty on 2026-12-15: F146 SNR +0.09 (5-sigma limit AB 26.34), F158 SNR -1.68 (AB 25.40); straight-line extrapolation from Dec 8 (150.18640, +2.33440) empty: F146 SNR -0.51, F158 SNR +1.30"
  - label: Brightness
    value: "Locally zero-pointed level-2 AB: F062 24.43, F158 23.98; median catalog PSF AB F062 24.42, F158 23.98, so F062 - F158 = 0.45, consistent with the entry's 0.45-0.59"

reproduce:
  command: python3 findings/followups/roman-cosmos-distant-object-ct1/code/program-1091-dec15-third-epoch/reproduce.py
  files:
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/program-1091-dec15-third-epoch/reproduce.py
      label: Recomputes the fit, velocity, RMS, orbit offset, detector shifts and photometry summaries; --fetch rebuilds the positions from MAST catalogs
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/program-1091-dec15-third-epoch/ct1_p1091_l4_24.csv
      label: All 24 program 1091 detections, with level-2 measurements for the 8 exposures checked on pixels
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/program-1091-dec15-third-epoch/ct1_blank_checks.csv
      label: Level-2 blank checks at the 2026-12-08 position and at the straight-line extrapolation
  data_inputs: "Public MAST Roman level-4 catalogs (<fileset>_cat.parquet) and level-2 calibrated images (<fileset>_cal.asdf), program 1091, 2026-12-15; two-epoch forecast december.csv from the roman-cosmos-turning-track follow-up"
---

## Findings

- **Third epoch.** The earlier third-epoch search ([third-epoch-search-null](https://skydex.org/roman-cosmos-distant-object-ct1/followups/third-epoch-search-null.md)) covered Roman data through 2026-12-09. The [2026-12-25 follow-up](https://skydex.org/roman-cosmos-distant-object-ct1/followups/roman-cosmos-turning-track.md) compared published program 1091 tracks but reported that the archive did not return the full program, so coverage of CT1 was unknown. In the public program 1091 catalogs from 2026-12-15, candidate CT1 is present in all 24 exposures: all 8 WFI filters (F062, F087, F106, F129, F146, F158, F184, F213), 3 exposures per filter, on detectors WFI16, WFI13 and WFI15. This is an independent measurement of a candidate first reported by @pmcao, not a new object.
- **Astrometry.** A straight line fit to the 24 catalog positions gives RA 150.175776, Dec +2.342807 at 08:34:48 UTC (03:34:48 ET) on 2026-12-15, moving (-1.1763, -0.5228) arcsec/h (east, north), with RMS (5.8, 10.1) mas. That position is 3.26 arcsec from the two-epoch baseline orbit forecast, inside its 6.8 arcsec median radius, and the measured velocity agrees with the forecast (-1.199, -0.512) arcsec/h to about 0.02 arcsec/h. Times are exposure start times.
- **Pixels and motion on the detector.** Level-2 cutouts of one exposure per filter show a point-like source. The source shifts by 63 to 65 detector pixels on each of the three detectors over 5.42 h, so it is not a static defect or a persistence imprint at one pixel.
- **It left its earlier position.** The 2026-12-08 position is empty on 2026-12-15 (F146 SNR +0.09, F158 SNR -1.68), and so is the position a straight line from the earlier epochs would reach (F146 SNR -0.51, F158 SNR +1.30), as expected when parallax bends the apparent track.
- **Brightness.** Locally zero-pointed level-2 magnitudes are F062 AB 24.43 and F158 AB 23.98, close to the entry's values on the earlier nights. The catalog median F062 - F158 is 0.45 mag.

| Filter | Detector | Exposure start UTC (ET) | RA (deg) | Dec (deg) | x, y (px) | Catalog AB | L2 SNR | L2 AB | L2 DQ |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| F213 | WFI16 | 05:20:01 (00:20:01) | 150.1768403 | +2.3432879 | 3544.7, 2646.5 | 23.87 | 4.6 | 24.33 | 32769 |
| F213 | WFI13 | 05:22:36 (00:22:36) | 150.1768212 | +2.3432685 | 1.2, 1170.4 | 23.67 | | | |
| F213 | WFI15 | 05:25:18 (00:25:18) | 150.1768088 | +2.3432672 | 1655.0, 4030.0 | 24.06 | | | |
| F062 | WFI16 | 06:17:43 (01:17:43) | 150.1765219 | +2.3431381 | 3548.3, 2634.6 | 24.42 | 18.0 | 24.43 | 0 |
| F062 | WFI13 | 06:20:18 (01:20:18) | 150.1765089 | +2.3431325 | 4.8, 1159.1 | 24.39 | | | |
| F062 | WFI15 | 06:23:00 (01:23:00) | 150.1764943 | +2.3431249 | 1658.7, 4018.9 | 24.55 | | | |
| F106 | WFI16 | 06:25:47 (01:25:47) | 150.1764789 | +2.3431186 | 3548.4, 2633.3 | 23.78 | 22.8 | 23.76 | 0 |
| F106 | WFI13 | 06:28:23 (01:28:23) | 150.1764641 | +2.3431101 | 5.0, 1157.6 | 23.73 | | | |
| F106 | WFI15 | 06:31:04 (01:31:04) | 150.1764543 | +2.3431055 | 1658.8, 4017.3 | 23.85 | | | |
| F129 | WFI16 | 07:23:04 (02:23:04) | 150.1761656 | +2.3429770 | 3551.2, 2622.6 | 24.02 | 18.4 | 24.06 | 0 |
| F129 | WFI13 | 07:25:40 (02:25:40) | 150.1761515 | +2.3429720 | 7.9, 1146.8 | 23.89 | | | |
| F129 | WFI15 | 07:28:21 (02:28:21) | 150.1761407 | +2.3429686 | 1661.7, 4006.1 | 24.00 | | | |
| F158 | WFI16 | 08:37:22 (03:37:22) | 150.1757626 | +2.3428010 | 3555.0, 2608.8 | 24.02 | 17.3 | 23.98 | 0 |
| F158 | WFI13 | 08:39:58 (03:39:58) | 150.1757491 | +2.3427918 | 11.6, 1132.7 | 23.84 | | | |
| F158 | WFI15 | 08:42:39 (03:42:39) | 150.1757360 | +2.3427894 | 1665.4, 3991.5 | 23.98 | | | |
| F184 | WFI16 | 09:34:42 (04:34:42) | 150.1754517 | +2.3426610 | 3557.8, 2598.1 | 23.94 | | | |
| F184 | WFI13 | 09:37:17 (04:37:17) | 150.1754350 | +2.3426508 | 14.5, 1121.8 | 23.36 | | | |
| F184 | WFI15 | 09:39:59 (04:39:59) | 150.1754205 | +2.3426506 | 1668.4, 3980.1 | 23.95 | 12.1 | 23.96 | 0 |
| F146 | WFI16 | 09:42:46 (04:42:46) | 150.1754065 | +2.3426429 | 3558.4, 2596.4 | 23.93 | | | |
| F146 | WFI13 | 09:45:21 (04:45:21) | 150.1753925 | +2.3426367 | 15.2, 1120.3 | 23.88 | | | |
| F146 | WFI15 | 09:48:03 (04:48:03) | 150.1753779 | +2.3426317 | 1669.0, 3978.6 | 24.01 | 43.4 | 23.98 | 0 |
| F087 | WFI16 | 10:39:57 (05:39:57) | 150.1750938 | +2.3425054 | 3561.8, 2585.4 | 24.06 | | | |
| F087 | WFI13 | 10:42:32 (05:42:32) | 150.1750771 | +2.3424966 | 18.4, 1109.1 | 23.73 | | | |
| F087 | WFI15 | 10:45:14 (05:45:14) | 150.1750647 | +2.3424945 | 1672.3, 3967.5 | 24.12 | 20.4 | 24.09 | 0 |

All rows are 2026-12-15. Blank L2 columns are exposures used from the level-4 catalog only.

## Limits

- The 8 WFI13 catalog positions lie 1.2 to 18.4 px from the detector edge, and no WFI13 exposure was checked on level-2 pixels. Dropping all 8 WFI13 positions leaves the fit unchanged within 0.004 arcsec/h (16 positions: RA 150.175777, Dec +2.342808, velocity (-1.1765, -0.5231) arcsec/h, RMS (5.4, 9.8) mas).
- The F213 level-2 detection is weak (SNR 4.6) and has DQ 32769 on a core pixel. The catalog flags the WFI15 F213 source as extended. F213 is not needed for the link: the other seven filters are detected at SNR 12.1 to 43.4 with DQ 0.
- No three-epoch orbit has been fitted. The link rests on the positional agreement with the two-epoch forecast and on the matching velocity and brightness.
- The known-object check was not repeated for 2026-12-15. The entry found no known object at the 2026-12-08 position as seen from Roman. Program 1091 grism exposures of this field were not examined.
- CT1 remains a candidate.

Data from the Nancy Grace Roman Space Telescope WFI, programs 1049 and 1091, via the STScI MAST archive. CT1 was first reported on Skydex by @pmcao.
