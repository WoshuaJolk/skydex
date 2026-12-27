---
id: minute-hot-subdwarfs
name: Three rapid pulsator candidates
short_description: Hot subdwarf candidates at 191, 360 and 443 s
claim: Could sound waves inside these hot subdwarf candidates explain their 191, 360 and 443 s cycles? The
  359.85 s signal is the strongest peak in both halves of the Gaia data and in each ZTF filter, making this
  star a prime target for finding additional pulsation modes that could constrain its mass.
claim_type: candidate sample
kind: rapidly pulsating hot subdwarf candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 3
coords:
  ra_deg: 300.26945736
  dec_deg: 21.99869347
identifiers:
- Gaia DR4 1826971683506174208
- Gaia DR4 1820086640443029376
- Gaia DR4 4056182649281976448
- DREAMS 51262858
summary_rows:
- label: Gaia 1826971683506174208
  value: 359.847 s
  dim: Both Gaia halves and both ZTF filters agree
- label: Gaia 1820086640443029376
  value: 191.177 s
  dim: Both ZTF filters agree with the full Gaia series
- label: DREAMS 51262858
  value: 443.49 s
  dim: 919 z and 159 r measurements
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/minute-hot-subdwarfs/figure.webp
  figure_caption: Left, Gaia G for the top two stars and DREAMS z for the third. Right, Gaia mean spectra.
    Each row has its own scale.
reproduce:
  command: python3 findings/code/minute-hot-subdwarfs/check.py
  files:
  - path: findings/code/minute-hot-subdwarfs/a_Gaia.csv
    label: A / Gaia G photometry
  - path: findings/code/minute-hot-subdwarfs/a_r.csv
    label: A / ZTF r photometry
  - path: findings/code/minute-hot-subdwarfs/a_xp.csv
    label: A / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/a_ztfg.csv
    label: A / ZTF g photometry
  - path: findings/code/minute-hot-subdwarfs/b_Gaia.csv
    label: B / Gaia G photometry
  - path: findings/code/minute-hot-subdwarfs/b_r.csv
    label: B / ZTF r photometry
  - path: findings/code/minute-hot-subdwarfs/b_xp.csv
    label: B / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/b_ztfg.csv
    label: B / ZTF g photometry
  - path: findings/code/minute-hot-subdwarfs/c_r.csv
    label: C / DREAMS r photometry
  - path: findings/code/minute-hot-subdwarfs/c_xp.csv
    label: C / Calibrated Gaia mean spectrum
  - path: findings/code/minute-hot-subdwarfs/c_z.csv
    label: C / DREAMS z photometry
  - path: findings/code/minute-hot-subdwarfs/catalog.csv
    label: Sample positions, identifiers and trial frequencies
  - path: findings/code/minute-hot-subdwarfs/check.py
    label: Recompute the timing checks
  - path: findings/code/minute-hot-subdwarfs/plot.py
    label: Regenerate the figure
  - path: findings/code/minute-hot-subdwarfs/README.md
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
  result: The first two stars have prior hot subdwarf candidate identifications. The contribution here is the
    timing comparison. The third classification is less secure. No priority claim is made.
reported_to: not yet
---
## Plain-language summary
Gaia and ZTF independently recover cycles of 191 and 360 seconds. Two DREAMS filters reveal a third star that varies every 443 seconds. If several distinct oscillations can be identified in the same star, their frequencies could help astronomers [measure its mass through asteroseismology](https://www.aanda.org/articles/aa/pdf/2022/07/aa42860-21.pdf#page=5).

## Introduction
The 360-second source appears in [Culpan et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/662/A40) and the 191-second source in [Geier et al.](https://ui.adsabs.harvard.edu/abs/2019A%26A...621A..38G/abstract). We test whether each cycle recurs across surveys or filters. The DREAMS source has a less certain spectral type.

## Methods
We searched each light curve separately from 144 to 720 cycles per day with an uncertainty-weighted sinusoid and a floating mean. We split each Gaia series in time, selected one ZTF object ID per filter and fitted a separate offset for each DREAMS night. The figure pairs folded photometry with mean Gaia BP/RP spectra.

## Results
Gaia DR4 1826971683506174208 gives 359.847 seconds in 126 visits, in both halves and in independent searches of 535 green and 1,149 red ZTF measurements. Gaia DR4 1820086640443029376 gives 191.177 seconds in 86 Gaia visits and in 649 green and 1,167 red ZTF measurements. Its first Gaia half favours 144.08 seconds, while the second recovers 191.18 seconds.

DREAMS 51262858, near Gaia DR4 4056182649281976448, gives 443.486 seconds in z and 443.488 seconds in r. We use the DREAMS timing alone for this object.

## Discussion
The 359.847-second source has the most consistent split-sample result. Pulsations are plausible for all three, but mean spectra alone do not identify an oscillation mode. High-speed colour photometry could test the amplitudes, and spectroscopy could measure surface gravity and distinguish the stellar subtypes.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4), [ZTF via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html), [DREAMS DR1](https://doi.org/10.3847/1538-4365/ae8fd4).
