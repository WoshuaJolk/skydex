---
id: gct-archive-407-tnos
name: "GCT survey (lead: GCT0136)"
batch_count: 610
short_description: "610 distant Solar System objects found by one amateur in public telescope archives"
claim: "610 trans-Neptunian objects, Centaurs and other distant objects found in public archival images (mainly DECam, plus CFHT MegaCam, Subaru HSC and Euclid) and not identified with any known object at registration: 603 with an orbit from at least two oppositions and 7 seen at one opposition only (GCT0514, GCT0516 and GCT0517 on unusual orbits, with their own pages; GCT0518, GCT0538 and the Jupiter Trojans GCT0521 and GCT0522); 567 of the 610 have been submitted to the MPC. 74 now carry an MPC designation, listed in catalog.csv: most were designated from Rubin or other survey observations and matched afterwards, so they are not claimed as new here."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object-candidates
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-10-30"
viewer: solar-orbit
identifiers:
  - "GCT/GCP internal survey numbers (full list in catalog.csv); GCS = number of an object when it had one opposition"
  - "arXiv:2611.14330"
summary_rows:
  - label: objects
    value: "610: 603 with orbits from ≥ 2 oppositions, 7 single-opposition"
    dim: "median arc 4.2 yr · 3–76 nights each"
  - label: classes
    value: "174 hot classical · 87 cold classical · 70 scattered disk · 83 resonant other than 3:2 · 64 plutinos"
    dim: "43 scattering · 35 detached · 18 Centaurs · 9 extreme TNOs · 7 Neptune Trojans · 3 retrograde · 2 Jupiter Trojans · 1 damocloid · 13 other"
  - label: lead object
    value: "GCT0136: retrograde, i 110°, a ≈ 208 AU (barycentric), q 22.8 AU"
    dim: "Find_Orb, 38 positions 2015–2023, rms 0.10″"
  - label: MPC
    value: "567 of 610 submitted (Oct–Dec 2026)"
    dim: "74 with an MPC designation (catalog.csv, column mpc_designation)"
  - label: overlap
    value: "43 also posted here by others · 29 in Wenhan Peng's Euclid list · 77 with nights in F. M. Giorgi's catalogue"
    dim: "130 different objects, listed in catalog.csv, column also_reported_by"
viewer_data:
  export_pill: "610 TNOs and Centaurs · archival DECam, CFHT, HSC, Euclid · lead GCT0136 retrograde"
  orbits_file: findings/code/gct-archive-407-tnos/catalog.csv
  el:
    a: 214.669879
    e: 0.8938037
    i: 110.38132
    node: 198.54692
    peri: 51.71898
    M0: 358.98376039
    n: 0.00031336
    epoch: 2460103.5
  obs_jd:
  - 2457131.667968
  - 2457133.680816
  - 2457134.666703
  - 2457134.669938
  - 2458578.628477
  - 2458584.762044
  - 2458584.779547
  - 2459291.772905
  - 2459299.729025
  - 2459299.73161
  - 2460019.819043
  - 2460019.820078
  - 2460022.80846
  - 2460022.809677
  - 2460025.822703
  - 2460031.800831
  - 2460034.828973
  - 2460037.754095
  - 2460037.75531
  - 2460043.776748
  - 2460046.767053
  - 2460061.734925
  - 2460061.735977
  - 2460062.67046
  - 2460062.671674
  - 2460064.752985
  - 2460064.754398
  - 2460076.703697
  - 2460079.687351
  - 2460082.666626
  - 2460082.667661
  - 2460085.674254
  - 2460085.675469
  - 2460089.676494
  - 2460089.677515
  - 2460100.648067
  - 2460100.649468
  - 2460103.616512
images:
  cutouts:
  - src: findings/assets/gct-archive-407-tnos/2019-04-05_VR.webp
    label: "GCT0136 · DECam VR · 2019-04-05 · 380 s · S/N 26.7"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-03-22_r.webp
    label: "GCT0136 · DECam r · 2023-03-22 · 70 s · S/N 10.2"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-04-27_r.webp
    label: "GCT0136 · DECam r · 2023-04-27 · 70 s · S/N 14.1"
    crosshair: [0.5, 0.5]
  - src: findings/assets/gct-archive-407-tnos/2023-05-25_r.webp
    label: "GCT0136 · DECam r · 2023-05-25 · 70 s · S/N 10.3"
    crosshair: [0.5, 0.5]
reproduce:
  command: null
  files:
    - path: findings/code/gct-archive-407-tnos/catalog.csv
      label: "Catalog of the 610 objects: class, a, e, i, q, Q, node, argument of perihelion, H, arc, nights, MPC status, overlaps"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part2_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:12:25.155_0000COa5: 5 objects (GCT0049, GCT0052, GCT0053, GCT0118, GCT0208)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part1_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:17:26.683_0000COa6: 10 objects (GCT0098, GCT0113, GCT0174, GCT0177, GCT0185, GCT0199, GCT0238, GCT0314, GCT0373, GCT0416)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part3_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:30:27.399_0000COa8: 4 objects (GCT0059, GCT0156, GCT0200, GCT0219) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_part2_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:43:43.068_0000COaF: 18 objects (GCT0138, GCT0148, GCT0159, GCT0160, GCT0161, GCT0162, GCT0163, GCT0164, GCT0172, GCT0191, GCT0203, GCT0205, GCT0210, GCT0213, GCT0225, GCT0232, GCT0389, GCT0419) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part5_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T20:57:36.738_0000COaI: 5 objects (2026 XB1, GCT0110, GCT0220, GCT0338, GCT0367) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part6_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T21:03:47.566_0000COaO: 6 objects (GCT0154, GCT0217, GCT0231, GCT0369, GCT0396, GCT0418) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_resend_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T23:06:10.616_0000CObS: 19 objects (GCT0048, GCT0050, GCT0051, GCT0054, GCT0056, GCT0057, GCT0101, GCT0107, GCT0109, GCT0111, GCT0112, GCT0114, GCT0116, GCT0119, GCT0126, GCT0128, GCT0129, GCT0130, GCT0137) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part4_resend_part2_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T23:06:12.432_0000CObT: 13 objects (GCT0048, GCT0101, GCT0107, GCT0109, GCT0111, GCT0112, GCT0114, GCT0116, GCT0126, GCT0128, GCT0129, GCT0130, GCT0137) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part7_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-10T22:14:16.006_0000CObD: 7 objects (GCT0117, GCT0134, GCT0176, GCT0196, GCT0280, GCT0309, GCT0382) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part8_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:39:30.935_0000CObh: 8 objects (GCT0066, GCT0070, GCT0078, GCT0248, GCT0304, GCT0337, GCT0381, GCT0461) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x1_W84_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:44:55.475_0000CObj: 10 objects (GCT0003, GCT0004, GCT0009, GCT0010, GCT0025, GCT0104, GCT0110, GCT0136, GCT0138, GCT0160) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_c568_1_568_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:44:56.906_0000CObk: 1 objects (GCT0389)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_t09_1_T09_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T01:56:42.645_0000CObo: 2 objects (GCT0389, GCT0396)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_c568_2_568_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T02:30:01.951_0000COc2: 1 objects (GCT0078)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x2_W84_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T02:44:17.634_0000COcA: 10 objects (GCT0009, GCT0011, GCT0017, GCT0025, GCT0049, GCT0280, GCT0286, GCT0367, GCT0373, GCT0419)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part11_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:47:36.448_0000COdX: 13 objects (GCT0063, GCT0068, GCT0072, GCT0079, GCT0094, GCT0239, GCT0282, GCT0339, GCT0346, GCT0362, GCT0441, GCT0489, GCT0490) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part9_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:28.168_0000COdb: 10 objects (GCT0047, GCT0273, GCT0274, GCT0310, GCT0321, GCT0354, GCT0388, GCT0393, GCT0414, GCT0437)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part10_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:30.885_0000COdc: 10 objects (GCT0449, GCT0453, GCT0455, GCT0457, GCT0458, GCT0478, GCT0479, GCT0483, GCT0485, GCT0486)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part12_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:34.038_0000COdd: 9 objects (GCT0448, GCT0450, GCT0452, GCT0454, GCT0471, GCT0476, GCT0477, GCT0484, GCT0487)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part13_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:37.087_0000COde: 2 objects (GCT0472, GCT0473)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part14_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T06:54:39.982_0000COdg: 2 objects (GCT0474, GCT0475)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_wave2_part15_part1_catalog_objects.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T07:17:10.243_0000COdr: 1 objects (GCT0480) (rows of objects in this catalog only)"
    - path: findings/code/gct-archive-407-tnos/mpc_all_20261210_extras_x3_W84_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T07:17:15.858_0000COdt: 4 objects (GCT0051, GCT0059, GCT0087, GCT0110)"
    - path: findings/code/gct-archive-407-tnos/GCT0296_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-11T12:40:57.339_0000COgI: 1 objects (GCT0296)"
    - path: findings/code/gct-archive-407-tnos/GCT0495.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:54.500_0000COlc: 1 objects (GCT0495)"
    - path: findings/code/gct-archive-407-tnos/GCT0496.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:55.935_0000COld: 1 objects (GCT0496)"
    - path: findings/code/gct-archive-407-tnos/GCT0497.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:57.156_0000COle: 1 objects (GCT0497)"
    - path: findings/code/gct-archive-407-tnos/GCT0498.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:58.406_0000COlf: 1 objects (GCT0498)"
    - path: findings/code/gct-archive-407-tnos/GCT0499.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:21:59.656_0000COlg: 1 objects (GCT0499)"
    - path: findings/code/gct-archive-407-tnos/GCT0500.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:00.907_0000COlh: 1 objects (GCT0500)"
    - path: findings/code/gct-archive-407-tnos/GCT0501.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:02.109_0000COli: 1 objects (GCT0501)"
    - path: findings/code/gct-archive-407-tnos/GCT0502.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:03.352_0000COlj: 1 objects (GCT0502)"
    - path: findings/code/gct-archive-407-tnos/GCT0503.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:04.603_0000COlk: 1 objects (GCT0503)"
    - path: findings/code/gct-archive-407-tnos/GCT0504.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:05.825_0000COll: 1 objects (GCT0504)"
    - path: findings/code/gct-archive-407-tnos/GCT0505.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:07.050_0000COlm: 1 objects (GCT0505)"
    - path: findings/code/gct-archive-407-tnos/GCT0506.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:08.296_0000COln: 1 objects (GCT0506)"
    - path: findings/code/gct-archive-407-tnos/GCT0507.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:09.574_0000COlo: 1 objects (GCT0507)"
    - path: findings/code/gct-archive-407-tnos/GCT0508.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:10.795_0000COlp: 1 objects (GCT0508)"
    - path: findings/code/gct-archive-407-tnos/GCT0509.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:12.011_0000COlq: 1 objects (GCT0509)"
    - path: findings/code/gct-archive-407-tnos/GCT0510.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:13.271_0000COlr: 1 objects (GCT0510)"
    - path: findings/code/gct-archive-407-tnos/GCT0511.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T00:22:14.500_0000COls: 1 objects (GCT0511)"
    - path: findings/code/gct-archive-407-tnos/mpc_gct0512_20261212_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T10:20:33.836_0000COpg: 1 objects (GCT0512) (rows sent inside a merged file with other objects; this is its block, byte-identical)"
    - path: findings/code/gct-archive-407-tnos/mpc_cfhtv_031_20261212_part1.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T13:49:37.196_0000COrH: 1 objects (GCT0513)"
    - path: findings/code/gct-archive-407-tnos/GCT0514_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T22:07:53.917_0000COvq: 1 objects (GCT0514)"
    - path: findings/code/gct-archive-407-tnos/GCT0516_W84.psv
      label: "ADES (PSV) as sent to the MPC, submission 2026-12-12T22:15:37.946_0000COvs: 1 objects (GCT0516)"
  repo: "https://github.com/gioelecerati/OrbitSift/tree/v0.1.0"
  data_inputs: "NOIRLab Astro Data Archive (DECam images, NSC DR2), CADC (CFHT MegaCam), SMOKA, HSC-SSP PDR and HSCLA (Subaru HSC), Euclid DR1; Rubin public alerts for a few arc extensions"
credit:
  observed_by: "Archival public programs: DECam/Blanco (W84, 451 objects), CFHT MegaCam (568 and T14, 156), Subaru HSC (T09, 145), Euclid (273, 37)"
  measured_by: "Gioele Cerati"
  found_by: "Gioele Cerati (@gioelecerati)"
data:
  survey: "DECam archival images 2013–2026, NOIRLab Source Catalog DR2, CFHT MegaCam and Subaru HSC archives, Euclid DR1"
  release: "Public archive data as of Oct–Dec 2026"
  usage_rules: "Public archival data; credit to the original programs, NOIRLab, CADC and NAOJ"
known_check:
  date: "2027-01-01"
  sources: ["MPCORB.DAT and Distant.txt (MPC), MPC comet list, checked per object at registration (Oct–Dec 2026) with orbit fits counted", "MPC Distant.txt of 22 Dec 2026: joint Find_Orb fits with the published MPC positions", "Skydex findings (orbit and same-exposure position match, up to 2026-12-24; orbit match for the objects added on 2026-12-26)", "Euclid track list of Wenhan Peng, GitHub Atlantis138/euclid-ees-tno, 11 Dec 2026 (position match, 2026-12-22)", "Catalogue of F. M. Giorgi, Zenodo 25157200, 13 Dec 2026 (nights and orbits, 2026-12-24)", "Objects added on 2026-12-31: MPC orbit files, published positions and Skydex findings, checked per object between 2026-12-26 and 2026-12-31 (orbit fits counted for 23 of the 26)", "All objects against 11,484 known distant objects, including those with short published arcs, 2027-01-01 (propagated orbits, joint fits for the matches; objects with an uncertain orbit only in part)", "GCT0757–GCT0770, added on 2027-01-01, and GCT0771–GCT0774, added on 2027-01-02: MPC orbit files, Skydex findings, the catalogue of F. M. Giorgi and that of Huang et al."]
  result: "No identification with known numbered or designated objects at registration. 74 of the 610 have an MPC designation as of 1 Jan 2027: none of the 65 designations added on 22 Dec was in the MPC files I had up to 11 Dec 2026. GCT0556 is an exception: 2001 XU254 was already known and I had missed it because of one wrong position. 43 objects match candidates posted on Skydex by others, before or after mine, and 29 of my Euclid objects are in Wenhan Peng's earlier public list (see catalog.csv). 77 objects have nights that F. M. Giorgi linked first or also linked (Zenodo 25157200, 13 Dec 2026)."
reported_to: "MPC: 567 of 610 submitted, Oct–Dec 2026 (74 of the 610 have an MPC designation, see catalog.csv). The other 43, added between 31 Dec 2026 and 2 Jan 2027, not yet."
---

## Evidence
All objects come from my own linking of moving sources in public archival data, mostly DECam: the NOIRLab Source Catalog DR2 for 2013–2019 and my own catalogs of DECam images for 2020–2026, with CFHT MegaCam and Subaru HSC archives for other fields and for precoveries. Every link was refitted with Find_Orb (DE440) and kept only with a bound orbit at sub-arcsecond residuals (typically 0.05–0.15″).

Since mid-November 2026, every new candidate and every unusual orbit was also checked on the images: a sum of the exposures along the predicted track, compared with off-track control sums, and a check that the source is absent from the same position on other nights (for some of the objects added on 31 Dec 2026 this image check is not finished, see Confidence). In the main DECam 2020–2026 run, control runs on shifted data gave 0 false links in 26,514 trials for the link classes that were kept.

The method and the first part of the sample are described in arXiv:2611.14330. The linking code is public (OrbitSift).

## Measured
For each object, catalog.csv lists the orbital elements (a, e, i, longitude of node, argument of perihelion), H_V, the date range of the observations, the number of nights and positions, and the MPC submission status. The full 3D orbit is shown here only for the lead object, GCT0136 (heliocentric osculating elements from Find_Orb; the catalog gives barycentric elements).

## Inferred
Dynamical classes come from the osculating orbits and, for the resonances with Neptune, from 10-million-year integrations of 25 orbits per object ([gct-neptune-resonances](https://skydex.org/gct-neptune-resonances)). They are marked "(provisional)" where the integration or the orbit is not yet decisive. Diameters assume an albedo between 0.05 and 0.15.

For the 65 objects matched to an MPC designation on 22 Dec 2026 and the three matched on 1 Jan 2027, the orbit in catalog.csv is the joint fit of my positions and the ones published by the MPC (barycentric elements); dates, nights and number of positions are mine only, except for GCT0465, where 46 of the 50 positions are Rubin's own.

## Confidence
Most orbits are well determined (≥ 2 oppositions). GCT0514, GCT0516 and GCT0517 were seen at one opposition each: their perihelion distance and inclination are well measured, their semi-major axis less so (see their own pages). The objects added on 13 Dec 2026 with short or two-season arcs, with formal 1σ uncertainties from Find_Orb (heliocentric; the real uncertainty of a one-opposition orbit is larger):
- GCT0518: 68 days (2022), 51 positions on 8 nights; a 53.8 ± 0.3 AU, e 0.355 ± 0.004. Near the 5:2 resonance: only 2 of 25 orbits stay in it for most of 10 million years.
- GCT0538: 133 days (2021), 129 positions on 25 nights; heliocentric a 42.018 ± 0.004 AU, e 0.1031 ± 0.0009 (Find_Orb, rms 0.10″).
- GCT0521 and GCT0522: 33 days (March–April 2026), 19 and 14 positions; a 5.163 ± 0.001 and 5.273 ± 0.001 AU. For each, 500 of 500 orbits drawn from the uncertainty librate around L4 over 10 kyr.
- GCT0523: 389 days, 2 oppositions (2020–2021), 14 positions; a 52.5 ± 0.1 AU, q 48.5 ± 0.9 AU (q stays above 45 AU at 3σ, so the detached class holds).
- GCT0526: 386 days, 2 oppositions (2006–2007), 9 positions; q 40.5 ± 1.3 AU, still loose.
- GCT0583 (GCS0194 when it had only 2010 positions): 22 positions on 17 nights in 3 oppositions (2010–2021), CFHT MegaCam and DECam; barycentric a 23.595 ± 0.001 AU, e 0.4206, q 13.67 AU. In my pixel test 3 of the 5 DECam positions found in 2021–2022 passed, one fewer than the 4 I had required beforehand. I accept the link because 8 of 9 CFHT positions of 2018 and 2021 passed the same test, and an orbit from the CFHT positions alone (19 of 19, rms 0.09″) predicts the DECam ones within 0.32″. The check for cometary activity is still open.

25 of the 26 objects added on 31 Dec 2026 are still in the list: GCT0749 was 2025 OP345, already designated, and is removed (see Corrections). All 25 have orbits from two or more oppositions, and I could not identify them with any object I could check. Their weak points:
- GCT0716 and GCT0718–GCT0723: the DECam positions are values from source catalogues, not yet measured again on the images. The H of these objects is provisional.
- GCT0717, GCT0725, GCT0726, GCT0727, GCT0728, GCT0732, GCT0739, GCT0740 and GCT0746 have two oppositions and arcs of 1.0 to 1.4 years. For GCT0740 q is 40.6 ± 0.7 AU.
- GCT0733: its second season rests on three faint detections (S/N 5–6).
- GCT0738: a 57.96 ± 0.39 AU, q 33.95 ± 0.14 AU.
- GCT0747 is the largest of them: H 5.2, 313–542 km for an albedo between 0.15 and 0.05.

Five more objects were added on 2026-12-31:
- GCT0750: Subaru HSC only, three oppositions from 2016 to 2020.
- GCT0751: it is too faint for most single exposures outside 2017. The other years come from sums of many exposures; see its page (gct0751).
- GCT0752: 23 of its 32 positions, those of 2022 and 2023, are values from source catalogues, not yet measured again on the images. No integration yet.
- GCT0753: most positions are values from source catalogues; see its page (gct0753).
- GCT0754: two oppositions, arc of 1.1 years. Its six DECam positions are faint, and three of them are sums of two to five images; see its page (gct0754).

Fifteen more objects were added on 2027-01-01:
- GCT0755: three oppositions from 2021 to 2024. Its positions are values from source catalogues. I have checked the six nights of 2021 and 2023 on the images, and the object is there in all of them; those of 2024 are not checked yet. Half of the 41 orbits I followed are lost within 4.9 million years.
- GCT0757–GCT0766: I had these ten with one season only, and now they have two to five. Nine were on my page of [one-season objects](https://skydex.org/gct-one-season-objects); GCT0764 was in this list as GCS0204. I could not identify them with any object I could check. I followed 25 orbits of each, the best one and 24 drawn from its errors, for 10 million years with the four giant planets. None of the ten is held in a resonance with Neptune. The closest case is GCT0757: 5 of its 25 orbits stay in the 7:4 for at least half of the time, and the best one does not.
- GCT0757, GCT0761 and GCT0765 have two oppositions and arcs of 0.8 to 1.1 years. The semi-major axis of GCT0757 is uncertain by 0.04 AU, more than that of the other nine.
- GCT0766 has two oppositions, 3.3 years apart. Its semi-major axis is uncertain by 0.02 AU and its perihelion by 0.16 AU.
- GCT0761 and GCT0765 rest on two oppositions, and a few of their positions of 2016 are uncertain on the images.
- GCT0762 and GCT0763: the positions of 2021 are values from a source catalogue.
- GCT0767: this is candidate C681 of Zesen Huang, listed from DECam images of 2019, and the credit for finding it goes to them. It was on my one-season page as GCS0050. I extended the orbit to four oppositions, from 2016 to 2022. All 25 orbits I followed stay in the 7:4 resonance with Neptune for 10 million years. The positions of 2021 and 2022 are values from a source catalogue. On one of the four CFHT nights of 2016 the object is about 0.7 mag fainter than expected.
- GCT0768: this is candidate C675 of Zesen Huang, listed from DECam images of 2019, and the credit for finding it goes to them. It was on my one-season page as GCS0049. I extended the orbit to three oppositions, 2019, 2021 and 2022. None of the 25 orbits I followed for 10 million years is held in the 7:4 resonance, which is close to it. The positions of 2021 and 2022 are values from a source catalogue.
- GCT0769: three oppositions, 2019, 2020 and 2021. It was on my one-season page as GCS0052. I could not identify it with any object I could check. None of the 25 orbits I followed for 10 million years is held in the 7:4 resonance, which is close to it. The positions of 2020 and 2021 are values from a source catalogue.
- GCT0770: three oppositions, 2014, 2017 and 2020, all from public Subaru HSC images. I first had it from 2017 only. Every position is measured on the images. 2014 is a single night with five exposures. I could not identify it with any object I could check. None of the 25 orbits I followed for 10 million years is held in a resonance with Neptune.

These fourteen orbits rest on public images taken by others, whom I thank for the observations:
- GCT0757: Subaru HSC images, and DECam images of the distant-object survey of S. Sheppard and C. Trujillo and of DELVE.
- GCT0758: Subaru HSC images, and DECam images of the survey of S. Sheppard and of the Legacy Surveys (DECaLS).
- GCT0759: CFHT images, and DECam images of the programmes of A. Parker and L. Allen.
- GCT0760: CFHT images of the programmes of B. Gladman and J.-M. Petit.
- GCT0761 and GCT0765: CFHT images of the programmes of B. Gladman.
- GCT0762 and GCT0763: CFHT images of the programmes of B. Gladman, and DECam images of the DEEP survey.
- GCT0764: CFHT images taken for the survey of M. Alexandersen, and Subaru HSC images taken by D. Tholen, S. Sheppard and C. Trujillo and by K. Ohtsuki, F. Yoshida, T. Terai and colleagues.
- GCT0766: DECam images, and Subaru HSC images taken for the MUSSES supernova survey by J. Jiang and colleagues.
- GCT0767: DECam images of the DEEP survey (2021 and 2022) and CFHT images of a programme of B. Gladman (2016).
- GCT0768: DECam images of the DEEP survey (2021 and 2022).
- GCT0769: DECam images; those of 2020 and 2021 are of the DEEP survey.
- GCT0770: Subaru HSC images of the HSC-SSP team and, for 2014, of the observers of programme o14015.

Four more objects were added on 2027-01-02:
- GCT0771: three oppositions, 2013, 2014 and 2016, in public CFHT and Subaru HSC images. It is now 61.4 AU from the Sun. All 25 orbits I followed stay in the 3:1 resonance with Neptune for 10 million years. I could not identify it with any object I could check. It is faint (r about 24.5), so the single detections are weak. Seven of its 17 positions are values from a source catalogue, and the other ten are measured on the images. The 2016 season is a single night. I thank the observers of these images.
- GCT0772: three oppositions, 2015, 2016 and 2018, in public CFHT and Subaru HSC images. It never comes closer than 42.5 AU to the Sun, and it is now 58.3 AU away. Its orbit is close to the 5:2 resonance with Neptune, but only 9 of the 25 orbits I followed for 10 million years stay in it at least half of the time, and none all the time, so I do not count it as resonant. It is faint (r about 24.9). 14 of its 22 positions are values from a source catalogue, and the other eight are measured on the images.
- GCT0773: three oppositions, 2015, 2016 and 2018, in public CFHT and Subaru HSC images. It is now 59.7 AU from the Sun. All 25 orbits I followed stay in the 2:1 resonance with Neptune for 10 million years. It is very faint (r about 25.4) and most of the single detections are weak: the case rests on all of them together. Nine of its 14 positions are values from a source catalogue, and the other five are measured on the images.
- GCT0774: two oppositions, 2014 and 2016, in public CFHT, Subaru HSC and DECam images. It was on my [one-season page](https://skydex.org/gct-one-season-objects) as GCS0237. It is now 31.2 AU from the Sun. All 25 orbits I followed stay in the 3:2 resonance with Neptune for 10 million years, like that of Pluto. All the positions are measured on the images. One of its two DECam nights is shallow, and the source is weak there.

I could not identify these three with any object I could check. The CFHT images of GCT0772 and GCT0773 are from programmes led by B. Gladman (15BP05, 16AP05 and 16BP06), and the Subaru images of both are from programme o18147. I thank them, and the observers of the images of GCT0774.

The identification check is a judgment based on counted orbit fits against the MPC catalogs. Some objects may have been designated by others after my check.

74 objects of this catalog have an MPC designation. Four were already known to me: GCT0044 = 2026 WM7, GCT0204 = 2026 XB1, GCT0084 = 2014 XU61 and GCT0040 = 2026 FU46. Two were added on 24 Dec 2026: GCT0197 = 2026 EB179 and GCT0556 = 2001 XU254 (known since 2001, see Corrections). The other 65 were added on 22 Dec 2026:
- 56 were identified by Wentao Li ([archival-tnos-matched-to-rubin-designations](https://skydex.org/archival-tnos-matched-to-rubin-designations)). I verified each with a joint Find_Orb fit of my positions and the MPC ones (at least 90% of the positions used, rms 0.05–0.15″; the same fits with a wrong designation all failed).
- 9 more came from my own check of the whole catalog, with the same fit: GCT0042 = 2026 EU176, GCT0099 = 2026 KV9, GCT0100 = 2026 KF10, GCT0181 = 2026 EF176, GCT0214 = 2026 EZ178, GCT0249 = 2026 GP131, GCT0312 = 2026 EE178, GCT0314 = 2025 KK71, GCT0377 = 2026 GW131.

Three more were added on 1 Jan 2027, found by a wider identity check of the whole list: GCT0320 = 2015 HR196, GCT0465 = 2025 HU115 and GCT0531 = 2026 GN134. They were designated after I had added them here. In the joint fits of my positions and the MPC ones 24 of 24, 71 of 73 and 17 of 17 positions are used.

The designation and the discovery credit are those recorded by the MPC. For GCT0168, GCT0274 and GCT0445 the MPC discovery exposure is earlier than my first one.

Twenty-three objects of this catalog were found independently by others, who published them or reported them to the MPC first or on the same day; they should be credited to them:
- Paul Barbaste ([decam-archive-tnos-mpc-2026-11-15](https://skydex.org/decam-archive-tnos-mpc-2026-11-15) and later findings): GCT0438 = PBT08 (MPC 2026-11-07), GCT0124 = PBFP08, GCT0261 = PBFE61, GCT0308 = PBFE27 (MPC 2026-11-15), GCT0253 = PBQ3P13, GCT0254 = PBQ3P08 (MPC 2026-11-17).
- Nassim Louissi: GCT0463 = VRG52A (MPC 2026-12-10).
- Marce Coll: GCT0280 = MC-KBO01, linked from isolated tracklets and sent to the MPC on 2026-12-10, the same day as my positions.
- J. Cody ([sfjc-archival-tnos](https://skydex.org/sfjc-archival-tnos)): GCT0581 = SFJC0010 = S02322A (MPC 2026-12-13). I have submitted my positions too. The two sets of positions fit one orbit: 17 of 17 used, rms 0.11″ (Find_Orb).
- Jinshuo Zhang and Jinbo Zhang ([decam-n1-nr22](https://skydex.org/decam-n1-nr22)): GCT0192 = NR22, published on 2026-12-13, the day I sent my positions to the MPC. 11 exposures are in common.
- F. M. Giorgi: GCT0656 = FMG1071, first published in Giorgi's catalogue (Zenodo 25157200, 13 Dec 2026). Frank Liao also found it ([dso0035-fmg1071-hsc-decam-2016-2020](https://skydex.org/dso0035-fmg1071-hsc-decam-2016-2020), MPC 2026-12-18): 9 of my 11 positions are the same detections as Liao's.
- Frank Liao ([d17n31-kbo-decam-2017](https://skydex.org/d17n31-kbo-decam-2017)): GCT0650 = D17N31 (MPC 2026-12-18). 19 of my 24 positions are the same detections of August 2017; those of June 2015 and June–July 2017 and the two-season orbit are mine.
- Zesen Huang ([huang-decam-distant-body-candidates](https://skydex.org/huang-decam-distant-body-candidates)): GCT0489 = C146, GCT0494 = C775, GCT0538 = C142, GCT0555 = C092, GCT0562 = C603, GCT0688 = C772, GCT0715 = C148, GCT0719 = C030, GCT0720 = C692, GCT0767 = C681 and GCT0768 = C675. Huang's list was public first.
I have now compared the whole list with Giorgi's catalogue, which covers the same public DECam and Subaru images. 77 objects of mine have nights in it. For many of them I had only part of the orbit, and I extended it with my own measurements on nights that Giorgi had linked first: those extensions should be credited to Giorgi. The column also_reported_by gives Giorgi's identifier for each object.

Each of the other matches was checked position by position (same-night rows within 5″). My later report of GCT0124 added its 2020–2024 DECam positions.

Twenty-nine of my Euclid objects were first published by Wenhan Peng, in the list of Euclid tracks [euclid-ees-tno](https://github.com/Atlantis138/euclid-ees-tno) (11 Dec 2026), before I added them here; the Euclid detections should be credited to Peng: GCT0585 = P1-346, GCT0586 = P1-404, GCT0588 = P1-239, GCT0589 = P1-232, GCT0590 = P1-394, GCT0591 = P1-393, GCT0592 = P1-288, GCT0593 = P1-426, GCT0594 = P1-194, GCT0595 = P1-094, GCT0596 = P1-132, GCT0598 = P1-229, GCT0600 = P1-503, GCT0601 = P1-095, GCT0604 = P1-583, GCT0605 = P1-454, GCT0609 = P1-473, GCT0610 = P1-547, GCT0612 = P1-067, GCT0615 = P1-006, GCT0616 = P1-181, GCT0652 = P1-073, GCT0665 = P1-291, GCT0666 = P1-231, GCT0667 = P1-198, GCT0670 = P1-571, GCT0671 = P1-154, GCT0672 = P1-176, GCT0673 = P1-235 (GCT0666 and GCT0667 are in the list but set aside there). GCT0588 and GCT0610 were also published here by David Jiménez Alba on the same day. The Subaru recoveries (for GCT0585, GCT0586 and GCT0615 the DECam ones too) and the multi-year orbits are mine.

## Left out
- Mean anomalies, epochs and the measured positions are not published here, except for the lead object and for the objects whose positions were sent to the MPC up to 12 Dec 2026 (ADES files attached, exactly as sent). For objects and extensions added from 13 Dec 2026 on, only the orbital elements are given.
- Other objects with a single opposition or an undetermined orbit are not included. The exceptions are GCT0514, GCT0516 and GCT0517, unusual orbits with a well-measured perihelion and inclination, each with its own page (skydex.org/gct0514, skydex.org/gct0516, skydex.org/gct0517), and GCT0518, GCT0538, GCT0521 and GCT0522 (uncertainties under Confidence).
- GCT0515 and GCD0001 have their own pages (skydex.org/gct0515, skydex.org/gcd0001) and are not repeated in this catalog.
- Objects that turned out to be earlier sightings of objects designated by others (precoveries) when I checked them are not included. Objects whose designation came or was recognised later stay in the list, with the designation in catalog.csv.

## Open questions
- Follow-up astrometry to confirm the extreme and retrograde orbits.
- More years of positions for the objects at the edge of a resonance.

## Reproduce
OrbitSift v0.1.0 (https://github.com/gioelecerati/OrbitSift, Zenodo record 24568670). Input data come from the public NOIRLab archive.

AI disclosure: the search, the fits and the checks were run with AI agents (Claude and Gemini) under my direction. Every object was checked against the images and the MPC catalogs before registration.

## Corrections
- 2026-12-10: first posting.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:12:25.155_0000COa5; 5 objects). MPC count updated to 56 of 407.
- 2026-12-10: added DECam cutouts of the lead object GCT0136 (2019 and 2023, single exposures, object at the centre; each frame checked against an earlier exposure of the same spot without the object).
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:17:26.683_0000COa6; 10 objects). MPC count updated to 66 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:30:27.399_0000COa8; 4 objects). MPC count updated to 70 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:43:36.041_0000COaE, 2026-12-10T20:43:43.068_0000COaF; 37 objects). MPC count updated to 107 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T20:57:36.738_0000COaI; 5 objects). MPC count updated to 112 of 407.
- 2026-12-10: added the ADES files sent to the MPC on 2026-12-10 (submissions 2026-12-10T21:03:47.566_0000COaO; 6 objects). MPC count updated to 118 of 407.
- 2026-12-11: added the ADES files sent to the MPC on 2026-12-10/11 (submissions 2026-12-10T23:06:10.616_0000CObS, 2026-12-10T23:06:12.432_0000CObT, 2026-12-10T22:14:16.006_0000CObD, 2026-12-11T01:39:30.935_0000CObh, 2026-12-11T01:44:55.475_0000CObj, 2026-12-11T01:44:56.906_0000CObk, 2026-12-11T01:56:42.645_0000CObo, 2026-12-11T02:30:01.951_0000COc2, 2026-12-11T02:44:17.634_0000COcA, 2026-12-11T06:47:36.448_0000COdX, 2026-12-11T06:54:28.168_0000COdb, 2026-12-11T06:54:30.885_0000COdc, 2026-12-11T06:54:34.038_0000COdd, 2026-12-11T06:54:37.087_0000COde, 2026-12-11T06:54:39.982_0000COdg, 2026-12-11T07:17:10.243_0000COdr, 2026-12-11T07:17:15.858_0000COdt; 122 objects). MPC count updated to 180 of 407.
- 2026-12-11: removed the ADES file of submission 2026-12-10T20:43:36.041_0000COaE, which the MPC rejected (more than 99 observation blocks); its rows were resent as 2026-12-10T23:06:10.616_0000CObS and 2026-12-10T23:06:12.432_0000CObT (attached), with 3 rows that matched other observers' unidentified tracklets left out.
- 2026-12-11: credited the eight objects found independently by P. Barbaste, N. Louissi and M. Coll (section Confidence).
- 2026-12-12: +17 objects GCT0495–GCT0511 (archival CFHT MegaCam 2004–2016, ≥ 2 oppositions each), total 424. Added the ADES files of 18 accepted MPC submissions (GCT0296: 2026-12-11T12:40:57.339_0000COgI; GCT0495–GCT0511: 2026-12-12T00:21:54.500_0000COlc to 2026-12-12T00:22:14.500_0000COls). GCT0296 row updated (arc 2013–2023, 21 nights, class resonant 9:4). MPC count updated to 198 of 424.
- 2026-12-12: H_V and diameters recomputed for all objects with one convention: H_V is now the Find_Orb value (orbit from the object's own positions, H-G phase law with G = 0.15, Find_Orb's band-to-V shifts) instead of the median r magnitude + 0.25 at the discovery distance (new values lower by 0.3 mag on median). CFHT MegaCam gri magnitudes are calibrated on Pan-STARRS r and are now treated as r (as w they came out 0.3-0.4 mag too bright). GCT0495-GCT0511 now have H_V and diameters. Same day: our DECam magnitudes measured on the images had been calibrated on Gaia G for every filter and labelled with the exposure's filter (g about 0.8 mag too bright, i and z about 0.5 too faint); they are now recalibrated in the band of each exposure (Gaia G/BP/RP colour terms, the same stars) and H_V and diameters are recomputed from them.
- 2026-12-12: +2 objects GCT0512 and GCT0513 (archival CFHT MegaCam 2010–2013, 2 oppositions each; H_V from the CFHT catalogue magnitudes of the same exposures), total 426. Added the ADES files of their accepted MPC submissions (GCT0512: 2026-12-12T10:20:33.836_0000COpg; GCT0513: 2026-12-12T13:49:37.196_0000COrH). MPC count updated to 200 of 426.
- 2026-12-12: +2 single-opposition objects on unusual orbits, each with its own page: GCT0514 (high-inclination Centaur, i 64°, perihelion 2029, DECam 2025) and GCT0516 (retrograde, comet-like, i 101°, q 5.9 AU, DECam 2026), total 428. Added the ADES files of their accepted MPC submissions (GCT0514: 2026-12-12T22:07:53.917_0000COvq; GCT0516: 2026-12-12T22:15:37.946_0000COvs). MPC count updated to 202 of 428.
- 2026-12-13: +10 objects GCT0517–GCT0526, total 438: GCT0517 (Jupiter-crossing Centaur, one opposition, own page), GCT0518 and GCT0519 (DECam COSMOS 2022, one opposition), GCT0520 (Uranus-crossing Centaur, DECam 2018–2025), GCT0521 and GCT0522 (Jupiter Trojans at L4, DECam 2026, 33-day arcs), GCT0523–GCT0526 (CFHT MegaCam, 2 oppositions each). All accepted by the MPC for processing (GCT0517: 2026-12-13T00:06:14.053_0000COwW; GCT0518: 2026-12-13T01:10:58.981_0000COwm; GCT0519: 2026-12-13T01:11:00.863_0000COwn; GCT0520: 2026-12-13T09:16:25.436_0000COyT; GCT0521: 2026-12-13T09:16:31.854_0000COyU; GCT0522: 2026-12-13T09:16:38.270_0000COyV; GCT0523: 2026-12-13T09:16:44.591_0000COyW; GCT0524: 2026-12-13T09:16:50.954_0000COyX; GCT0525: 2026-12-13T09:16:58.245_0000COyY; GCT0526: 2026-12-13T09:17:04.870_0000COyZ). MPC count updated to 212 of 438. GCT0458, GCT0496, GCT0506 and GCT0510 updated with archival CFHT extensions, also sent to the MPC (GCT0458: 2026-12-13T09:17:11.495_0000COya; GCT0496: 2026-12-13T09:17:18.019_0000COyb; GCT0506: 2026-12-13T09:17:24.457_0000COyc; GCT0510: 2026-12-13T09:17:31.021_0000COyd): new elements, arcs and counts in catalog.csv. From this update on, only orbital elements are posted here, no ADES files.
- 2026-12-13: MPC count updated to 355 of 438: 143 more objects were submitted to the MPC on 13 Dec 2026 as part of the archival backlog (submission IDs 2026-12-13T09:12:59.460_0000COyL to 2026-12-13T09:14:14.234_0000COyR, all accepted for processing). submitted_to_mpc updated in catalog.csv; no other change.
- 2026-12-14: +19 objects with orbits from 2 or more oppositions (archival CFHT MegaCam 2011–2025), total 457: GCT0527, GCT0528, GCT0529, GCT0530, GCT0531, GCT0532, GCT0533, GCT0534, GCT0535, GCT0536, GCT0537, GCT0543, GCT0544, GCT0545, GCT0546, GCT0547, GCT0548, GCT0549, GCT0550. All accepted by the MPC for processing (submission IDs 2026-12-14T11:01:50.233_0000CP9v to 2026-12-14T11:06:10.363_0000CPAJ). GCT0519 updated with its 2021 DECam observations (2026-12-14T11:01:38.035_0000CP9u): arc 2021–2022, 2 oppositions, new elements in catalog.csv. MPC count updated to 374 of 457. Orbital elements only, no positions.
- 2026-12-15: +7 objects, total 464. GCT0551, GCT0552, GCT0553 and GCT0554: orbits from 2 oppositions (archival CFHT MegaCam 2009–2011), submitted to the MPC (submission IDs 2026-12-14T12:16:22.153_0000CPDz to 2026-12-14T12:16:56.461_0000CPE2). GCT0555 and GCT0556: orbits from 2 or more oppositions (archival DECam 2016–2021), not yet submitted. GCT0538: one opposition (DECam 2021, 26 nights, 133 days), submitted to the MPC (2026-12-14T11:03:54.526_0000CPA7). MPC count updated to 379 of 464. Orbital elements only, no positions.
- 2026-12-16: +1 object, total 465. GCT0139: second opposition found in archival DECam images of 2019, so its orbit now rests on 2019 and 2025–2026 (23 positions on 16 nights; hot classical, a 43.70 AU, e 0.098, i 10.8°). Its 2025–2026 positions were accepted by the MPC for processing; the 2019 ones are not yet submitted. GCT0555 and GCT0556: elements refreshed after their positions were re-measured. MPC count 380 of 465. Orbital elements only, no positions.
- 2026-12-17: +2 objects with orbits from 2 oppositions (archival DECam 2021–2023), total 467. GCT0542: hot classical, high-inclination (a 43.33 AU, e 0.074, i 33.0°; 45 positions on 15 nights, 2021-12-28 to 2023-03-25); 29 of its 45 positions were submitted to the MPC on 12 and 14 Dec 2026. GCT0557: inner classical (a 38.51 AU, e 0.025, i 19.9°; 31 positions on 10 nights, 2022-01-03 to 2023-03-25); not submitted to the MPC. Neither matches a known object (Find_Orb fits against the distant-object and MPCORB lists). MPC count 381 of 467. Orbital elements only, no positions.
- 2026-12-18: +3 objects with orbits from 2 oppositions, total 470; +1 orbit extended. GCT0559 (cold classical, a 44.56 AU, e 0.098, i 2.5°; 20 obs on 4 nights, 2016-04 to 2017-01) and GCT0560 (cold classical, a 43.16 AU, e 0.059, i 2.5°; 19 obs on 4 nights, 2016-04 to 2017-02): observations are Subaru HSC (T09) tracklets of other observers in the MPC Isolated Tracklet File (ITF); ours is the linkage and orbit (confirmed on 2 additional HSC nights each); not submitted to the MPC. GCT0562 (hot classical, high-inclination, a 42.10 AU, e 0.137, i 23.1°; 10 DECam W84 obs on 6 nights, 2024-01-29 to 2025-05-28, arc 485 d; LS DR10 AB H_V 6.50 ± 0.32 with ~0.5 mag rotational brightening on 2025-05-19, Find_Orb H 6.3): not submitted to the MPC. GCT0371: elements and arc updated to 3 oppositions (2022-08-25 to 2025-01-04, 13 obs on 13 nights, arc 863 d; barycentric a 40.950 AU, e 0.1286, i 27.677°; Find_Orb 13/13 rms 0.119"). MPC count 381 of 470. Orbital elements only, no positions.
- 2026-12-22: +2 single-opposition objects with a well-determined orbit, total 472 at that step, both from archival CFHT MegaCam images and not submitted to the MPC. GCS0194: Centaur (a 23.7 AU, e 0.413, i 17.8°, barycentric), now GCT0583, see below. GCS0204: scattered disk, provisional (a 54.0 AU, e 0.276, i 5.2°). Neither matches a known object (40 and 42 joint Find_Orb fits against MPCORB and Distant.txt). MPC count 381 of 472. Orbital elements only, no positions.
- 2026-12-22: MPC designations added for 67 objects in catalog.csv (column mpc_designation), 69 in total. 56 of the matches are by Wentao Li (archival-tnos-matched-to-rubin-designations), verified here; 9 are from my own check; GCT0040 = 2026 FU46 and GCT0084 = 2014 XU61 were known and missing here. The orbits of the 65 are now joint fits with the published MPC positions.
- 2026-12-22: H_V and diameters corrected for 35 objects with CFHT MegaCam data: some magnitudes already converted to V had been labelled r, and some wide-band gri magnitudes calibrated on r had been labelled w. H_V changes by −0.2 to +0.3 mag. Positions and orbits did not change.
- 2026-12-22: GCT0551 now includes 8 DECam positions of 2025 (3 oppositions, 19 positions on 11 nights). GCT0122: one position removed because it does not belong to this object (22 left, same orbit).
- 2026-12-22: +12 objects with orbits from 2 to 4 oppositions, total 484, and GCS0194 becomes GCT0583 (Centaur, now 3 oppositions, 2010–2021: a 23.60 AU, e 0.421, q 13.67 AU, i 17.9°). All were single-season objects of mine, found again in other years in archival Subaru HSC, DECam and CFHT images: GCT0566 (scattering, a 44.12 AU, e 0.431, i 27.3°), GCT0567 (hot classical, near the 3:2 resonance, not integrated, a 39.62 AU, e 0.190, i 4.1°), GCT0568 (cold classical, a 42.91 AU, e 0.027, i 2.8°), GCT0569 (cold classical, a 43.23 AU, e 0.074, i 1.7°), GCT0571 (cold classical, a 43.92 AU, e 0.098, i 4.2°), GCT0573 (cold classical, a 43.94 AU, e 0.099, i 2.8°), GCT0574 (hot classical, a 46.52 AU, e 0.080, i 17.1°), GCT0575 (hot classical, a 43.54 AU, e 0.036, i 12.4°), GCT0576 (hot classical, a 41.56 AU, e 0.050, i 15.6°), GCT0580 (scattered disk, a 48.27 AU, e 0.331, i 19.1°), GCT0581 (hot classical, a 45.49 AU, e 0.208, i 15.7°), GCT0582 (scattered disk, a 83.62 AU, e 0.578, i 25.6°). In control searches with shifted orbits none reached the score of the real one (200 controls for each object). None matches an object designated by the MPC in the pairs I could settle; for GCT0567 one identity check with a poorly observed older object is still open. GCT0581 was also found by J. Cody (S02322A). Some positions of GCT0568, GCT0575 and GCT0580 were submitted to the MPC on 11–12 Dec 2026 under their earlier numbers GCS0032, GCS0070 and GCS0155; the others are not submitted. MPC count 384 of 484. Orbital elements only, no positions.
- 2026-12-22: +11 objects, total 495. I found them in the public Euclid DR1 images and then again in older archival images (Subaru HSC for all 11; DECam too for GCT0584, GCT0585 and GCT0586): orbits from 2 to 6 oppositions, 2016–2024, arcs of 5.2 to 7.4 years. GCT0584 (hot classical, a 46.87 AU, e 0.216, i 15.3°), GCT0585 (cold classical, at the edge of the 7:4 resonance, a 43.66 AU, e 0.041, i 0.8°), GCT0586 (cold classical, a 43.77 AU, e 0.065, i 1.6°), GCT0588 (cold classical, a 44.89 AU, e 0.100, i 1.2°), GCT0589 (hot classical, a 40.94 AU, e 0.095, i 14.9°), GCT0590 (cold classical, a 44.70 AU, e 0.049, i 2.6°), GCT0591 (cold classical, a 44.06 AU, e 0.083, i 1.0°), GCT0592 (cold classical, a 45.14 AU, e 0.117, i 1.1°), GCT0593 (cold classical, a 46.01 AU, e 0.050, i 1.4°), GCT0594 (resonant 7:4, a 43.61 AU, e 0.129, i 1.5°), GCT0595 (cold classical, a 43.75 AU, e 0.038, i 0.7°). GCT0594 librates in the 7:4 resonance with Neptune in all 41 orbit clones over 10 million years. GCT0585 librates there only at intervals. Two reserves: the search alone did not pass the threshold I had set beforehand for GCT0589 and GCT0591; I accepted them after an extra test on independent exposures, added after the find. GCT0595 was found at the second attempt of the search, with more exposures. Two were first published here by others. GCT0584 is EBL2_548_2366 of David Jiménez Alba (11 Dec 2026, Euclid and DECam images of the same night); Craig Vander Galien (EUC077_0088, 16 Dec 2026) followed it in DECam images over four oppositions and submitted it to the MPC; I add the Subaru positions of 2019 and 2020. GCT0588 is EB0-B02 of David Jiménez Alba (11 Dec 2026, Euclid images); the Subaru recovery and the multi-year orbit are mine. The other nine are also in Wenhan Peng's list (see 2026-12-23). None matches an object designated by the MPC: I tested the 422 candidate pairs with MPCORB and Distant.txt of 22 Dec 2026 one by one, against the published observations of each object. Not submitted to the MPC. Orbital elements only, no positions.
- 2026-12-22: `also_reported_by` is now complete for published positions. I compared all my objects with every position published on Skydex up to today, by exposure and by orbit; 25 of the 495 are also in entries of others. 19 of them were reported to the MPC by others before any report of mine: GCT0069 (Rubin-C, Joshua Wolk, Will DePue, Luke Farritor, 5 Nov), GCT0076 (DTN0019, Danielius Stasiulis, 20 Dec), GCT0122 (XMM41C, Nassim Louissi, 10 Dec), GCT0124 (PBFP08, Paul Barbaste, 15 Nov), GCT0191 (XMM35B, Nassim Louissi, 10 Dec), GCT0209 (XMM38A, Nassim Louissi, 10 Dec), GCT0247 (D001, Brandon Schlichter, 15 Dec), GCT0253 (PBQ3P13, Paul Barbaste, 17 Nov), GCT0254 (PBQ3P08, Paul Barbaste, 17 Nov), GCT0261 (PBFE61, Paul Barbaste, 15 Nov), GCT0280 (MC-KBO01, Marce Coll, 10 Dec), GCT0308 (PBFE27, Paul Barbaste, 15 Nov), GCT0335 (DP2-V001, Joshua Wolk, Will DePue, Luke Farritor, 17 Nov), GCT0427 (XMM40D, Nassim Louissi, 10 Dec), GCT0438 (PBT08, Paul Barbaste, 7 Nov), GCT0443 (L012, Brandon Schlichter, 7 Dec), GCT0463 (VRG52A, Nassim Louissi, 10 Dec), GCT0581 (S02322A, J. Cody, 13 Dec), GCT0584 (EUC077_0088, Craig Vander Galien, 16 Dec). Entries without positions could not be compared.
- 2026-12-22 (evening): +12 objects, total 507, found in the same way: in the public Euclid DR1 images and then again in older archival Subaru HSC images of at least two other years or seasons. 2017–2023, arcs of 4.2 to 6.5 years. GCT0596 (inner classical, a 37.845 ± 0.001 AU, e 0.052, i 1.0°), GCT0598 (cold classical, a 42.587 ± 0.001 AU, e 0.062, i 3.4°), GCT0599 (hot classical, a 43.571 ± 0.002 AU, e 0.179, i 19.9°), GCT0600 (cold classical, a 44.539 ± 0.002 AU, e 0.114, i 4.2°), GCT0601 (hot classical, a 44.917 ± 0.002 AU, e 0.130, i 2.7°), GCT0602 (hot classical, high-inclination, a 40.949 ± 0.004 AU, e 0.108, i 29.8°), GCT0603 (plutino (3:2), high-inclination, a 39.370 ± 0.048 AU, e 0.217, i 25.8°), GCT0604 (plutino (3:2), a 39.390 ± 0.002 AU, e 0.209, i 18.3°), GCT0605 (hot classical, a 42.725 ± 0.007 AU, e 0.122, i 19.3°), GCT0607 (cold classical, a 43.966 ± 0.003 AU, e 0.026, i 1.1°), GCT0609 (scattered disk, a 66.25 ± 0.21 AU, e 0.416, i 12.2°), GCT0610 (hot classical, high-inclination, a 41.811 ± 0.005 AU, e 0.129, i 22.6°) (barycentric elements; formal 1σ of a from Find_Orb). The plutinos GCT0603 and GCT0604 stay in the 3:2 resonance with Neptune in all the orbit clones I integrated (5 or 10 million years). GCT0599 is close to the 7:4 resonance and GCT0600 to the 9:5, but they librate only at intervals. The search score of GCT0609 passed the threshold by little; seven Subaru exposures of another season, October 2019, confirm it. For GCT0609 the formal error of a is 0.21 AU; leaving out one season moves a by about 1.6 AU. Two were first published here by David Jiménez Alba, from the Euclid images (11 Dec 2026): GCT0603 is his EB0X12 and GCT0610 his EB0-B01; the Subaru recovery and the multi-year orbits are mine. Seven of the other ten are also in Wenhan Peng's list (see 2026-12-23). For GCT0599, GCT0602 and GCT0607 I found no match among published positions; David Jiménez Alba reports 561 objects in the same Euclid strip and gives positions for 34, so some of the three may be among his. None matches an object designated by the MPC (420 candidate pairs with MPCORB and Distant.txt of 22 Dec 2026, tested one by one). The Euclid detections of several of my Euclid objects, GCT0588 among them, are also in the MPC's isolated-tracklet file of 22 December 2026, reported under Euclid's own program code (M. Pontinen) and not linked to other years; they were not in the file of 13 December. GCT0589: four more Subaru positions of October to December 2019, now three oppositions and 30 positions. GCT0591: one Euclid position removed (0.12″ off), same orbit. None of these objects has been submitted to the MPC. Orbital elements only, no positions.
- 2026-12-22 (night): +2 objects, total 509, both seen in the public Euclid DR1 images and then again in older archival Subaru HSC images. GCT0611 (scattered disk, a 88.54 ± 0.02 AU, e 0.595, i 32.1°, q 35.8 AU) was first published here by David Jiménez Alba as ECOS02, from the Euclid images (11 Dec 2026). I add the Subaru positions of 2015 to 2019 and the multi-year orbit: 75 positions over four oppositions, arc of 9.7 years. Of the nine Subaru positions four are sums of the exposures of one night and five are single exposures; the evidence is the whole track. GCT0612 (hot classical, a 43.469 ± 0.002 AU, e 0.061, i 8.8°): 28 positions over three oppositions, 2017–2023, arc of 6.4 years. Its second Subaru season has one position; other exposures of that season support it. It is also in Wenhan Peng's list (see 2026-12-23). Barycentric elements; formal 1σ of a from Find_Orb. Neither matches an object designated by the MPC (60 candidate pairs with MPCORB and Distant.txt of 22 Dec 2026, tested one by one). None of these objects has been submitted to the MPC. Orbital elements only, no positions.
- 2026-12-22: GCT0597 and GCT0606: withdrawn.
- 2026-12-23: credit to Wenhan Peng for 19 objects (section Confidence and column also_reported_by). I had not compared my Euclid objects with this list before. At least 11 Euclid positions of each object are the same detections. The entries of 2026-12-22 that reported no match for 17 of them are corrected. Orbits and number of objects did not change.
- 2026-12-24: +31 objects with orbits from 2 or more oppositions, total 540: GCT0192, GCT0197, GCT0613–GCT0620 and GCT0650–GCT0670; elements, arcs and number of positions are in catalog.csv. The most unusual: GCT0659 (a 134.4 AU, q 38.5 AU, i 5.2°), GCT0614 (a 110.0 AU, q 44.0 AU, i 32.2°), GCT0651 (a 99.6 AU, q 35.8 AU, i 42.7°), GCT0613 (a 98.1 AU, q 35.4 AU, i 10.8°) and GCT0664 (a 43.4 AU, q 10.7 AU, i 25.8°). Ten of the 31 were found or published by others too, see Confidence. GCT0459 was wrong: with more positions it is a cold classical (a 42.87 AU, e 0.065), not a scattered disk object at 45.8 AU. GCT0556 is not new: it is 2001 XU254; its position of 2016 belonged to another source and is removed, and the orbit is now the joint fit with the MPC positions. 57 other rows are refreshed (positions added or removed, night counts, H, MPC status); GCT0538 has 25 nights, not 26. MPC count 393 of 540. Orbital elements only, no positions.
- 2026-12-26: +18 objects with orbits from 2 or more oppositions, total 558: GCT0090, GCT0170, GCT0398, GCT0671–GCT0673, GCT0675, GCT0677, GCT0682–GCT0684, GCT0688–GCT0693 and GCT0715; elements, arcs and number of positions are in catalog.csv. GCT0090, GCT0170 and GCT0398 are older objects of mine whose orbit now rests on more seasons, on nights that F. M. Giorgi linked first. The most unusual: GCT0684 (a 71.2 AU, q 29.8 AU, i 32.9°) and the Centaur GCT0675 (a 17.2 AU, q 12.8 AU, i 8.6°). GCT0715 was linked in DECam source catalogues with a search for slow objects and then found in public Subaru images of nights not used for the link; its DECam positions are catalogue values, not yet re-measured on the images. GCT0677 (7:4), GCT0690 (5:2) and GCT0691 (3:2) stay in resonance with Neptune in all 7 orbits I integrated for 5 million years. 78 other rows are refreshed: new nights, new elements and the credits to F. M. Giorgi. Seven of them now have a firm resonant class after the same integrations: GCT0227 (5:2), GCT0430 (4:1), GCT0273, GCT0297, GCT0320, GCT0343 and GCT0492 (3:2). GCT0014, GCT0015 and GCT0077 now include my positions of 15 Dec 2026 from the Telescopio Nazionale Galileo (Z19), sent to the MPC on 18 Dec 2026. The other new positions are not submitted to the MPC. MPC count 395 of 558. Orbital elements only, no positions.
- 2026-12-26: +1 object, total 559: GCT0714, an extreme TNO (a 463 AU, q 38.7 AU, i 18.8°), with its own page (gct0714). Nine of its 15 positions were submitted to the MPC today (submission 2026-12-26T09:42:45.650_0000CSDK, accepted for processing). MPC count 396 of 559. Orbital elements only, no positions.
- 2026-12-26: all 559 objects have now been submitted to the MPC (396 before). `submitted_to_mpc` updated in catalog.csv for the other 163. For GCT0559 and GCT0560 the observations belong to other observers and were already in the MPC file of unlinked observations. No other change.
- 2026-12-27: classes of 97 objects changed after 10-million-year integrations of 25 orbits for each object (page gct-neptune-resonances). 124 objects stay in a resonance with Neptune for the whole time; five provisional resonance labels were removed (GCT0101, GCT0293, GCT0331, GCT0479, GCT0505). No change to orbits or positions.
- 2026-12-28: +1 object, total 560: GCT0736, a damocloid on a nearly polar orbit (a 177.7 AU, q 11.3 AU, i 82.0°), with its own page (gct0736). 18 of its 20 positions were submitted to the MPC today (submission 2026-12-28T09:05:18.594_0000CSh9, accepted for processing). Orbital elements only, no positions.
- 2026-12-28: +1 object, total 561: GCT0737, an extreme TNO (a ≈ 1,090 AU, uncertain, between 850 and 1,700; q 44.3 AU, i 2.4°), with its own page (gct0737). 18 of its 23 positions were submitted to the MPC today (submission 2026-12-28T09:47:38.823_0000CShe, accepted for processing). Orbital elements only, no positions.
- 2026-12-29: +1 object, total 562: GCT0741, a Neptune Trojan at L4 (a 30.00 AU, e 0.072, i 29.8°), found in archival CFHT images of 2022 and then in Subaru images of 2014. The seven Neptune Trojans of the survey have their own page (gct-neptune-trojans-l4). All 44 positions were submitted to the MPC today (submission 2026-12-29T01:29:57.478_0000CSqT, accepted for processing). Orbital elements only, no positions.
- 2026-12-31: +26 objects with orbits from 2 or more oppositions, total 588: GCT0713, GCT0716–GCT0734, GCT0738–GCT0740, GCT0746, GCT0747 and GCT0749; elements, arcs and number of positions are in catalog.csv. The most unusual are the detached objects GCT0713 (a 132.2 AU, q 40.5 AU, i 23.0°) and GCT0739 (a 123.5 AU, q 38.3 AU, i 29.6°); the largest is GCT0747 (H 5.2). GCT0723 (7:4), GCT0724 (4:3), GCT0731 (3:2) and GCT0749 (5:3) are in resonance with Neptune. GCT0719 and GCT0720 were published first by Zesen Huang (C030 and C692). The page said that all objects had been submitted to the MPC: of the 26 new ones only GCT0713 and GCT0716 have been, so the count is now 564 of 588. The row of GCT0741 is refreshed (47 positions on 13 nights, three oppositions; 44 of them were submitted). Apart from the credits below, no other row changed. Orbital elements only, no positions.
- 2026-12-31: credit to Zesen Huang for seven objects already in this catalogue, GCT0489 (C146), GCT0494 (C775), GCT0538 (C142), GCT0555 (C092), GCT0562 (C603), GCT0688 (C772) and GCT0715 (C148), which were public first in Huang's list (section Confidence and column also_reported_by).
- 2026-12-31: +2 objects, total 590: GCT0750 (hot classical, high-inclination, a 38.03 AU, q 35.4 AU, i 39.4°, three oppositions) and GCT0751 (detached, a 88.1 AU, q 56.6 AU, i 38.0°, five oppositions), with its own page (gct0751). GCT0747 has been submitted to the MPC. Seven of the 17 positions of GCT0751 had been submitted on 11 Dec 2026 as GCD0004; the others follow; MPC count 566 of 590. No other row changed. Orbital elements only, no positions.
- 2026-12-31: +3 objects, total 593: GCT0752 (Centaur, a 22.4 AU, q 13.7 AU, i 17.3°, three oppositions), GCT0753 (on an almost upright orbit, a 41.0 AU, q 11.7 AU, i 74.2°, four oppositions), with its own page (gct0753), and GCT0754 (plutino, a 39.3 AU, q 30.2 AU, i 46.6°, two oppositions; all 41 orbits I followed stay in the 3:2 resonance with Neptune for 10 million years). They are not submitted to the MPC yet; MPC count 566 of 593. Orbital elements only, no positions.
- 2026-12-31: 33 rows of catalog.csv corrected; the number of nights does not change in any of them. In 17 rows H and the size change, because the DECam catalogue magnitudes, or the bands they were given in, have been corrected: GCT0174, 0287, 0294, 0301, 0424, 0426, 0431, 0434, 0461, 0490, 0514, 0516, 0517, 0520, 0521, 0522 and 0583. The pages of GCT0514, GCT0516 and GCT0517 now give the same values. In 17 rows the number of positions is lower, because I removed duplicate catalogue rows of the same exposures: GCT0030, 0053, 0057, 0058, 0065, 0066, 0070, 0072, 0075, 0095, 0117, 0189, 0240, 0280, 0431, 0441 and 0466. For GCT0466 this also changes the orbit slightly (a from 36.595 to 36.603 AU).
- 2026-12-31: GCT0754 now has its own page (gct0754). Totals and MPC count do not change.
- 2027-01-01: a wider identity check of the whole list found four objects that are already designated. GCT0320 = 2015 HR196, GCT0465 = 2025 HU115 and GCT0531 = 2026 GN134 were designated after I had added them, and stay in the list (column mpc_designation); their orbit is now the joint fit with the MPC positions. GCT0749 is removed: it is 2025 OP345, a Rubin discovery already designated when I added it on 31 Dec 2026. I missed it because its published arc is only 18 days. The discovery credit is the one in the MPC's record. 74 objects now have a designation.
- 2027-01-01: GCT0751: positions measured again and submitted to the MPC in full. a from 88.057 to 88.071 AU, H from 7.2 to 7.0 and size from 125–216 to 138–239 km; the change of size comes from the colour conversion, not from a brighter object. GCT0754: submitted to the MPC on 2026-12-31 (UTC), after a new measurement: a from 39.338 to 39.341 AU and size from 95–164 to 96–167 km. I had written that each of its DECam positions is the sum of one night: this is true for three of the six.
- 2027-01-01: +1 object: GCT0755 (Centaur, a 23.1 AU, q 12.3 AU, i 12.2°, three oppositions). It is not submitted to the MPC yet. With GCT0749 removed the total is still 593; MPC count 567 of 593. Orbital elements only, no positions.
- 2027-01-01: +10 objects, GCT0757–GCT0766, with orbits from two to five oppositions (2011–2024). One of them, GCT0764, replaces GCS0204, so the total goes from 593 to 602. GCS0204 had five positions of 2011; GCT0764 has 14 over four oppositions, and its class changes from scattered disk (provisional) to detached (a from 53.99 to 53.75 AU, q from 39.10 to 38.95 AU). The five positions of 2011 had been submitted to the MPC in December 2026; the rest, and the other nine objects, are not submitted yet. MPC count 567 of 602. Orbital elements only, no positions.
- 2027-01-01: GCT0755 has 22 positions on 15 nights instead of 23 on 16. I removed one night of 2023, because on the image another source lies at the same place. The semi-major axis changes by 0.001 AU.
- 2027-01-01: +3 objects, total 605: GCT0767 (resonant 7:4, a 43.67 AU, e 0.035, i 11.8°, four oppositions), which is candidate C681 of Zesen Huang, credited first; GCT0768 (cold classical, a 43.76 AU, e 0.049, i 2.5°, three oppositions), which is candidate C675 of Zesen Huang, credited first; GCT0769 (cold classical, a 43.85 AU, e 0.068, i 2.6°, three oppositions). Not submitted to the MPC. MPC count 567 of 605. Orbital elements only, no positions.
- 2027-01-01: +1 object, total 606: GCT0770 (detached, a 50.05 AU, e 0.264, q 36.8 AU, i 10.7°, three oppositions). Not submitted to the MPC. MPC count 567 of 606. Orbital elements only, no positions.
- 2027-01-02: +1 object, total 607: GCT0771 (resonant 3:1, a 62.78 AU, e 0.444, q 34.9 AU, i 13.6°, three oppositions). Not submitted to the MPC. MPC count 567 of 607. Orbital elements only, no positions.
- 2027-01-02: +3 objects, total 610: GCT0772 (detached, a 55.39 AU, e 0.233, q 42.5 AU, i 26.9°, three oppositions); GCT0773 (resonant 2:1, a 47.86 AU, e 0.317, q 32.7 AU, i 3.8°, three oppositions); GCT0774 (plutino, a 39.32 AU, e 0.293, q 27.8 AU, i 12.6°, two oppositions, until now GCS0237 on the one-season page). Not submitted to the MPC. MPC count 567 of 610. Orbital elements only, no positions.
