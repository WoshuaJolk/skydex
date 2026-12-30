---
id: two-multifrequency-fields
name: 2 multimode pulsator candidates with periods of 20.87–61.08 min
short_description: TESS sees two cycles shift together. Extra far-UV light hints at a hot companion to TIC 310631509.
claim: TESS recovers both periods of Gaia DR4 1302427052735398784 in two seasons. Both peaks shifted later, and GALEX found excess far-UV light. A third cycle improves predictions near DREAMS 56071821.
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
- label: TESS timing shifts
  value: +225 and +236 s
  dim: 2024 versus 2022 at fixed periods
- label: GALEX far UV
  value: 18.97 and 18.82 AB mag
  dim: Brighter than the single-star fit
- label: DREAMS 56071821
  value: 50.68, 61.08 and 57.93 min
  dim: One choice of the 61-minute alias
- label: Omitted nights
  value: 9 of 11 in z, 9 of 10 in r
  dim: Lower prediction error with a third term
viewer: figure
images:
  fov_arcsec: 45
  survey: Gaia, ZTF, DREAMS, TESS and GALEX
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
  - path: findings/code/two-multifrequency-fields/a_xp.csv
    label: A / Calibrated Gaia mean spectrum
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
    label: Recompute the timing checks
  - path: findings/code/two-multifrequency-fields/plot.py
    label: Regenerate the figure
  - path: findings/code/two-multifrequency-fields/README.md
    label: Data selection, units and statistical limits
  - path: findings/code/two-multifrequency-fields/verify1302.py
    label: Repeat the TESS searches, timing tests and atmosphere fits
  - path: findings/code/two-multifrequency-fields/plot1302.py
    label: Recreate the TESS and ultraviolet comparison
  - path: findings/code/two-multifrequency-fields/tess_early.csv
    label: TIC 310631509 light curves from sectors 25, 51 and 52
  - path: findings/code/two-multifrequency-fields/tess_late.csv
    label: TIC 310631509 light curves from sectors 78 and 79
  - path: findings/code/two-multifrequency-fields/sector_tests.csv
    label: Per-sector aperture and pixel diagnostics
  - path: findings/code/two-multifrequency-fields/visits.csv
    label: GALEX single visits and source counts
  - path: findings/code/two-multifrequency-fields/photometry.csv
    label: Photometry and Gaia XP windows with adopted errors
  - path: findings/code/two-multifrequency-fields/primary_grid.csv
    label: Synthetic fluxes of the primary at the reference distance
  - path: findings/code/two-multifrequency-fields/companion_grid.csv
    label: Synthetic companion fluxes at the same distance
  - path: findings/code/two-multifrequency-fields/delays.csv
    label: Peak timing by survey, season and frequency
  - path: findings/code/two-multifrequency-fields/al.csv
    label: Gaia along-scan positions averaged by transit
  - path: findings/code/two-multifrequency-fields/trial_orbits.csv
    label: Illustrative fits under a common light travel time hypothesis
  data_inputs: Attached tables. Python 3, NumPy, SciPy and Astropy. Plotting uses Matplotlib and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, ZTF, DREAMS, NASA TESS and GALEX
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and DREAMS
  release: Gaia DR4, ZTF, DREAMS DR1, TESS full-frame images and GALEX GR6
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
TESS saw Gaia DR4 1302427052735398784 brighten every 20.87 and 22.54 minutes. From 2022 to 2024 both peaks shifted later by about four minutes relative to fixed periods. The star also gives off more far-ultraviolet light than our single-star model predicts. Could a hot, low-mass white dwarf companion explain both clues?

In the crowded DREAMS field, a third cycle improves predictions on nine nights in each colour.

## Introduction
We tested whether uneven sampling or nearby stars could explain extra peaks.

## Two cycles in TESS and a possible companion

In each season we removed the strongest signal and searched the remaining light curve.

| TESS sectors | Strongest peak (min) | Next peak (min) |
|---|---:|---:|
| 51 and 52 (2022) | 22.53907 | 20.87005 |
| 78 and 79 (2024) | 22.53933 | 20.86908 |

Sector 25 sampled only every 30 minutes. Sector 51 alone has a competing peak. In sector 79 both signals peak within one pixel of the target.

![TESS periods, shifts in peak timing and two GALEX measurements](https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/assets/two-multifrequency-fields/timing.webp)

At 20.87 and 22.54 minutes, the peaks shifted by +225 ± 31 and +236 ± 26 seconds, respectively, from 2022 to 2024. Independent ZTF measurements give shifts of 266 ± 37 and 241 ± 24 seconds, respectively.

GALEX measured far-ultraviolet magnitudes of 18.97 ± 0.12 in 2006 and 18.82 ± 0.17 in 2007. A single star fitted to the full data predicts 20.13 in one model grid. Adding a hot white dwarf gives 18.90. The advantage nearly disappears if we omit the far-ultraviolet band. [SDSS had already selected this target](https://sdss.org/dr20/mwm/programs/cb) using Gaia and GALEX.

## Candidate periods
Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 1302427052735398784|20.869550397|1252.1730238192|Two-frequency pulsator candidate|TESS recovers both cycles in two seasons. The peaks shift together.|different|below|
|Gaia DR4 1302427052735398784|22.539216123|1352.35296738|Additional cycle|Strongest TESS peak in both seasonal searches.|different|below|
|Gaia DR4 4056114166076610816|50.6810039942|3040.8602396525|Possible three-frequency pulsator|DREAMS 56071821 shows all three signals. The 61 min period has rival solutions and a neighbour lies 0.72 arcsec away.|different|alert|
|Gaia DR4 4056114166076610816|61.0848097171|3665.08858303|Additional cycle|One of several nearby peaks.|different|alert|
|Gaia DR4 4056114166076610816|57.9308567948|3475.85140769|Additional cycle|Tested alongside the main cycle.|different|alert|

## Methods
For Gaia DR4 1302427052735398784 we added a 22.54-minute term to a 20.87-minute fit. For DREAMS 56071821 we added 57.93 minutes to a fit with 50.68 and 61.08 minutes. We fixed frequencies selected from the full series, removed a weighted offset from each year or night, and fitted the sine and cosine coefficients using the other groups.

## Results
For the Gaia source the second term reduced summed prediction error by 15.5% in G, 14.5% in ZTF g and 5.4% in ZTF r. Omitting the noisiest Gaia visit leaves the rounded gain unchanged. The 20.87-minute term falls at 69.000049 cycles per day. Its proximity to an integer daily frequency led us to test both cycles with TESS.

For DREAMS the third term reduced the error by 35.6% in z and 20.8% in r. It helped on 9 of 11 nights in z and 9 of 10 in r.

The Gaia match for DREAMS 56071821 has a strong scan-angle warning (sig24 = 14.84) and a G correlation of −0.787 with the image model. These flags concern Gaia. They cannot establish the origin of the ground-based DREAMS signals.

## Discussion
If the star orbits a companion, the extra distance its light travels could shift both peaks together. Fitting the timing and 174 Gaia position measurements gives one possible orbit of about 6.6 years. It favours a lower mass than the roughly 0.7 solar masses in the ultraviolet example. A low-mass white dwarf is one possibility. Gaia alone does not resolve the orbit. Changes in pulsation could also shift the peaks, and we have yet to link the ultraviolet source to the timing shifts.

For DREAMS 56071821 the comparison depends on the selected frequencies. An earlier test that estimated frequencies from only the first six nights gave worse later z predictions with the third term. Competing aliases around 61 minutes and a neighbour 0.72 arcseconds away leave the number of independent modes uncertain. Spatially resolved photometry could establish which star carries each period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).

## Measurements and credit
For TIC 310631509 we used [TESSCut](https://mast.stsci.edu/tesscut/), [GALEX](https://galex.stsci.edu/GR6/?page=sqlform), Pan-STARRS, 2MASS, AllWISE, Gaia XP and the [Montréal white dwarf models](https://www.astro.umontreal.ca/~bergeron/CoolingModels/). The timing test follows the idea of [Murphy et al. (2014)](https://arxiv.org/abs/1404.5649).

[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/two-multifrequency-fields/periods.json). The digits reproduce the folds. Report history [#4179](https://github.com/macrogrants/skydex/pull/4179).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV gives catalogue periods in minutes. Blanks denote missing or unqueried values.

## Corrections

2026-12-27. Flagged the scan-angle risk for the Gaia counterpart and the near-integer frequency in the other field.

2026-12-30. Added the TESS, timing and far-ultraviolet tests for Gaia DR4 1302427052735398784. The listed folding periods and the DREAMS analysis are unchanged.
