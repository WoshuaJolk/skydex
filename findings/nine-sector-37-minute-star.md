---
id: nine-sector-37-minute-star
name: A pulsator candidate with a 37.11-minute cycle in nine TESS sectors
short_description: Gaia and TESS recover the same cycle. A neighbor 1.78 arcseconds away shows much less variation
  at that period.
claim: The 37.110935-minute signal of Gaia DR4 5530231814829019008 recurs as the strongest central-pixel peak
  in nine separate TESS sectors.
claim_type: candidate
kind: Short-period pulsator candidate
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 128.102312
  dec_deg: -37.194116
identifiers:
- Gaia DR4 5530231814829019008
- TIC 821225464
summary_rows:
- label: Gaia period
  value: 37.110935 min
  dim: 83 G measurements
- label: TESS sectors
  value: 9 of 9
  dim: 78,274 central-pixel measurements
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/nine-sector-37-minute-star/figure.webp
  figure_caption: Relative light at the Gaia period, brighter upward. Each orange dot at right is the strongest
    peak from one TESS sector.
reproduce:
  command: python3 findings/code/nine-sector-37-minute-star/verify.py
  files:
  - path: findings/code/nine-sector-37-minute-star/5530231814829019008.csv
    label: Relative photometry and controls for Gaia 5530231814829019008
  - path: findings/code/nine-sector-37-minute-star/extract.py
    label: Optional extraction from original TESSCut images
  - path: findings/code/nine-sector-37-minute-star/tess1.csv
    label: TESS sectors 34, 35, 61
  - path: findings/code/nine-sector-37-minute-star/tess2.csv
    label: TESS sectors 62, 88
  - path: findings/code/nine-sector-37-minute-star/tess3.csv
    label: TESS sectors 89
  - path: findings/code/nine-sector-37-minute-star/tess4.csv
    label: TESS sectors 109
  - path: findings/code/nine-sector-37-minute-star/tess5.csv
    label: TESS sectors 110, 111
  - path: findings/code/nine-sector-37-minute-star/verify.py
    label: Offline period searches, tests and figure
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and TESS
  release: Gaia DR4 and TESS full-frame images via MAST TESSCut
  usage_rules: Derived relative photometry with survey attribution.
known_check:
  date: '2026-12-29'
  sources:
  - SkyDex repository text and PR search
  - Gaia DR4 classifier features and short timescale table
  - VSX, ASAS-SN and Chen et al. 2020 via VizieR
  - OGLE BLAP list and ALeRCE alerts
  result: The Gaia classifier frequency corresponds to 1311.86 min. No matching 37.11 min report found in the
    records searched. SIMBAD and some repository attachments were unavailable.
reported_to: not yet
---
## Plain-language summary

The star brightens and fades in just over 37 minutes. A second star almost as bright lies well inside a single TESS pixel. Gaia measures them separately, while TESS lets us test whether the same rhythm returns year after year. The short period and the size of the change make this a candidate for rapid stellar pulsation.

## Results

Gaia DR4 5530231814829019008 (TIC 821225464) has a strongest period of **37.110935 minutes** in 83 Gaia G measurements. A sinusoid fitted at that period spans about 0.183 mag from minimum to maximum.

| TESS sector | Strongest period (min) | Measurements |
|---|---:|---:|
| 34 | 37.105978 | 3,473 |
| 35 | 37.123879 | 2,762 |
| 61 | 37.111270 | 10,482 |
| 62 | 37.124659 | 10,806 |
| 88 | 37.108250 | 11,625 |
| 89 | 37.102929 | 11,998 |
| 109 | 37.112759 | 11,171 |
| 110 | 37.114024 | 9,107 |
| 111 | 37.104246 | 6,850 |

Each sector's strongest peak lies within half a frequency resolution element of the Gaia frequency. The combined central-pixel light curve agrees in phase with Gaia to about 0.01 cycle.

## Which star varies?

The Gaia periodogram power at the short period is 0.922 for the target and 0.053 for Gaia DR4 5530231776170423040, 1.78 arcseconds away. This favors the target. TESS alone cannot separate the pair.

Do alternating cycles differ? A weak component at twice the period differs in phase by 0.19 cycle between surveys. Applying the Gaia half-frequency template to TESS gives a one-sided daily sign-test probability of 0.11. We retain 37.11 minutes as the photometric period.

## How to check

We searched Gaia from 0.05 to 100 cycles per day and each TESS sector from 3 to the lower of 100 cycles per day and 0.49 divided by the cadence in days. The supplied script uses the nearest pixel to the Gaia position, selected before the search. Comparisons across apertures are sensitive to crowding.

[Gaia DR4](https://gea.esac.esa.int/archive/) lists a different classifier period of 1311.86 minutes. The [MAST TESSCut](https://mast.stsci.edu/tesscut/) light curves provide independent evidence for the short signal. Resolved color measurements could distinguish pulsation from binary variability.
