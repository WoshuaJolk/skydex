---
id: close-period-pulsators
name: 2 candidate pulsators with closely spaced 53–59 minute cycles
short_description: A second rhythm recurs in two colors for both stars. In one, Gaia also sees the pair only
  19.5 seconds apart.
claim: After removal of the main waves, ZTF g and r independently recover secondary periods of 58.276 and 55.376
  minutes. Gaia also recovers the first.
claim_type: candidate sample
kind: Candidate multiperiodic pulsators
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
batch_count: 2
coords:
  ra_deg: 287.512781
  dec_deg: -11.149618
identifiers:
- Gaia DR4 4199204403066120704
- Gaia DR4 1830094365239852928
- TIC 123425821
- TIC 352881572
summary_rows:
- label: Gaia 4199204403066120704
  value: 58.601 and 58.276 min
  dim: Both signals in Gaia and ZTF
- label: Gaia 1830094365239852928
  value: 53.746 and 55.376 min
  dim: Both signals in ZTF g and r
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/close-period-pulsators/figure.webp
  figure_caption: Residual light after removing the main cycle. Each row folds all three bands at the ZTF red
    secondary period. Brighter is up.
reproduce:
  command: python3 findings/code/close-period-pulsators/verify.py
  files:
  - path: findings/code/close-period-pulsators/1830094365239852928.csv
    label: Relative photometry and controls for Gaia 1830094365239852928
  - path: findings/code/close-period-pulsators/4199204403066120704.csv
    label: Relative photometry and controls for Gaia 4199204403066120704
  - path: findings/code/close-period-pulsators/sources.csv
    label: Coordinates, periods and comparison stars
  - path: findings/code/close-period-pulsators/verify.py
    label: Offline period searches, tests and figure
credit:
  observed_by: ESA Gaia / DPAC and Zwicky Transient Facility
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF DR24 via SNAD
  usage_rules: Derived relative photometry with survey attribution.
known_check:
  date: '2026-12-29'
  sources:
  - SkyDex repository text and PR search
  - Gaia DR4 classifier features and short timescale table
  - VSX, ASAS-SN and Chen et al. 2020 via VizieR
  - OGLE BLAP list and ALeRCE alerts
  result: Gaia already lists the 58.60 min frequency. An ALeRCE alert lies nearby. No report of these two specific
    frequency pairs found in the material searched. SIMBAD and some repository attachments were unavailable.
reported_to: not yet
---
## Plain-language summary

Both stars brighten roughly once an hour. Subtract that rhythm and a weaker one remains. For the first star, the two signals are so close that they would move into and out of step every 7.3 days. The question is whether we see two pulsations or one pulsation that changes over time.

## Results

Periods in minutes from separate searches of each light curve follow. The last three columns give the strongest residual periods after removing the main frequency and its second and third harmonics.

| Gaia DR4 source ID | Main G | Main g | Main r | Residual G | Residual g | Residual r |
|---|---:|---:|---:|---:|---:|---:|
| 4199204403066120704 | 58.601368 | 58.601481 | 58.601493 | 58.276157 | 58.276175 | 58.276206 |
| 1830094365239852928 | 53.745774 | 53.745734 | 53.745741 | 25.118548 | 55.376490 | 55.376502 |

**Gaia 4199204403066120704.** Simple sinusoidal changes in amplitude would put similar peaks on opposite sides of the main frequency. In ZTF red light the second wave spans 15.8 millimagnitudes from faintest to brightest, against 1.3 at the mirror frequency. Gaia and ZTF green show the same imbalance. The bright neighbor 3.8 arcseconds away shows no comparable secondary signal in any of the three bands.

**Gaia 1830094365239852928.** The second wave spans 20.0 millimagnitudes in green and 15.1 in red. Both halves of each ZTF series support it. Gaia recovers the main wave but does not independently recover the secondary one.

## Checks and previous work

We examined 85 Gaia variables. We searched 0.05–100 cycles per day for the primary and 3–100 for residual peaks. At the red secondary frequency, the green signal in each star survived 10,000 daily sign flips with no null trial as strong. These are local checks following selection. The sample-wide false-positive rate is unknown. Two frequencies alone do not establish two independent modes.

Gaia DR4 classifier features already give 58.601395 minutes for the first star. The nearby [ALeRCE alert ZTF18abrhggy](https://alerce.online/object/ZTF18abrhggy) has a different automated period of about 73.60 minutes. Our contribution is the paired frequencies and their color and neighbor checks. Data come from [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) via [SNAD](https://db.ztf.snad.space/).
