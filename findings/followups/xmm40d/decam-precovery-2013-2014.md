---
parent: xmm40d
id: decam-precovery-2013-2014
title: XMM40D precovery in three DECam images from 2013 and 2014
kind: follow-up
author: Samir Mohammad (@eidolon3)
date: 2027-01-01
summary: Three DECam detections extend the observed arc back to 4 October 2013. The 31 public measurements span 13.15 years and fit one orbit with a radial RMS of 0.134 arcsec.
---

## Earlier observations

Three images from the Dark Energy Camera at Cerro Tololo show a faint source moving along the predicted path of XMM40D. The earliest image predates the first measurement in the published DECam table by 1,424 days. Nassim Louissi reported XMM40D in December 2026, and Gioele Cerati identified it with GCT0427. This follow-up adds astrometry to their work.

The positions below are measured ICRS centroids in degrees at the UTC exposure midpoints. The last two columns give the radial residual in the full fit and the prediction error when the entire night was omitted, both in arcseconds.

| UTC midpoint | Exposure (CCD) | Band | RA | Dec | S/N | Residual | Withheld |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2013-10-04T03:57:05.615Z | 241101 (N12) | g | 12.240154 | -4.966821 | 5.64 | 0.085 | 0.112 |
| 2013-10-11T05:05:44.316Z | 242770 (S18) | g | 12.111224 | -5.033605 | 6.78 | 0.175 | 0.235 |
| 2014-11-15T02:12:43.182Z | 377759 (N8) | r | 13.383081 | -5.273825 | 8.54 | 0.150 | 0.202 |

## Measurement and orbit checks

I searched public NOIRLab DECam images near the path predicted from the 2017â€“2026 observations and fitted each centroid freely. The central 9 by 9 pixels around each detection were unflagged. At the same positions, the strongest signal in the Legacy Surveys DR10 reference images was 1.55 standard deviations.

The fit combines 23 DECam measurements with eight public 2026 Rubin alerts distributed by Fink. They cover 19 nights from 4 October 2013 to 29 November 2026. A topocentric orbit fit using the JPL DE440s ephemeris gives a radial RMS of 0.134 arcsec. The barycentric elements at MJD 61356.934992 TDB are a = 96.718 AU, q = 39.974 AU, e = 0.58669 and i = 24.7211 degrees.

The largest prediction error across all 19 omitted nights was 0.235 arcsec. These tests measure consistency after selection because the later orbit guided the archival search. Three alert cutouts were unavailable, including both on the final night, when the target passed 0.52 arcsec from a faint galaxy.
