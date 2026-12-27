---
id: two-multifrequency-fields
name: 2 multimode pulsator candidates with periods of 20.87–61.08 min
short_description: One star shows two close cycles in Gaia and ZTF. Three cycles help explain the changing light near DREAMS 56071821.
claim: A second cycle improves predictions in Gaia and both ZTF colours for Gaia DR4 1302427052735398784. Near DREAMS 56071821 a third cycle improves predictions on nine nights in each colour.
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
summary_rows:
- label: Gaia 1302427052735398784
  value: 20.87 and 22.54 min
  dim: Two-frequency trial in Gaia G and ZTF g and r
- label: DREAMS 56071821
  value: 50.68, 61.08 and 57.93 min
  dim: One choice of the 61-minute alias
- label: Omitted nights
  value: 9 of 11 in z, 9 of 10 in r
  dim: Lower prediction error with a third term
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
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
  data_inputs: Attached tables. Python 3, NumPy, SciPy and Astropy. Plotting uses Matplotlib and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, ZTF and DREAMS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and DREAMS
  release: Gaia DR4, ZTF and DREAMS DR1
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
Gaia DR4 1302427052735398784 varies on two timescales just 1.67 minutes apart. In the crowded DREAMS field, a third cycle improves predictions on nine nights in each colour. Pinpointing where each variation comes from would tell us whether the three frequencies can be modelled together to study one star’s interior.

## Introduction
An extra peak can come from pulsation, uneven sampling or light from another star. We compared two selected fields with different observing cadences.

## Candidate periods
Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 1302427052735398784|20.869550397|1252.1730238192|Two-frequency pulsator candidate|The second cycle improves predictions in Gaia and both ZTF colours.|different|below|
|Gaia DR4 1302427052735398784|22.539216123|1352.35296738|Additional cycle|Tested alongside the main cycle.|different|below|
|Gaia DR4 4056114166076610816|50.6810039942|3040.8602396525|Possible three-frequency pulsator|DREAMS 56071821 shows all three signals. The 61 min period has rival solutions and a neighbour lies 0.72 arcsec away.|different|alert|
|Gaia DR4 4056114166076610816|61.0848097171|3665.08858303|Additional cycle|One of several nearby peaks.|different|alert|
|Gaia DR4 4056114166076610816|57.9308567948|3475.85140769|Additional cycle|Tested alongside the main cycle.|different|alert|

## Methods
For Gaia DR4 1302427052735398784 we added a 22.54-minute term to a 20.87-minute fit. For DREAMS 56071821 we added 57.93 minutes to a fit with 50.68 and 61.08 minutes. We fixed frequencies selected from the full series, removed a weighted offset from each year or night, and fitted the sine and cosine coefficients using the other groups.

## Results
For the Gaia source the second term reduced summed prediction error by 15.5% in G, 14.5% in ZTF g and 5.4% in ZTF r. Excluding one very uncertain Gaia visit changes the G result to 15.5% after rounding to one decimal place. The 20.87-minute term falls at 69.000049 cycles per day. Its proximity to an integer daily frequency motivates a check against sampling aliases.

For DREAMS the third term reduced the error by 35.6% in z and 20.8% in r. It helped on 9 of 11 nights in z and 9 of 10 in r.

The Gaia match for DREAMS 56071821 has a strong scan-angle warning (sig24 = 14.84) and a G correlation of −0.787 with the image model. These flags concern Gaia. They cannot establish the origin of the ground-based DREAMS signals.

## Discussion
The comparison depends on the selected frequencies. An earlier test that estimated frequencies from only the first six nights gave worse later z predictions with the third term. Competing aliases around 61 minutes and a neighbour 0.72 arcseconds away leave the number of independent modes uncertain. Spatially resolved photometry could establish which star carries each period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/two-multifrequency-fields/periods.json). The digits reproduce the folds. Report history [#4179](https://github.com/macrogrants/skydex/pull/4179).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Flagged the scan-angle risk for the Gaia counterpart and the near-integer frequency in the other field.
