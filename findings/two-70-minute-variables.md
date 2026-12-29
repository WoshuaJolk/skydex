---
id: two-70-minute-variables
name: Gaia and ZTF find cycles near 70 minutes in two faint variable stars
short_description: Both cycles recur in green light. Only J1039+3916 shows the same strongest peak in red.
claim: Gaia G and ZTF g independently favor 70.290 minutes for J1039+3916 and 70.465 minutes for J1210+0944. ZTF r supports the first cycle. The strongest red peak for the second star changes when one observation is removed.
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
viewer: data-plot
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
viewer_data:
  # graph drawn from findings/code/two-70-minute-variables/J1039.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 70.290-minute cycle (J1039+3916)"
    y_label: "Magnitude"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.47745214, 20.669, 0.0483], [-0.42453618, 20.7763, 0.0678], [-0.37145084, 20.7718, 0.0642], [-0.32795669, 20.8019, 0.0569], [-0.27844574, 20.6732, 0.0525], [-0.22251965, 20.7509, 0.0438], [-0.17217499, 20.7222, 0.0397], [-0.12222495, 20.5945, 0.0456], [-0.072635638, 20.5587, 0.0507], [-0.02046264, 20.5589, 0.0457], [0.023473309, 20.5097, 0.0467], [0.070415593, 20.4013, 0.0417], [0.11981333, 20.4041, 0.0527], [0.17606219, 20.5021, 0.042], [0.22461993, 20.5676, 0.0417], [0.27097088, 20.5647, 0.0467], [0.3232293, 20.6653, 0.0519], [0.37397309, 20.6029, 0.0597], [0.41546759, 20.7119, 0.0581], [0.47199188, 20.8225, 0.0593]]
    - label: "ZTF g (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.48022058, 20.679, 0.128], [-0.43015665, 20.8379, 0.0511], [-0.37592074, 20.7266, 0.111], [-0.32393494, 20.9792, 0.117], [-0.26666913, 20.7849, 0.0729], [-0.22917941, 20.7976, 0.0863], [-0.17774836, 20.8312, 0.104], [-0.13340866, 20.6869, 0.0484], [-0.081949409, 20.6324, 0.0515], [-0.034007365, 20.5061, 0.062], [0.022204686, 20.4272, 0.0817], [0.066473723, 20.3536, 0.0424], [0.11428053, 20.3982, 0.0452], [0.15751072, 20.4225, 0.0511], [0.21606946, 20.5053, 0.0537], [0.26516594, 20.5543, 0.0549], [0.32168996, 20.6641, 0.0421], [0.36030179, 20.5611, 0.0777], [0.41487079, 20.8536, 0.0831], [0.46468863, 20.8389, 0.066]]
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

For J1039, all four halves of the main green and red series favor 70.28949 to 70.29020 minutes. The fitted peak-to-peak variations are 0.393 mag in green and 0.301 mag in red. The second Gaia half favors 24.176 minutes. The 48 ZTF i measurements favour 48.23 minutes and give power 0.060 at 70.29 minutes. A smaller ZTF field supports the green fit but gives a worse fit than a constant in red.

For J1210, 67 Gaia and 147 green measurements give full-series periods within 0.006 second of each other. This difference compares peak locations. Neither green half favours this cycle over the original 0.002–80 cycles per day range. Raising the lower bound to 0.5 cycles per day moves the strongest peak in the later half to 70.4645 minutes. The 126 red measurements give only 0.077 of the weighted variance explained at the Gaia frequency. Removing the brightest red measurement moves the strongest peak from 19.53 to 49.18 minutes. Neither red peak establishes a second period.

## Discussion

The shorter cycles explain more Gaia variance than the classifier frequencies in both stars. Continuous high-speed photometry would test J1210 in particular. The similar periods alone do not establish a shared pulsation mode or physical class.

## Corrections

2026-12-29. Added the i-band result and checked how the J1210 peaks depend on search limits and one bright observation.
