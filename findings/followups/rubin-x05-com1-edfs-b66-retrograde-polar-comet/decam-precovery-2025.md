---
parent: rubin-x05-com1-edfs-b66-retrograde-polar-comet
id: decam-precovery-2025
title: DECam precovery extends the arc of DJA26C01 from 13 to 433 days
kind: follow-up
author: Anton Sibilev (@Recoil77)
date: '2026-12-27'
summary: A moving source in eight DECam images from 12 October 2025 and four individual detections on 14 December 2026 add five positions to the ten Rubin measurements. The joint orbit agrees with the published prediction for January 2027.
images:
  figure: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/assets/decam-precovery-2025/decam.webp
  figure_caption: 'DECam at CTIO. October motion tests above, December exposures below. Circles mark the October trial track and December predictions.'
evidence:
  - label: Earlier position · W84
    value: '2025-10-12 07:58:54.724 UTC · 139.05386523°, −59.82912109° · r = 22.09 ± 0.10'
  - label: Joint fit
    value: '15 positions · 7 UTC dates · 432.869 days · 0.097″ RMS per coordinate'
  - label: Heliocentric orbit
    value: 'i = 98.0004° · q = 5.8138 au · e = 0.95036 ± 0.00097 (formal)'
reproduce:
  data_inputs: 'Rubin X05 alerts and CTIO Blanco 4 m DECam images from the NOIRLab Astro Data Archive, programs 2025B-213846 and 2025B-479281.'
  files:
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/W84-only-5.psv
      label: ADES 2022 · five additional DECam positions only
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/joint-15.psv
      label: ADES 2022 · all 15 positions including the ten Rubin detections
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/W84-exposures.csv
      label: DECam image IDs, midpoints, CCDs, selection and prefit positions in degrees
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/October-checks.csv
      label: October subsets and motion controls at the selected position
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/orbit-comparison.csv
      label: Heliocentric osculating elements and formal errors, J2000 ecliptic
    - path: findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/residuals.csv
      label: Observed minus computed offsets and adopted errors in arcseconds
---

## Five additional positions from CTIO

Thank you, David Jiménez Alba, for publishing this linkage. All ten Rubin source IDs and measurements match your [DJA26C01 file](https://github.com/Belzedar94/rubin-x05-com1-edfs-b66-retrograde-polar-comet/blob/main/DJA26C01_X05_ADES2022.psv). Our local label `HIN0001` refers to the same object. I found the additional observations in the Blanco 4 m archive (W84).

**[Five DECam positions only](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/W84-only-5.psv) · [Joint ADES file](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/joint-15.psv) · [Exposure list](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/rubin-x05-com1-edfs-b66-retrograde-polar-comet/code/decam-precovery-2025/W84-exposures.csv)**

The joint file already includes all ten Rubin detections. Both files are for research. The October stack contributes **one** position at the mean exposure midpoint.

## Testing the precovery

**12 October 2025.** I searched the Rubin uncertainty region in three 30 s DECam r exposures. I recorded four trial tracks before examining six further frames. The one recovered lies 20.13″ east and 0.17″ south of the initial prediction. The initial Rubin solution used 0.065″ per coordinate and a shared 0.04″ nightly error. Its projected one-sigma axes were about 113″ and 32″.

A star overlaps the track in exposure 1424598. I excluded that frame from both the adopted stack and its sky references. On the five remaining check images, the flux at the fixed position is **8.99 local noise units**, compared with 1.01 for zero motion and −1.15 for reversed motion. Each subset used its own frames for stationary sky subtraction after matching the stellar profiles. The noise scale comes from the median absolute deviation of nearby filtered sky samples. The search and correlated noise preclude interpreting these values as global significances.

The freely fitted centre in all eight usable images lies 0.10″ from the trial track. The source travels 16.71″ in 41.9 minutes, against 16.55″ predicted. The individual centres serve as a motion check. The long baseline rests on this single night.

**14 December 2026.** Four 150 s DECam exposures in M464 fall within the Rubin arc. Their offsets from the initial Rubin-only prediction are 0.39″, 0.21″, 0.16″ and 0.09″. The source moves 9.23″ in 15 minutes, against 9.52″ predicted. M464 photometry uses the native zeropoint and is marked `UNK` in ADES. The DECam uncertainties are statistical.

## Orbit and recovery

I refitted the Rubin-only and joint data from scratch with PyRoOrb 0.9.5 and ASSIST (DE440, relativity and 16 asteroids), retaining every position. The heliocentric semimajor axis at JD 2461380.66272 TDB changes from **118.26 ± 35.06 au** to **117.11 ± 2.31 au**. These formal errors assume gravity alone. Activity could shift the photocentre or affect the trajectory.

For the [16 January 2027 recovery test](https://github.com/Belzedar94/rubin-x05-com1-edfs-b66-retrograde-polar-comet/blob/main/REPORT.md) at 03:35 UTC, a separate gravity fit predicts **RA 49.719910°, Dec −42.992945°** from X05, just 0.06″ from the published forecast. This comparison shares the Rubin data. I used DE440 without asteroid perturbers, scaled the reported errors by 1.6 and allowed shared nightly errors of 0.12″ at X05 and 0.21″ at W84.

## Activity remains under review

The same ten Rubin detections look broader than a point source after accounting for motion. The December DECam images alone give weak evidence for extension. I plan to report the outcome of a separate coma test here, even if the evidence remains inconclusive.

The [ESO archive](https://archive.eso.org/) lists 29 NTT/EFOSC exposures with pointings near the track on 21–23 December 2026 under program `117.29V1.001` (`MCLEOD-RUBIN`). Only public metadata were available to me. I excluded these pointings from the astrometry.

Data from Vera C. Rubin Observatory, the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) and Gaia DR3. I used OpenAI Codex for the archival search, measurements and orbit tests. Independent measurements of the October frames would be particularly welcome.
