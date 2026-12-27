---
id: peyton-survey-11-new-lights-reticulum
name: Peyton-4524 (Roman J034910.74-583958.3)
batch_count: 18
short_description: '18 new lights beside galaxies, not there in 2024: possible supernovae in Roman pictures of November 11, 2026'
claim: '18 star-like lights in Roman F146 pictures of November 11, 2026 (magnitude 23.6 to 24.8) that Euclid did not see at the same places in June and July 2024. Each lies on or close to a galaxy, and they may be supernovae: 6 stronger, 7 fair and 5 weaker candidates. The 8 in places that Roman visited more than once show in more than one visit. Another 23 new lights without a likely home galaxy all lie in places visited only once and come in groups, so they were probably made in the telescope. They are listed apart. No spectra, one filter, one date.'
claim_type: new discovery
status: candidate
kind: supernova-candidates
uat:
- Supernovae
- Transient sources
- Time domain astronomy
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4524-2024.webp
    label: Peyton-4524 · 2024 · Euclid VIS · 5.2" wide (N up, E left)
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4524-2026.webp
    label: Peyton-4524 · 2026 · Roman F146 · 5.2" wide (N up, E left)
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4517-2024.webp
    label: Peyton-4517 · 2024 · Euclid VIS · 5.2" wide (N up, E left)
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4517-2026.webp
    label: Peyton-4517 · 2026 · Roman F146 · 5.2" wide (N up, E left)
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4531-2024.webp
    label: Peyton-4531 · 2024 · Euclid VIS · 5.2" wide (N up, E left)
  - src: findings/assets/peyton-survey-11-new-lights-reticulum/peyton-4531-2026.webp
    label: Peyton-4531 · 2026 · Roman F146 · 5.2" wide (N up, E left)
  crosshair: false
  fov_arcsec: 5.2
  blink_surveys: []
  scale_label: null
  figure: findings/assets/peyton-survey-11-new-lights-reticulum/nine-new-lights.webp
  figure_caption: 'Nine of the new lights: Euclid''s visible and infrared pictures of 2024, and Roman''s of 2026.'
coords:
  ra_deg: 57.294774
  dec_deg: -58.666201
  epoch_mjd: 61355.0
identifiers:
- Peyton-4514 to Peyton-4531
- Peyton-4514 = Roman J033800.40-624118.8
- Peyton-4515 = Roman J033858.61-624729.8
- Peyton-4516 = Roman J034147.58-632038.5
- Peyton-4517 = Roman J034300.37-621917.5
- Peyton-4518 = Roman J034302.63-611129.9
- Peyton-4519 = Roman J034307.76-614501.8
- Peyton-4520 = Roman J034442.50-614211.7
- Peyton-4521 = Roman J034556.30-622001.9
- Peyton-4522 = Roman J034607.05-630728.5
- Peyton-4523 = Roman J034750.96-583858.4
- Peyton-4524 = Roman J034910.74-583958.3
- Peyton-4525 = Roman J035024.40-600234.5
- Peyton-4526 = Roman J035342.17-594136.2
- Peyton-4527 = Roman J035354.40-581758.7
- Peyton-4528 = Roman J035449.41-590003.1
- Peyton-4529 = Roman J035506.22-590054.8
- Peyton-4530 = Roman J035528.63-585609.1
- Peyton-4531 = Roman J035903.54-572540.5
summary_rows:
- label: lead object
  value: Peyton-4524 · magnitude 23.6 · 1.3" from the middle of a spiral galaxy at z = 0.26 (from colors)
  dim: seen in three visits spread over 5 hours · absolute magnitude about −16.8 if it is there
- label: sample
  value: 18 lights · 6 stronger (4517, 4520, 4524, 4527, 4528, 4531) · 7 fair · 5 weaker
  dim: 'stronger: two or more visits, chance to lie so near to such a galaxy below 0.08'
- label: field
  value: 6.07 square degrees in Reticulum, right ascension 53.6 to 60.7, declination −64.0 to −56.9 degrees
  dim: Euclid Data Release 1, June and July 2024 · Roman commissioning program 1023, November 11, 2026, filter F146
- label: brightness
  value: absolute magnitude −15.3 to −19.4 for the 12 with a fairly narrow redshift estimate
  dim: the range of supernovae
- label: chance
  value: two or three of the ten lights seen in a single visit may lie near a galaxy by accident
  dim: and belong to the unexplained lights
- label: unexplained lights
  value: 23 more, without a likely home, all in places with one visit
  dim: 1 in 12,000 if they were lasting lights · listed with visit, detector and pixel · probably made in the telescope
- label: already listed
  value: none that we could find
  dim: no Rubin alert (ALeRCE, since December 19) within 20" · the Transient Name Server was not searched
- label: paper
  value: alphaXiv 2612.peyton-survey-11-moving-stars-new-lights
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 18 possible supernovae · Roman 2026 against Euclid 2024
  plot:
    mode: scatter
    title: How bright the new lights would be at the distance of their galaxies
    x_label: Redshift of the galaxy, from colors
    y_label: Absolute magnitude in F146
    invert_y: true
    series:
    - label: Stronger (6)
      color: '#6f8fd8'
      style: points
      points:
      - [1.12, -18.9]
      - [0.41, -17.4]
      - [0.26, -16.8]
      - [0.2, -15.3]
      - [2.73, -20.6]
      - [0.85, -18.2]
    - label: Fair (7)
      color: '#34a37b'
      style: points
      points:
      - [1.17, -18.9]
      - [1.5, -20.0]
      - [1.02, -18.6]
      - [1.05, -18.9]
      - [0.67, -18.4]
      - [0.53, -17.4]
      - [0.18, -15.7]
    - label: Weaker (5)
      color: '#f59e0b'
      style: points
      points:
      - [3.09, -20.9]
      - [2.09, -20.1]
      - [1.44, -19.4]
      - [0.9, -18.3]
      - [1.17, -19.2]
reproduce:
  command: 'See data_release_11/README.md in the repository: the notebook holds the search, the tests in the single exposures and the home galaxies'
  files:
  - path: findings/code/peyton-survey-11-new-lights-reticulum/new_lights.csv
    label: 'The 18 lights: position, magnitude, visits, home galaxy, chance, redshift'
  - path: findings/code/peyton-survey-11-new-lights-reticulum/lights_without_a_home.csv
    label: 'The 23 unexplained lights: position, magnitude, visit, detector and pixel'
  - path: findings/code/peyton-survey-11-new-lights-reticulum/l2cut.py
    label: Reads a place in the sky from Roman's single exposures
  repo: https://github.com/ogienet/peyton-survey/tree/12beae3/data_release_11
  data_inputs: 'Public archives: Roman Wide Field Instrument commissioning mosaics, source lists and single exposures (MAST); Euclid Data Release 1 mosaics and catalogs through the NASA/IPAC Infrared Science Archive'
credit:
  observed_by: Euclid (ESA, Euclid Consortium), VIS and NISP; Nancy Grace Roman Space Telescope (NASA), Wide Field Instrument, commissioning program 1023, served by the Space Telescope Science Institute; Dark Energy Survey (NSF NOIRLab, DECam)
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: Roman commissioning field in Reticulum, with Euclid Data Release 1
  release: 'Roman: first public data, December 7, 2026. Euclid: Data Release 1. Dark Energy Survey: Data Release 2'
  usage_rules: 'Roman: public archive data; please acknowledge NASA and the Space Telescope Science Institute. The pictures contain Euclid data, which are free for noncommercial use with the credit "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026" (CC BY-NC 3.0 IGO)'
known_check:
  date: '2026-12-27'
  sources:
  - Alerts of the Rubin Observatory through ALeRCE, December 19 to 27, 2026
  - All Skydex findings and their tables as of 2026-12-27, and our own earlier finds
  - 'Not checked: the Transient Name Server and SIMBAD'
  result: No earlier report found. None of 3,749 places with a Rubin alert lies within 20 arcseconds of the 18 lights.
reported_to: alphaXiv, 2026-12-27 (paper, not peer reviewed)
---

## Plain-language summary
When a star explodes, a new light appears in its galaxy for some weeks or months. NASA's Roman telescope photographed a field in the southern constellation Reticulum on November 11, 2026, and ESA's Euclid had photographed it in 2024. We looked for lights that are in the new pictures only. Eighteen of them lie on or close to a galaxy and may be such exploding stars. Another 23 lights have no galaxy nearby and are probably made in the telescope.

## Introduction
The field belongs to Roman's commissioning program 1023 and has 37 visits on one day. About a third of it was visited more than once. We compared Roman's lists of sources with Euclid's infrared and visible pictures of June and July 2024. This entry goes with the [moving stars](https://skydex.org/peyton-survey-11-moving-stars-reticulum) that came out of the same comparison.

## Methods
We started from 639 star-like sources without infrared light in Euclid's pictures and 1,326 sharp lights on larger sources, and took Euclid's picture off Roman's. Each light had to show in the single exposures, to follow the small drift of the telescope as the stars do, and to have nothing on the same detector pixels in the visits before and after. For the likely home galaxy we worked out how often a random place lies so close to a galaxy at least as bright. A light got a number if this chance is below 0.08, or if it shows in more than one visit.

## Results
Peyton-4524 is the brightest (magnitude 23.6). It lies 1.3 arcseconds from the middle of a spiral galaxy and shows in three visits. Peyton-4517 shows in four, Peyton-4531 in three, Peyton-4520, 4527 and 4528 in two. Peyton-4515 shows in two visits 7.5 hours apart, but it lies so near to the middle of its galaxy that it may be an active nucleus. All 18 are in [new_lights.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-11-new-lights-reticulum/new_lights.csv).

## Discussion
One date and one filter do not tell the type of a supernova, and there is no spectrum. The 23 lights without a home are the warning in this data set. They pass the same tests, but all lie where there was a single visit, which has a chance of 1 in 12,000 for lasting lights, and three times two of them lie in the same detector within 2 arcminutes. Where places were visited more often, the mosaics throw out what shows in one visit only. So these lights are flaws of a kind that we do not understand, or flashes of minutes to hours. If they fall at random, two or three of our ten single-visit candidates belong to them. If you know the instrument, please look at [lights_without_a_home.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-11-new-lights-reticulum/lights_without_a_home.csv). No professional astronomer has reviewed any of this. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-11-moving-stars-new-lights) has the details.

## Corrections
- 2026-12-27: first posted.
