---
id: slltne3
name: SLLTNE3
short_description: "SLLTNE3: a faint icy world in the Kuiper belt, found in old images and followed from 2015 to 2018"
claim: "SLLTNE3 is a trans-Neptunian object candidate in public DECam images, measured at 17 positions on 9 nights in 2015, 2016 and 2018. One orbit fits them all: barycentric a = 45.95 au, e = 0.081, i = 11.66°. We found no counterpart in the catalogues and published lists we searched."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-27"
viewer: solar-orbit
coords:
  ra_deg: 219.577062
  dec_deg: -16.685300
  epoch_mjd: 57137.304180
identifiers:
  - "SLLTNE3 (MPC trkSub)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltne3/motion1.webp
    label: "2015-04-25 · 07:18 UTC · DECam VR, 300 s"
    crosshair: [0.425, 0.526]
  - src: findings/assets/slltne3/motion2.webp
    label: "2015-04-25 · 08:07 UTC · DECam VR, 300 s · the bright streak is a cosmic ray"
    crosshair: [0.500, 0.500]
  - src: findings/assets/slltne3/motion3.webp
    label: "2015-04-25 · 08:57 UTC · DECam VR, 300 s"
    crosshair: [0.580, 0.465]
  - src: findings/assets/slltne3/motion_rgb.webp
    label: "The three images combined: stars stay white, SLLTNE3 appears as red, green and blue dots at the centre"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 45.95 au · e 0.081 · i 11.66°"
    dim: "barycentric · perihelion 42.2 au"
  - label: distance
    value: "42.4 au from the Sun in 2016"
    dim: "about 80 to 190 km across, for a reflectivity of 20% to 4%"
  - label: observations
    value: "17 positions on 9 nights, 2015 to 2018"
    dim: "3 oppositions · magnitude about 24.0"
  - label: MPC
    value: "submitted, no designation yet"
    dim: "27 December 2026"
viewer_data:
  export_pill: "SLLTNE3 · Kuiper belt · archival DECam"
  el:
    a: 46.24322
    e: 0.08684
    i: 11.63656
    node: 227.83581
    peri: 338.24302
    M0: 14.58793
    n: 0.003134238
    epoch: 2457505.7543
  obs_jd:
  - 2457137.804180
  - 2457137.838690
  - 2457137.873160
  - 2457138.800020
  - 2457138.869820
  - 2457194.551680
  - 2457195.549980
  - 2457197.493100
  - 2457197.563810
  - 2457454.851790
  - 2457454.853860
  - 2457504.720411
  - 2457505.683600
  - 2457505.754300
  - 2457505.826600
  - 2458250.643530
  - 2458250.665486
reproduce:
  command: null
  files:
    - path: findings/code/slltne3/positions.csv
      label: "The 17 positions, with uncertainties"
    - path: findings/code/slltne3/orbit.json
      label: "Orbit, uncertainties and state vector"
    - path: findings/code/slltne3/night_tests.csv
      label: "Expected and measured signal on four nights"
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
    - "Skydex positions and orbits, including the GCT survey"
    - "Published lists of Cerati and Giorgi"
  result: "No match found."
reported_to: "MPC, 27 December 2026, submission 2026-12-27T14:58:46.978_0000CSUR. Receipt only, no designation yet."
---

## Plain-language summary

SLLTNE3 is a faint icy body in the Kuiper belt, beyond Neptune. It is about 42 times farther from the Sun than Earth is. I found it in public images taken for other projects, and followed it across three years.

## Introduction

I searched one field near the ecliptic that the Dark Energy Camera in Chile observed all night on 25 and 26 April 2016. SLLTNE3 is also listed in my [main catalogue](https://skydex.org/decam-archive-32-tnos-landi), which holds all my candidates. It is the same object, not a second one.

## Methods

I added up the images of each night along many possible motions and looked for a faint source moving at the speed of a distant object. I then searched public images of March 2016 and of April and June 2015 for the same object, and fitted one orbit with the Sun and planets. Positions are measured against Gaia stars.

This search tries many combinations, so a chance link is possible. I made three checks:

- **A known object.** The same steps recovered the known object 2003 HD57 without using its orbit.
- **One night left out.** For each of the five nights in 2015, I fitted the orbit without that night. The sources of that night lay within about 2 sigma of the prediction. Shifting the prediction to 400 random places gave as many matches 0 to 6 times, depending on the night.
- **A later year.** I chose five nights in advance that the link had never used. Only one of them, 11 May 2018, had usable images of the right place.

## Results

- **Orbit:** a 45.951 ± 0.005 au, e 0.0809 ± 0.0002, i 11.657°, chi-squared 29.8 for 28 degrees of freedom. These errors assume that every position belongs to the object.
- **May 2018:** two exposures 32 minutes apart each show a source within 0.4" of the prediction, with signal-to-noise 5.4 and 6.0. Nothing is seen at either place in the other exposure, so the source moved as expected.
- **Brightness:** about magnitude 24.0. The signal measured in June 2015 and May 2018 agrees with this value.

## Discussion

- **My own test was narrowly missed.** I had asked for a Bayes factor above 200 on nights never used before. The 2018 night gave 198. A second random draw of the comparison positions gave about 1,070, so the number itself is uncertain. I count the test as not passed, and SLLTNE3 stays a candidate.
- **What could be wrong:** the object is probably real, but one or more of the faint 2015 positions could belong to something else. The test with one night left out makes this unlikely.
- **Next test:** images from another year, with at least three exposures in one night.

## Names and citation
Names: SLLTNE3 (MPC trkSub).

To cite this entry: Landi, S. (2026), "SLLTNE3: a faint icy world in the Kuiper belt, found in old images and followed from 2015 to 2018", Skydex, https://skydex.org/slltne3

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.

## Corrections

- 2026-12-27: added the link to the main catalogue.
- 2026-12-27: added the submission to the Minor Planet Center. Positions and orbit are unchanged.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.
