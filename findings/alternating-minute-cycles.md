---
id: alternating-minute-cycles
name: 2 candidate double-wave variables with 31.92–48.26 min cycles
short_description: Odd and even cycles may differ in mean brightness. The clearest signal is in red light at 31.92 minutes.
claim: A weak component at half the main frequency suggests possible repeats every 96.51544 minutes for Gaia 3397343732709701248 and 63.84472 minutes for Gaia 179705314317792384. These values double the measured Gaia periods.
claim_type: candidate sample
kind: Short-period stars with possible alternating light curves
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
batch_count: 2
coords:
  ra_deg: 82.90515
  dec_deg: 17.536669
identifiers:
- Gaia DR4 3397343732709701248
- Gaia DR4 179705314317792384
- TIC 719315299
- TIC 662089339
summary_rows:
- label: Gaia 3397343732709701248
  value: 48.257720 min
  dim: Possible alternation in Gaia and ZTF
- label: Gaia 179705314317792384
  value: 31.922360 min
  dim: Strongest in ZTF red light
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/alternating-minute-cycles/figure.webp
  figure_caption: ZTF r at twice the main period. Right panels show the residuals and their fitted half-frequency
    component. Positive values mean brighter light.
reproduce:
  command: python3 findings/code/alternating-minute-cycles/verify.py
  files:
  - path: findings/code/alternating-minute-cycles/verify.py
    label: Period searches, fits and figure
  - path: findings/code/alternating-minute-cycles/sources.csv
    label: Source coordinates, periods and Gaia diagnostics
  - path: findings/code/alternating-minute-cycles/3397343732709701248.csv
    label: Relative photometry for Gaia 3397343732709701248
  - path: findings/code/alternating-minute-cycles/179705314317792384.csv
    label: Relative photometry for Gaia 179705314317792384
credit:
  observed_by: ESA Gaia / DPAC, Zwicky Transient Facility and Pan-STARRS1
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and Pan-STARRS1
  release: Gaia DR4, ZTF public light curves and PS1 DR2
  usage_rules: Derived relative photometry with survey attribution.
known_check:
  date: '2026-12-29'
  sources:
  - SkyDex index, repository text and PR search
  - Gaia DR4 classifier features
  - VizieR VSX, ASAS-SN and Chen et al. 2020 ZTF catalogues
  - OGLE BLAP list
  result: No matching report of these short periods found in the records checked. Gaia already flags variability.
    SIMBAD and some Gaia specialty lookups were incomplete. No priority claim.
reported_to: not yet
---
## Plain-language summary
The two stars brighten roughly every 48 and 32 minutes. Look at two successive cycles together and a small difference emerges. That difference could distinguish a star that pulsates unevenly from a rotating star or a binary that presents two different faces.

## Results
Independent searches of Gaia G and the green and red ZTF light curves give the following strongest periods in minutes. The final column gives twice the Gaia period, a proposed repeat time.

| Gaia DR4 source ID | Gaia G | ZTF g | ZTF r | Twice G |
|---|---:|---:|---:|---:|
| 3397343732709701248 | 48.257720 | 48.257708 | 48.257692 | 96.515440 |
| 179705314317792384 | 31.922360 | 31.922367 | 31.922349 | 63.844720 |

**Gaia 3397343732709701248.** A slow component with half the main frequency has a fitted semi-amplitude of 6.0, 8.9 and 6.6 millimagnitudes in G, g and r. Its shape and amplitude learned from Gaia reduce the weighted residual sum of squares by 1.36% across 1,058 ZTF points. The day-grouped test gives p = 0.00058, or 0.0104 across nine targets and two templates. A noisier 504-exposure comparison-star subtraction was inconclusive.

**Gaia 179705314317792384.** The extra component reaches 14.9 millimagnitudes in 1,838 red measurements. The two largest ZTF fields separately give 14.0 and 15.8 millimagnitudes. Subtracting a nearby star on 1,767 shared exposures still gives 16.8 millimagnitudes. Gaia alone and ZTF g alone do not establish alternation.

At half the main frequency the ZTF r day-block tests give local p values of 0.01182 for the 48.26-minute star and 0.00002 for the 31.92-minute star. The additional wave can shift the mean brightness of alternate cycles without changing the size of the main oscillation.

## Methods
I searched 0.05–100 cycles per day using Lomb–Scargle, then fitted a separate zero point per light curve and removed the main frequency and its next two harmonics. I tested the half-frequency against those terms, also allowing three times the half-frequency in the amplitude fit. Day-block sign flips keep paired colours together in the template test. These are exploratory tests within a selected sample. The parent search has no calibrated false-positive rate.

## Discussion
Both short periods also fit Pan-STARRS photometry. The doubled periods remain candidates. Resolved, fast photometry over multiple pairs of cycles could distinguish true alternation from blending. Radial velocities could test an orbital explanation.

## Data and previous work
The finder shows Gaia 3397343732709701248 (82.905150°, +17.536669°). Gaia 179705314317792384 lies at 67.291058°, +39.715757°. The catalogue frequencies in the Gaia spurious_signal rows correspond to 103.37 and 241.84 minutes, respectively. The scan statistics in sources.csv do not test the short periods directly. The ZTF alert [ZTF19aaemvkh](https://alerce.online/object/ZTF19aaemvkh) lies 0.1 arcsec from the first source. Its ALeRCE feature query returned no period. The contribution here is the shorter periods and the observed differences between alternating cycles. Data come from [ESA Gaia and DPAC](https://gea.esac.esa.int/archive/), [ZTF at IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) and [Pan-STARRS at MAST](https://catalogs.mast.stsci.edu/panstarrs/).

## Corrections

2026-12-29. Paired each possible doubled period with its source, clarified how it was calculated and added the red-band tests.
