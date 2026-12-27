---
parent: tic-158631654-gaia-dr4-2102510053312028928-triple
id: qlp-sectors-83-85-105
title: 'Times in the TESS QLP light curves of sector 105 are wrong by up to 496 s; a repair, also for sectors 83 and 85'
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: 'Sector 105 (version 1, downloaded in November 2026) has wrong times on all 16 chips. Faults in 83 and 85 were known; with the chips we add, 13 of 15 are wrong in the second orbit of 83 (up to 25 s), cameras 2 and 4 in that of 85 (88 to 169 s). A script repairs all three.'
reproduce:
  command: 'cd findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/ && uv run --with numpy,astropy python check.py'
  files:
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/README.md
    label: What each file is, and what is weak
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/qlp_clock.py
    label: Repairs the times of a QLP file from these sectors
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/chips.csv
    label: Verdict for each camera and chip
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/files.csv
    label: Error range of all 294 light curves
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/samples.csv
    label: Exposures used to redo the sum
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/check.py
    label: Our measurements on this page, from the tables
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/measure.py
    label: How the tables were made
  - path: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/code/qlp-sectors-83-85-105/make_figure.py
    label: Draws the figure
  data_inputs: 'Public TESS light curves from MAST and the public TESS bucket on Amazon: QLP (Huang et al. 2020, doi:10.17909/t9-r086-e880), TESS-SPOC (Caldwell et al. 2020) and SPOC 2-minute files (Jenkins et al. 2016). The FITS files are not attached.'
images:
  figure: findings/followups/tic-158631654-gaia-dr4-2102510053312028928-triple/assets/qlp-sectors-83-85-105/figure.webp
  figure_caption: Range of the time error on each camera chip, as published (blue) and after the repair (orange). A chip is written camera-CCD. The smallest bars are drawn larger than they are.
evidence:
- label: Sector 83, second orbit
  value: '-25 to +19 s on 13 chips (117 stars); right on 1-2 and 2-1 (22 stars)'
- label: Sector 85, second orbit
  value: '-169 to -88 s on cameras 2 and 4 (48 stars); right on cameras 1 and 3 (48 stars)'
- label: Sector 105, version 1
  value: '-496 to +294 s on all 16 chips (43 stars)'
- label: After the repair
  value: 0 to 3 s late, as in normal QLP files
---

## Plain-language summary
The Quick-Look Pipeline (QLP) at MIT makes light curves from TESS images. In a few sectors its times are wrong, for some stars by minutes. We checked three of these sectors chip by chip, to show which stars are affected, and give a script that repairs the times. The faults of sectors 83 and 85 were known before; sector 105 is new here.

## Introduction
The faults of sectors 83 and 85 were known. Shporer and Drori listed one star in sector 85 in October 2026, in the files of their AutoTTV code (github.com/shporer/autottv). Project Aletheia reported both sectors on 21 December (projectaletheia.org/findings/out-f-nasa-mast-tess-qlp-clock-2026-12-21) and says that the MAST archive confirmed them. Ada Folio and Andre N. treated V0361 Cas in sector 85. Andrew Roberts (doi:10.5281/zenodo.25626603, now version 6, doi:10.5281/zenodo.25668010) showed that the fault depends on the chip. The tables of Avi Agola's follow-up to this entry also contain the shifts. We add the chips missing from Roberts' table, and sector 105.

## Methods
For 294 stars we compared each QLP time with the time at the spacecraft, taken from NASA's SPOC light curves, plus the light travel for the star's direction. For 51 stars that have a SPOC light curve of their own, a direct comparison gives the same error to 1.4 s.

## Results
| Sector (error: QLP minus right time) | Wrong chips (camera-CCD) | Right chips | Error |
| :--- | :--- | :--- | :--- |
| 83, from BTJD 3571.92 | 1-3, 1-4, 2-2 to 2-4, all of cameras 3 and 4 | 1-2, 2-1 | −25 to +19 s; camera 1 only −6 to +5 s |
| 85, from BTJD 3623.44 | all of cameras 2 and 4 | all of cameras 1 and 3 | −169 to −88 s |
| 105, version 1, whole sector | all 16 | none | −496 to +294 s |

Chip 1-1 in sector 83 is open: our 16 files end before the second orbit. The script treats it as wrong there, which is a guess. On the 14 chips that Roberts also checked in sectors 83 and 85, we agree with him.

**Cause, inferred from the times.** Sectors 83 and 85 fit the fault that MAST describes for sectors 74 to 79: the position of TESS had its axes along the Earth's orbit instead of the equator. Shporer and Drori had shown this for sector 85, Project Aletheia and Roberts for both, and our repair of these two sectors uses the rule that Shporer and Drori published. The times of sector 105 fit one fixed position for the whole month, about 9 light-seconds from the centre of the Solar System instead of about 500, so the correction is almost missing. Roberts found the same pattern in sectors 102 to 104, where MAST says that the velocity of TESS was used in place of its position. Sector 105 looks like the same fault, still present one sector later. Mislabelled frames would shift all stars alike, and they do not.

## Discussion
MAST lists sectors 99 to 104 as wrong; on 27 December 2026 its QLP page did not mention sector 105. We downloaded those files in November 2026 and could not check whether they have been replaced since. According to Project Aletheia, sectors 83 and 85 will be updated, so the script accepts version 1 files only. We checked 1 to 16 stars on a chip, not every star.

## Corrections
- 2026-12-27: Title and summary now put sector 105 first. The summary also says that the faults of sectors 83 and 85 were known before us, and that we add chips. The measurements are unchanged.
