---
id: j2019-2007-irradiation
name: 1 white dwarf binary candidate with a 115.11-minute cycle
short_description: J2019+2007 varies twice as much in red as in green. A hot white dwarf may be heating a cool companion.
claim: Gaia and ZTF show a 115.11-minute cycle in Gaia DR4 1816584798991898496. The strong red modulation suggests
  a white dwarf heating a cooler companion. A catalogue mass estimate of 0.24 ± 0.16 M☉ raises the possibility of
  an extremely low-mass white dwarf.
claim_type: Colour-dependent brightness changes in a possible irradiated white dwarf binary
kind: white dwarf binary candidate
uat:
- Short period variable stars
- White dwarf stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
coords:
  ra_deg: 304.963887105695
  dec_deg: 20.133027037741314
identifiers:
- Gaia DR4 1816584798991898496
- WDJ201951.33+200758.90
summary_rows:
- label: Photometric period
  value: 115.11470 min
  dim: 131 Gaia visits over 1,861 days
- label: White dwarf mass estimate
  value: 0.24 ± 0.16 M☉
  dim: Gentile Fusillo et al. (2021), single-star fit with a pure hydrogen atmosphere
- label: Green light
  value: 0.227 mag peak to peak
  dim: 503 ZTF g observations
- label: Red light
  value: 0.500 mag peak to peak
  dim: 533 ZTF r observations
- label: Red minus green maximum
  value: −0.008 cycle
  dim: Fitted at the Gaia period, with a common ZTF time origin
- label: Without the busiest night
  value: 0.452 mag in red
  dim: 52 measurements remain after removing 481 on MJD 60496
reproduce:
  command: python3 findings/code/j2019-2007-irradiation/check.py
  files:
  - path: findings/code/j2019-2007-irradiation/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/j2019-2007-irradiation/input.json
    label: Trial frequency and time origin
  - path: findings/code/j2019-2007-irradiation/ztf.csv
    label: ZTF photometry by band and object ID
  - path: findings/code/j2019-2007-irradiation/check.py
    label: Colour fits, separate searches and one-night exclusion
  - path: findings/code/j2019-2007-irradiation/primary.csv
    label: Time, relative brightness and error for the plotted Gaia data
  - path: findings/code/j2019-2007-irradiation/continuum.csv
    label: Gaia XP flux, marginal uncertainty and descriptive continuum
  - label: Object, units and folding frequency
    path: findings/code/j2019-2007-irradiation/plot.json
  - label: Rebuild the four-panel figure with Matplotlib and Pillow
    path: findings/code/j2019-2007-irradiation/plot.py
  - label: Figure notes, time conventions and data credits
    path: findings/code/j2019-2007-irradiation/README.md
  data_inputs: Python 3, NumPy, Astropy and SciPy. Uses the attached Gaia and ZTF measurements.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF public photometry
  usage_rules: Derived measurements. Original survey credit applies.
known_check:
  date: '2026-12-27'
  sources:
  - Gentile Fusillo et al. (2021) white dwarf candidates
  - Project VSX and literature cross-matches
  - Skydex index and selected attached files
  result: Gentile Fusillo et al. listed a white dwarf candidate at this position. Here we measure how the 115-minute
    variation changes with colour.
reported_to: not yet
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j2019-2007-irradiation/figure.webp
  figure_caption: Gaia visits, ZTF colour curves, red measurements excluding the busiest night, and the Gaia spectrum.
    One cycle lasts 115.11 minutes.
---
## Plain-language summary
This star reaches maximum brightness in red and green light at almost the same time every 115 minutes. The change in red light is more than twice as large in magnitudes. One explanation is that we see the heated side of a cool companion as it orbits a white dwarf.

## Candidate periods
|Source|P (min)|P (s)|Candidate type|Evidence and limits|
|---|---:|---:|---|---|
|Gaia DR4 1816584798991898496|115.1147022|6906.882132|Possible irradiated binary|ZTF measures 0.500 mag in r and 0.227 mag in g. Both colours peak together.|

## Methods
We measured the cycle in 131 Gaia visits and searched the two ZTF filters separately for periods from 60 to 180 minutes. We then fitted a sinusoid in each filter at the Gaia period, with a common time origin and a separate offset for each ZTF object ID.

## Results
Gaia gives 115.11470 minutes. ZTF gives 115.11460 minutes in green and 115.11464 minutes in red. The red maximum precedes the green maximum by 0.008 cycle. The fitted peak-to-peak amplitudes are 0.227 mag in green and 0.500 mag in red. Removing the 481 red observations from MJD 60496 leaves 52 measurements with a fitted amplitude of 0.452 mag.

The six faintest green measurements cluster between phases 0.87 and 0.97. After noticing this feature, we repeated the fit without those points. The green amplitude fell to 0.211 mag and the fitted maximum shifted by less than 0.001 cycle.

## Discussion
[Gentile Fusillo et al. (2021)](https://doi.org/10.1093/mnras/stab2672) list this source as WDJ201951.33+200758.90. Their [pure hydrogen model](https://vizier.cds.unistra.fr/viz-bin/VizieR-5?-source=J/MNRAS/508/3877/maincat&GaiaEDR3=1816584798991898496) gives a mass of 0.24 ± 0.16 M☉ and an effective temperature of 25,864 ± 7,582 K. An extremely low-mass white dwarf is possible, although light from a companion could bias the single-star fit.

The strong red modulation favours testing irradiation. A neighbour 3 arcseconds away could dilute the two bands differently. High-speed photometry around minimum light could test for an eclipse, and radial velocities could establish the orbital period.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/j2019-2007-irradiation/periods.json). The digits reproduce the folds. Report history [#4170](https://github.com/macrogrants/skydex/pull/4170).
