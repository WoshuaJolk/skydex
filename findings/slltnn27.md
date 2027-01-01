---
id: slltnn27
name: "SLLTNN27 (2014 HJ209)"
short_description: "SLLTNN27 = 2014 HJ209: a Kuiper belt object that goes around the Sun once for every two turns of Neptune"
claim: "SLLTNN27 (2014 HJ209 = 2014 HZ210), a rediscovered trans-Neptunian object, has an orbit measured from 2014 to 2022, with a barycentric semi-major axis of 47.73 au. Its best-fit orbit and 10 orbits drawn from the fit uncertainty all librate in the 2:1 resonance with Neptune for 10 million years."
claim_type: recovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-25"
viewer: solar-orbit
coords:
  ra_deg: 219.138546
  dec_deg: -12.129970
  epoch_mjd: 56771.283121
identifiers:
  - "SLLTNN27 (MPC trkSub)"
  - "2014 HJ209 (MPC designation)"
  - "2014 HZ210 (MPC designation)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltnn27/motion1.webp
    label: "2014-04-30 · 03:10 UTC · DECam VR"
    crosshair: [0.418, 0.529]
  - src: findings/assets/slltnn27/motion2.webp
    label: "2014-04-30 · 04:00 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/slltnn27/motion3.webp
    label: "2014-04-30 · 04:49 UTC · DECam VR"
    crosshair: [0.579, 0.470]
  - src: findings/assets/slltnn27/motion_rgb.webp
    label: "The three images combined: stars stay white, SLLTNN27 appears as red, green and blue dots"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 47.73 au · e 0.152 · i 10.89°"
    dim: "barycentric · perihelion 40.5 au · uncertainty on a 0.002 au"
  - label: resonance
    value: "2:1 with Neptune"
    dim: "11 of 11 simulated orbits librate for 10 million years"
  - label: observations
    value: "25 positions on 12 nights, 2014 to 2022"
    dim: "6 oppositions · median mag 23.5"
  - label: MPC
    value: "2014 HJ209 = 2014 HZ210"
    dim: "my positions sent 25 to 27 December 2026"
viewer_data:
  export_pill: "SLLTNN27 · 2:1 resonance · archival DECam"
  el:
    a: 47.78816
    e: 0.153574
    i: 10.89408
    node: 204.9176
    peri: 356.89345
    M0: 13.77654
    n: 0.002983483
    epoch: 2456777.666917
  obs_jd:
  - 2456771.783121
  - 2456771.792655
  - 2456772.799830
  - 2456772.809396
  - 2456773.720929
  - 2456773.727238
  - 2456777.632409
  - 2456777.666917
  - 2456777.701384
  - 2456778.619081
  - 2456778.654509
  - 2456778.688868
  - 2456804.499534
  - 2456804.517118
  - 2457185.483294
  - 2457185.490114
  - 2457194.473702
  - 2457194.508551
  - 2457194.544068
  - 2457452.900714
  - 2458542.875300
  - 2458542.876690
  - 2458542.886306
  - 2458883.861428
  - 2459722.814242
reproduce:
  command: "python3 findings/code/slltnn27/resonance.py 10"
  files:
    - path: findings/code/slltnn27/positions.csv
      label: "The 25 positions, with uncertainties and MPC submission IDs"
    - path: findings/code/slltnn27/states.json
      label: "Starting states: giant planets, best-fit orbit and 10 clones"
    - path: findings/code/slltnn27/resonance.py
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
  date: "2026-12-30"
  sources:
    - "MPCORB and the MPC Isolated Tracklet File"
    - "MPC Check Near-Duplicates service (published observations)"
    - "Skydex positions and orbits, including the 559 objects of the GCT survey"
    - "Published lists of Cerati and Giorgi"
  result: "Same object as 2014 HJ209 and 2014 HZ210, whose published observations cover five nights between 24 April and 1 May 2014. No published orbit found."
reported_to: "MPC, 25 to 27 December 2026. The object already had the designations 2014 HJ209 and 2014 HZ210."
---

## Plain-language summary

SLLTNN27 is an icy body beyond Neptune. It goes around the Sun once while Neptune goes around twice. This rhythm helps keep the two apart.

## Introduction

I found SLLTNN27 in old public images from the Dark Energy Camera in Chile. The search did not know it, but the object was already in the Minor Planet Center database as 2014 HJ209 and 2014 HZ210, with published observations from five nights between 24 April and 1 May 2014. This makes it one of the [rediscovered objects](https://skydex.org/decam-archive-32-tnos-landi) that check my method blindly. The first report belongs to the teams that observed it. This page adds an orbit measured from 2014 to 2022, its motion in the images and its relation to Neptune. The two designations appear to be the same object: my single orbit passes within 0.3 arcsec of both sets of positions.

## Methods

I measured 25 positions against Gaia stars and fitted one orbit with the Sun and planets. I drew 10 more orbits from the uncertainty of the fit. I then followed all 11 for 10 million years with the four giant planets, adding the mass of the inner planets to the Sun.

An object is in a 2:1 resonance if the angle 2λ − λ(Neptune) − ϖ swings around a value and never takes all values. Here λ is the mean longitude and ϖ the longitude of perihelion. I sampled it every 1,000 years and split the run into 20 windows of 0.5 million years. A window counts if the angle leaves a gap wider than 20°. Centres and half-widths are medians over the windows. The integrator is WHFast (REBOUND) with a 180-day step.

## Results

- **Orbit:** a 47.731 ± 0.002 au, e 0.1520, i 10.895°, chi-squared 48.5 for 44 degrees of freedom.
- **Resonance:** the angle swings around 272°, not 180°, with a half-width of 22°. This one-sided motion is called asymmetric libration, a known feature of the 2:1 resonance. All 11 orbits librate in every window. Over the full 10 million years, each leaves at least 309° never visited.
- **Range:** the semi-major axis of the best fit stays between 47.67 and 47.80 au.

It was seen in six oppositions, more than any other object in my list.

## Discussion

- **Orbit not yet official:** the Minor Planet Center has my positions, but has not yet joined them to these designations.
- **Limits of the test:** 10 orbits sample the uncertainty of the fit but not possible systematic errors in the positions. Ten million years is short compared with the age of the Solar System, so this does not show that the resonance is ancient.
- **Next test:** new positions in 2027 would extend the 8.1-year record.

**Update, 30 December 2026:** MPC designations added. The first version presented the object as a new candidate. The orbit and the resonance are unchanged.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.

## Names and citation
Names: SLLTNN27 (MPC trkSub), 2014 HJ209 (MPC designation), 2014 HZ210 (MPC designation).

To cite this entry: Landi, S. (2026), "SLLTNN27 = 2014 HJ209: a Kuiper belt object that goes around the Sun once for every two turns of Neptune", Skydex, https://skydex.org/slltnn27

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
