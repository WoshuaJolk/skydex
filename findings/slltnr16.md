---
id: slltnr16
name: SLLTNR16
short_description: "SLLTNR16: a Kuiper belt object that goes around the Sun four times while Neptune goes around five times"
claim: "SLLTNR16 is a trans-Neptunian object candidate with a barycentric semi-major axis of 34.87 au. Its best-fit orbit and 10 orbits drawn from the fit uncertainty all librate in the 5:4 resonance with Neptune for 10 million years."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-25"
viewer: solar-orbit
coords:
  ra_deg: 211.625791
  dec_deg: -13.998151
  epoch_mjd: 56777.058690
identifiers:
  - "SLLTNR16 (MPC trkSub)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltnr16/motion1.webp
    label: "2015-04-25 · 03:37 UTC · DECam VR"
    crosshair: [0.402, 0.534]
  - src: findings/assets/slltnr16/motion2.webp
    label: "2015-04-25 · 04:27 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/slltnr16/motion3.webp
    label: "2015-04-25 · 05:16 UTC · DECam VR"
    crosshair: [0.595, 0.470]
  - src: findings/assets/slltnr16/motion_rgb.webp
    label: "The three images combined: stars stay white, SLLTNR16 appears as red, green and blue dots"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 34.87 au · e 0.068 · i 2.37°"
    dim: "barycentric · perihelion 32.5 au · uncertainty on a 0.003 au"
  - label: resonance
    value: "5:4 with Neptune"
    dim: "11 of 11 simulated orbits librate for 10 million years"
  - label: observations
    value: "22 positions on 8 nights, 2014 to 2016"
    dim: "3 oppositions · median mag 23.8"
  - label: MPC
    value: "submitted, no designation yet"
    dim: "25 to 27 December 2026"
viewer_data:
  export_pill: "SLLTNR16 · 5:4 resonance · archival DECam"
  el:
    a: 34.9046
    e: 0.065683
    i: 2.36858
    node: 7.09742
    peri: 306.18792
    M0: 268.65358
    n: 0.004779474
    epoch: 2456779.259118
  obs_jd:
  - 2456777.558690
  - 2456777.593186
  - 2456778.511576
  - 2456778.545986
  - 2456778.580793
  - 2456781.528878
  - 2456781.563999
  - 2456781.598404
  - 2457137.651212
  - 2457137.685665
  - 2457137.720047
  - 2457137.754551
  - 2457138.681242
  - 2457138.750403
  - 2457452.871653
  - 2457509.712633
  - 2457509.715841
  - 2457509.719046
  - 2457509.722270
  - 2457511.744981
  - 2457511.751365
  - 2457511.757748
reproduce:
  command: "python3 findings/code/slltnr16/resonance.py 10"
  files:
    - path: findings/code/slltnr16/positions.csv
      label: "The 22 positions, with uncertainties and MPC submission IDs"
    - path: findings/code/slltnr16/states.json
      label: "Starting states: giant planets, best-fit orbit and 10 clones"
    - path: findings/code/slltnr16/resonance.py
      label: "Resonance test"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, and Gaia DR3"
credit:
  observed_by: "Observers of the public DECam programmes"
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
    - "Skydex positions and orbits, including the 559 objects of the GCT survey"
    - "Published lists of Cerati and Giorgi"
  result: "No match found."
reported_to: "MPC, 25 to 27 December 2026. Receipts only, no designation yet."
---

## Plain-language summary

SLLTNR16 is an icy body just outside the orbit of Neptune. It goes around the Sun four times while Neptune goes around five times. This rhythm helps keep the two apart.

## Introduction

I found SLLTNR16 in old public images from the Dark Energy Camera in Chile. It is one of the [32 candidates](https://skydex.org/decam-archive-32-tnos-landi) in my list. This page adds its motion in the images and its relation to Neptune.

## Methods

I measured 22 positions against Gaia stars and fitted one orbit with the Sun and planets. I drew 10 more orbits from the uncertainty of the fit. I then followed all 11 for 10 million years with the four giant planets, adding the mass of the inner planets to the Sun.

An object is in a 5:4 resonance if the angle 5λ − 4λ(Neptune) − ϖ swings around a value and never takes all values. Here λ is the mean longitude and ϖ the longitude of perihelion. I sampled it every 1,000 years and split the run into 20 windows of 0.5 million years. A window counts if the angle leaves a gap wider than 20°. Centres and half-widths are medians over the windows. The integrator is WHFast (REBOUND) with a 180-day step.

## Results

- **Orbit:** a 34.873 ± 0.003 au, e 0.0679, i 2.373°, chi-squared 44.2 for 38 degrees of freedom.
- **Resonance:** the angle swings around 180°, with a half-width of 32° for the best fit and 29 to 37° for all 11 orbits. All 11 orbits librate in every window. Over the full 10 million years, each leaves at least 281° never visited.
- **Range:** the semi-major axis of the best fit stays between 34.83 and 34.94 au.

The 5:4 is a narrow resonance close to Neptune.

## Discussion

- **Still a candidate:** the Minor Planet Center has the positions but has not given a designation.
- **Limits of the test:** 10 orbits sample the uncertainty of the fit but not possible systematic errors in the positions. Ten million years is short compared with the age of the Solar System, so this does not show that the resonance is ancient.
- **Next test:** new positions in 2027 would extend the 2.0-year record.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.

## Names and citation
Names: SLLTNR16 (MPC trkSub).

To cite this entry: Landi, S. (2026), "SLLTNR16: a Kuiper belt object that goes around the Sun four times while Neptune goes around five times", Skydex, https://skydex.org/slltnr16

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
