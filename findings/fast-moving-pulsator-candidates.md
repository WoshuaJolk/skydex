---
id: fast-moving-pulsator-candidates
name: 2 candidate SX Phoenicis stars with 51.50–52.38 min cycles
short_description: Both stars move rapidly across our line of sight and brighten more strongly in green than
  in red.
claim: Gaia and ZTF independently recover 51.505 and 52.376 minute cycles. Their colour-dependent amplitudes
  and estimated transverse speeds make these two stars SX Phoenicis candidates.
claim_type: candidate sample
kind: Candidate high-velocity short-period pulsators
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
batch_count: 2
coords:
  ra_deg: 289.880791
  dec_deg: 26.164678
identifiers:
- Gaia DR4 2024236335945645440
- Gaia DR4 4076838620142445440
- TIC 89373992
- TIC 723778
summary_rows:
- label: Gaia 2024236335945645440
  value: 51.504971 min
  dim: 152 mmag in g and 96 in r
- label: Gaia 4076838620142445440
  value: 52.376414 min
  dim: 137 mmag in g and 95 in r
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/fast-moving-pulsator-candidates/figure.webp
  figure_caption: ZTF g and r points binned at the Gaia periods, with separate sinusoidal fits. Positive values
    mean brighter light. A small horizontal offset separates the markers.
reproduce:
  command: python3 findings/code/fast-moving-pulsator-candidates/verify.py
  files:
  - path: findings/code/fast-moving-pulsator-candidates/verify.py
    label: Period searches, fits and figure
  - path: findings/code/fast-moving-pulsator-candidates/sources.csv
    label: Source coordinates, periods and Gaia diagnostics
  - path: findings/code/fast-moving-pulsator-candidates/2024236335945645440.csv
    label: Relative photometry for Gaia 2024236335945645440
  - path: findings/code/fast-moving-pulsator-candidates/4076838620142445440.csv
    label: Relative photometry for Gaia 4076838620142445440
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
These two stars brighten and fade in less than an hour. Both vary more in green light than in red. Their motion across the sky suggests they may belong to an older population of pulsating stars that can be hard to distinguish from ordinary Delta Scuti stars.

## Results
The three period columns give independent strongest peaks in minutes. The last column gives the fitted peak-to-peak amplitudes in millimagnitudes.

| Gaia DR4 source ID | Gaia G | ZTF g | ZTF r | g / r amplitudes |
|---|---:|---:|---:|---:|
| 2024236335945645440 | 51.504971 | 51.504953 | 51.504942 | 152 ± 12 / 96 ± 8 |
| 4076838620142445440 | 52.376414 | 52.376406 | 52.376418 | 137 ± 5 / 95 ± 3 |

The excess in green is 56 ± 14 and 42 ± 6 millimagnitudes, accounting for observations on shared days. Pan-STARRS photometry also supports both cycles at the Gaia periods.

**How fast do the stars move?** Combining proper motions of 15.77 and 11.02 milliarcseconds per year with Gaia DR4 GSP-Phot distances of 4.50 and 4.63 kpc gives heliocentric transverse speeds of about 336 and 242 km/s. Using DR3 parameters instead gives 337 and 175 km/s. The second estimate is especially sensitive to distance. DR3 and DR4 share observations.

## Methods
I selected these two stars from a twelve-object review. Separate Lomb–Scargle searches covered 0.05–100 cycles per day. At the Gaia periods I fitted a sinusoid in each ZTF band with separate offsets for each light curve. The errors group measurements by day. Matching periods in two ground-based filters help address the elevated Gaia scan-angle statistic for the first star. The parent search has no calibrated false-positive rate.

## Discussion
The combination of short periods and large transverse speeds motivates an [SX Phoenicis interpretation](https://academic.oup.com/mnras/article/426/3/2413/989143). Gaia photometric models suggest subsolar metallicities. Spectroscopic abundances and radial velocities could distinguish these candidates from Delta Scuti stars and test their Galactic motions.

## Data and previous work
Gaia DR4 classifier features give periods of 6576.6 and 92.97 minutes respectively. The shorter cycles recur in [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html). Supplementary photometry comes from [Pan-STARRS](https://catalogs.mast.stsci.edu/panstarrs/).
