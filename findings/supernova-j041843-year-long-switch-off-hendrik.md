---
id: supernova-j041843-year-long-switch-off-hendrik
name: 'Supernova without a known report stayed bright for more than a year, then switched off'
short_description: 'A hydrogen-rich supernova from 2014 that faded very slowly and then vanished within months'
claim: 'Gaia DR4 4779395527741126272 is very likely a hydrogen-rich supernova in a small blue galaxy at a redshift of about 0.04 for which no earlier report was found. It appeared between December 2013 and September 2014, changed by less than a factor of two over 421 days, then its flux fell along a nearly straight line toward zero by about July 2016. Dark Energy Camera images show nothing in 2013 and nothing from December 2016 on. Radioactive cobalt cannot explain the slow phase; a collision with gas shed earlier by the star is the likely explanation.'
claim_type: discovery
status: candidate
kind: 'supernova, hydrogen-rich, long-lasting'
uat:
- Core-collapse supernovae
- Type II supernovae
- Transient sources
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/supernova-j041843-year-long-switch-off-hendrik/context.webp
  figure: findings/assets/supernova-j041843-year-long-switch-off-hendrik/figure.webp
  cutout_label: Legacy Survey after the supernova, north up, east left; the bright bar is a detector streak from a nearby star
  fov_arcsec: 60
coords:
  ra_deg: 64.679805
  dec_deg: -53.544940
  epoch_mjd: 56922.65
identifiers:
- 'Gaia DR4 4779395527741126272'
summary_rows:
- label: 'slow phase'
  value: '421 days within a factor of 1.9'
  dim: 'Gaia, September 2014 to November 2015; G = 17.72 to 18.41'
- label: 'switch-off'
  value: 'flux falls in a nearly straight line'
  dim: 'November 2015 to June 2016; the line reaches zero around 16 July 2016'
- label: 'before and after'
  value: 'not visible on 6 December 2013 and from 3 December 2016'
  dim: 'Dark Energy Camera, g fainter than 23.6 and 23.8 (3 sigma)'
- label: 'spectrum'
  value: 'strong hydrogen line and calcium triplet'
  dim: 'Gaia DR4 mean spectrum, very low resolution'
- label: 'redshift'
  value: 'about 0.04 (Gaia: 0.038)'
  dim: 'from the lines of the supernova; no spectrum of the host was found, its photometric redshift is 0.05'
- label: 'absolute magnitude'
  value: 'about -18.5 at the first Gaia visit'
  dim: 'the true maximum may have been earlier and brighter'
- label: 'not checked'
  value: 'SIMBAD and ASAS-SN light curves could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026'
reproduce:
  command: uv run --with numpy python findings/code/supernova-j041843-year-long-switch-off-hendrik/reproduce.py
  files:
  - path: findings/code/supernova-j041843-year-long-switch-off-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/supernova-j041843-year-long-switch-off-hendrik/gaia.csv
    label: 'Gaia DR4 transits; use_g and use_rp mark the values used'
  - path: findings/code/supernova-j041843-year-long-switch-off-hendrik/decam.csv
    label: 'Dark Energy Camera limits'
  - path: findings/code/supernova-j041843-year-long-switch-off-hendrik/gaia_spectrum.csv
    label: 'Gaia DR4 mean spectrum, 550 to 960 nm'
  - path: findings/code/supernova-j041843-year-long-switch-off-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, Dark Energy Camera exposures of the Legacy Surveys'
credit:
  observed_by: 'Gaia (ESA); Dark Energy Camera'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, Legacy Surveys'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'Gaia Science Alerts, Rochester supernova list, VSX, NED'
  - 'Zenodo list of Gaia DR4 transients 25661024 (covers events up to 250 days)'
  - 'OpenAlex, arXiv'
  result: 'No report of this event was found. SIMBAD, the ASAS-SN light curves and the OPTICON archive were not checked.'
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: Year
    y_label: 'Brightness (magnitudes)'
    invert_y: true
    series:
      - label: 'Gaia, visible light'
        style: points
        points: [[2014.725, 17.732], [2014.842, 17.897], [2014.937, 17.888], [2015.023, 17.878], [2015.098, 17.898], [2015.197, 17.928], [2015.256, 17.98], [2015.364, 18.025], [2015.529, 18.129], [2015.609, 18.173], [2015.699, 18.239], [2015.878, 18.415], [2015.97, 18.598], [2016.058, 18.814], [2016.13, 18.99], [2016.231, 19.336], [2016.289, 19.547], [2016.397, 20.035], [2016.461, 20.471]]
---

## Plain-language summary

In 2014 a massive star exploded in a small galaxy about 530 million light-years away. We found no sign that anyone reported it. Normal supernovae of this kind fade after about three months. This one kept shining for more than a year and then went out within about eight months.

## Introduction

Hydrogen-rich supernovae usually have a bright phase of about 100 days. A few last far longer, such as iPTF14hls with about 600 days. In others, such as SN 2010jl and SN 2015da, the debris runs into dense gas that the star shed before it exploded.

## Methods

The object stood out in a search for unusual Gaia DR4 light curves. I read the light curve and the mean spectrum from the Gaia archive copy and calibrated the spectrum with GaiaXPy. Images from the Dark Energy Camera show the time before and after.

## Results

| Date | Brightness | Source |
|---|---:|---|
| 6 December 2013 | not visible (limit 23.6, g) | Dark Energy Camera |
| 22 September 2014 | 17.73 (G) | Gaia |
| 14 April 2015 | 17.98 (G) | Gaia |
| 17 November 2015 | 18.41 (G) | Gaia |
| 17 June 2016 | 20.47 (G) | Gaia |
| 3 December 2016 | not visible (limit 23.8, g) | Dark Energy Camera |

From November 2014 to April 2015 it faded by only 0.04 mag per 100 days. Radioactive cobalt would give almost one magnitude. The object lies 1.3 arcsec from the center of the galaxy.

## Discussion

Reasons for caution:

- **Type.** Gaia's spectrum is a coarse average over all visits. Narrow lines, the usual sign of a collision with dense gas, could not be seen in it.
- **Start unknown.** The explosion date is uncertain by nine months, and the peak may have been missed.
- **Image during the event.** The only Dark Energy Camera exposure taken while it was bright shows it at the detector edge, so it could not be measured there.
- **Rejected values.** One Gaia G value (15.52, a single CCD with 44 percent error) and two red values were discarded. A star of magnitude 7 lies about one arcminute away and also makes the infrared data from NEOWISE unusable.
- **Similar cases.** Long-lasting supernovae with gas collisions are known. The straight decline to zero is the unusual part.

The remnant may still be visible in radio or X-rays if the debris is still running into gas.
