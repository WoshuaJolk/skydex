---
id: two-multifrequency-fields
name: 2 multimode pulsator candidates with periods of 20.87–61.08 min
short_description: TESS recovers two cycles 1.67 minutes apart. A third cycle improves predictions in the DREAMS field.
claim: TESS recovers the 20.87 and 22.54 minute signals of Gaia DR4 1302427052735398784 in two seasons. Three periods improve predictions near DREAMS 56071821.
claim_type: candidate sample
kind: multifrequency variable candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 2
coords:
  ra_deg: 245.78134301
  dec_deg: 24.50748497
identifiers:
- Gaia DR4 1302427052735398784
- Gaia DR4 4056114166076610816
- DREAMS 56071821
- TIC 310631509
summary_rows:
- label: Gaia 1302427052735398784
  value: 20.87 and 22.54 min
  dim: Both recur in TESS in 2022 and 2024
- label: DREAMS 56071821
  value: 50.68, 61.08 and 57.93 min
  dim: One choice of the 61-minute alias
- label: Omitted nights
  value: 9 of 11 in z, 9 of 10 in r
  dim: Lower prediction error with a third term
viewer: figure
images:
  fov_arcsec: 45
  survey: Gaia, ZTF, DREAMS and TESS
  figure: findings/assets/two-multifrequency-fields/figure.webp
  figure_caption: Left, primary cycle. Right, additional cycle with other fitted terms removed. Top, Gaia G.
    Bottom, DREAMS z.
reproduce:
  command: python3 findings/code/two-multifrequency-fields/check.py
  files:
  - path: findings/code/two-multifrequency-fields/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/two-multifrequency-fields/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/two-multifrequency-fields/a_Gaia.csv
    label: A / Gaia G photometry
  - path: findings/code/two-multifrequency-fields/a_r.csv
    label: A / ZTF r photometry
  - path: findings/code/two-multifrequency-fields/a_ztfg.csv
    label: A / ZTF g photometry
  - path: findings/code/two-multifrequency-fields/b_r.csv
    label: B / DREAMS r photometry
  - path: findings/code/two-multifrequency-fields/b_xp.csv
    label: B / Calibrated Gaia mean spectrum
  - path: findings/code/two-multifrequency-fields/b_z.csv
    label: B / DREAMS z photometry
  - path: findings/code/two-multifrequency-fields/catalog.csv
    label: Sample positions, identifiers and trial frequencies
  - path: findings/code/two-multifrequency-fields/check.py
    label: Recompute the period and prediction tests
  - path: findings/code/two-multifrequency-fields/plot.py
    label: Regenerate the figure
  - path: findings/code/two-multifrequency-fields/README.md
    label: Data selection, units and statistical limits
  - path: findings/code/two-multifrequency-fields/verify1302.py
    label: Repeat the TESS period searches
  - path: findings/code/two-multifrequency-fields/tess_early.csv
    label: TIC 310631509 light curves from sectors 25, 51 and 52
  - path: findings/code/two-multifrequency-fields/tess_late.csv
    label: TIC 310631509 light curves from sectors 78 and 79
  - path: findings/code/two-multifrequency-fields/sector_tests.csv
    label: Per-sector aperture and pixel diagnostics
  data_inputs: Attached tables. Python 3, NumPy, SciPy and Astropy. Plotting uses Matplotlib and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, ZTF, DREAMS, NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF, DREAMS and TESS
  release: Gaia DR4, ZTF, DREAMS DR1, and TESS full-frame images
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex public index and selected finding texts
  - Existing project catalogue and literature crossmatches
  result: The two fields have prior survey detections. We quantify the predictive gain from additional periods.
    No priority claim is made.
reported_to: not yet
---
## Plain-language summary
TESS saw Gaia DR4 1302427052735398784 (TIC 310631509) vary every 20.87 and 22.54 minutes. We recovered both cycles in 2022 and again in 2024. In the crowded DREAMS field, a third cycle improves predictions on nine nights in each colour.

## Two cycles in two TESS seasons

The shorter cycle is close to 69 cycles per day. Ground-based observations can favour frequencies close to a whole number of cycles per day. We checked both signals in data from space. We searched each TESS season separately, removed its strongest signal and searched again.

| TESS sectors | Strongest peak (min) | Next peak (min) |
|---|---:|---:|
| 51 and 52 (2022) | 22.53907 | 20.87005 |
| 78 and 79 (2024) | 22.53933 | 20.86908 |

Sector 25 sampled only every 30 minutes. Sector 51 alone has a competing peak. In sector 79 both signals peak within one pixel of the target.

## Candidate periods
Neither [Gaia search](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) matches within 0.1%. Scan flags possible sensitivity to viewing angle.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 1302427052735398784|20.869550397|1252.1730238192|Two-frequency pulsator candidate|Second peak in both TESS seasons after removing the longer period.|different|below|
|Gaia DR4 1302427052735398784|22.539216123|1352.35296738|Additional cycle|Strongest TESS peak in both seasonal searches.|different|below|
|Gaia DR4 4056114166076610816|50.6810039942|3040.8602396525|Possible three-frequency pulsator|DREAMS 56071821 shows all three signals. The 61 min period has rival solutions and a neighbour lies 0.72 arcsec away.|different|alert|
|Gaia DR4 4056114166076610816|61.0848097171|3665.08858303|Additional cycle|One of several nearby peaks.|different|alert|
|Gaia DR4 4056114166076610816|57.9308567948|3475.85140769|Additional cycle|Tested alongside the main cycle.|different|alert|

## Methods
We fixed periods from all observations, then left out each year or night in turn to test predictions.

## Results
Adding 22.54 minutes reduced prediction error by 15.5% in Gaia G, 14.5% in ZTF g and 5.4% in r. TESS helps check the near-integer daily frequency of the other pulse.

For DREAMS the third term reduced the error by 35.6% in z and 20.8% in r. It helped on 9 of 11 nights in z and 9 of 10 in r.

The Gaia match for DREAMS 56071821 has a strong scan-angle warning (sig24 = 14.84) and a G correlation of −0.787 with the image model. These flags concern Gaia. They cannot establish the origin of the ground-based DREAMS signals.

## Discussion
The repeated peaks support two signals in the TESS aperture. The pixels span 21 arcseconds, so a nearby unresolved source could still contribute. [SDSS previously selected the Gaia target](https://sdss.org/dr20/mwm/programs/cb).

For DREAMS 56071821 the comparison depends on the selected frequencies. An earlier test that estimated frequencies from only the first six nights gave worse later z predictions with the third term. Competing aliases around 61 minutes and a neighbour 0.72 arcseconds away leave the number of independent modes uncertain. Spatially resolved photometry could establish which star carries each period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).

## Measurements and credit
We used [NASA TESS full-frame images via TESSCut](https://mast.stsci.edu/tesscut/) for TIC 310631509.

[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/two-multifrequency-fields/periods.json). The digits reproduce the folds. Report history [#4179](https://github.com/macrogrants/skydex/pull/4179).

Scan thresholds and the period tests are in the attached README.

## Corrections

2026-12-27. Flagged the scan-angle risk for the Gaia counterpart and the near-integer frequency in the other field.

2026-12-30. Added the TESS measurements. Later that day we narrowed this entry to the observed periods and their recovery across surveys. We removed exploratory interpretations and their supporting files. The five listed periods are unchanged.
