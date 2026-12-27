---
id: two-periodic-white-dwarfs
name: Two variable white dwarf candidates
short_description: 15.62 and 92.53 min cycles in white dwarf candidates
claim: Could a magnetic spot rotating into view explain the 15.62-minute cycle of white dwarf candidate Gaia
  DR4 5289797720233463168? In 17 of 19 TESS sectors the brightness variation has a positive component at the
  phase predicted by Gaia, giving a specific timescale to test for repeating magnetic changes.
claim_type: candidate sample
kind: periodic white dwarf candidates
uat:
- Periodic variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 2
coords:
  ra_deg: 120.15304612
  dec_deg: -62.16156197
identifiers:
- Gaia DR4 5289797720233463168
- Gaia DR4 941019809772577792
summary_rows:
- label: Gaia 5289797720233463168
  value: 15.61779 min
  dim: 95 Gaia measurements
- label: TESS phase test
  value: 17 of 19 sectors
  dim: Positive component at the Gaia phase
- label: Gaia 941019809772577792
  value: 92.53234 min
  dim: 49 Gaia visits and 200 ZTF measurements
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/two-periodic-white-dwarfs/figure.webp
  figure_caption: Gaia folds for both stars, the first star’s Gaia mean spectrum and the second star’s ZTF
    data folded at the Gaia period.
reproduce:
  command: python3 findings/code/two-periodic-white-dwarfs/check.py
  files:
  - path: findings/code/two-periodic-white-dwarfs/a_Gaia.csv
    label: A / Gaia G photometry
  - path: findings/code/two-periodic-white-dwarfs/a_xp.csv
    label: A / Calibrated Gaia mean spectrum
  - path: findings/code/two-periodic-white-dwarfs/b_Gaia.csv
    label: B / Gaia G photometry
  - path: findings/code/two-periodic-white-dwarfs/b_r.csv
    label: B / ZTF r photometry
  - path: findings/code/two-periodic-white-dwarfs/b_ztfg.csv
    label: B / ZTF g photometry
  - path: findings/code/two-periodic-white-dwarfs/catalog.csv
    label: Sample positions, identifiers and trial frequencies
  - path: findings/code/two-periodic-white-dwarfs/check.py
    label: Recompute the timing checks
  - path: findings/code/two-periodic-white-dwarfs/plot.py
    label: Regenerate the figure
  - path: findings/code/two-periodic-white-dwarfs/README.md
    label: Data selection, units and statistical limits
  - path: findings/code/two-periodic-white-dwarfs/sectors.csv
    label: TESS sector projections for source A
  data_inputs: Attached tables. Python 3, NumPy, SciPy and Astropy. Plotting uses Matplotlib and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, ZTF and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4, ZTF and TESS sector summaries
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex public index and selected finding texts
  - Existing project catalogue and literature crossmatches
  result: White dwarf candidates are already catalogued. We report their measured cycles and compare the surveys.
    No priority claim is made.
reported_to: not yet
---
## Plain-language summary
The faster candidate varies every 15.62 minutes. If a surface spot causes the variation, it could reveal how fast the white dwarf spins. For the slower candidate, combining green and red measurements recovers Gaia’s 92.53-minute cycle even though each colour separately favours a different period.

## Introduction
We selected two sources with white dwarf identifications in the [Gaia white dwarf catalogue](https://doi.org/10.1093/mnras/stab2672). Their different periods allow two tests of the Gaia timing with other telescopes.

## Methods
We fitted weighted sinusoids to 95 and 49 Gaia visits, searching 24 to 720 and 8 to 24 cycles per day respectively. For the first target we counted TESS sectors with a positive component at the predicted Gaia phase. For the second we searched ZTF green and red data separately and together, allowing one offset per object ID and a common sinusoid in the joint fit.

## Results
Gaia DR4 5289797720233463168 varies every 15.61779 minutes with a fitted peak-to-peak amplitude of 0.123 mag. The TESS projection is positive in 17 of 19 sectors. This is a test at the Gaia frequency.

Gaia DR4 941019809772577792 gives 92.53234 minutes. A joint search of 96 green and 104 red measurements gives 92.53234 minutes to the same precision. Separate searches favour 98.87 and 73.50 minutes, respectively.

## Discussion
For the faster target, measuring whether circular polarisation repeats with the light curve would test the [magnetic rotation interpretation](https://doi.org/10.1088/0004-637X/773/1/47). Crowding in TESS pixels limits the association, and pulsation or orbital modulation remain possible. For the slower target, continuous photometry over several cycles could distinguish the 92.53-minute signal from the competing peaks.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [TESS via MAST](https://archive.stsci.edu/missions-and-data/tess).
