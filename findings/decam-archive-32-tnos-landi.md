---
id: decam-archive-32-tnos-landi
name: "Landi survey (lead: SLLTNS18)"
batch_count: 41
short_description: "Landi survey: candidate Kuiper belt objects found in archival telescope images"
claim: "Forty-one trans-Neptunian object candidates measured in public archival images (609 positions: 603 from DECam and 6 from Subaru HSC). Orbits are fitted for 22 of them, seen in 2 to 6 oppositions between 2013 and 2024. The other 19 were seen in one season only, over 2 to 37 days, and have no determined orbit."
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
  - "SLLTNE3"
  - "SLLTNW0 to SLLTNW7"
  - "doi:10.5281/zenodo.25679173 (first 32 objects)"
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
    value: "41: 22 with orbits, 19 seen in one season only"
    dim: "609 positions · 6 to 12 nights for each object with an orbit"
  - label: arcs
    value: "1.0 to 10.7 years, median 2.5"
    dim: "for the 22 objects with orbits"
  - label: lead object
    value: "SLLTNS18: a 42.92 au, e 0.060, i 2.81°"
    dim: "19 positions on 7 nights, 2014 to 2018 · mag 23.1"
  - label: MPC
    value: "all 41 submitted, 25 to 27 December 2026"
    dim: "receipts only, no designation yet"
viewer_data:
  export_pill: "41 TNO candidates · archival DECam · 22 with orbits"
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
  dots:
  - {x: -40.46, y: -8.47, z: -0.93}
  - {x: -29.52, y: -25.52, z: -0.72}
  - {x: -30.91, y: -26.71, z: 0.62}
  - {x: -33.66, y: -28.89, z: 0.32}
  - {x: -36.45, y: -29.14, z: -0.58}
  - {x: -31.93, y: -27.37, z: 0.71}
  - {x: -30.97, y: -26.38, z: 2.09}
  - {x: -27.99, y: -22.34, z: 1.15}
  - {x: -32.57, y: -28.3, z: 1.82}
  - {x: -26.81, y: -22.03, z: 0.79}
  - {x: -34.61, y: -27.8, z: 1.32}
  - {x: -34.67, y: -23.24, z: -1.48}
  - {x: -31.09, y: -19.14, z: -2.67}
  - {x: -28.96, y: -19.84, z: -0.67}
  - {x: -35.8, y: -24.52, z: -1.29}
  - {x: -38.03, y: -26.3, z: -2.8}
  - {x: -27.75, y: -32.69, z: 1.59}
  - {x: -29.52, y: -28.06, z: 1.8}
  - {x: -31.31, y: -22.44, z: -0.73}
  - {x: -41.06, y: -28.71, z: -0.67}
  - {x: -27.1, y: -28.1, z: 2.12}
  - {x: -31.37, y: -28.45, z: -0.85}
  - {x: -30.57, y: 29.96, z: -0.24}
  - {x: -31.33, y: 29.89, z: 0.32}
  - {x: -30.6, y: 29.34, z: -0.67}
  - {x: -29.51, y: 28.75, z: -0.3}
  - {x: -27.57, y: 26.15, z: -0.21}
  - {x: -35.04, y: 33.1, z: -0.01}
  - {x: -34.58, y: 33.86, z: -0.55}
  - {x: -30.45, y: 29.5, z: 0.42}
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
      label: "22 objects with orbits: barycentric elements, uncertainties and state vectors"
    - path: findings/code/decam-archive-32-tnos-landi/objects_group_B.csv
      label: "19 objects seen in one season, without orbits"
    - path: findings/code/decam-archive-32-tnos-landi/positions.csv
      label: "609 positions with errors, magnitudes and MPC submission IDs"
    - path: findings/code/decam-archive-32-tnos-landi/leave_one_year_out.csv
      label: "Test of the first 21 orbits, leaving out one year at a time"
    - path: findings/code/decam-archive-32-tnos-landi/orbits.json
      label: "Heliocentric elements, for the 3D view only"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, Subaru HSC images from SMOKA for SLLTNA2, and Gaia and Pan-STARRS1 stars. Dataset of the first 32 objects, with covariances: https://doi.org/10.5281/zenodo.25679173"
credit:
  observed_by: "The observers and investigators of the public DECam programmes (17 listed in the Zenodo record for the first 32 objects; 2015A-0610, 2016A-0189, 2016A-0302 and 2018A-0393 for SLLTNE3; 2019A-0308 for SLLTNW0 to SLLTNW7), and of the archival Subaru HSC images"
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
  result: "No compatible identification found in the catalogues and machine-readable tables searched. Earlier reports could have been missed, above all for the 19 single-season objects."
reported_to: "Minor Planet Center, 25 to 27 December 2026 (submission IDs in positions.csv). Receipts only, no designation yet"
---

## Plain-language summary

Forty-one faint points that moved slowly across old public telescope images are probably icy bodies beyond Neptune. For 22 of them, images from different years are linked by a single orbit.

## Introduction

Archival images taken for other purposes still hold Kuiper belt objects that nobody has reported. This page lists all the candidates of my search, and I update it when I find new ones. The first 32 came from DECam fields near the ecliptic, mostly from 2014 to 2016. Two more fields gave the other nine: one from April 2016 ([SLLTNE3](https://skydex.org/slltne3)) and one from early 2022 ([SLLTNW0 to SLLTNW7](https://skydex.org/a763-field-tnos-landi)). Those two pages explain their search and tests. They describe the same objects, so they should not be counted twice.

## Methods

This section describes the search for the first 32 objects. I subtracted the fixed sky and searched for moving sources, both in single exposures and by adding exposures along trial motions. Each track then gave predicted positions for other nights and years, which I searched with the same measurement repeated on shifted control tracks. In a blind test, this step detected 8 of 10 known objects, and none in 10 empty control regions. Only 6 of the 8 had the right position on every night, below the 90% I had set beforehand. In two other controls on shifted sky, 3 of 110 and 5 of 110 gave a chance link.

## Results

| Group | Objects | Positions | What is known |
|---|---|---|---|
| Two or more oppositions | 22 | 424 (423 used in the orbits) | Orbits with a from 34.9 to 55.3 au |
| One season, 2 to 11 days | 11 | 126 | Slow motion typical of the Kuiper belt, orbit not determined |
| One season, 36 or 37 days | 8 | 59 | Distance 38 to 48 au, orbit not determined |

Median magnitudes of the 22 objects run from 22.9 to 24.1. SLLTNN2 has the widest orbit (a 55.3 au, e 0.37, i 26.9°), and SLLTNA2 the longest arc (2014 to 2024).

I compared the positions and orbital planes with the published lists named above and found no compatible identification. As a check, two objects already published by Cerati matched the planes listed there within 0.0012°. Among the first 21 orbits, the closest plane is 0.028° away (SLLTNN4 and GCT0591), and its perihelion points elsewhere. For SLLTNE3, no listed orbit matches. The first 11 single-season objects could be compared only through positions. For the eight from 2022, I also compared the orbital planes where no positions are published; for SLLTNW6 that check is not conclusive.

In the 3D view, red is the lead object, SLLTNS18, with the years of its observations. Amber marks five orbits in resonance with Neptune (SLLTNR16, SLLTNN2, SLLTNN5, SLLTNN27 and SLLTNN29), and grey-blue the other 16. Each dot shows where an object was when it was first photographed, so the groups of dots mark the parts of the sky that I searched. There are 30 dots: for the other 11 objects the distance is not known.

The images show the lead object, SLLTNS18, on 30 April 2014. The three exposures cover the same patch of sky: the stars stay in place and the object shifts by 5.2 arcsec in 1.7 hours.

## Discussion

- **Candidates only:** the MPC has not accepted or designated any of them. I have not measured the false-discovery rate of the whole list.
- **Weakest cases:** the 19 single-season objects, then SLLTNN13, SLLTNP2 and SLLTNS12, which have only two oppositions. SLLTNE3 narrowly missed a confirmation test that I had set beforehand.
- **Orbits to treat with caution:** with one year left out, the orbit misses that year by 14.6 arcsec for SLLTNQ31 (2016) and by 0.18 arcsec for SLLTNQ32 (2014). This is 2.5 and 3 times the expected error.
- **Possible earlier reports:** Cerati withholds the positions of about 110 objects.
- **Already published objects left out:** SLLTNR48 is GCT0070 (Cerati) and NSC0769 (Giorgi). SLLTNN17 is F4-TNO-2 (N. V. Sharma).
- **Next test:** new detections at the predicted positions, in images not used here. State vectors are in catalog.csv. Covariances for the first 32 objects are on [Zenodo](https://doi.org/10.5281/zenodo.25679173).

Search software, measurements and text were produced with the AI assistant Claude Code (Anthropic).

## Corrections

- **2026-12-27:** nine objects added, for a total of 41: SLLTNE3 and SLLTNW0 to SLLTNW7. The rows of the first 32 did not change. New colours and dots in the 3D view.
- **2026-12-27:** close-up images replaced with wider ones that show the motion. No measurement changed.
