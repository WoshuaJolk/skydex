---
id: two-periodic-white-dwarfs
name: 7 Periodically Variable White Dwarf Candidates
short_description: Cycles from 149 seconds to 93 minutes could trace pulsations, spin or binary motion.
claim: We find periodic brightness variations in seven white dwarf candidates in Gaia DR4. The shortest cycle lasts
  148.52 seconds. Another candidate varies by 0.134 mag peak to peak every 36.21 minutes. Its fitted phase of maximum
  light differs by just 0.009 cycle between the two halves of the Gaia observations.
claim_type: candidate sample
kind: periodic white dwarf candidates
uat:
- Periodic variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 7
coords:
  ra_deg: 120.15304612
  dec_deg: -62.16156197
identifiers:
- Gaia DR4 4657141581548166912
- Gaia DR4 6264769727512483200
- Gaia DR4 5538789588702951936
- Gaia DR4 1738153542203255936
- Gaia DR4 5289797720233463168
- Gaia DR4 5580763956190149632
- Gaia DR4 941019809772577792
summary_rows:
- label: Shortest cycle
  value: 148.52 s
  dim: 55 Gaia visits
- label: 36.21-minute cycle
  value: 0.134 mag
  dim: Peak-to-peak sinusoidal amplitude
- label: Gaia 941019809772577792
  value: 92.53234 min
  dim: 49 Gaia visits and 200 ZTF measurements
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/two-periodic-white-dwarfs/figure.webp
  figure_caption: Gaia G measurements folded on seven photometric periods, with the mean Gaia XP spectrum of Gaia
    DR4 5289797720233463168. The two colours separate the first and second halves in time.
reproduce:
  command: python3 findings/code/two-periodic-white-dwarfs/timing.py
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
  - path: findings/code/two-periodic-white-dwarfs/timing.py
    label: Verify all seven fixed-period fits
  - path: findings/code/two-periodic-white-dwarfs/sample.csv
    label: Seven periods, positions and fitted amplitudes
  - path: findings/code/two-periodic-white-dwarfs/folds.py
    label: Regenerate the seven Gaia folds
  - path: findings/code/two-periodic-white-dwarfs/4657141581548166912.csv
    label: Gaia G for 4657141581548166912
  - path: findings/code/two-periodic-white-dwarfs/6264769727512483200.csv
    label: Gaia G for 6264769727512483200
  - path: findings/code/two-periodic-white-dwarfs/5538789588702951936.csv
    label: Gaia G for 5538789588702951936
  - path: findings/code/two-periodic-white-dwarfs/1738153542203255936.csv
    label: Gaia G for 1738153542203255936
  - path: findings/code/two-periodic-white-dwarfs/5580763956190149632.csv
    label: Gaia G for 5580763956190149632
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
  result: Gaia DR4 5289797720233463168 and 941019809772577792 were already included in this Skydex entry. We make
    no claim of first identification for the sample.
reported_to: not yet
---
## Plain-language summary
A star that brightens every 149 seconds could be pulsating or showing us a bright region as it spins. Another repeats every 36 minutes with nearly the same timing across years. We compare seven white dwarf candidates to identify which measurements could distinguish these explanations.

## Introduction
We examine seven white dwarf candidates whose Gaia G light curves show cycles ranging from 148.52 seconds to 92.53 minutes. Pulsations, rotation and binary motion can produce similar brightness variations, so the photometric period alone cannot identify the mechanism.

## Methods
We fit a sinusoid and a constant to each Gaia G series at its selected period with inverse-variance weights. We split each series in time and compare the fitted phase of maximum light using one reference epoch per star. We also compare the 15.62-minute signal with TESS observations and the 92.53-minute signal with ZTF photometry. For the other five candidates we use Gaia data alone.

## Results

**Gaia DR4 4657141581548166912** · 2.47535 min · 55 visits · 210.63 mmag peak to peak. The shortest cycle lasts 148.52 s. Removing the two most extreme visits leaves a fitted amplitude near 0.19 mag. Pulsation and rapid rotation are possible, and the white dwarf identification is tentative.

**Gaia DR4 6264769727512483200** · 3.92973 min · 57 visits · 64.00 mmag peak to peak. The 3.93-minute fit depends on the weights. One excursion reaches 1.23 mag with a 0.66 mag uncertainty. Removing the two largest excursions leaves a 64 mmag signal. Its origin remains open.

**Gaia DR4 5538789588702951936** · 6.06884 min · 91 visits · 64.12 mmag peak to peak. The 6.07-minute variation could arise from pulsation or a rotating surface feature. Independent frequencies would favour pulsation.

**Gaia DR4 1738153542203255936** · 7.16435 min · 65 visits · 78.30 mmag peak to peak. The DA identification of GALEX J205905.3+081923 makes the 430 s cycle a candidate for a ZZ Ceti pulsation. A temperature measurement and a mode spectrum would test that interpretation.

**Gaia DR4 5289797720233463168** · 15.61779 min · 95 visits · 122.70 mmag peak to peak. A rotating magnetic spot could explain the 15.62-minute signal. In 17 of 19 TESS sectors the component at the predicted Gaia phase is positive. This fixed-frequency test does not establish magnetism.

**Gaia DR4 5580763956190149632** · 36.21178 min · 93 visits · 133.95 mmag peak to peak. The 36.21-minute signal has the highest weighted sinusoidal power in the sample. The fitted phases of maximum light differ by 0.009 cycle between the two halves of the Gaia series. Polarimetry and radial velocities could distinguish rotation from binary modulation.

**Gaia DR4 941019809772577792** · 92.53234 min · 49 visits · 26.69 % peak to peak. A joint search of 96 ZTF g and 104 r measurements recovers 92.53234 minutes. Separate searches favour 98.87 and 73.50 minutes. Rotation and orbital modulation both remain plausible.

## Discussion
The 36.21-minute signal is a useful test for rotational modulation. Repeating circular polarisation would support a magnetic interpretation. A periodic velocity shift would motivate a binary model. For the shortest cycles, fast continuous photometry could resolve additional pulsation modes and sampling aliases.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) and [TESS via MAST](https://archive.stsci.edu/missions-and-data/tess).
