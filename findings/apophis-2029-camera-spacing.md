---
id: apophis-2029-camera-spacing
name: How far apart should cameras be to catch Apophis hiding a star in 2029?
short_description: For 60 bright stars, a model favors much closer spacing to measure the asteroid’s silhouette than to catch one dip.
claim: In an ideal nine-camera model for 60 possible stellar occultations by Apophis, the best tested spacing for three 30 ms chords changes from 40 to 125 metres as the projected diameter increases from 250 to 430 metres.
claim_type: prediction
kind: near-Earth asteroid occultation forecast
uat:
- Asteroid occultation
- Stellar occultation
- Near-Earth objects
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/apophis-2029-camera-spacing/main.webp
  cutout_label: Model shadow of Apophis passing in front of Gamma Hydrae on 13 April 2029 UTC. The marker is enlarged. The line is a coarse track over Natural Earth geography. A fresh topocentric solution is needed before choosing any site.
  crosshair: false
  figure: findings/assets/apophis-2029-camera-spacing/detail.webp
  figure_caption: Nine cameras across the nominal track. The two curves give the median chance of at least one or at least three usable timings under the same random displacement. Only formal orbit uncertainty is included.
summary_rows:
- label: Hipparcos stars tested
  value: 61,701
- label: Strict land examples
  value: '60'
- label: Median central duration
  value: 49.7 ms
- label: Best spacing at 340 m width
  value: 85 m for three chords
reproduce:
  command: python3 -B findings/code/apophis-2029-camera-spacing/verify.py
  data_inputs: Motion and uncertainty projections for 60 stars from JPL Horizons. Hipparcos and geographic selection queries, observer samples and the camera-spacing grid are included.
  files:
  - path: findings/code/apophis-2029-camera-spacing/README.md
    label: Methods, source links and full replay
  - path: findings/code/apophis-2029-camera-spacing/verify.py
    label: Offline checks
  - path: findings/code/apophis-2029-camera-spacing/figures.py
    label: Recreate the two panels
  - path: findings/code/apophis-2029-camera-spacing/refine.csv
    label: Durations, uncertainties and offsets at 60 samples
  - path: findings/code/apophis-2029-camera-spacing/spacings.csv
    label: 378 combinations of width, duration and spacing
  - path: findings/code/apophis-2029-camera-spacing/shortlist.csv
    label: All 756 bright-star cases in the broad sample
  - path: findings/code/apophis-2029-camera-spacing/astro.py
    label: astro.py
  - path: findings/code/apophis-2029-camera-spacing/design.py
    label: design.py
  - path: findings/code/apophis-2029-camera-spacing/event.py
    label: event.py
  - path: findings/code/apophis-2029-camera-spacing/fetch_inputs.py
    label: fetch_inputs.py
  - path: findings/code/apophis-2029-camera-spacing/geofig.py
    label: geofig.py
  - path: findings/code/apophis-2029-camera-spacing/metrics.py
    label: metrics.py
  - path: findings/code/apophis-2029-camera-spacing/network.py
    label: network.py
  - path: findings/code/apophis-2029-camera-spacing/observer.json
    label: observer.json
  - path: findings/code/apophis-2029-camera-spacing/paths.csv
    label: paths.csv
  - path: findings/code/apophis-2029-camera-spacing/replay.py
    label: replay.py
  - path: findings/code/apophis-2029-camera-spacing/sample.py
    label: sample.py
  - path: findings/code/apophis-2029-camera-spacing/seeds.csv
    label: seeds.csv
  - path: findings/code/apophis-2029-camera-spacing/sources.json
    label: sources.json
  - path: findings/code/apophis-2029-camera-spacing/spacings.py
    label: spacings.py
  - path: findings/code/apophis-2029-camera-spacing/stars_hip.py
    label: stars_hip.py
  - path: findings/code/apophis-2029-camera-spacing/summarize.py
    label: summarize.py
credit:
  observed_by: ESA Hipparcos mission and observers contributing to the JPL Apophis orbit. Geography from Natural Earth.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe. Motion and uncertainty projections for 60 stars from JPL Horizons.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Hipparcos and JPL Horizons
  release: NASA HEASARC Hipparcos, JPL solution 220 and Natural Earth country polygons.
  usage_rules: Public catalog and ephemeris queries with hashes. Natural Earth public-domain geography. Figures show a model.
known_check:
  date: '2026-12-29'
  sources:
  - Skydex Apophis reports
  - NASA HEASARC Hipparcos
  - JPL Horizons
  - Published Apophis occultation work
  result: Apophis occultations and the 2029 flyby are known. The analysis concerns camera placement under different projected widths. It does not establish priority for an event or a predicted path.
reported_to: not yet
---

## Plain-language summary

During the safe 13 April 2029 flyby, asteroid 99942 Apophis could briefly hide bright stars. One camera might catch a dip. Several cameras at different distances from the shadow's center could trace the asteroid's outline. In our model, spacing them for the best chance of catching one dip can make it impossible to record three useful ones.

## Introduction

A chord is the line across the silhouette traced by one observer. The length follows from how long the star disappears and how quickly the shadow moves. [Occultations have already helped constrain Apophis's orbit](https://doi.org/10.1088/1674-4527/aec8bd). This test asks how to distribute nine cameras when the object's projected width is uncertain.

## Methods

We screened 61,701 Hipparcos stars over 48 hours starting 13 April UTC. For 60 stars the shadow crossed modeled land with the Sun below −18°, the star above 30°, a combined-light drop of at least 0.2 magnitudes and a central duration of at least 30 milliseconds for a 340 m disk.

We queried [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) at one sample location per star. We projected the orbit uncertainty across the track and integrated the chance that a common shift leaves one or three cameras with at least 30 milliseconds of obscuration.

## Results

At one sample point in Australia, Gamma Hydrae gives a possible central duration of 182 milliseconds. The samples for Pollux and Regulus give only 45 and 49 milliseconds.

For a 340 m disk, 240 m spacing gives a median 98.6% chance of at least one qualifying chord and zero chance of three. On a 5 m grid, 85 m spacing maximizes the median chance of three at 52.8%. That peak moves to 40 m for a 250 m disk and 125 m for a 430 m disk.

## Discussion

These are ideal projected spacings after centering on an updated track. At 56 of 60 coarse sample locations the refined offset already exceeds the assumed radius. Real campaigns need improved stellar astrometry, a rotating shape model, local terrain checks and cameras fast enough to resolve the dip. The sample coordinates cannot guide deployment.
