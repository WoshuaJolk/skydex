---
id: slltnn29
name: "SLLTNN29 (2014 HX208)"
short_description: "SLLTNN29 = 2014 HX208: a Kuiper belt object that keeps step with Neptune as Pluto does, two turns for every three"
claim: "SLLTNN29 is a trans-Neptunian object candidate first published by Huang et al. as C002 (ZHTNO02), with a barycentric semi-major axis of 39.41 au. Its best-fit orbit and 10 orbits drawn from the fit uncertainty all librate in the 3:2 resonance with Neptune for 10 million years."
claim_type: independent detection and resonance test
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-25"
viewer: solar-orbit
coords:
  ra_deg: 216.972256
  dec_deg: -12.615085
  epoch_mjd: 56771.284710
identifiers:
  - "SLLTNN29 (MPC trkSub)"
  - "C002 / ZHTNO02 (Huang et al.)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltnn29/motion1.webp
    label: "2014-04-30 · 02:37 UTC · DECam VR"
    crosshair: [0.403, 0.531]
  - src: findings/assets/slltnn29/motion2.webp
    label: "2014-04-30 · 03:27 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/slltnn29/motion3.webp
    label: "2014-04-30 · 04:16 UTC · DECam VR"
    crosshair: [0.593, 0.472]
  - src: findings/assets/slltnn29/motion_rgb.webp
    label: "The three images combined: stars stay white, SLLTNN29 appears as red, green and blue dots"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 39.41 au · e 0.188 · i 4.55°"
    dim: "barycentric · perihelion 32.0 au · uncertainty on a 0.004 au"
  - label: resonance
    value: "3:2 with Neptune"
    dim: "11 of 11 simulated orbits librate for 10 million years"
  - label: observations
    value: "19 positions on 8 nights, 2014 to 2021"
    dim: "5 oppositions · median mag 23.9"
  - label: MPC
    value: "2014 HX208"
    dim: "25 to 27 December 2026"
viewer_data:
  export_pill: "SLLTNN29 · 3:2 resonance · archival DECam"
  el:
    a: 39.48788
    e: 0.190311
    i: 4.5562
    node: 62.40685
    peri: 85.19645
    M0: 51.36682
    n: 0.003971991
    epoch: 2456777.643999
  obs_jd:
  - 2456771.784710
  - 2456771.791078
  - 2456772.801403
  - 2456772.807740
  - 2456777.609561
  - 2456777.643999
  - 2456777.678460
  - 2456778.596218
  - 2456778.631598
  - 2456778.666028
  - 2457138.792373
  - 2457138.827706
  - 2457138.862173
  - 2457452.894535
  - 2457452.896599
  - 2458250.634697
  - 2458250.656717
  - 2459374.521157
  - 2459374.674163
reproduce:
  command: "python3 findings/code/slltnn29/resonance.py 10"
  files:
    - path: findings/code/slltnn29/positions.csv
      label: "The 19 positions, with uncertainties and MPC submission IDs"
    - path: findings/code/slltnn29/states.json
      label: "Starting states: giant planets, best-fit orbit and 10 clones"
    - path: findings/code/slltnn29/resonance.py
      label: "Resonance test"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, and Gaia DR3"
credit:
  observed_by: "Observers of the public DECam programmes"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Zesen Huang and the OpenRSI Astronomy team (C002, first). Found independently by Simonluca Landi (@simonlucalandi)"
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
    - "Huang et al., https://huggingface.co/datasets/huangzs/decam-tno-candidates"
  result: "Same object as C002 (ZHTNO02) of Huang et al., who say they reported it to the MPC on 19 November 2026 and published it before this page."
reported_to: "MPC, 25 to 27 December 2026. MPC designation: 2014 HX208."
---

## Plain-language summary

SLLTNN29 is an icy body on a Pluto-like orbit. It goes around the Sun twice while Neptune goes around three times. This rhythm helps keep the two apart.

## Introduction

I found SLLTNN29 in old public images from the Dark Energy Camera in Chile, but I was not the first. Zesen Huang and the OpenRSI Astronomy team had already published it as C002 (ZHTNO02) in their [DECam candidate catalogue](https://huggingface.co/datasets/huangzs/decam-tno-candidates). Credit for the find goes to them. My orbit agrees with their predicted positions for August 2023 to 0.34 arcsec. I found it in the search behind my [list of candidates](https://skydex.org/decam-archive-32-tnos-landi). This page adds its motion in the images and its relation to Neptune.

## Methods

I measured 19 positions against Gaia stars and fitted one orbit with the Sun and planets. I drew 10 more orbits from the uncertainty of the fit. I then followed all 11 for 10 million years with the four giant planets, adding the mass of the inner planets to the Sun.

An object is in a 3:2 resonance if the angle 3λ − 2λ(Neptune) − ϖ swings around a value and never takes all values. Here λ is the mean longitude and ϖ the longitude of perihelion. I sampled it every 1,000 years and split the run into 20 windows of 0.5 million years. A window counts if the angle leaves a gap wider than 20°. Centres and half-widths are medians over the windows. The integrator is WHFast (REBOUND) with a 180-day step.

## Results

- **Orbit:** a 39.412 ± 0.004 au, e 0.1877, i 4.554°, chi-squared 36.1 for 32 degrees of freedom.
- **Resonance:** the angle swings around 180°, with a half-width of 46° for the best fit and 45 to 47° for all 11 orbits. All 11 orbits librate in every window. Over the full 10 million years, each leaves at least 262° never visited.
- **Range:** the semi-major axis of the best fit stays between 39.32 and 39.50 au.

Objects in this resonance are called plutinos.

## Discussion

- **Designation:** the Minor Planet Center lists this object as 2014 HX208.
- **Limits of the test:** 10 orbits sample the uncertainty of the fit but not possible systematic errors in the positions. Ten million years is short compared with the age of the Solar System, so this does not show that the resonance is ancient.
- **Next test:** new positions in 2027 would extend the 7.1-year record.

## Names and citation
Names: SLLTNN29 (MPC trkSub), C002 / ZHTNO02 (Huang et al.), 2014 HX208 (MPC designation).

To cite this entry: Landi, S. (2026), "SLLTNN29 = 2014 HX208: a Kuiper belt object that keeps step with Neptune as Pluto does, two turns for every three", Skydex, https://skydex.org/slltnn29

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.

## Corrections

- **2027-01-01:** MPC designation 2014 HX208 added; this page said that there was none. Measurements unchanged.
- **2026-12-27:** this page first said that no match had been found. The catalogue of Huang et al., released earlier, contains the same object. Credit and claim corrected; measurements unchanged.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.
