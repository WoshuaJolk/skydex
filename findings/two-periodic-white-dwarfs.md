---
id: two-periodic-white-dwarfs
name: 8 Periodically Variable White Dwarf Candidates
short_description: One white dwarf candidate varies every 149 seconds. Another shows alternating peaks over 4.48
  hours.
claim: Among eight white dwarf candidates, Gaia DR4 5377345337161802880 shows alternating cycles. A 268.53-minute
  double wave predicts the Gaia measurements better than a repeating 134.27-minute pattern. The shortest cycle in
  the sample lasts 148.52 seconds.
claim_type: candidate sample
kind: periodic white dwarf candidates
uat:
- Periodic variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 8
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
- Gaia DR4 5377345337161802880
summary_rows:
- label: Shortest cycle
  value: 148.52 s
  dim: 55 Gaia visits
- label: 36.21-minute cycle
  value: 0.134 mag
  dim: Peak-to-peak sinusoidal amplitude
- label: Gaia 5377345337161802880
  value: 268.53 min
  dim: Double wave in 101 Gaia visits
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/two-periodic-white-dwarfs/figure.webp
  figure_caption: Gaia G folds for eight candidates. Row four compares 134.27 and 268.53 min for the same star.
    Colours distinguish the two time halves. Bottom right shows the Gaia XP spectrum of 5289797720233463168.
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
    label: Verify all eight fixed-period fits
  - path: findings/code/two-periodic-white-dwarfs/sample.csv
    label: Eight periods, positions and fitted amplitudes
  - path: findings/code/two-periodic-white-dwarfs/folds.py
    label: Regenerate the Gaia folds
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
  - path: findings/code/two-periodic-white-dwarfs/5377345337161802880.csv
    label: Gaia G for 5377345337161802880
  - path: findings/code/two-periodic-white-dwarfs/double5377.py
    label: Test alternating cycles with held-out Gaia blocks
  - path: findings/code/two-periodic-white-dwarfs/5377_tess_peaks.csv
    label: TESS periodogram summaries and subset checks for 5377345337161802880
  data_inputs: Attached tables. Python 3 with NumPy, SciPy and Astropy. Matplotlib and Pillow for the figure. TESS
    comparisons use derived summaries.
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
  - Skydex follow-up by @joce, fainter batch, tess_test_all_134.csv row 59
  result: The shorter period of Gaia DR4 5377345337161802880 is public. We compare the two folds and do not claim
    priority for the source or its 134.27-minute signal. The other seven candidates retain their published measurements.
reported_to: not yet
---
## Plain-language summary
A star that brightens every 149 seconds could be pulsating or showing us a bright region as it spins. Another repeats every 36 minutes with nearly the same timing across years. In a third star, consecutive cycles differ in shape. Its brightness pattern repeats more closely every 4.48 hours.

## Introduction
We examine eight white dwarf candidates with Gaia G brightness cycles from 148.52 seconds to 4.48 hours. Pulsations, rotation and binary motion can produce similar brightness variations, so the photometric period alone cannot identify the mechanism.

## Methods
We fit a sinusoid and a constant to each Gaia G series at its selected period with inverse-variance weights. We split each series in time and compare the fitted phase of maximum light using one reference epoch per star. We also compare the 15.62-minute signal with TESS observations and the 92.53-minute signal with ZTF photometry. For the double wave we compare fixed-period harmonic fits using 42 time blocks, leaving out one block at a time. Five candidates have Gaia data alone.

## Results

**Gaia DR4 4657141581548166912** · 2.47535 min · 55 visits · 210.63 mmag peak to peak. The shortest cycle lasts 148.52 s. Removing the two most extreme visits leaves a fitted amplitude near 0.19 mag. Pulsation and rapid rotation are possible, and the white dwarf identification is tentative.

**Gaia DR4 6264769727512483200** · 3.92973 min · 57 visits · 64.00 mmag peak to peak. The 3.93-minute fit depends on the weights. One excursion reaches 1.23 mag with a 0.66 mag uncertainty. Removing the two largest excursions leaves a 64 mmag signal. Its origin remains open.

**Gaia DR4 5538789588702951936** · 6.06884 min · 91 visits · 64.12 mmag peak to peak. The 6.07-minute variation could arise from pulsation or a rotating surface feature. Independent frequencies would favour pulsation.

**Gaia DR4 1738153542203255936** · 7.16435 min · 65 visits · 78.30 mmag peak to peak. The DA identification of GALEX J205905.3+081923 makes the 430 s cycle a candidate for a ZZ Ceti pulsation. A temperature measurement and a mode spectrum would test that interpretation.

**Gaia DR4 5289797720233463168** · 15.61779 min · 95 visits · 122.70 mmag peak to peak. A rotating magnetic spot could explain the 15.62-minute signal. In 17 of 19 TESS sectors the component at the predicted Gaia phase is positive. This fixed-frequency test does not establish magnetism.

**Gaia DR4 5580763956190149632** · 36.21178 min · 93 visits · 133.95 mmag peak to peak. The 36.21-minute signal has the highest weighted sinusoidal power in the sample. The fitted phases of maximum light differ by 0.009 cycle between the two halves of the Gaia series. Polarimetry and radial velocities could distinguish rotation from binary modulation.

**Gaia DR4 941019809772577792** · 92.53234 min · 49 visits · 26.69 % peak to peak. A joint search of 96 ZTF g and 104 r measurements recovers 92.53234 minutes. Separate searches favour 98.87 and 73.50 minutes. Rotation and orbital modulation both remain plausible.

**Gaia DR4 5377345337161802880** · 101 visits · 268.53 min double wave. [A public Skydex table by @joce](https://github.com/macrogrants/skydex/blob/092d0a6641c720d4d02cfed6a7700f3ee168337b/findings/followups/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess/code/fainter-batch-g18-19/tess_test_all_134.csv#L59) already lists 134.26653 min, with none of four TESS sectors passing that analysis. Alternating cycles in Gaia suggest twice this period. The four-harmonic fit spans 0.098 mag peak to peak. Relative to a constant, the double wave reduces held-out weighted squared error by 90.2%, compared with 53.9% for two harmonics and 48.7% for four harmonics at 134.27 min. The periods were selected using the full Gaia series.

The strongest peak in 64,339 combined TESS measurements across eight sectors lies at 268.532 min. It loses first place in time subsets and after tighter clipping. A brighter star lies 15.59 arcsec away. The TESS result alone cannot identify the source.

## Discussion
For the double wave, resolved photometry could test the alternating peaks. Its 4.48-hour timescale does not by itself determine the orbital or spin period.

The 36.21-minute signal is a useful test for rotational modulation. Repeating circular polarisation would support a magnetic interpretation. A periodic velocity shift would motivate a binary model. For the shortest cycles, fast continuous photometry could resolve additional pulsation modes and sampling aliases.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) and [TESS via MAST](https://archive.stsci.edu/missions-and-data/tess).
