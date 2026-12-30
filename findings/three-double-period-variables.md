---
id: three-double-period-variables
name: Three known variables with a second cycle near 49 minutes
short_description: One star may be a close binary. Its second rhythm persists even after accounting for the proposed orbit.
claim: I measure secondary cycles near 49 minutes in three known variables. ZTF supports two. TESS recovers the signal in three sectors for Gaia 4607 and two for Gaia 4567.
claim_type: candidate
kind: Short-period variables with two candidate pulsation frequencies
uat:
- Short period variable stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
batch_count: 3
coords:
  ra_deg: 267.076812
  dec_deg: 34.326106
identifiers:
- Gaia DR4 4607515265883359360
- Gaia DR4 858872414137849088
- Gaia DR4 4567959338644464640
- ZTFJ114409.79+603031.00
summary_rows:
- label: Gaia 4607
  value: 45.81351 and 49.07679 min
  dim: Both ZTF bands and three TESS sectors recover both signals
- label: Gaia 8588
  value: 43.67734 and 48.49400 min
  dim: The second signal survives a fit to the proposed 87.35-minute orbit
- label: Gaia 4567
  value: 45.70470 and 48.35458 min
  dim: TESS sectors 52 and 79 recover both peaks
viewer: figure
images:
  survey: auto
  fov_arcsec: 45
  figure: findings/assets/three-double-period-variables/figure.webp
  figure_caption: The second cycle in each star after removing the main variation. Each panel has its own phase zero and brightness scale.
credit:
  observed_by: ESA Gaia / DPAC, ZTF at Palomar and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR3 and DR4, public ZTF photometry and MAST TESSCut
  usage_rules: Reduced measurements with survey credits and source links in the data notes.
known_check:
  date: '2026-12-30'
  sources:
  - Wang et al. (2023), Table 1
  - Lin et al. (2026), Table 1
  - Gaia DR3 short time-scale and main-sequence oscillator tables
  - AAVSO VSX 6279487
  - SkyDex repository and pull requests by Gaia ID
  result: All three variables have earlier period records. I report evidence for additional frequencies without claiming priority for the stars or their main periods.
reported_to: not yet
reproduce:
  command: python3 findings/code/three-double-period-variables/check.py
  data_inputs: Attached tables. Python 3 with NumPy, pandas, Astropy and SciPy. The figure uses Matplotlib and Pillow.
  files:
  - {path: findings/code/three-double-period-variables/catalog.csv, label: Positions and two-frequency Gaia fits for all three targets}
  - {path: findings/code/three-double-period-variables/results.csv, label: Independent peak searches and prediction tests by series}
  - {path: findings/code/three-double-period-variables/verify_cutouts.py, label: Optional pixel check against six MAST TESS cutouts}
  - {path: findings/code/three-double-period-variables/check.py, label: Repeat the period searches and compare the models}
  - {path: findings/code/three-double-period-variables/README.md, label: Survey credits and measurement conventions}
  - {path: findings/code/three-double-period-variables/plot.py, label: Rebuild the nine folded light curves}
  - {path: findings/code/three-double-period-variables/optical.csv, label: Gaia G and ZTF measurements}
  - {path: findings/code/three-double-period-variables/tess.csv, label: Gaia 4567 in TESS sectors 52 and 79}
  - {path: findings/code/three-double-period-variables/centroid.csv, label: TESS amplitude centroids for Gaia 4567}
  - {path: findings/code/three-double-period-variables/sectors4607.csv, label: Gaia 4607 in TESS sectors 53 and 79}
  - {path: findings/code/three-double-period-variables/sector80.csv, label: Gaia 4607 in TESS sector 80}
  - {path: findings/code/three-double-period-variables/sectors8588.csv, label: Gaia 8588 in TESS sectors 41 and 48 and 75}
  - {path: findings/code/three-double-period-variables/g3st.csv, label: Gaia DR3 short time-scale frequency for Gaia 4567}
  - {path: findings/code/three-double-period-variables/g3osc.csv, label: Gaia DR3 oscillator frequency for Gaia 4567}
  - {path: findings/code/three-double-period-variables/g3params.csv, label: Gaia DR3 stellar parameters for Gaia 4567}
---

## Plain-language summary

Three stars brighten and fade in less than an hour. After removing the strongest variation in each star, I found a second, slightly slower cycle in observations from different telescopes.

## Introduction

[Wang et al. (2023)](https://doi.org/10.1093/mnras/stad2120) list a 45.792-minute cycle for Gaia 4607. Their value is close to our primary period of 45.81351 minutes. [Lin et al. (2026)](https://zenodo.org/records/21980866) interpret the 43.677-minute variation of Gaia 8588 as a possible double wave from an 87.355-minute binary orbit. For Gaia 4567, Gaia DR3 lists 45.705 and 73.776 minutes in different tables, with the longer value also in [VSX](https://www.aavso.org/vsx/index.php?view=detail.top&oid=6279487).

## Methods

I searched each Gaia G light curve for the strongest period, subtracted a sine wave at that period and searched again. I repeated both searches independently in ZTF or TESS. To test a binary explanation, I fitted four harmonics of a cycle twice as long as the primary variation and measured how much the second signal improved predictions from one half of the observations to the other.

## Results

| Gaia DR4 source | Main cycle (min) | Second cycle (min) | Independent second peak (min) |
| --- | ---: | ---: | --- |
| 4607515265883359360 | 45.81351 | 49.07679 | ZTF g 49.07681, r 49.07679 |
| 858872414137849088 | 43.67734 | 48.49400 | ZTF g 48.49408, r 48.49397 |
| 4567959338644464640 | 45.70470 | 48.35458 | TESS S52 48.35679, S79 48.35513 |

After subtracting each sector's own strongest sinusoid for Gaia 4607, the highest remaining peaks in TESS sectors 53, 79 and 80 occur at 49.07833, 49.07406 and 49.08299 minutes. The corresponding primary peaks are at 45.80681, 45.81272 and 45.81188 minutes. The three sectors support the ZTF result. They do not by themselves identify the star responsible within the TESS aperture.

These are separate searches. The attached catalogue gives the joint Gaia fits. For Gaia 4607, the second cycle reduced the weighted squared prediction error by 31–33% in green and 13–25% in red. For Gaia 8588, the improvement was 6–12% across both colours and both time directions.

## Discussion

The 48.494-minute signal in ZTFJ114409.79+603031.00 survives the orbital fit. Pulsation could accompany binary motion, and radial velocities could test the proposed orbit. The ZTF data overlap earlier work, while the second frequency worsens predictions in both directions in TESS sectors 41, 48 and 75.

For the bright A-type candidate Gaia 4567, both frequencies peak in the same TESS pixel in each sector. The second cycle improves predictions in both sectors even with the 73.776-minute signal included, but fails that test in ZTF. Fast imaging that separates nearby stars could establish whether each pair of cycles comes from a single star.


## Corrections

2026-12-30. The original script skipped blind searches for six TESS series whose names lacked an underscore. The updated script and table include all six. Three give additional support for Gaia 4607. The earlier fixed-frequency tests are unchanged. The physical origin of the cycles remains open.
