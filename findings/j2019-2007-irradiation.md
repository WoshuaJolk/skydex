---
id: j2019-2007-irradiation
name: The 115-minute eclipsing binary J2019+2007 varies twice as much in red
short_description: The fitted peaks nearly coincide. The red amplitude stays about twice as large when the busiest night is omitted.
claim: In the known eclipsing binary ZTFJ2019+2007, the fitted red-to-green amplitude ratio is 2.20 in magnitudes. Excluding the busiest red night gives 1.99. The fitted maxima differ by −0.008 cycle.
claim_type: measurement
kind: eclipsing-binary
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
- ZTFJ2019+2007
- ZTF19aasmcgp
summary_rows:
- label: Red to green amplitude ratio
  value: 2.20
  dim: Fitted peak-to-peak amplitudes of 0.500 mag in ZTF r and 0.227 mag in g
- label: Red minus green maximum
  value: −0.008 cycle
  dim: Both fits use the same time origin and the Gaia period
- label: Without the busiest night
  value: 1.99
  dim: A single fit to 52 red points on 44 sparse days gives 0.452 mag
- label: Leave one more red day out
  value: 1.92–2.12
  dim: Range of 44 amplitude ratios with the green data held fixed
- label: Photometric period
  value: 115.1147022 min
  dim: Gaia fold across 131 visits, consistent with the earlier ZTF catalogue
reproduce:
  command: python3 findings/code/j2019-2007-irradiation/check.py
  files:
  - path: findings/code/j2019-2007-irradiation/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/j2019-2007-irradiation/periods.json
    label: Source IDs, exact folds, evidence and report history
  - path: findings/code/j2019-2007-irradiation/input.json
    label: Trial frequency and time origin
  - path: findings/code/j2019-2007-irradiation/ztf.csv
    label: ZTF photometry by band and object ID
  - path: findings/code/j2019-2007-irradiation/check.py
    label: Colour fits, separate period searches and 44 tests of the red amplitude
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
  found_by: SCoPe III lists the period. Jan van Roestel catalogued the eclipses and reflection effect. Xinghang Yu (@bestdo77) measured the colour contrast and tested sensitivity to sampling.
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF public photometry
  usage_rules: Derived measurements. Original survey credit applies.
known_check:
  date: '2026-12-30'
  sources:
  - Healy et al. (2024), ZTF SCoPe III, https://zenodo.org/records/18891510
  - Jan van Roestel, ZTF eclipsing white dwarf catalogue, https://doi.org/10.5281/zenodo.15007293
  - https://github.com/janvanroestel/eclipsingWD-explorer/blob/38fd2da2365337b9fe11635955832221f52b7b7d/data.js
  - Gaia DR4 classification features
  - Gentile Fusillo et al. (2021) white dwarf candidates
  - Project VSX and literature cross-matches
  - Skydex index and selected attached files
  result: SCoPe III field 592 gives 115.114688 minutes. ALeRCE lists alert object ZTF19aasmcgp. ZTFJ2019+2007 was already listed with a 115.114750-minute period, eclipses and reflection. Gaia DR4 also lists the period. This analysis measures the relative amplitudes and peak phases independently using public data.
reported_to: not yet
viewer: data-plot
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j2019-2007-irradiation/figure.webp
  figure_caption: Gaia visits, ZTF colour curves, red measurements excluding the busiest night, and the Gaia spectrum.
    One cycle lasts 115.11 minutes.
viewer_data:
  # graph drawn from findings/code/j2019-2007-irradiation/ztf.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 115.11-minute cycle"
    y_label: "ZTF brightness (mag)"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.4741227, 19.8293, 0.0233], [-0.4252248, 19.9166, 0.0264], [-0.37747318, 20.022, 0.0293], [-0.32691501, 20.0713, 0.0276], [-0.27833552, 20.1212, 0.0228], [-0.22336994, 20.2399, 0.0337], [-0.17576158, 20.2493, 0.0284], [-0.13848014, 20.2774, 0.0578], [-0.057333026, 20.2188, 0.0383], [-0.026557854, 20.158, 0.0357], [0.023228128, 20.2192, 0.0281], [0.072664043, 20.1787, 0.0295], [0.12392328, 20.1562, 0.0373], [0.17545184, 20.0429, 0.039], [0.22497196, 19.9881, 0.0268], [0.27434394, 19.8556, 0.0225], [0.32401788, 19.823, 0.0259], [0.37596961, 19.7859, 0.0178], [0.42783132, 19.7595, 0.0194], [0.47349, 19.787, 0.0176]]
    - label: "ZTF g (binned)"
      color: "#047857"
      style: "points"
      points: [[-0.47671963, 19.6991, 0.031], [-0.4252781, 19.7068, 0.0241], [-0.3769609, 19.7662, 0.0184], [-0.32260601, 19.7651, 0.0229], [-0.27309953, 19.778, 0.0203], [-0.22326136, 19.8233, 0.0386], [-0.17463505, 19.8701, 0.0288], [-0.13638601, 20.034, 0.31], [-0.063006167, 19.9531, 0.208], [-0.025879375, 19.8231, 0.0435], [0.027160996, 19.8413, 0.0189], [0.076713248, 19.843, 0.0307], [0.1252803, 19.7973, 0.0229], [0.17605894, 19.7879, 0.0184], [0.22367935, 19.703, 0.0188], [0.27936615, 19.6937, 0.0244], [0.32395287, 19.657, 0.0267], [0.37471117, 19.6709, 0.0229], [0.42066201, 19.6663, 0.0237], [0.46900407, 19.6574, 0.0228]]
---
## Plain-language summary
Every 115 minutes, J2019+2007 reaches its brightest point in red and green light at nearly the same time. The swing in red is twice as large in magnitudes. One night accounts for 90% of the red measurements. Does the difference survive without it?

## Prior work
The [ZTF SCoPe III catalogue](https://doi.org/10.3847/1538-4365/ad33c6) includes this source in [field 592](https://zenodo.org/records/18891510). The row for Gaia EDR3 1816584798991898496 lists an automated period of 0.07994075575161487 days (115.114688 minutes). This record predates the eclipse and reflection classification below.

Jan van Roestel's [31 March 2026 table](https://github.com/janvanroestel/eclipsingWD-explorer/blob/38fd2da2365337b9fe11635955832221f52b7b7d/data.js) lists ZTFJ2019+2007 with a period of 115.114750 minutes and the tags `eclipsing` and `reflection`. See also the [ZTF catalogue of eclipsing white dwarfs](https://doi.org/10.5281/zenodo.15007293). The catalogue position is within 0.1 arcsec of Gaia DR4 1816584798991898496. We independently measured how the wave changes with colour using the same survey and checked its period against Gaia.

## Methods
We searched 60 to 180 minutes in each ZTF filter separately. At the Gaia period we fitted a sinusoid in each band with a common time origin and a separate offset for each ZTF object ID. The amplitudes below measure the full swing of the fitted wave, not the depth of the eclipse.

## Results

| Data | Measurements | Period (min) | Fitted peak-to-peak amplitude (mag) |
|---|---:|---:|---:|
| Gaia G folding period | 131 | 115.1147022 | — |
| ZTF g | 503 | 115.114604 | 0.227 |
| ZTF r | 533 | 115.114645 | 0.500 |
| ZTF r without MJD 60496 | 52 | 115.114728 | 0.452 |

The red amplitude is **2.20 times** the green amplitude. The fitted red peak leads the green peak by 0.008 cycle. Gaia DR4 also lists 115.11532 and 115.11470 minutes in its [classification features](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html).

Removing the 481 red measurements on MJD 60496 leaves 52 points on 44 days. On 37 of these days there is only one red measurement. Fitting all 52 together gives a ratio of **1.99**. Fitting the first and last 22 days separately gives ratios of **2.15** and **1.83** against the same green fit. These estimates share a denominator. We then removed one more observing day at a time from the remaining red data and repeated the fit at the Gaia period. With the green measurements unchanged, all 44 ratios fall between **1.92 and 2.12**. This range describes sensitivity to sampling, not a confidence interval.

The six faintest green points cluster between phases 0.87 and 0.97. Excluding them reduces the green amplitude to 0.211 mag and shifts its fitted maximum by less than 0.001 cycle.

## Discussion
[Gentile Fusillo et al. (2021)](https://doi.org/10.1093/mnras/stab2672) list this source as WDJ201951.33+200758.90. Their [pure hydrogen model](https://vizier.cds.unistra.fr/viz-bin/VizieR-5?-source=J/MNRAS/508/3877/maincat&GaiaEDR3=1816584798991898496) gives a mass of 0.24 ± 0.16 M☉ and an effective temperature of 25,864 ± 7,582 K. An extremely low-mass white dwarf is possible, although light from a companion could bias the single-star fit.

The stronger red wave and nearly coincident maxima are consistent with the catalogued reflection effect. A cool companion can contribute more red light when its heated face turns toward us. Gaia's automated classifier gives the delta Scuti or SX Phoenicis class a score of 0.804. A neighbour 3 arcseconds away could dilute the bands differently. Fast multicolour measurements through eclipse could separate the light of the two stars.

Xinghang Yu, Tianjin University. Data from [ESA Gaia / DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4) and [ZTF at Palomar via NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).

## Measurements and credit
[Periods and evidence by source](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/j2019-2007-irradiation/periods.json). The digits reproduce the folds. Report history [#4170](https://github.com/macrogrants/skydex/pull/4170).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Added the catalogue period and competing classification, qualified the mass estimate and repeated the red search without MJD 60496.

2026-12-30. We missed van Roestel's earlier catalogue entry in the original report. We now credit the period, eclipsing classification and reflection tag, and add 44 tests of the red amplitude after excluding the busiest night.

2026-12-30. Added the SCoPe III period and clarified how the 44 sparse days enter the pooled fit. Added a chronological split and corrected the filter colours in the interactive plot. No nightly amplitude measurement is implied.
