---
parent: gaia-false-quasar-redshift-stars
id: two-more-eclipse-clocks
title: Two candidate eclipsing cataclysmic variables with 95.31 and 103.53 minute cycles
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: Two stars in the parent catalogue fade for about six minutes at a time. Clocks fitted to TESS alone place all 12 deep Gaia visits inside the predicted windows. One star has a different, 59.34-minute catalogue period.
images:
  fov_arcsec: 45
  figure_caption: TESS eclipse profiles and the times of Gaia fades. Shading marks the fitted width. Orange marks deep Gaia points.
  figure: findings/followups/gaia-false-quasar-redshift-stars/assets/two-more-eclipse-clocks/profiles.webp
evidence:
- label: Gaia DR4 5198858114228747136
  value: 95.30559 min in TESS sectors 39 and 66. Four deep Gaia points span 4.96 min in phase.
- label: Gaia DR4 6429395415949102464
  value: 103.53156 min in five TESS sectors. All eight deep Gaia visits lie within 2.88 min of the predicted centre.
reproduce:
  command: python3 findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/check.py
  data_inputs: Attached reduced photometry. Python 3, NumPy, Astropy and SciPy. Use Matplotlib and Pillow for the figure.
  files:
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/5198_s39.csv
    label: Gaia 5198, TESS sector 39
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/5198_s66.csv
    label: Gaia 5198, TESS sector 66
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/5198_s93.csv
    label: Gaia 5198, TESS sector 93
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/6429_s101.csv
    label: Gaia 6429, TESS sector 101
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/6429_s102.csv
    label: Gaia 6429, TESS sector 102
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/6429_s103.csv
    label: Gaia 6429, TESS sector 103
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/6429_s104.csv
    label: Gaia 6429, TESS sector 104
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/6429_s67.csv
    label: Gaia 6429, TESS sector 67
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/catalog.csv
    label: Gaia IDs, positions, eclipse windows and timing solutions
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/check.py
    label: Repeat each sector search and compare with Gaia
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/gaia.csv
    label: Gaia DR4 G photometry
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/neighbours.csv
    label: Gaia measurements of nearby stars during the fades
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/plot.py
    label: Rebuild the eclipse profiles
  - path: findings/followups/gaia-false-quasar-redshift-stars/code/two-more-eclipse-clocks/README.md
    label: Survey credits, selection and timing conventions
---

## Findings

I find short, recurring eclipses in two more stars in Haden Wasserbaech's [catalogue of apparent quasar redshifts](https://skydex.org/gaia-false-quasar-redshift-stars). Both are listed in its 946-star sample, outside the six systems timed in the parent report. The narrow dips offer a way to study what gets covered as these systems change brightness.

| Gaia DR4 source | TESS ID | Cycle (min) | Deep Gaia visits | Deepest drop in G |
| --- | --- | ---: | ---: | ---: |
| 5198858114228747136 | TIC 904054239 | 95.30559 | 4 of 74 | 1.59 mag |
| 6429395415949102464 | TIC 466238399 | 103.53156 | 8 of 142 | 2.28 mag |

**Which clock predicts the eclipses?** [VSX 10846164](https://www.aavso.org/vsx/index.php?view=detail.top&oid=10846164) lists the first star as a cataclysmic variable with a 59.344-minute period, also present in Gaia DR3 short-timescale data. At that period the four deep Gaia DR4 visits span about 28.22 minutes in phase. They fit inside 4.97 minutes at the period recovered independently in TESS sectors 39 and 66. The three Gaia neighbours within 7 arcsec changed by less than 0.030 mag at those four times. Sector 93 has a different strongest peak. The 59-minute signal could have a separate origin.

[VSX 10847794](https://www.aavso.org/vsx/index.php?view=detail.top&oid=10847794) lists the second star as a dwarf nova. TESS sectors 67 and 101–104 each recover 103.53 minutes. Two Gaia neighbours within 10 arcsec show no comparable drops in 11 matched visits. Gaia DR4 classifies the first source as eclipsing and the second as cataclysmic. Neither appears in its eclipsing-binary period table.

I fitted only the recurring TESS peaks and checked the predicted times in Gaia. Each star has one additional Gaia visit inside the window that falls short of the deep-fade threshold. The stars vary outside eclipse, and TESS blends nearby light. Resolved high-speed colours through eclipse could distinguish a compact hot source from a larger accretion region.
