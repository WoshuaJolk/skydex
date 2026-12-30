---
id: two-multifrequency-fields
name: 2 multimode pulsator candidates with periods of 20.87–61.08 min
short_description: Two pulses drift together over about 6.6 years. Could a hot white dwarf also explain the UV light?
claim: Both pulses of Gaia DR4 1302427052735398784 show a similar timing drift. A hot companion could also explain the excess far-UV light. A third cycle improves predictions near DREAMS 56071821.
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
- label: Timing cycles fitted separately
  value: 6.59 and 6.71 years
  dim: Gaia, ZTF and TESS together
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
  - path: findings/code/two-multifrequency-fields/companion.py
    label: Check both pulse timings, UV positions and illustrative models
  - path: findings/code/two-multifrequency-fields/plot_clocks.py
    label: Rebuild the shared timing curve figure
  - path: findings/code/two-multifrequency-fields/uv_offsets.csv
    label: GALEX offsets for the target and field stars
  - path: findings/code/two-multifrequency-fields/orbit_examples.csv
    label: Orbital and stellar parameters for four test cases
  - path: findings/code/two-multifrequency-fields/model_flux.csv
    label: Predicted primary and UV source fluxes for each case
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
TESS recovered two pulses in Gaia DR4 1302427052735398784 (TIC 310631509). Both peak early or late together. Could a hot, low-mass white dwarf explain the timing shifts and the extra ultraviolet light?

In the crowded DREAMS field, a third cycle improves predictions on nine nights in each colour.

## Two cycles in TESS and a possible companion

We searched each season separately, removed the strongest signal and searched again.

| TESS sectors | Strongest peak (min) | Next peak (min) |
|---|---:|---:|
| 51 and 52 (2022) | 22.53907 | 20.87005 |
| 78 and 79 (2024) | 22.53933 | 20.86908 |

Sector 25 sampled only every 30 minutes. Sector 51 alone has a competing peak. In sector 79 both signals peak within one pixel of the target.

![TESS periods, shifts in peak timing and two GALEX measurements](https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/assets/two-multifrequency-fields/timing.webp)

From 2022 to 2024 the peaks shifted later by 225 ± 31 and 236 ± 26 seconds at fixed periods. ZTF gives 266 ± 37 and 241 ± 24 seconds.

GALEX measured far-UV magnitudes of 18.97 in 2006 and 18.82 in 2007. Our single-star fit predicts 20.13. Without this band the hot companion barely improves the fit. [SDSS previously selected this source](https://sdss.org/dr20/mwm/programs/cb).

## Do both pulses trace the same orbit?

The two pulses give similar timing cycles when fitted separately across Gaia, ZTF and TESS. The 20.87-minute pulse gives 6.59 years and the 22.54-minute pulse gives 6.71 years.

![Two pulse timings compared with the same fitted orbit](https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/assets/two-multifrequency-fields/clocks.webp)

The line shows a joint fit to both pulses and 174 Gaia positions. In a separate test, using one pulse to predict the other cut the error score from 247 to 19. Reversing the test cut it from 351 to 24. Using ZTF alone did not improve predictions for the other surveys.

## Could the companion supply the ultraviolet light?

Corrected GALEX offsets of 0.17 and 0.11 arcseconds cannot resolve the predicted separation of about 0.001 arcseconds. Two trial models let a helium-core white dwarf supply about 80% of the far-UV light.

| Assumed distance | Primary mass (solar) | Companion mass (solar) | Temperature | Trial orbit |
|---|---:|---:|---:|---:|
| 2.35 kpc | 1.16 | 0.19 | 20,600 K | 6.57 years |
| 2.71 kpc | 1.60 | 0.24 | 24,600 K | 6.52 years |

A separate UV source fits equally well. The total scores change from 136.10 to 135.80 and from 135.85 to 135.70. We cannot yet link the UV source to the orbit.

## Candidate periods
Neither [Gaia search](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) matches within 0.1%. Scan flags possible sensitivity to viewing angle.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 1302427052735398784|20.869550397|1252.1730238192|Two-frequency pulsator candidate|TESS recovers both cycles in two seasons. The peaks shift together.|different|below|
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
As a star orbits, its light travels a varying distance to Earth. Both pulses could also drift for reasons within the star. Gaia alone leaves the orbit uncertain. A [simple mass transfer model](https://doi.org/10.1088/0004-637X/699/1/40) suggests days to weeks for such low masses. Our examples span years. Spectra could test whether the hot source moves opposite the pulsator.

For DREAMS 56071821 the comparison depends on the selected frequencies. An earlier test that estimated frequencies from only the first six nights gave worse later z predictions with the third term. Competing aliases around 61 minutes and a neighbour 0.72 arcseconds away leave the number of independent modes uncertain. Spatially resolved photometry could establish which star carries each period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).

## Measurements and credit
For TIC 310631509 we used [TESSCut](https://mast.stsci.edu/tesscut/), [GALEX](https://galex.stsci.edu/GR6/?page=sqlform), Pan-STARRS, 2MASS, AllWISE, Gaia XP and the [Montréal white dwarf models](https://www.astro.umontreal.ca/~bergeron/CoolingModels/). We combined [helium-core tracks from Althaus et al.](https://evolgroup.fcaglp.unlp.edu.ar/public/oldpage/TRACKS/tracks_heliumcore.html) with approximate hydrogen spectra scaled to each radius. The timing test follows the idea of [Murphy et al. (2014)](https://arxiv.org/abs/1404.5649).

[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/two-multifrequency-fields/periods.json). The digits reproduce the folds. Report history [#4179](https://github.com/macrogrants/skydex/pull/4179).

Scan thresholds and the timing tests are in the attached README.

## Corrections

2026-12-27. Flagged the scan-angle risk for the Gaia counterpart and the near-integer frequency in the other field.

2026-12-30. Added TESS and GALEX measurements.

2026-12-30. Compared the two pulse timings of TIC 310631509 and tested whether the same companion could supply the ultraviolet light.
