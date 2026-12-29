---
id: quasar-flare-dust-echo-j042736-hendrik
name: 'One-time quasar outburst with a dust echo (MASTER OT J042736.41-494347.2)'
short_description: A supposed nearby star outburst is a distant quasar that flared once
claim: 'The 2015 transient MASTER OT J042736.41-494347.2, listed in VSX as a dwarf nova (type UG), coincides with a quasar at z = 0.577 (Gaia DR4 spectrophotometric redshift). Gaia shows a single flare to 10.6 times the normal brightness that returned to the starting level by 2018; NEOWISE shows a delayed infrared echo that lasted until about 2022. The object and the 2015 detection are known; the new property is the identification of the outburst as an event in a quasar nucleus.'
claim_type: 'new property of a known object'
status: candidate
kind: 'nuclear transient, cause open'
uat:
- Quasars
- Transient sources
- Tidal disruption
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/quasar-flare-dust-echo-j042736-hendrik/context.webp
  figure: findings/assets/quasar-flare-dust-echo-j042736-hendrik/figure.webp
  cutout_label: Legacy Survey, 60 arcsec wide, north up, east left
  fov_arcsec: 60
coords:
  ra_deg: 66.901683
  dec_deg: -49.729635
  epoch_mjd: 57217.0
identifiers:
- 'Gaia DR4 4787697940043055744'
- 'MASTER OT J042736.41-494347.2'
- 'WISEA J042736.38-494346.6'
summary_rows:
- label: 'outburst'
  value: '10.6 times normal, G = 17.45'
  dim: 'brightest Gaia visit on 14 July 2015; 100 days without data before it, so the true peak may differ'
- label: 'infrared echo'
  value: '2.3 times normal at 3.4 micrometres'
  dim: 'highest in January 2016, about 194 days after the brightest Gaia visit; 4.6 micrometres about 2.0 times'
- label: 'redshift'
  value: '0.577 (Gaia DR4)'
  dim: 'no warning flags; Legacy Survey photometric redshift 0.59 +/- 0.25; no classical spectrum'
- label: 'light output'
  value: 'about 2 x 10^45 erg/s at peak in one optical band'
  dim: 'about 3 x 10^52 erg in that band; the total is not measured'
- label: 'quasar evidence'
  value: 'no parallax or proper motion'
  dim: 'Gaia quasar probability 0.999998; W1 - W2 = 0.8-1.0 mag'
- label: 'radio'
  value: 'no source in SUMSS or RACS catalogues'
  dim: 'argues against a blazar'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026 (20 arcsec)'
reproduce:
  command: uv run --with numpy python findings/code/quasar-flare-dust-echo-j042736-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-flare-dust-echo-j042736-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/quasar-flare-dust-echo-j042736-hendrik/gaia.csv
    label: 'gaia measurements'
  - path: findings/code/quasar-flare-dust-echo-j042736-hendrik/neowise.csv
    label: 'neowise measurements'
  - path: findings/code/quasar-flare-dust-echo-j042736-hendrik/skymapper_master.csv
    label: 'skymapper and master measurements'
  - path: findings/code/quasar-flare-dust-echo-j042736-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, NEOWISE, SkyMapper DR4, Legacy Survey DR10'
credit:
  observed_by: 'Gaia (ESA); NEOWISE (NASA); MASTER; SkyMapper; Legacy Survey'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, NEOWISE, SkyMapper DR4, Legacy Survey DR10'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'VSX and other VizieR catalogues through the CfA mirror'
  - 'NED'
  - 'WISE-VAULT catalogue of variable active galaxies (Zenodo 23682572)'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'Gaia Alerts, ASAS-SN transient list'
  - 'OpenAlex, web search'
  - 'Papers on extreme quasar flares: Graham 2017, Hinkle 2024, Wiseman 2025'
  result: 'The outburst itself was announced in 2015 as a possible dwarf nova (ATel 7897). The WISE-VAULT catalogue (arXiv:2611.17996) lists the source among 632,939 infrared-variable active galaxies without describing it. No report linking the outburst to the quasar was found. SIMBAD could not be checked.'
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: Year
    y_label: 'Brightness (times normal)'
    invert_y: false
    series:
      - label: 'Gaia, visible light'
        style: points
        points: [[2014.723, 1.094], [2014.839, 1.229], [2014.939, 1.136], [2015.022, 1.354], [2015.101, 1.914], [2015.198, 5.068], [2015.257, 6.403], [2015.53, 10.558], [2015.698, 6.304], [2015.796, 4.898], [2015.875, 4.153], [2015.972, 3.224], [2016.058, 3.509], [2016.132, 2.587], [2016.233, 2.291], [2016.29, 2.194], [2016.399, 2.04], [2016.459, 1.912], [2016.563, 1.755], [2016.732, 1.497], [2016.833, 1.641], [2016.912, 1.463], [2017.005, 1.542], [2017.093, 1.545], [2017.163, 1.486], [2017.267, 1.261], [2017.322, 1.374], [2017.494, 1.172], [2017.596, 1.259], [2017.682, 1.129], [2017.767, 1.167], [2017.949, 1.151], [2018.038, 1.198], [2018.3, 1.05], [2018.355, 1.038], [2018.531, 0.973], [2018.72, 0.997], [2018.802, 0.992], [2018.905, 0.924], [2018.985, 1.032], [2019.069, 1.058], [2019.164, 1.139], [2019.226, 1.189], [2019.334, 0.974], [2019.497, 0.891], [2019.675, 1.055], [2019.739, 1.007], [2019.845, 0.926], [2019.898, 0.951], [2020.0, 0.984]]
      - label: 'NEOWISE, 3.4 micrometres'
        style: points
        points: [[2014.081, 1.0, 0.021], [2014.601, 0.97, 0.021], [2015.072, 1.056, 0.017], [2015.591, 1.896, 0.027], [2015.599, 1.961, 0.025], [2016.062, 2.34, 0.029], [2016.596, 2.172, 0.028], [2017.053, 1.957, 0.024], [2017.594, 1.759, 0.025], [2018.037, 1.578, 0.027], [2018.596, 1.387, 0.019], [2019.028, 1.262, 0.021], [2019.595, 1.2, 0.023], [2020.032, 1.153, 0.021], [2020.595, 1.149, 0.021], [2021.03, 1.141, 0.021], [2021.598, 1.064, 0.022], [2022.031, 1.046, 0.015], [2022.595, 1.0, 0.022], [2023.032, 0.991, 0.022], [2023.594, 0.975, 0.017], [2024.031, 0.978, 0.022]]
---

## Plain-language summary

In 2015 a robotic telescope reported a new point of light, thought to be a small outburst of a nearby star. It was in fact the core of a galaxy more than five billion light-years of travel time away. It became ten times brighter within months, faded smoothly and returned to where it had started. Warm dust around the black hole lit up later and glowed for years.

## Introduction

Quasars flicker all the time, but single, smooth, large outbursts are rare. They can come from a star torn apart by the central black hole or from a sudden change in the gas disc that feeds it.

## Methods

I searched the Gaia DR4 light curves of quasar candidates for a quiet start, a steep rise and a steady decline. The same selection applied to time-reversed light curves gave 4 hits instead of 30. Without being told, it also found known events such as ASASSN-15lh, 1ES 1927+654 and AT 2017gge. NEOWISE exposures were averaged per half-year visit.

## Results

| Quantity | Value |
|---|---|
| Normal brightness | G = 20.02 |
| Brightest Gaia visit | G = 17.45, 14 July 2015 |
| MASTER detection | 17.6 mag (unfiltered), 9 August 2015 |
| Infrared peak at 3.4 micrometres | January 2016 |
| Return to normal | visible light 2018, infrared about 2022 |

The MASTER detection lies on the Gaia curve. A dwarf nova would show no such delayed and drawn-out infrared echo.

## Discussion

Reasons for caution:

- **No classical spectrum.** The redshift comes from Gaia's low-resolution spectrum and agrees with a photometric estimate.
- **Cause open.** The nucleus was already active before the outburst, so a disc flare is as possible as a disrupted star.
- **Energy is rough.** Only one optical band was used, without correction for redshift effects or dust.
- **Gap before the peak.** The brightest moment may have been missed.

A spectrum of the quasar would settle the redshift and could still show changed emission lines.
