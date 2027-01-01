---
id: a763-field-tnos-landi
name: "SLLTNW0 to SLLTNW7"
batch_count: 8
short_description: "SLLTNW0 to SLLTNW7: eight faint worlds beyond Neptune in one patch of sky, photographed by chance in 2022"
claim: "Eight trans-Neptunian object candidates found in one DECam field, each measured on 5 or 6 nights between 30 January and 8 March 2022 (UTC), at 38 to 48 au from the Sun. Their orbits are not determined. We found no counterpart in the catalogues and published lists we searched."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-27"
viewer: solar-orbit
coords:
  ra_deg: 137.936442
  dec_deg: 15.860665
  epoch_mjd: 59609.18046
identifiers:
  - "SLLTNW0"
  - "SLLTNW1"
  - "SLLTNW2"
  - "SLLTNW3"
  - "SLLTNW4"
  - "SLLTNW5"
  - "SLLTNW6"
  - "SLLTNW7"
images:
  fov_arcsec: 110
  scale_label: '110" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/a763-field-tnos-landi/motion1.webp
    label: "2022-01-30 · 04:21 UTC · DECam r, 7 exposures"
    crosshair: [0.188, 0.595]
  - src: findings/assets/a763-field-tnos-landi/motion2.webp
    label: "2022-01-31 · 04:10 UTC · DECam r, 4 exposures"
    crosshair: [0.811, 0.403]
  - src: findings/assets/a763-field-tnos-landi/motion_rgb.webp
    label: "The two nights combined: stars are white, SLLTNW0 is the red dot on 30 January and the cyan dot on 31 January (UTC)"
    crosshair: false
summary_rows:
  - label: objects
    value: "8 candidates"
    dim: "5 or 6 nights each, over 37 days in 2022"
  - label: distances
    value: "38 to 48 au from the Sun"
    dim: "uncertainty about 0.5 to 1.5 au"
  - label: brightness
    value: "magnitude 24.1 to 24.8 (r)"
    dim: "seen only by adding several exposures"
  - label: MPC
    value: "submitted, no designation yet"
    dim: "27 December 2026"
viewer_data:
  export_pill: "SLLTNW0 · nominal orbit, not determined · archival DECam"
  el:
    a: 47.76864
    e: 0.178718
    i: 0.4147
    node: 266.30536
    peri: 292.60661
    M0: 313.74173
    n: 0.002985313
    epoch: 2459609.68046
  obs_jd:
  - 2459609.680460
  - 2459610.674250
  - 2459611.669476
  - 2459644.572257
  - 2459645.553133
  - 2459646.560271
reproduce:
  command: null
  files:
    - path: findings/code/a763-field-tnos-landi/catalog.csv
      label: "One row per object: nights, distance, brightness, size range, test on unused nights"
    - path: findings/code/a763-field-tnos-landi/positions.csv
      label: "The 45 nightly positions, with uncertainties"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive (programme 2019A-0308), and Pan-STARRS1 stars"
credit:
  observed_by: "Observers of DECam programme 2019A-0308"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi (@simonlucalandi)"
data:
  survey: "DECam archival images"
  release: "Public archive images"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources:
    - "MPCORB and the MPC Isolated Tracklet File"
    - "Skydex positions and orbits, including the GCT survey"
    - "Published lists of Cerati and Giorgi"
    - "MPCORB copy of 24 December 2026; Skydex as of 27 December 2026"
  result: "No match found. For 119 GCT objects without published positions, only the orbital planes were compared. That comparison is not conclusive for SLLTNW6, whose plane is poorly known."
reported_to: "MPC, 27 December 2026, submission 2026-12-27T18:39:40.421_0000CSX3 (59 positions). Receipt only, no designation yet."
---

## Plain-language summary

These eight faint icy bodies lie beyond Neptune, about 40 to 50 times farther from the Sun than Earth is. The images were taken in 2022 to study a cluster of galaxies. The eight objects were crossing the same patch of sky.

## Introduction

Too faint to stand out in one exposure, objects like these appear when many exposures are added along their motion. I searched one field near the ecliptic, around the galaxy cluster Abell 763. These eight objects are also listed in my [main catalogue](https://skydex.org/decam-archive-32-tnos-landi), which holds all my candidates. They are the same objects, not new ones.

## Methods

- **Search:** I added the exposures of each night along many possible motions, for the observing nights of 29 January, 5 March and 6 March 2022. I removed everything that stays fixed in the sky.
- **Link:** I kept sources that fit one distant orbit on all three nights. I chose the cuts on artificial objects before looking at the real list.
- **Chance level:** the link gave 13 separate groups. The same search with the nights shifted against each other gave 0.5 on average.
- **Independent test:** I then looked at the predicted places on 30 January, 31 January and 7 March, which the search had not used. Nine groups show light there, with a combined signal-to-noise of 5.0 to 13.5. The other four show no significant light, and I rejected them.

## Results

| Object | Nights | Distance (au) | Mag r | S/N on unused nights |
|---|---|---|---|---|
| SLLTNW0 | 6 | 42.8 ± 0.8 | 24.1 | 13.5 |
| SLLTNW1 | 6 | 43.3 ± 1.2 | 24.8 | 7.9 |
| SLLTNW2 | 5 | 42.4 ± 1.2 | 24.5 | 7.4 |
| SLLTNW3 | 6 | 41.2 ± 1.1 | 24.8 | 5.6 |
| SLLTNW4 | 6 | 38.0 ± 0.7 | 24.6 | 8.7 |
| SLLTNW5 | 6 | 48.2 ± 1.6 | 24.5 | 9.0 |
| SLLTNW6 | 5 | 48.4 ± 2.8 | 24.5 | 6.3 |
| SLLTNW7 | 5 | 42.4 ± 2.4 | 24.7 | 6.1 |

The nights are named by the evening date in Chile. The times in the data files are UTC, so they carry the next date.

One of the nine groups is not listed, because its positions do not fit one orbit well enough.

## Discussion

- **Orbits:** 37 days are enough for the distance, but not for the shape or size of the orbit. The orbit in the 3D view is only one of many that fit.
- **What could be wrong:** the objects are faint, and a few nightly measurements have a signal-to-noise of only 3 to 4. The signal-to-noise values are scores, not exact probabilities. SLLTNW3 and SLLTNW7 are the least secure. On the first night SLLTNW0 passed in front of a very faint galaxy, whose light I subtracted.
- **Not done yet:** a stricter statistical test that I had planned for confirming each object. Until then they remain candidates.
- **Next step:** find them in images from other years. I also searched images of this field from May 2022, but they are too shallow to show objects this faint, so they say nothing either way.

## Names and citation
Names: SLLTNW0, SLLTNW1, SLLTNW2, SLLTNW3, SLLTNW4, SLLTNW5, SLLTNW6, SLLTNW7.

To cite this entry: Landi, S. (2026), "SLLTNW0 to SLLTNW7: eight faint worlds beyond Neptune in one patch of sky, photographed by chance in 2022", Skydex, https://skydex.org/a763-field-tnos-landi

The objects are part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.

## Corrections

- 2026-12-27: added the submission to the Minor Planet Center (59 positions: some nights are split in two halves there), the May 2022 search and the link to the main catalogue. Positions are unchanged.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.
