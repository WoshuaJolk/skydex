---
id: two-70-minute-variables
name: Gaia and ZTF find cycles near 70 minutes in two faint variable stars
short_description: Both cycles recur in green light. Only J1039+3916 shows the same strongest peak in red.
claim: Gaia G and ZTF g independently favor 70.290 minutes for J1039+3916 and 70.465 minutes for J1210+0944. The main ZTF r series supports the first cycle but favors 19.53 minutes for the second star.
claim_type: recovery
batch_count: 2
kind: Photometric periods of two candidate pulsators
uat:
  - Periodic variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 159.96078368462
  dec_deg: 39.269016089592
identifiers:
  - Gaia DR4 779199701349103616
  - Gaia DR4 3905940226460175744
summary_rows:
  - label: J1039+3916
    value: 70.290 min
    dim: Gaia G and ZTF g and r agree
  - label: J1210+0944
    value: 70.465 min
    dim: Gaia G and ZTF g agree
viewer: figure
images:
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/two-70-minute-variables/fold.webp
  figure_caption: Each row uses its Gaia period. Both ZTF bands use the phase origin fitted in green light. Gaia has a separate time zero. The sky position above refers to J1039.
reproduce:
  command: python3 findings/code/two-70-minute-variables/verify.py
  files:
    - path: findings/code/two-70-minute-variables/catalog.csv
      label: Coordinates, identifiers and periods for both stars
    - path: findings/code/two-70-minute-variables/peaks.csv
      label: Full and split period searches
    - path: findings/code/two-70-minute-variables/README.md
      label: Archive links and data selection
    - path: findings/code/two-70-minute-variables/verify.py
      label: Reproduce the measurements and figure
    - path: findings/code/two-70-minute-variables/J1039.csv
      label: J1039 photometry
    - path: findings/code/two-70-minute-variables/J1210.csv
      label: J1210 photometry
  data_inputs: Derived Gaia DR4 G and ZTF time series with fitting uncertainties.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu with AI assistance for analysis and writing
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and IRSA ZTF light curves
  usage_rules: Derived measurements with survey and archive credits.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR4 classifier features and Gaia DR3 variability tables
    - VSX, Chen et al. 2020 and ASAS-SN via VizieR
    - Selected Skydex and Zenodo tables by Gaia identifier
  result: Gaia flags both stars as possible Delta Scuti or SX Phoenicis variables. I did not find these periods in the external tables checked. Alias coverage is incomplete. I make no priority claim.
reported_to: not yet
---
## Plain-language summary

Two faint stars brighten and fade about every 70 minutes. Both show the same timing in Gaia and ground-based green light. The evidence is stronger for J1039, where red light also gives the same period.

## Introduction

Both stars have Gaia G magnitudes near 20. The frequencies used in the [Gaia DR4](https://gea.esac.esa.int/archive/) classifier correspond to periods near 193 and 188 minutes. I checked which cycles recur in [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) observations. The positions and identifiers of both stars are in the attached catalog.

## Methods

I searched each main series independently from 0.002 to 80 cycles per day with a weighted floating-mean Lomb–Scargle periodogram. I refined the ten highest local peaks and repeated the search in chronological halves. These stars were selected after a wider search. The peak values give no survey-wide false-alarm probability.

## Results

| Star | Gaia G (min) | ZTF g (min) | ZTF r (min) |
| --- | ---: | ---: | ---: |
| J1039+3916 | 70.289698 | 70.289759 | 70.289903 |
| J1210+0944 | 70.465167 | 70.465071 | 19.527097 |

For J1039, all four halves of the main green and red series favor 70.28949 to 70.29020 minutes. The fitted peak-to-peak variations are 0.393 mag in green and 0.301 mag in red. The second Gaia half favors 24.176 minutes. A smaller ZTF field supports the green fit but gives a worse fit than a constant in red.

For J1210, 67 Gaia and 147 green measurements give full-series periods within 0.006 second of each other. This difference compares peak locations. Neither green half independently favors this cycle. The 126 red measurements give only 0.077 of the weighted variance explained at the Gaia frequency.

## Discussion

The shorter cycles explain more Gaia variance than the classifier frequencies in both stars. Continuous high-speed photometry would test J1210 in particular. The similar periods alone do not establish a shared pulsation mode or physical class.
