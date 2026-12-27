---
id: decam-archive-32-tnos-landi
name: SLLTNS18
batch_count: 32
short_description: "Thirty-two candidate icy worlds beyond Neptune, found in old public telescope images"
claim: "Thirty-two trans-Neptunian object candidates measured in public archival images (533 positions: 527 from DECam and 6 from Subaru HSC). Orbits are fitted for 21 of them, seen in 2 to 6 oppositions between 2013 and 2024. The other 11 have arcs of 2 to 11 days and no determined orbit."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-25"
viewer: solar-orbit
coords:
  ra_deg: 221.985771
  dec_deg: -13.463375
  epoch_mjd: 56777.224295
identifiers:
  - "SLLTN + internal number (MPC trkSub; full list in catalog.csv and objects_group_B.csv)"
  - "doi:10.5281/zenodo.25679173"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. SLLTNS18 moved 5.2" in 1.7 hours'
  cutouts:
  - src: findings/assets/decam-archive-32-tnos-landi/motion_rgb.webp
    label: "05:22 (red), 06:14 (green) and 07:05 UTC (blue) overlaid: stars stay white, SLLTNS18 moves"
    crosshair: false
  - src: findings/assets/decam-archive-32-tnos-landi/motion1.webp
    label: "2014-04-30 · 05:22 UTC · DECam VR"
    crosshair: [0.416, 0.524]
  - src: findings/assets/decam-archive-32-tnos-landi/motion2.webp
    label: "2014-04-30 · 06:14 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/decam-archive-32-tnos-landi/motion3.webp
    label: "2014-04-30 · 07:05 UTC · DECam VR"
    crosshair: [0.583, 0.476]
summary_rows:
  - label: objects
    value: "32: 21 with orbits, 11 seen in one season only"
    dim: "533 positions · 6 to 12 nights for each object with an orbit"
  - label: arcs
    value: "1.0 to 10.7 years, median 2.0"
    dim: "for the 21 objects with orbits"
  - label: lead object
    value: "SLLTNS18: a 42.92 au, e 0.060, i 2.81°"
    dim: "19 positions on 7 nights, 2014 to 2018 · mag 23.1"
  - label: MPC
    value: "all 32 submitted, 25 to 27 December 2026"
    dim: "receipts only, no designation yet"
viewer_data:
  export_pill: "32 TNO candidates · archival DECam · 21 with orbits"
  orbits_file: findings/code/decam-archive-32-tnos-landi/orbits.json
  el:
    a: 42.95005
    e: 0.061372
    i: 2.80683
    node: 107.6323
    peri: 79.89785
    M0: 32.01382
    n: 0.003501536
    epoch: 2456779.761852
  obs_jd:
  - 2456777.724295
  - 2456777.760265
  - 2456777.795623
  - 2456781.728648
  - 2456781.763899
  - 2456781.798379
  - 2456804.534209
  - 2456804.537631
  - 2456804.541051
  - 2456804.544453
  - 2456804.547854
  - 2456804.55127
  - 2457077.708658
  - 2457077.710721
  - 2458220.689172
  - 2458221.660546
  - 2458221.664762
  - 2458249.660753
  - 2458249.68102
reproduce:
  command: null
  files:
    - path: findings/code/decam-archive-32-tnos-landi/catalog.csv
      label: "21 objects with orbits: barycentric elements, uncertainties and state vectors"
    - path: findings/code/decam-archive-32-tnos-landi/objects_group_B.csv
      label: "11 objects seen in one season, without orbits"
    - path: findings/code/decam-archive-32-tnos-landi/positions.csv
      label: "533 positions with errors, magnitudes and MPC submission IDs"
    - path: findings/code/decam-archive-32-tnos-landi/leave_one_year_out.csv
      label: "Test of each orbit, leaving out one year at a time"
    - path: findings/code/decam-archive-32-tnos-landi/orbits.json
      label: "Heliocentric elements, for the 3D view only"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, Subaru HSC images from SMOKA for SLLTNA2, and Gaia stars. Full dataset with covariances: https://doi.org/10.5281/zenodo.25679173"
credit:
  observed_by: "The observers and investigators of 17 public DECam programmes, listed in the Zenodo record, and of the archival Subaru HSC images"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi, with Claude Code (Anthropic)"
data:
  survey: "DECam archival images (NOIRLab), with Subaru HSC for one object"
  release: "Public archive images, 2013 to 2024"
  usage_rules: "Public data. Positions and tables: CC BY 4.0"
known_check:
  date: "2026-12-27"
  sources:
    - "MPC orbit catalogue (MPCORB) and Isolated Tracklet File"
    - "Cerati, arXiv:2611.14330v6: positions, and orbits in the Skydex catalogue"
    - "Giorgi, doi:10.5281/zenodo.25157200"
    - "Skydex tables with readable positions or orbits"
  result: "No compatible identification found in the catalogues and machine-readable tables searched. Earlier reports could have been missed, above all for the 11 single-season objects."
reported_to: "Minor Planet Center, 25 to 27 December 2026 (submission IDs in positions.csv). Receipts only, no designation yet"
---

## Plain-language summary

Thirty-two faint points that moved slowly across old public telescope images are probably icy bodies beyond Neptune. For 21 of them, images from different years are linked by a single orbit.

## Introduction

Archival images taken for other purposes still hold Kuiper belt objects that nobody has reported. This search used DECam fields near the ecliptic, mostly from 2014 to 2016.

## Methods

I subtracted the fixed sky and searched for moving sources, both in single exposures and by adding exposures along trial motions. Each track then gave predicted positions for other nights and years, which I searched with the same measurement repeated on shifted control tracks. In a blind test, this step detected 8 of 10 known objects, and none in 10 empty control regions. Only 6 of the 8 had the right position on every night, below the 90% I had set beforehand. In two other controls on shifted sky, 3 of 110 and 5 of 110 gave a chance link.

## Results

| Group | Objects | Positions | What is known |
|---|---|---|---|
| Two or more oppositions | 21 | 407 (406 used in the orbits) | Orbits with a from 34.9 to 55.3 au |
| One season | 11 | 126 | Slow motion typical of the Kuiper belt, orbit not determined |

Median magnitudes of the 21 objects run from 22.9 to 24.1. SLLTNN2 has the widest orbit (a 55.3 au, e 0.37, i 26.9°), and SLLTNA2 the longest arc (2014 to 2024).

I compared the positions and orbital planes with the published lists named above and found no compatible identification. As a check, two objects already published by Cerati matched his listed orbital planes within 0.0012°. The closest plane to one of these 21 is 0.028° away (SLLTNN4 and GCT0591), and its perihelion points elsewhere. The 11 single-season objects could be compared only through positions.

The images show the lead object, SLLTNS18, on 30 April 2014. The three exposures cover the same patch of sky: the stars stay in place and the object shifts by 5.2 arcsec in 1.7 hours.

## Discussion

- **Candidates only:** the MPC has not accepted or designated any of them. I have not measured the false-discovery rate of the whole list.
- **Weakest cases:** the 11 single-season objects, then SLLTNN13, SLLTNP2 and SLLTNS12, which have only two oppositions.
- **Orbits to treat with caution:** with one year left out, the orbit misses that year by 14.6 arcsec for SLLTNQ31 (2016) and by 0.18 arcsec for SLLTNQ32 (2014). This is 2.5 and 3 times the expected error.
- **Possible earlier reports:** Cerati withholds the positions of about 110 objects.
- **Already published objects left out:** SLLTNR48 is GCT0070 (Cerati) and NSC0769 (Giorgi). SLLTNN17 is F4-TNO-2 (N. V. Sharma).
- **Next test:** new detections at the predicted positions, in images not used here. The state vectors and covariances for this are on [Zenodo](https://doi.org/10.5281/zenodo.25679173).

Search software, measurements and text were produced with the AI assistant Claude Code (Anthropic).

## Corrections

- **2026-12-27:** close-up images replaced with wider ones that show the motion. No measurement changed.
