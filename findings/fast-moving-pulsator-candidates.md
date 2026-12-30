---
id: fast-moving-pulsator-candidates
name: A 51.505-minute SX Phoenicis candidate compared with V148 in M22
short_description: The candidate varies more in green than in red, much like the known pulsator V148.
claim: Gaia and both ZTF bands independently recover a 51.505-minute cycle in Gaia DR4 2024236335945645440. The green amplitude exceeds the red by 56 ± 14 millimagnitudes.
claim_type: candidate
kind: SX Phoenicis candidate
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 289.880791
  dec_deg: 26.164678
identifiers:
- Gaia DR4 2024236335945645440
- Gaia DR4 4076838620142445440
- TIC 89373992
- TIC 723778
- OGLE-BLG-DSCT-15910
summary_rows:
- label: Gaia 2024236335945645440
  value: 51.504971 min
  dim: 152 mmag in g and 96 in r
- label: V148 in M22 (comparison)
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
  found_by: Xinghang Yu (@bestdo77) for the 51.505-minute candidate. OGLE and Yepez et al. for V148.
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
  - Yepez et al. (2026), Tables 1, 2 and 6
  result: The second star is the known cluster member V148. I found no prior 51.505-minute period for the first star in the records checked. SIMBAD was unavailable.
reported_to: not yet
---
## Plain-language summary
The 51.505-minute star changes brightness about 1.6 times as much in green light as in red. A known SX Phoenicis star in the globular cluster M22 shows a similar colour difference. Can spectra distinguish the candidate from a Delta Scuti star?

## Results
The three period columns give independent strongest peaks in minutes. The last column gives the fitted peak-to-peak amplitudes in millimagnitudes.

| Gaia DR4 source ID | Gaia G | ZTF g | ZTF r | g / r amplitudes |
|---|---:|---:|---:|---:|
| 2024236335945645440 | 51.504971 | 51.504953 | 51.504942 | 152 ± 12 / 96 ± 8 |
| 4076838620142445440 | 52.376414 | 52.376406 | 52.376418 | 137 ± 5 / 95 ± 3 |

The green excess is 56 ± 14 millimagnitudes for the candidate and 42 ± 6 for V148. Each fit uses all observations in its band. The errors account for measurements on the same day. The two filters share only four observing days for the candidate and 91 for V148. On those 91 days alone, V148 spans 133 ± 7 millimagnitudes in g and 92 ± 8 in r. Pan-STARRS photometry supports both cycles at the Gaia periods.

**A known comparison star.** [Yepez et al. (2026), Tables 1, 2 and 6](https://arxiv.org/abs/2609.11850) identify Gaia 4076838620142445440 as V148 (OGLE-BLG-DSCT-15910), a fundamental-mode SX Phoenicis star in M22. Their 0.036372 days is 52.37568 minutes, within 0.05 seconds of the Gaia fit. Its motion includes the bulk motion of the cluster.

**How fast is the candidate moving?** At the Gaia DR4 photometric distance of 4.50 kpc, its proper motion of 15.77 milliarcseconds per year implies a transverse speed of 336 km/s relative to the Sun. At 2 kpc that would fall to 150 km/s. The parallax of 0.177 ± 0.045 mas leaves considerable uncertainty.

## Methods
I selected these two stars from a twelve-object review. Separate Lomb–Scargle searches covered 0.05–100 cycles per day. At the Gaia periods I fitted a sinusoid in each ZTF band with separate offsets for each light curve. The errors group measurements by day. The Gaia spurious_signal rows in sources.csv refer to catalogue frequencies equivalent to 6576.6 and 92.97 minutes. The scan statistic of 7.38 for the first object does not measure the significance of an artefact at 51.505 minutes. The parent search has no calibrated false-positive rate.

## Discussion
The short period, colour dependence and possible high speed motivate the [SX Phoenicis interpretation](https://academic.oup.com/mnras/article/426/3/2413/989143). A spectrum could test the metal abundance and measure radial velocity.

The finder is centred on the candidate (289.880791°, +26.164678°). V148 is at 279.296244°, −23.894036°.

## Data and previous work
Gaia DR4 classifier features give periods of 6576.6 and 92.97 minutes respectively. The shorter cycles recur in [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html). Supplementary photometry comes from [Pan-STARRS](https://catalogs.mast.stsci.edu/panstarrs/).

## Corrections

2026-12-29. I withdraw the novelty claim for Gaia 4076838620142445440. V148 is retained as a comparison only. Added the prior identification, shared-day comparison and catalogue-frequency context.
