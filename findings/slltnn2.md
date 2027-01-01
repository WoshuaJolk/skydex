---
id: slltnn2
name: "SLLTNN2 (2014 HF209)"
short_description: "SLLTNN2 = 2014 HF209: a tilted Kuiper belt object that goes around twice while Neptune goes around five times"
claim: "SLLTNN2 (2014 HF209), a rediscovered trans-Neptunian object, has an orbit measured from 2014 to 2022, with a barycentric semi-major axis of 55.34 au. Its best-fit orbit and 10 orbits drawn from the fit uncertainty all librate in the 5:2 resonance with Neptune for 10 million years."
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
  ra_deg: 218.226816
  dec_deg: -16.154175
  epoch_mjd: 56772.286843
identifiers:
  - "SLLTNN2 (MPC trkSub)"
  - "2014 HF209 (MPC designation)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltnn2/motion1.webp
    label: "2014-04-30 · 02:59 UTC · DECam VR"
    crosshair: [0.419, 0.535]
  - src: findings/assets/slltnn2/motion2.webp
    label: "2014-04-30 · 03:49 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/slltnn2/motion3.webp
    label: "2014-04-30 · 04:39 UTC · DECam VR"
    crosshair: [0.586, 0.467]
  - src: findings/assets/slltnn2/motion_rgb.webp
    label: "The three images combined: stars stay white, SLLTNN2 appears as red, green and blue dots"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 55.34 au · e 0.374 · i 26.91°"
    dim: "barycentric · perihelion 34.7 au · uncertainty on a 0.008 au"
  - label: resonance
    value: "5:2 with Neptune"
    dim: "11 of 11 simulated orbits librate for 10 million years"
  - label: observations
    value: "19 positions on 10 nights, 2014 to 2022"
    dim: "5 oppositions · median mag 23.7"
  - label: MPC
    value: "2014 HF209"
    dim: "my positions sent 25 to 27 December 2026"
viewer_data:
  export_pill: "SLLTNN2 · 5:2 resonance · archival DECam"
  el:
    a: 55.52968
    e: 0.376763
    i: 26.92065
    node: 222.91564
    peri: 303.56255
    M0: 24.6732
    n: 0.00238186
    epoch: 2456777.659279
  obs_jd:
  - 2456772.786843
  - 2456772.793295
  - 2456773.733618
  - 2456773.743106
  - 2456777.624795
  - 2456777.659279
  - 2456777.693768
  - 2456778.611473
  - 2456778.681271
  - 2456781.629073
  - 2456781.663566
  - 2456781.698150
  - 2457195.546126
  - 2457197.525166
  - 2457197.560003
  - 2458249.643206
  - 2458249.645734
  - 2458617.634319
  - 2459722.814242
reproduce:
  command: "python3 findings/code/slltnn2/resonance.py 10"
  files:
    - path: findings/code/slltnn2/positions.csv
      label: "The 19 positions, with uncertainties and MPC submission IDs"
    - path: findings/code/slltnn2/states.json
      label: "Starting states: giant planets, best-fit orbit and 10 clones"
    - path: findings/code/slltnn2/resonance.py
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
  result: "Same object as 2014 HF209, whose published observations cover two nights, 30 April and 1 May 2014. No published orbit found."
reported_to: "MPC, 25 to 27 December 2026. The object already had the designation 2014 HF209."
---

## Plain-language summary

SLLTNN2 is an icy body on an elongated orbit tilted by 27 degrees. It goes around the Sun twice while Neptune goes around five times. This rhythm helps keep the two apart.

## Introduction

I found SLLTNN2 in old public images from the Dark Energy Camera in Chile. The search did not know it, but the object was already in the Minor Planet Center database as 2014 HF209, with published observations from two nights, 30 April and 1 May 2014. This makes it one of the [rediscovered objects](https://skydex.org/decam-archive-32-tnos-landi) that check my method blindly. The first report belongs to the team that observed it. This page adds an orbit measured from 2014 to 2022, its motion in the images and its relation to Neptune.

## Methods

I measured 19 positions against Gaia stars and fitted one orbit with the Sun and planets. I drew 10 more orbits from the uncertainty of the fit. I then followed all 11 for 10 million years with the four giant planets, adding the mass of the inner planets to the Sun.

An object is in a 5:2 resonance if the angle 5λ − 2λ(Neptune) − 3ϖ swings around a value and never takes all values. Here λ is the mean longitude and ϖ the longitude of perihelion. I sampled it every 1,000 years and split the run into 20 windows of 0.5 million years. A window counts if the angle leaves a gap wider than 20°. Centres and half-widths are medians over the windows. The integrator is WHFast (REBOUND) with a 180-day step.

## Results

- **Orbit:** a 55.340 ± 0.008 au, e 0.3739, i 26.909°, chi-squared 26.9 for 32 degrees of freedom.
- **Resonance:** the angle swings around 180°, with a half-width of 47° for the best fit and 45 to 54° for all 11 orbits. All 11 orbits librate in every window. Over the full 10 million years, each leaves at least 240° never visited.
- **Range:** the semi-major axis of the best fit stays between 55.29 and 55.48 au.

The orbit is tilted by 26.9° and takes the object from 34.7 au out to about 76 au.

## Discussion

- **Orbit not yet official:** the Minor Planet Center has my positions, but has not yet joined them to this designation.
- **Limits of the test:** 10 orbits sample the uncertainty of the fit but not possible systematic errors in the positions. Ten million years is short compared with the age of the Solar System, so this does not show that the resonance is ancient.
- **Next test:** new positions in 2027 would extend the 8.1-year record.

**Update, 30 December 2026:** MPC designation added. The first version presented the object as a new candidate. The orbit and the resonance are unchanged.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.

## Names and citation
Names: SLLTNN2 (MPC trkSub), 2014 HF209 (MPC designation).

To cite this entry: Landi, S. (2026), "SLLTNN2 = 2014 HF209: a tilted Kuiper belt object that goes around twice while Neptune goes around five times", Skydex, https://skydex.org/slltnn2

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
