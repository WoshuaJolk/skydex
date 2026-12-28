# Gaia DR4 4492385055445277312: files

`check_numbers.py` rebuilds the quoted numbers from the tables here in a few seconds: `uv run --with numpy,pandas python check_numbers.py`. `wave.py` does the same for the wave (see below) in a few minutes. `star_fit.py` and `infrared.py` need the public images, which are not attached.

| File | What it is |
|---|---|
| `gaia_visits.csv` | Gaia DR4 epoch photometry of the star and of its nearest Gaia neighbour (4492385059742586240, 14.3 arcsec away). Kept: visits with 3 or more CCDs and no quality flag. `jd` is Gaia's barycentric time (TCB) |
| `gaia_field_changes.csv` | Change in G of 885 stars of the same field (G 18.3 to 19.2) between the same dates |
| `panstarrs.csv` | Pan-STARRS1 DR2 detections of the star, each adjusted by the median shift of the stars around it |
| `ztf_images.csv` | Brightness of both stars on 631 ZTF images, in microjansky (magnitude = 23.9 - 2.5 log10), made by `star_fit.py` |
| `ztf_control_stars.csv` | Means of a year for field stars of the same fits (not marked as variable by Gaia) |
| `field_stars.csv` | Positions, motions and magnitudes (Gaia, Pan-STARRS) of the stars in the fits |
| `other_measurements.csv` | Loss per year from two other programs, written separately |
| `field_waves.csv` | Highest peaks of the wave search on field stars, made by `wave.py` |
| `catwise.csv` | CatWISE2020 stars of the field, for `infrared.py` |
| `unwise_periods.csv`, `unwise_field.csv` | Results of `infrared.py`: the star and 66 field stars of similar brightness |
| `quasars.csv` | Proper motions of 191 SDSS DR16Q quasars of G 18.4 to 19.2 in Gaia DR4 |

## How the ZTF numbers are made
Field 536, CCD 6: quadrant 4 in 2018-20 and 2024-26, mostly quadrant 3 in 2021-23. One to a few exposures a night, seeing below 3.2 arcsec, airmass below 1.9. All Gaia stars to G 20.8 are fitted together, with places fixed from Gaia. Steady stars set the zero point of each image, tied to Pan-STARRS with a colour term. The loss is the change of the mean brightness since 2018, minus the median change of field stars of similar brightness, 21 in r and 13 in g (the median is 0.01 to 0.03 mag in r, 0.02 to 0.08 in g; the stars scatter by 0.01 to 0.04 around it). One of them, 4492385540776363648, jumps by up to 0.3 mag in r between years; we did not look into the reason, and the median is not affected by it.

## How well it works
`other_measurements.csv` holds two more results. One program (weighted aperture, the same images) was written by an AI agent that was asked to measure the star but was not given our numbers. The other (profile fit of one star at a time) also used images that are not in our set.

| | r 2025 | r 2026 | g 2025 | g 2026 |
|---|---|---|---|---|
| All stars fitted together | 0.87 | 0.84 | 1.14 | 1.05 |
| Weighted aperture | 0.86 | 0.84 | 1.02 | 0.97 |
| One star at a time | 0.85 | 0.83 | 1.07 | 1.08 |

The page gives the first row, with 0.02 mag as the error in r and "about 1.1" in g.

## Before the fade
The star was not perfectly steady. Gaia has it 0.04 mag brighter from August 2017 to October 2018 than from 2014 to spring 2017, and ZTF in 2018 has it 0.08 mag brighter in g and r than Pan-STARRS in 2010-13. Counted from 2010-13 the loss is therefore about 0.08 mag smaller.

## The wave
A sine is searched for on top of a cubic trend for every filter and year. Besides the shuffled versions and the field stars, 300 simulated stars that flicker irregularly (`wave.py`) do not reach the wave of the star in 2018-20 or in 2021-23 either. ZTF looks at the star at similar hours every night, so 17.5 days and 0.944 days fit about equally well. In 2024-26 we do not see the wave. The two periods found, 17.61 days (2018-20) and 17.45 days (2021-23), are 0.16 days apart; the peaks are about 0.3 days wide, so this is not a measured change.

## Infrared
The unWISE coadds are cumulative, so single periods come from differences. The 2020-24 value uses 146 exposures. The error is the scatter of the 66 field stars. 2021-24 ends in March 2024.

## Expected from dust
Cardelli, Clayton & Mathis (1989) at 0.485, 0.645 and 3.35 micron, for R_V 3.1 and 5.5.

## Earlier listings
Chen et al. (2020, ApJS 249, 18, table of suspected variables; first ZTF data) list ZTFJ173939.58+100630.5 with amplitudes of 0.29 mag in g and 0.23 in r and formal periods of 0.999 and 0.998 days. Arévalo et al. (2026, A&A 705, A247) classify ZTF light curves by machine; their most likely class for this star is a distant active galaxy, with probability 0.50, and they leave it out of their clean list. ZTF alerts: ZTF19abkognl.
