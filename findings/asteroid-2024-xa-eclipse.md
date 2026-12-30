---
id: asteroid-2024-xa-eclipse
name: Earth hid the Sun from asteroid 2024 XA for nearly 23 minutes, an orbit model suggests
short_description: The model gives a 5.6-second sunrise. The last optical report in the search came 230 seconds before totality.
claim: A JPL Horizons reconstruction puts near-Earth asteroid 2024 XA inside Earth’s umbra for 1,373 seconds on 1 December 2024. All 512 sampled orbits give a total eclipse in the same geometric model.
claim_type: analysis
kind: near-Earth asteroid eclipse reconstruction
uat:
- Near-Earth objects
- Eclipses
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/asteroid-2024-xa-eclipse/main.webp
  cutout_label: Model view from 2024 XA as the Sun emerges from behind Earth on 1 December 2024. The pale ring marks the Sun. The blue edge marks Earth. Time runs from the end of totality. The view rotates to keep the centers horizontal and omits
    the atmosphere.
  crosshair: false
  figure: findings/assets/asteroid-2024-xa-eclipse/detail.webp
  figure_caption: Predicted durations for four past flybys with a spherical Earth of radius 6,371 km. Every case remained a total eclipse in 512 orbital draws. Duration is geometric. No light curve was detected.
summary_rows:
- label: Totality at the asteroid
  value: 22 min 53 s
- label: Modeled sunrise
  value: 5.6 s
- label: Flybys screened
  value: 2,124
- label: Orbit samples for 2024 XA
  value: '512'
reproduce:
  command: python3 -B findings/code/asteroid-2024-xa-eclipse/verify.py
  data_inputs: Geometric eclipse calculations based on 43 JPL Horizons trajectories. The package includes every selected vector series, covariance draws, archive times and source queries.
  files:
  - path: findings/code/asteroid-2024-xa-eclipse/README.md
    label: Methods, source links and full replay
  - path: findings/code/asteroid-2024-xa-eclipse/verify.py
    label: Offline checks
  - path: findings/code/asteroid-2024-xa-eclipse/figures.py
    label: Recreate the two panels
  - path: findings/code/asteroid-2024-xa-eclipse/eclipses.csv
    label: Contact times and sensitivity to Earth radius
  - path: findings/code/asteroid-2024-xa-eclipse/observations.csv
    label: ESA NEOCC optical timestamps near the events
  - path: findings/code/asteroid-2024-xa-eclipse/sensitivity.csv
    label: Orbit sample results including the nominal solutions
  - path: findings/code/asteroid-2024-xa-eclipse/scan.csv
    label: Geometric screen for 2,124 flybys
  - path: findings/code/asteroid-2024-xa-eclipse/catalog.py
    label: catalog.py
  - path: findings/code/asteroid-2024-xa-eclipse/design.py
    label: design.py
  - path: findings/code/asteroid-2024-xa-eclipse/eclipse.py
    label: eclipse.py
  - path: findings/code/asteroid-2024-xa-eclipse/fetch.py
    label: fetch.py
  - path: findings/code/asteroid-2024-xa-eclipse/propagate.py
    label: propagate.py
  - path: findings/code/asteroid-2024-xa-eclipse/read.py
    label: read.py
  - path: findings/code/asteroid-2024-xa-eclipse/refine.py
    label: refine.py
  - path: findings/code/asteroid-2024-xa-eclipse/scout.py
    label: scout.py
  - path: findings/code/asteroid-2024-xa-eclipse/screen-input.csv
    label: screen-input.csv
  - path: findings/code/asteroid-2024-xa-eclipse/sol0.json
    label: sol0.json
  - path: findings/code/asteroid-2024-xa-eclipse/sol1.json
    label: sol1.json
  - path: findings/code/asteroid-2024-xa-eclipse/sol2.json
    label: sol2.json
  - path: findings/code/asteroid-2024-xa-eclipse/sol3.json
    label: sol3.json
  - path: findings/code/asteroid-2024-xa-eclipse/sources.json
    label: sources.json
  - path: findings/code/asteroid-2024-xa-eclipse/tests.py
    label: tests.py
  - path: findings/code/asteroid-2024-xa-eclipse/uncertainty.csv
    label: uncertainty.csv
  - path: findings/code/asteroid-2024-xa-eclipse/vectors0.json
    label: vectors0.json
  - path: findings/code/asteroid-2024-xa-eclipse/vectors1.json
    label: vectors1.json
  - path: findings/code/asteroid-2024-xa-eclipse/vectors2.json
    label: vectors2.json
  - path: findings/code/asteroid-2024-xa-eclipse/vectors3.json
    label: vectors3.json
  - path: findings/code/asteroid-2024-xa-eclipse/vectors4.json
    label: vectors4.json
credit:
  observed_by: Observers contributing to JPL Small-Body Database solutions and ESA NEOCC optical observation records.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe. Geometric eclipse calculations based on 43 JPL Horizons trajectories.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JPL Horizons, SBDB, CNEOS and ESA NEOCC
  release: Solar System Dynamics API, DE440s, Horizons geometric states and ESA RWO records, December 2026.
  usage_rules: Public NASA/JPL and ESA archive queries with source links. Derived data, selected vectors and a model animation.
known_check:
  date: '2026-12-29'
  sources:
  - Skydex
  - JPL Horizons and SBDB
  - ESA NEOCC
  - OpenAlex
  - Crossref
  result: The asteroid and the eclipse method are known. Earlier predictions for individual encounters may exist. No priority claim is made.
reported_to: not yet
---

## Plain-language summary

On 1 December 2024, the Sun would have disappeared behind Earth for almost 23 minutes as seen from asteroid 2024 XA. The return of direct sunlight would have taken only about six seconds. These times come from the asteroid's calculated trajectory. The last optical measurement we found came almost four minutes before totality.

## Introduction

An asteroid can pass through Earth's shadow during a close flyby. The apparent sizes of Earth and the Sun determine whether the asteroid sees a partial or a total eclipse. [Earlier work on eclipse prediction](https://doi.org/10.48550/arXiv.astro-ph/0509830) describes how observations of the transition could constrain an orbit. We looked for historical cases with fast transitions and checked whether observations covered them.

## Methods

We screened 2,124 flybys from the [JPL close approach database](https://ssd-api.jpl.nasa.gov/doc/cad.html). For 43 cases we interpolated JPL Horizons positions and velocities. We computed the apparent disks from each asteroid, allowed for light travel and solved for the times their edges touched.

For four cases we propagated 512 orbital samples each from JPL covariance matrices. We searched [ESA NEOCC](https://neo.ssa.esa.int/) optical records for observations near the model times.

## Results

The nominal model gives 32 total eclipses, including 30 in the past. It gives a partial eclipse for the comparison object 2012 XE54.

For 2024 XA, totality runs from approximately 09:21:57 to 09:44:50 UTC at the asteroid. The Sun takes 17.5 seconds to disappear and 5.6 seconds to emerge. The middle 95% of orbital draws give durations of 1,372.46 to 1,372.93 seconds. Increasing Earth's effective radius by 50 km adds about 13 seconds, much more than the spread from orbit uncertainty.

## Discussion

All 23 optical timestamps found within a day of this event precede totality. A missing measurement cannot confirm dimming. Refraction and scattered light could alter the transitions. The model makes no claim about surface cooling. The search has different past and future distance cuts and can miss events, so these counts cannot establish a rate.
