# What was and was not held out

All times below are UTC on 27 December 2026. They come from the local analysis log. These were internal freezes, with no public registration or independent time stamp. The paper, stream track and SkyDex report were already public. “Withheld” means that the corresponding individual values were left unexamined during that step. Some tables were already downloaded. The log concerns the order of analysis and cannot establish discovery priority.

| UTC | Fixed before inspecting the specified data | What followed |
|---|---|---|
| 07:08:44 | Fitted the proper-motion field on even Gaia random indices without radial velocities. Fixed a common-direction perspective comparison and the smooth, step and multiple-ridge alternatives. The three positional bands also gave forecasts for two Gaia RVS groups. | Tested odd indices, then looked at individual Gaia RVS velocities. Only two qualifying stars per outer band in the shared longitude interval, below the five per group required for a contrast interval. |
| 07:20:57 | After looking at both bright halves, extended the proper-motion window and selected the three-component model. Fixed the extrapolation to 20.5 ≤ G < 20.8. | The faint test was inconclusive. |
| 07:29:14 | Saw sky coordinates, Gaia motions and reference codes for the 20 historical velocity entries. Chose the closest pair and assigned C and A by nearest motion surface. Fixed +322.3 and +284.8 km/s, with a difference of order tens of km/s. | Opened individual historical values in the central rectangle. The two values had already been published and their catalog selection used spectroscopy. A third nearby star is a consistency check only. |
| 07:32:09 | Fixed the independent faint DECam spatial test with a 3 standard error threshold for each spatial grouping and magnitude-shifted comparisons. | Failed the longitude criterion. |
| 07:40:14 | Fixed the other-stream velocity diagnostic on stars outside Ylgr. Removed 17 duplicate source–stream pairs before reading the matched velocities, preferring the lowest quoted uncertainty. | The median absolute error reached 38 km/s when streams received equal weight. |
| 07:54:50 | Past spectra for two of the historical members had been matched. There were three additional candidates within three proper-motion covariance radii. Used the pre-existing joint model to select two with weights above 0.7. Fixed +340.6 and +287.0 km/s and kept the third as a foreground comparison. | Read those three SDSS velocities and abundances. Accepted the published +269.7 ± 12.3 as a noisy check, although its error exceeds the initial 10 km/s cut for independent high-quality measurements. |
| 08:04:37 | Fixed three low-weight predictions outside the main latitude range. | All three differed markedly from the extrapolations. |
| 08:24:13 | Planned an outer-longitude spline check. Two historical negative-longitude velocities had already been seen. | Fitted to Gaia astrometry, excluding the spectroscopic test stars. |
| 08:28:21 and 08:29:26 | Chose RR Lyrae proper-motion and astrometric cuts, then predicted +314.8 km/s for the one match before inspecting the distance or its individual velocity. | The match has low-quality velocity data and a discrepant distance. |
| 08:34:06 | The sole new SDSS candidate in the outer longitude range at weight above 0.7 had a forecast of +249.3 km/s. Fixed the other outer comparisons and 29 DESI DR1 Milky Way Survey predictions. | Measured +134.8 ± 4.4 for the SDSS candidate. The 29 DESI forecasts were compared at 10:02. |
| 09:03:03 | Extended the bright-star search using positions and proper motions alone after inspecting the RVS aggregate counts, the original eight stars and the RR Lyrae. Among 35 selected targets outside earlier samples, two had Gaia velocities in the downloaded table. Fixed +355.38 km/s for the only high-quality star and +351.80 for the flagged star. Set a ±35 km/s descriptive agreement window for the high-quality target. | The high-quality velocity gave +358.42 ± 1.67 km/s. The star with an outlier probability of 0.27 gave +89.67 ± 2.06. Six bright blue candidates lack usable unflagged DECam photometry. |
| 09:31:59 | Outside the central latitude range, applied the same motion and Gaia velocity quality rules. No high-quality candidate survived. The only motion-selected star among 129, DR4 3538650841103466240, had signal-to-noise of 2.61. Fixed +366.81 km/s with the same ±35 km/s check. | Read +384.62 ± 9.76. The star remains below the quality threshold. Three other exterior velocities lie in this window. |
| 10:00 | Set the DESI comparison to primary successful coadds with zero RVS warning, red S/N ≥ 5 and velocity error below 20 km/s. Retained the older limits for sensitivity. | Among 17 additional stars and 10 historical members, 7 and 10 respectively meet the velocity and chemistry rule. |
| 10:06:15 | Excluded those 29 targets, historical Ylgr members and Sloan matches. Fixed the second sample, 36 control shifts, direct predictions, velocity adjustments estimated from the first sample, and tighter chemistry cuts. The northern file had been counted. The individual values had not yet been examined. | Of 25 eligible targets, 1 passes directly, 6 with adjustments, 3 with the tighter rule. All southern tiles were retrieved after an initial partial check. |
| 10:18:29 | Before inspecting Gaia DR4 atmosphere fields, anticipated a roughly 4,900 K evolved star with log g below 2.8 and [M/H] below −1 at roughly 8.8 kpc for 3545978983024102528. | The reported values are 4,921 K, 1.67, −1.51 and 8.96 kpc. Other targets disagree. |
| 10:37 | After the DESI checks, fitted two continuations to an eight-star metal-poor subset. Fixed motion, velocity and chemistry tests before examining new individual spectra beyond x = −24.5°. The first northern DESI query already existed. | No strict match among nine additional stars with spectra. |
| 11:02 | Extended the same rule to new Gaia cones and unreviewed Sloan spectra. Specified highest red S/N for additional DESI coadds when the archive could not supply a primary flag. | Three Sloan matches, four supplementary DESI matches, one star in common. The two measurements of that star fall on opposite sides of the looser velocity threshold. |

The local bin counts, model sensitivities, smooth Galactic orbit examples, chemical comparisons, plate controls and all extrapolations beyond the first two tests are exploratory. The close pair already appeared in a stream catalog. Even the two extra SDSS stars contributed Gaia astrometry to the original full fit. The no-legacy and no-spectra variants measure dependence on those choices. The color calibration shown in phototest.csv removes both extra stars.

## Frozen outputs

These SHA-256 digests from the local records can be checked against the unmodified files included here.

| File | SHA-256 |
|---|---|
| blind-lock.json | 692e4c31d00158bca597d15c125b24da1c7402fa584e3509fac86ccc342b2a0f |
| pair_prediction.csv | 642d64344b16243cddddff497e49115c71f85dcfbfa65728ea3247f7453e60b1 |
| plate_frozen.csv | 2fd23284fec3ac43043fc6cb50529cacd35647e3b4f52600dfb9d5f3c2d36f47 |
| wing_candidates.csv | b3da3c6183c1da2f4882118c8762a2117786cf4f5bacae653c92fb46ac3b8e9f |
| lum_candidates.csv | 15d40c60fa1e67c2de2304604aa55cc608ffbe354b1db6494aba4414cd7ec4d5 |
| far_rvs.csv | 292c96c67b98e839f64fa33eb02e87b7498680d4e06e1a9d72c33ab3e0fc1c97 |
