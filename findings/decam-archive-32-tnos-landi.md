---
id: decam-archive-32-tnos-landi
name: "Landi survey (lead: SLLTNN26)"
batch_count: 160
short_description: "Landi survey: candidate Kuiper belt objects found in archival telescope images"
claim: "One hundred and sixty trans-Neptunian object candidates measured in public archival images (1507 positions: 802 from DECam, 417 from CFHT MegaCam and 288 from Subaru HSC). Orbits are fitted for 48 of them, seen in 2 to 4 oppositions between 2011 and 2023. The other 112 have no determined orbit: they were seen in one season only, over 2 to 62 days. The same search also found, without prior knowledge of them, 22 objects already reported by others: 17 with an MPC designation, listed separately with longer arcs, and five published by Huang et al. They are not counted."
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
  ra_deg: 215.409758
  dec_deg: -12.456863
  epoch_mjd: 56777.143999
identifiers:
  - "SLLTN + internal number (MPC trkSub; full list in catalog.csv and objects_group_B.csv)"
  - "SLLTNE3"
  - "SLLTNW0 to SLLTNW7"
  - "SLLTNW8 to SLLTNW10"
  - "SLLTNZ1 to SLLTNZ10"
  - "SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10"
  - "SLLTNV1 to SLLTNV8"
  - "SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21"
  - "SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29"
  - "SLLTNU30 and SLLTNU31"
  - "SLLTNU32 to SLLTNU36"
  - "SLLTNX1 to SLLTNX13 and SLLTNX15 to SLLTNX89"
  - "doi:10.5281/zenodo.25679173 (first 32 objects)"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. SLLTNN26 moved 4.9" in 1.7 hours'
  cutouts:
  - src: findings/assets/decam-archive-32-tnos-landi/n26_motion_rgb.webp
    label: "02:37 (red), 03:27 (green) and 04:16 UTC (blue) overlaid: stars stay white, SLLTNN26 moves"
    crosshair: false
  - src: findings/assets/decam-archive-32-tnos-landi/n26_motion1.webp
    label: "2014-04-30 · 02:37 UTC · DECam VR"
    crosshair: [0.421, 0.526]
  - src: findings/assets/decam-archive-32-tnos-landi/n26_motion2.webp
    label: "2014-04-30 · 03:27 UTC · DECam VR"
    crosshair: [0.500, 0.500]
  - src: findings/assets/decam-archive-32-tnos-landi/n26_motion3.webp
    label: "2014-04-30 · 04:16 UTC · DECam VR"
    crosshair: [0.578, 0.477]
summary_rows:
  - label: objects
    value: "160: 48 with orbits, 112 without"
    dim: "1507 positions · 4 to 24 nights for each object with an orbit"
  - label: arcs
    value: "0.8 to 8.1 years, median 1.2"
    dim: "for the 48 objects with orbits"
  - label: lead object
    value: "SLLTNN26: a 45.08 au, e 0.118, i 7.16°"
    dim: "42 positions on 24 nights, 2013 to 2016 · mag 24.0"
  - label: MPC
    value: "all 160 submitted, 25 to 30 December 2026"
    dim: "receipts only, no designation yet · not sent: two positions of SLLTNZ2"
viewer_data:
  export_pill: "160 TNO candidates · archival images · 48 with orbits"
  orbits_file: findings/code/decam-archive-32-tnos-landi/orbits.json
  el:
    a: 45.15243
    e: 0.120386
    i: 7.16152
    node: 49.48303
    peri: 83.08116
    M0: 71.04354
    n: 0.003248496
    epoch: 2456776.791561
  dots:
  - {x: -40.46, y: -8.47, z: -0.93}
  - {x: -29.52, y: -25.52, z: -0.72}
  - {x: -30.91, y: -26.71, z: 0.62}
  - {x: -33.66, y: -28.89, z: 0.32}
  - {x: -36.45, y: -29.14, z: -0.58}
  - {x: -31.93, y: -27.37, z: 0.71}
  - {x: -30.97, y: -26.38, z: 2.09}
  - {x: -32.57, y: -28.3, z: 1.82}
  - {x: -34.67, y: -23.24, z: -1.48}
  - {x: -31.09, y: -19.14, z: -2.67}
  - {x: -28.96, y: -19.84, z: -0.67}
  - {x: -35.8, y: -24.52, z: -1.29}
  - {x: -38.03, y: -26.3, z: -2.8}
  - {x: -27.75, y: -32.69, z: 1.59}
  - {x: -31.31, y: -22.44, z: -0.73}
  - {x: -41.06, y: -28.71, z: -0.67}
  - {x: -31.37, y: -28.45, z: -0.85}
  - {x: -35.53, y: -25.7, z: 1.3}
  - {x: -30.57, y: 29.96, z: -0.24}
  - {x: -31.33, y: 29.89, z: 0.32}
  - {x: -30.6, y: 29.34, z: -0.67}
  - {x: -29.51, y: 28.75, z: -0.3}
  - {x: -27.57, y: 26.15, z: -0.21}
  - {x: -35.04, y: 33.1, z: -0.01}
  - {x: -34.58, y: 33.86, z: -0.55}
  - {x: -30.45, y: 29.5, z: 0.42}
  - {x: 14.6485, y: 39.4671, z: 1.2013}
  - {x: 16.895, y: 43.6537, z: 1.2971}
  - {x: 17.1814, y: 44.4422, z: 0.543}
  - {x: 15.6268, y: 40.5073, z: 0.6459}
  - {x: 14.4407, y: 40.3449, z: 1.3806}
  - {x: 15.11, y: 40.0821, z: 1.8616}
  - {x: 15.8468, y: 34.2457, z: 3.3902}
  - {x: 13.4105, y: 39.9492, z: 1.1261}
  - {x: 13.2091, y: 34.9103, z: 1.4567}
  - {x: 14.43, y: -39.16, z: 0.22}
  - {x: 14.2, y: -38.57, z: -0.64}
  - {x: 14.23, y: -39.26, z: -0.02}
  - {x: 14.2863, y: 41.8024, z: 2.4226}
  - {x: 14.9276, y: 42.0314, z: 2.542}
  - {x: 13.084, y: 38.4525, z: 2.3317}
  - {x: 14.3947, y: 35.8913, z: 2.1193}
  - {x: 15.344, y: 39.1508, z: 1.5314}
  - {x: 13.2864, y: 33.7059, z: 1.246}
  - {x: 16.1998, y: 40.3364, z: 1.6512}
  - {x: 11.3541, y: 32.1843, z: 0.8571}
  - {x: 14.3986, y: 41.192, z: 0.6001}
  - {x: 14.9304, y: 41.0232, z: 0.2946}
  - {x: 12.6703, y: 33.1922, z: 2.1243}
  - {x: 11.8633, y: 30.5427, z: 2.1524}
  - {x: 14.0095, y: 41.9534, z: 3.3945}
  - {x: 13.6716, y: 38.7511, z: 3.6235}
  - {x: 13.3654, y: 36.0068, z: 3.7942}
  - {x: 13.284, y: 35.9215, z: 3.3202}
  - {x: 13.0165, y: -42.5037, z: 0.1576}
  - {x: 12.9243, y: -43.1068, z: 0.1436}
  - {x: 12.6453, y: -41.9553, z: -0.0347}
  - {x: 12.2253, y: -41.8658, z: 0.318}
  - {x: 11.059, y: -40.738, z: 2.1419}
  - {x: 12.0376, y: -40.4775, z: -0.0618}
  - {x: 10.0295, y: -33.6618, z: 0.4324}
  - {x: 12.6209, y: -39.2252, z: 0.0308}
  - {x: 8.1591, y: -27.4137, z: 0.3939}
  - {x: 15.2634, y: -37.1372, z: 0.7094}
  - {x: 12.5045, y: -31.0683, z: 0.7331}
  - {x: 13.9084, y: -33.7826, z: 0.5928}
  - {x: 12.2746, y: -31.1393, z: 0.2784}
  - {x: 16.2028, y: -39.5906, z: -0.0042}
  - {x: 15.2315, y: -37.4267, z: 0.4375}
  - {x: 11.9064, y: -29.0029, z: 0.5445}
  - {x: 12.0877, y: -30.3188, z: 0.1507}
  - {x: 15.1299, y: -37.4348, z: 0.1343}
  - {x: 15.6267, y: -39.0965, z: 0.2909}
  - {x: 11.3448, y: -29.7438, z: -0.0082}
  - {x: 18.3914, y: -44.5866, z: 0.6009}
  - {x: 17.5387, y: -42.8724, z: 0.0229}
  - {x: 37.9579, y: -20.1102, z: -1.5581}
  - {x: 37.658, y: -20.1791, z: -1.4954}
  - {x: 39.4361, y: -21.1586, z: -1.554}
  - {x: 36.6307, y: -19.5999, z: -1.2393}
  - {x: 39.4252, y: -20.9912, z: -1.6187}
  - {x: 36.2024, y: -19.0822, z: -1.3869}
  - {x: 37.505, y: -19.9327, z: -1.136}
  - {x: 36.9556, y: -19.6886, z: -0.8459}
  - {x: 45.1253, y: -23.9674, z: -1.4974}
  - {x: 38.5658, y: -20.5152, z: -1.2191}
  - {x: 39.4441, y: -20.8216, z: -1.5532}
  - {x: 36.134, y: -19.5826, z: -1.343}
  - {x: 41.1386, y: -22.1519, z: -1.3934}
  - {x: 36.3591, y: -19.7881, z: -1.247}
  - {x: 43.4081, y: -22.974, z: -1.6789}
  - {x: 39.7082, y: -21.3278, z: -1.3038}
  - {x: 43.7878, y: -23.2646, z: -1.3135}
  - {x: 15.5079, y: -27.222, z: -5.2622}
  obs_jd:
  - 2456359.041567
  - 2456359.098628
  - 2456389.903183
  - 2456389.946890
  - 2456390.935525
  - 2456391.882100
  - 2456391.925333
  - 2456391.968483
  - 2456423.970177
  - 2456424.971494
  - 2456455.867528
  - 2456455.912502
  - 2456477.827022
  - 2456479.834823
  - 2456713.081748
  - 2456714.051350
  - 2456717.012767
  - 2456752.917606
  - 2456770.713487
  - 2456770.722991
  - 2456771.735325
  - 2456771.744825
  - 2456772.735286
  - 2456772.744787
  - 2456773.669548
  - 2456773.679055
  - 2456777.609561
  - 2456777.643999
  - 2456777.678460
  - 2456778.596218
  - 2456778.631598
  - 2456778.666028
  - 2456781.613773
  - 2456781.648288
  - 2456781.682891
  - 2456834.824980
  - 2456856.792209
  - 2457194.450883
  - 2457194.485719
  - 2457194.521175
  - 2457537.859983
  - 2457544.845065
reproduce:
  command: null
  files:
    - path: findings/code/decam-archive-32-tnos-landi/catalog.csv
      label: "66 objects with orbits: barycentric elements, uncertainties and state vectors. The column earlier_report marks the 18 already reported by others: 13 with an MPC designation and five published by Huang et al. (one of these also has a designation)"
    - path: findings/code/decam-archive-32-tnos-landi/objects_group_B.csv
      label: "116 objects without a determined orbit. The column earlier_report marks the four with an MPC designation"
    - path: findings/code/decam-archive-32-tnos-landi/positions.csv
      label: "1893 positions (386 of them belong to the 22 objects already reported by others) with errors, magnitudes and MPC submission IDs"
    - path: findings/code/decam-archive-32-tnos-landi/leave_one_year_out.csv
      label: "Test of the first 21 orbits, SLLTNN26 and SLLTNU8, leaving out one year (for SLLTNU8, one season) at a time. For SLLTNZ2, SLLTNZ3, SLLTNV4 and SLLTNV5: distance between the prediction made from two seasons and the source found in the third"
    - path: findings/code/decam-archive-32-tnos-landi/orbits.json
      label: "Heliocentric elements, for the 3D view only"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, Subaru HSC images from SMOKA for SLLTNA2, SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, SLLTNU22, SLLTNU23, SLLTNU26 to SLLTNU29, SLLTNU30, SLLTNU31, and SLLTNU32 to SLLTNU36, CFHT MegaCam images from CADC for SLLTNN26, SLLTNN1, SLLTNU1, SLLTNU8, SLLTNX45 to SLLTNX72 and SLLTNX75 to SLLTNX89, and Gaia and Pan-STARRS1 stars. Dataset of the first 32 objects, with covariances: https://doi.org/10.5281/zenodo.25679173"
credit:
  observed_by: "The observers and investigators of the public DECam programmes (17 listed in the Zenodo record for the first 32 objects; 2015A-0610, 2016A-0189, 2016A-0302 and 2018A-0393 for SLLTNE3; 2019A-0308 for SLLTNW0 to SLLTNW10; 2021A-0062 for SLLTNX1 to SLLTNX13, SLLTNX20, SLLTNX26, SLLTNX30 to SLLTNX44, SLLTNV1 to SLLTNV8, SLLTNZ2 and SLLTNZ3; 2018A-0177 for SLLTNZ1 to SLLTNZ6, SLLTNV4 and SLLTNV5; 2019A-0915 for SLLTNZ2, SLLTNZ3, SLLTNZ7 to SLLTNZ10, SLLTNV4, SLLTNV5, SLLTNV8, SLLTNX15 to SLLTNX30; 2022A-998307 for SLLTNX6, SLLTNX26 and SLLTNX32 to SLLTNX44 in August 2022), of the archival Subaru HSC images (programme o15321 for all the SLLTNU objects, o14197 for SLLTNU8 and SLLTNU14 in January 2015, and o15322 for SLLTNU1, SLLTNU8 and SLLTNU19 in January 2016), and of the CFHT images of SLLTNN26 and SLLTNN1 (runs 13AP05, 13AP06, 13BP05, 14AP05 and 16AP05, PI Brett Gladman) of SLLTNU1 (run 14BH07) and of SLLTNU8 (runs 11AC99, PI Brendan Sinnott, and 12BD94, PI Jean-Charles Cuillandre), and of SLLTNX45 to SLLTNX72 and SLLTNX75 to SLLTNX89 (run 22BP34, PI Wesley Fraser, CLASSY survey; 2023 images from runs 23BP34, PI Wesley Fraser, 23BT05, PI Edward Ashton, and 23BF10, PI Jean-Marc Petit)"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi, with Claude Code (Anthropic)"
data:
  survey: "DECam archival images (NOIRLab), with Subaru HSC for thirty-one of the 160 objects and CFHT MegaCam for forty"
  release: "Public archive images, 2011 to 2024"
  usage_rules: "Public data. Positions and tables: CC BY 4.0"
known_check:
  date: "2026-12-30"
  sources:
    - "MPC orbit catalogue (MPCORB) and Isolated Tracklet File"
    - "MPC Check Near-Duplicates service: all published observations, on every night with positions listed here (30 December 2026)"
    - "Cerati, arXiv:2611.14330v6: positions, and orbits in the Skydex catalogue"
    - "Giorgi, doi:10.5281/zenodo.25157200"
    - "Skydex tables with readable positions or orbits"
    - "Huang et al., DECam distant-body candidates, https://huggingface.co/datasets/huangzs/decam-tno-candidates (release of 4 December 2026)"
    - "Huang et al., the two candidate lists added to Skydex on 29 December 2026 (451 DECam and 276 Rubin orbits), for SLLTNX43 to SLLTNX72 and SLLTNX75 to SLLTNX89"
    - "OSSOS full data release, arXiv:1805.11740 (SLLTNN26 and SLLTNN1)"
  result: "Five objects match entries of Huang et al., published before this page: SLLTNN29 (C002), SLLTNP2 (C814), SLLTNP9 (C001), SLLTNS18 (C684) and SLLTNY32 (C762). Seventeen more have an MPC designation and are listed in their own table. No compatible identification found for the other 160. Earlier reports could have been missed: observations not yet published by the MPC, or made only on other nights, cannot be seen. A few entries of Huang et al. give no positions or orbit and could not be compared."
reported_to: "Minor Planet Center, 25 to 30 December 2026 (submission IDs in positions.csv). Receipts only, no designation yet. Positions without an ID have not been sent"
---

## Plain-language summary

One hundred and sixty faint points that moved slowly across old public telescope images are probably icy bodies beyond Neptune. For 48 of them, images from different years are linked by a single orbit. The same search also found 17 objects that already have an official designation, without knowing about them. For 13 of these, my positions extend the published observations to other years.

## Introduction

Archival images taken for other purposes still hold Kuiper belt objects with no public identification. This page lists all the candidates of my search, and I update it when I find new ones. The first 32 objects I listed came from DECam fields near the ecliptic, mostly from 2014 to 2016. Two more DECam fields gave nine others: one from April 2016 ([SLLTNE3](https://skydex.org/slltne3)) and one from early 2022 ([SLLTNW0 to SLLTNW7](https://skydex.org/a763-field-tnos-landi)). Nine more, SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10, come from Subaru images of Taurus. The faintest three, SLLTNV1 to SLLTNV3, come from DECam images of Sagittarius taken in 2021. Ten more, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, come from four more Subaru fields in Taurus, and six, SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29, from another three. Two more, SLLTNU30 and SLLTNU31, are in the same Subaru images but their motion is outside the usual range. The newest four, SLLTNU32 to SLLTNU35, are in the same images too: my first search had wrongly rejected them. For the same reason I went back to the 2022 field, and found three more there: SLLTNW8 to SLLTNW10. The newest six, SLLTNZ1 to SLLTNZ6, come from DECam images of Sagittarius taken on three nights of June 2018. Images of July 2019 then added four more, SLLTNZ7 to SLLTNZ10, and gave orbits to three objects: SLLTNZ2, SLLTNV4 and [SLLTNZ3](https://skydex.org/slltnz3), which goes much farther from the Sun than all the others. A second look at the 2021 images added SLLTNV5, now linked across three oppositions, and SLLTNV6 to SLLTNV8. Another check of the Subaru images added SLLTNU36. Another 29, SLLTNX1 to SLLTNX29, come from two more DECam fields in Sagittarius, photographed in 2021 and in 2019. I then compared the tracks of all the seasons: three objects already on this page now have an orbit, one new object, SLLTNX30, comes with its orbit, and SLLTNX31 has been added without one. Ten more, SLLTNX32 to SLLTNX41, come from another field in Sagittarius, photographed in 2021 and 2022, and each has an orbit. The same field gave [SLLTNX42](https://skydex.org/slltnx42), on a long and tilted orbit, and, after a deeper search, SLLTNX43 and SLLTNX44. SLLTNX45 to SLLTNX72 come from CFHT images of Aquarius taken in August and September 2022, and 17 of them were found again in 2023. Two more, [SLLTNX73](https://skydex.org/slltnx73) and SLLTNX74, come from DECam images of 2023. SLLTNX73 is on a long orbit. The latest 15, SLLTNX75 to SLLTNX89, come from CFHT images of Taurus taken in October and November 2022. The pages of SLLTNE3 and SLLTNW0 to SLLTNW7 explain their search and tests. They describe the same objects, so they should not be counted twice.

Five of the objects I listed were not new. Zesen Huang and the OpenRSI Astronomy team had already published them in their [DECam candidate catalogue](https://huggingface.co/datasets/huangzs/decam-tno-candidates), first released on 25 November 2026, which I had not checked. Credit for them goes to that team, and I no longer count them here.

## Methods

This section describes the search for the first 32 objects. I subtracted the fixed sky and searched for moving sources, both in single exposures and by adding exposures along trial motions. Each track then gave predicted positions for other nights and years, which I searched with the same measurement repeated on shifted control tracks. In a blind test, this step detected 8 of 10 known objects, and none in 10 empty control regions. Only 6 of the 8 had the right position on every night, below the 90% I had set beforehand. In two other controls on shifted sky, 3 of 110 and 5 of 110 gave a chance link.

SLLTNN26 and SLLTNN1 were extended later, with CFHT MegaCam images that I had not used before. For SLLTNN26 I first fitted 2014 and one night of 2015, then measured the light at the positions this orbit predicted for 2013 and 2016, where the uncertainty was 0.2 to 0.6 arcsec. I repeated the measurement at 1,000 shifted positions.

SLLTNU1 to SLLTNU10 were found in three Subaru HSC fields, each photographed three times a night on 16, 17 and 18 November 2015 (z, i and r filters). I made a list of the sources in every exposure, removed those seen in the same place on different nights, and joined the rest into slow, nearly straight tracks. Three checks followed: the same search on shifted nights, the motion inside each single night compared with nearby stars of similar brightness, and a fit with no assumption about distance. A second search started from the sources that move inside a single night. It gave back most of the first five and added SLLTNU6, SLLTNU8, SLLTNU9 and SLLTNU10, which the first search had missed. With its final cuts, chosen after looking at the data, 9 tracks pass, counting objects already found. Shifted nights gave 5 in 40 trials per field, or about 0.1 by chance. One object, SLLTNU7, is held back until more images are checked.

I then ran the second search, with the same final cuts, on four more fields photographed on the same three nights. This time the cuts were fixed before looking. They passed 12 tracks, against about 0.7 expected by chance from the shifted nights (11 against about 0.2 with a stricter limit on the motion inside single nights). One is the known object 2003 UY291. Another, SLLTNU13, was rejected because a fixed star lies at its position on 17 November. The other ten are listed here.

The same search with the same cuts then ran on three more fields. It passed 9 tracks, against about 0.3 expected by chance from the shifted nights. One is the known object (148780) Altjira. I rejected two others because a fixed star lies at one of their positions: the light is still there on another night. The other six are listed here. This search only accepts motion typical of the Kuiper belt, so it misses much more distant, much closer or steeply tilted objects.

I therefore ran a third search on the same images, with no condition on direction or orbit, for any motion up to 9 arcsec per hour. The motion inside each night has to agree with the motion between nights. All ten fields are done. Outside the usual range of motion most tracks are chance alignments, as the shifted nights show. Two stand out, because they are in all 9 exposures with nearly perfect agreement. The shifted nights give about 0.1 such tracks in the first eight fields, but I chose this limit after seeing the list. They are SLLTNU30 and SLLTNU31.

The third search also returned tracks with ordinary Kuiper belt motion that were not in my list. My first search had seen most of them, but fixed limits in the later steps had removed them. For example, SLLTNU32 had a value of 12.0 where the limit was 12. I checked ten such tracks again, one by one, and added four: SLLTNU32 to SLLTNU35. The ten shifted skies never gave a track as good as three of these, and gave one as good as SLLTNU34. I chose these four after seeing the data, so these counts are not strict probabilities.

SLLTNV1 to SLLTNV3 are too faint for single exposures. I subtracted the stars from 34 exposures on each of three nights (14 June, 8 August and 11 August 2021) and added them along many possible motions. I first joined the two August nights. Among pairs moving like typical Kuiper belt objects there were 17, against 0.5 expected by chance; I chose that motion window after seeing the list, so this is a guide, not a test. The August tracks then predicted where each object should be on 14 June, within about 10 arcsec. Images cover 12 of the 17 predicted places, and at 6 of them I found a faint moving source of the right brightness. At shifted places about 0.1 would be expected in all. I list only the three that look clean in both halves of every night. The other three lie beside star residues, in June or in August. I held them back, and later confirmed one of them, SLLTNV4, in other years.

## Results

| Group | Objects | Positions | What is known |
|---|---|---|---|
| Two or more oppositions | 48 | 647 | Orbits with a from 34.9 to 52.7 au, about 89 au for SLLTNX73, about 110 au for SLLTNX42 and about 210 au for SLLTNZ3 |
| One season, 2 to 11 days | 7 | 71 | Slow motion typical of the Kuiper belt, orbit not determined |
| One season, 36 or 37 days (SLLTNW0 to SLLTNW10) | 11 | 83 | Distance 34 to 48 au, orbit not determined |
| One season, 3 nights in a row (SLLTNU2 to SLLTNU6, SLLTNU9 to SLLTNU12, SLLTNU15 to SLLTNU18, SLLTNU20 to SLLTNU23, SLLTNU26 to SLLTNU29) | 21 | 170 | Distance about 32 to 47 au if the orbit is typical of the belt, orbit not determined |
| One season, 3 nights in a row, recovered from the rejected tracks (SLLTNU32 to SLLTNU36) | 5 | 34 | Distance about 30 to 47 au if the orbit is typical of the belt, orbit not determined |
| One season, 3 nights in a row, unusual motion (SLLTNU30) | 1 | 9 | Distance about 26 to 38 au, orbit not determined |
| One season, 4 nights over 51 days (SLLTNU31) | 1 | 13 | First orbit estimate: a 35 to 47 au, e 0.21 to 0.42, i 3.3° |
| One season, 3 nights over 3 days, DECam 2019 (SLLTNZ7 to SLLTNZ10) | 4 | 20 | Distance not determined, orbit not determined |
| One season, 3 nights in a row, DECam 2018 (SLLTNZ1, SLLTNZ4 to SLLTNZ6) | 4 | 22 | Distance about 40 to 47 au if the orbit is nearly circular, orbit not determined |
| One season, 3 nights over 58 days (SLLTNV1 to SLLTNV3) | 3 | 18 | Distance about 40 to 43 au, orbit not determined |
| One season, 3 nights over 58 days, second look (SLLTNV6 and SLLTNV7) | 2 | 11 | Distance about 30 to 34 au if the object is bound to the Sun, orbit not determined |
| One season, 4 nights over 62 days (SLLTNX1 to SLLTNX5, SLLTNX7 to SLLTNX13) | 12 | 86 | Distance about 29 to 49 au, orbit only sketched |
| One season, 3 or 4 nights over 2 to 3 days, DECam 2019 (SLLTNX15 to SLLTNX19, SLLTNX21 to SLLTNX25, SLLTNX27 and SLLTNX28) | 12 | 82 | Distance about 26 to 53 au if the object is bound to the Sun and goes round it in the usual direction, orbit not determined |
| One season, 3 nights over 3 days, faster motion (SLLTNX29) | 1 | 6 | Distance about 10 to 18 au if the object is bound to the Sun, orbit not determined |
| One season, 3 nights over 3 days, DECam 2021 (SLLTNX31) | 1 | 6 | Distance about 31 to 43 au if the object is bound to the Sun, orbit not determined |
| One season, 4 nights over 51 days (SLLTNU19) | 1 | 10 | Distance 33 to 35 au, orbit not determined |
| One season, 4 or 5 nights over 31 to 46 days, CFHT 2022 (10 of SLLTNX45 to SLLTNX72 not linked to 2023) | 10 | 94 | Distance 26 to 47 au for the objects followed for 46 days, orbit only sketched |
| One season, 3 nights over 55 days, DECam 2023 (SLLTNX74) | 1 | 6 | Distance about 40 au, orbit not determined |
| One season, 4 nights over 25 days, CFHT 2022 (SLLTNX75 to SLLTNX89) | 15 | 119 | Distance about 28 to 52 au if the orbit is not very elongated, orbit not determined |

### Rediscovered objects: a blind check of the method

Seventeen of the objects found by this search already have an MPC designation. The search did not use that information, so they are a blind check: the method finds real objects, at the right place. My positions typically agree with the published ones within 0.2 arcsec (0.6 in the worst case).

For 13 of them the published observations cover a few nights of one season, and my positions link them to other years. This gives an orbit to objects that would otherwise be hard to find again. SLLTNN2 (2014 HF209), for example, had two published nights, and is now followed from 2014 to 2022. SLLTNN27 links two designations, 2014 HJ209 and 2014 HZ210, that appear to be the same object.

| My label | MPC designation | Published observations | My positions | a (au) |
|---|---|---|---|---|
| SLLTNN1 | 2014 HE209 | 2 nights, 2014-04-30 to 2014-05-01 | 11 nights, 51 days in 2014 | not determined |
| SLLTNN2 | 2014 HF209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2022 | 55.34 |
| SLLTNN25 | 2014 HA209 | 2 nights, 2014-04-30 to 2014-05-01 | 5 nights, 11 days in 2014 | not determined |
| SLLTNN27 | 2014 HJ209 = 2014 HZ210 | 2 nights, 2014-04-30 to 2014-05-01; 3 nights, 2014-04-24 to 2014-04-26 | 12 nights, 2014 to 2022 | 47.73 |
| SLLTNN3 | 2014 HQ209 | 2 nights, 2014-04-30 to 2014-05-01 | 3 nights, 4 days in 2014 | not determined |
| SLLTNN32 | 2014 HK209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2021 | 43.41 |
| SLLTNN4 | 2014 HP209 | 2 nights, 2014-04-30 to 2014-05-01 | 12 nights, 2014 to 2019 | 43.77 |
| SLLTNN5 | 2014 HN209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2021 | 47.66 |
| SLLTNA2 | 2015 HF197 | 3 nights, 2015-04-18 to 2015-04-21 | 8 nights, 2014 to 2024 | 42.96 |
| SLLTNQ32 | 2015 HK195 | 2 nights, 2015-04-25 to 2015-04-26 | 8 nights, 2013 to 2016 | 39.38 |
| SLLTNT5 | 2015 HK196 | 2 nights, 2015-04-25 to 2015-04-26 | 8 nights, 2014 to 2016 | 42.56 |
| SLLTNX46 | 2022 PV45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.79 |
| SLLTNX54 | 2022 PK45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.72 |
| SLLTNX61 | 2022 QO301 | 5 nights, 2022-08-22 to 2022-09-20 | 4 nights, 31 days in 2022 | not determined |
| SLLTNX68 | 2022 PO45 | 5 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 43.86 |
| SLLTNX70 | 2022 PU45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.84 |
| SLLTNX72 | 2022 PT45 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 45.04 |

The first report of these objects belongs to the teams that observed them, and I do not count them among the 160. The published observations are those in the MPC database on 30 December 2026. These objects were not in the copy of the MPC orbit catalogue that I use. I found them with the MPC service that compares positions with all the published observations, which is now part of my checks before every update.

Five other objects were published first by Huang et al. My orbits agree with their positions to 0.2 to 0.35 arcsec (median for each object). For SLLTNN29 only their predicted positions were available. It also has an MPC designation, 2014 HX208:

| My label | Huang et al. | Reported by them to the MPC |
|---|---|---|
| SLLTNP9 | C001 (ZHTNO01) | yes, 19 November 2026 |
| SLLTNN29 | C002 (ZHTNO02) | yes, 19 November 2026 |
| SLLTNS18 | C684 | no, as of 4 December 2026 |
| SLLTNY32 | C762 | no, as of 4 December 2026 |
| SLLTNP2 | C814 | no, as of 4 December 2026 |

Median magnitudes of the 48 objects, in different filters, run from 22.2 to 26.3. SLLTNZ3 has the widest orbit (a about 210 au), then SLLTNX42 (a about 110 au), then SLLTNX73 (a about 89 au), and SLLTNN16 the longest arc (2014 to 2022).

**SLLTNN26** now has 42 positions from March 2013 to June 2016: a 45.081 ± 0.002 au, e 0.1178, i 7.159°, chi-square 47.6 for 78 degrees of freedom. At the predicted 2013 positions the evidence for a source is about 23 powers of ten; the highest of the 1,000 shifted positions gave −3.4. In 2016 alone the test is weak: one of the 1,000 did better. With any one year left out, the orbit predicts that year within 0.17 arcsec. On two nights, 1 and 3 February 2014, the object looks fainter than expected (signal-to-noise 2.1 and 2.9, against 4.9 and 6.4), and I have no explanation yet.

**SLLTNN1** was found in all five CFHT images that cover it, from 4 April to 25 May 2014. I have not found it in 2015.

**The first nine Taurus objects** have magnitudes from 22.4 to 24.4 in r. Each appears in 7 to 9 of the 9 exposures, and no steady source is seen at its position on the other two nights. Each also moves inside the single nights, at about the speed found between the nights. Combining the nights, the motion is 5 to 25 times its formal error, a figure somewhat inflated because the second search selects on motion. In a grid of distances from 0.3 to 90 au, the closed orbits that fit lie between 34 and 64 au from Earth. Likely inclinations, which depend on the assumed orbits, are about 2° for SLLTNU2 and SLLTNU9, 3° for SLLTNU4 and SLLTNU6, 5° for SLLTNU3, 16° for SLLTNU5, and near 26° for SLLTNU10. SLLTNU1 and SLLTNU8 now have fitted orbits, described below. The search also recovered two known objects, 2014 UQ224 and 2003 UN284.

**The ten objects from the four new fields** have magnitudes from 23.3 to 24.3 in r. Each appears in 7 to 9 of the 9 exposures. At the position of each night, the catalogues of the other two nights hold no source above signal-to-noise 4 within 0.6 arcsec. Combining the nights, the westward motion inside single nights is 3.5 to 16 times its formal error. This figure is again inflated, because the search selects on that motion. Its value is mostly a little larger than the motion between the nights (by 2.7 formal errors for SLLTNU15), as such a selection would produce. In the same grid of distances, the closed orbits that fit lie between 30 and 60 au from Earth.

SLLTNU12 is the weakest of the ten: its motion inside the nights is the least certain. I therefore measured the light at its three positions in every exposure. On the right nights all 8 exposures show it, with signal-to-noise 3.8 to 6.2. On the other nights the 16 measurements never exceed 1.3. The same test on SLLTNU21, which lies in a crowded field, gave 9 detections on the right nights and at most 1.9 on the others.

**The six objects from the last three fields** have magnitudes from 23.2 to 24.5 in r. Each appears in 7 to 9 of the 9 exposures, and I measured the light at each night's position in every exposure. Combining the nights, the westward motion inside single nights is 3.3 to 9.4 times its formal error, inflated by the selection as above. The closed orbits that fit lie between 29 and 60 au from Earth. Two cases needed a closer look. Near the 16 November position of SLLTNU26 there is one bright signal in a single exposure of 18 November, 1.2 arcsec away. It is gone about 5 minutes later and is not in the 17 November images, so it is not a star. A faint red star lies 0.9 arcsec from the 18 November position of SLLTNU28. It is too faint in r to be the object, but it may shift those positions slightly, so I widened their errors to 0.15 arcsec.

**SLLTNU32 to SLLTNU35** (r 23.4 to 24.9) are each in 6 to 8 of the 9 exposures. In the others they mostly fall in a gap or near an edge of the detectors. The motion inside the single nights fits a moving object better than a fixed one. The evidence is strong for SLLTNU32 and SLLTNU34. It is weaker for SLLTNU33, where only the r night shows the motion clearly, and for SLLTNU35. At the place of each night I measured the light in the other nights, and found no fixed star. I put the chance that SLLTNU35 is real at about 96 percent, and the other three at 98 percent or more. These are my own estimates. **SLLTNU36** (r 23.6) was held back at first, because one catalogue had a source near its place on another night. The two usable r exposures give signals of 2.9 and 0.5 times the noise there, so I cannot exclude a faint fixed source at that place. However, the motion inside each of the three nights agrees with the motion between nights. On the i and r nights SLLTNU36 is seen at 7.5 to 11.6 times the noise in each exposure.

**SLLTNW8 to SLLTNW10** (r about 24.2) are in the same 2022 field as SLLTNW0 to SLLTNW7. In the new search each detection has a weight, learned from artificial objects added to the images, instead of passing or failing fixed limits. The same search on 27 shifted skies gave nothing as good as these three, but I set the limit after seeing the list. The best test is on nights that the search did not use. On 31 January (UTC) all three are at the predicted place, at 9.2, 9.5 and 14.3 times the noise, and none of 200 shifted positions is as bright. One orbit fits all the positions of each object, 7 to 9 over 37 days. If the radial speed is small, the distances are about 34, 41 and 43 au. SLLTNW10 is less secure in March: on 7 March it falls in the halo of a bright star and I could not measure it. I put the chance that each object is real at 99 percent or more. This is my own estimate.

**SLLTNZ1 to SLLTNZ6** (magnitude about 24.2 to 25.1 in the wide VR filter) are in 28 DECam exposures of 5 minutes taken on 16, 17 and 18 June 2018 (UTC). I added the exposures along many possible motions, gave each faint source a weight learned from artificial objects, and joined the three nights. Seventeen tracks scored 9 or more. The best chance track in 12 shifted skies scored 5.6. I had loosened two tolerances after seeing which artificial objects were lost, so this is not a strict test. Three of the tracks are known objects: 2018 MF13, 2004 LW31 and 2023 PJ5. My positions of 2018 MF13 agree with those at the MPC within about 0.1 arcsec.

I then removed the fixed stars, using the other two nights, and looked at the images again. The six objects are visible on every night, at 4.7 times the noise or more. In 38 tracks shifted by 25 to 60 arcsec, none reaches 4 on all three nights. This check uses the same images as the search, so it is not independent. I put the chance that each object is real at 96 percent or more. This is my own estimate. I left out five other likely tracks. One may be GCT0669 (Cerati), whose positions are not public. Another could formally be 2021 NS71, which has a very uncertain orbit. The other three are less certain. Two days of motion say almost nothing about the orbit: the distances above only hold for nearly circular orbits. The images were taken by the New Horizons team to find Kuiper belt objects. They reported 2018 MF13 and 2018 MG13 from the same nights, so they may have seen some of these six without publishing them.

**Images of July 2019.** I searched one more field of Sagittarius in the same way, photographed through the g, r and i filters on four nights from 3 to 6 July 2019 (UTC). Eighteen tracks scored 6 or more, and the best chance track in 12 shifted skies scored 3.2. Two of them are probably the known objects 2018 MF13 and 2025 NS88. I then looked for the others in the images of 2018 and 2021.

- **SLLTNZ3** is seen in June 2018, July 2019 and August 2021. The first two seasons gave a narrow strip for 10 August 2021 (UTC), 92 arcsec long (1 sigma) and 0.2 arcsec wide. In 134 exposures there is one good source on that strip, at 18 times the noise and 37 arcsec from the predicted centre. One orbit fits the 7 positions, with a 212 ± 15 au, e 0.80, i 13.5° and a closest distance to the Sun of 41.7 au. It has [its own page](https://skydex.org/slltnz3).
- **SLLTNV4** is one of the three objects of 2021 that I had held back because of star residues. The July 2019 track fits the same orbit. The two seasons together predicted its place in June 2018 within 7 arcsec along a line. On both nights with usable images there is a source 7.8 arcsec from the prediction and within 0.2 arcsec of the line, at 5.3 and 6.4 times the noise. The orbit has a 45.96 ± 0.01 au, e 0.112 and i 1.95°, with chi-square 7.7 for 12 degrees of freedom. The positions of July 2019 are the ones of the search, less precise than the others.
- **SLLTNZ2** is seen in June 2018, July 2019 and June 2021. In 2021 it is 54 arcsec from the prediction (1.4 sigma) and on the predicted line, on four nights out of four, at 3 to 6 times the noise. The orbit has a 44.16 ± 0.22 au, e 0.057 and i 4.99°, with chi-square 13 for 18 degrees of freedom. I gave larger errors to 12 and 13 June 2021, after seeing that they fit less well: on the 13th a star lies 2 arcsec away. The position common to the four nights was also chosen after seeing the images.
- **SLLTNZ7 to SLLTNZ10** (magnitude about 24.0 to 24.8) are visible on three nights, 3, 5 and 6 July 2019, at 5 times the noise or more in each. On 4 July the images are less sharp and I could not measure them. They move by 2.8 to 3.1 arcsec per hour, as expected for objects beyond Neptune. Three days are not enough to know the distance or the orbit. I put the chance that each is real at 94 percent or more. This is my own estimate.

**A second look at August 2021.** In my first search of the 2021 field, fixed limits on distance and on image coverage had removed some bright tracks. I joined the images of 9 and 12 August 2021 (UTC) again, with a score instead of fixed limits. Seventeen pairs scored above 5, where shifted skies give 0.17 by chance. I then looked for the new ones on 15 June 2021 (UTC), in 40 exposures, inside the area where each orbit could be.

- **SLLTNV5** is seen in June 2018, July 2019, June 2021 and August 2021. The 2021 observations matched a track of July 2019 that I had left aside, because it was measured on only two nights. Together they predicted the place in June 2018 within about 4 arcsec along a narrow strip. On 16 and 17 June 2018 (UTC) there are sources within 0.5 arcsec of the predicted places, among crowded stars. On 18 June there was no significant detection. One orbit fits the 11 positions, with a 42.705 ± 0.003 au, e 0.038 and i 4.74°, and chi-square 20.7 for 16 degrees of freedom. The uncertainty is formal. This fits a classical Kuiper belt orbit.
- **SLLTNV6, SLLTNV7 and SLLTNV8** (magnitude about 24.2, 24.0 and 24.4) are found on all three nights, at 13, 12 and 10 times the noise in June. None of 774, 664 and 747 shifted search areas gave an equally high score. These areas overlap, so they are not independent trials. In August 2021, the best orbits bound to the Sun are at about 32 to 34, 30 to 32 and 34 to 37 au. These ranges are only indicative, and the shape and size of the orbits are not determined. In June, stars lie close to SLLTNV6 and SLLTNV7. I left out one half-night of SLLTNV7 and one of SLLTNV8, because the signal was too weak. SLLTNV8 has since been linked to July 2019 (see below).

**Two more fields in Sagittarius.** I searched them in the same way, by adding the exposures of each night along many possible motions and then joining the nights.

- **SLLTNX1 to SLLTNX13** (VR magnitude about 23.9 to 25.6) come from 36 exposures on each of four nights: 12 and 14 June, 11 and 13 August 2021 (UTC). I searched June and August separately, two nights each, then joined the two lists. Sixteen pairs fit a single orbit. In 20 copies of the sky with the August tracks shifted, no pair does. This puts the expected number of chance pairs in the whole search below 0.15 (95 percent upper limit, if the shifted copies are representative). The distances are fairly well known, but the shape of the orbits is not. SLLTNX2 is close to 29 au and its orbit is tilted by about 23°. SLLTNX7, at about 49 au, is tilted by about 22°. I held back three of the 16 pairs, because stars spoil one of their nights.
- **SLLTNX14 to SLLTNX28** (SLLTNX14 turned out to be SLLTNV8, r about 23.9 to 25.1) come from four nights in a row, 3 to 6 July 2019 (UTC), with 30 to 34 exposures a night. Eighteen tracks appear on three or four nights, and none in 24 shifted copies of the sky. I held back three, because nearby stars spoil the measured positions or hide the object in single exposures. Three days are too short for an orbit.
- **SLLTNX22** is the odd one of this group. Among the orbits bound to the Sun that I tried, nearly all are tilted by at least 28°, and the nearly circular ones by more than 40°. It has only five good half-night positions, so this needs new images.
- **SLLTNX29** (r about 24.5) is in the same field but moves about 8.5 arcsec per hour, two to three times faster than the others. It is probably closer to the Sun than Neptune, so it may be a Centaur and not a trans-Neptunian object. Saturn was 1.3° away. SLLTNX29 is not one of its moons: it moves across the sky at almost 6 km/s relative to Saturn, against an escape speed of 1.5 km/s at that distance.

I measured all of them again on the single exposures, separately for each half of every night. As a check, I repeated the same measurement at 102 other places, 35 to 55 arcsec away. In the sum of a full night, none has a signal above 4 times the noise within 0.6 arcsec of the centre on more than one night. The objects have one on three or four nights. This uses the same images as the search, so it tests the measurement and is not independent proof. I have not established how complete this search is.

**Joining the seasons.** I compared 20 tracks of August 2021 with 31 tracks of July 2019, looking for pairs that fit a single orbit. Two pairs fit with chi-square below 4 and three below 8. In 120 copies of the sky with shifted tracks, the average numbers are 0.03 and 0.13 per copy. I also tried other pairs of seasons, so these figures are a guide and not a strict test. Afterwards I measured all the positions again and left out those spoiled by a star.

- **SLLTNV8 and SLLTNX14 are the same object.** I had listed them separately, from August 2021 and July 2019. It keeps the name SLLTNV8. An orbit fitted without the position of June 2021 predicts it to about 1.3 arcsec, with a formal uncertainty of about 1.9 arcsec. The orbit has a 36.56 ± 0.08 au, e 0.144 and i 12.43°, from 15 positions on 8 nights, with chi-square 16.9 for 24 degrees of freedom.
- **SLLTNX20** is seen on four nights of July 2019 and three of August 2021: a 43.97 ± 0.06 au, e 0.043, i 2.74°, chi-square 10.9 for 20 degrees of freedom. I left out one half-night of July 2019, where a nearby star makes the object look 1.8 magnitudes too bright.
- **SLLTNX30** (magnitude about 24.2) is new: three nights of July 2019 and three of August 2021, a 43.95 ± 0.07 au, e 0.065, i 2.11°, chi-square 6.6 for 12 degrees of freedom. Stars are close to it on several nights, and I left out 4 of its 13 half-night positions. Without the four affected nights a becomes 44.10 au, so the real uncertainty is larger than the formal one. I think it likely that all its positions belong to one object, at about 96 percent. This is my own estimate, not a calibrated probability.
- **SLLTNX6** was seen in June and August 2021. Its orbit gave a line about 1,000 arcsec long for late August 2022. On 26 and 28 August 2022 (UTC) there is a source on that line, at 6.5 and 6.8 times the noise, and the two agree with one orbit: a 43.9 ± 0.3 au, e 0.04 ± 0.04, i 3.62°. If chance sources are spread evenly along this line, an accidental alignment within 3 arcsec has a probability of about 2 percent. The same search on six other objects found none.
- **SLLTNX31** (magnitude about 24.0) is new, with three nights of August 2021 and no orbit. On a fourth night a star covers it.

The search also returned 2025 NO547, a known object. Its uncertain orbit falls 2.4 arcsec from one of my tracks, which I therefore left out of this page.

**A deep field seen in 2021 and 2022.** I searched one more field in Sagittarius, with 40 exposures of 2 minutes on each of two nights, 24-25 and 27-28 August 2022 (UTC). Adding the exposures along many possible motions, I found 70 tracks above my score limit, against 7.4 in shifted skies. After looking at the images I kept 54 of them. Two nights are not enough for an orbit, so I looked for the same objects in 80 exposures of 13 June and 9-10 August 2021 (UTC). I searched each of those nights on its own. For each 2022 track I then asked whether any orbit joins it to one source on each 2021 night, with the right motion and brightness.

With 2021 sources above 7.3 times the noise on both nights and chi-square below 10, 14 tracks find a partner. In 40 shifted skies the average is 0.5. I set these limits after a first look at the results, so this is a guide and not a strict test. Fainter sources give many chance matches, and I did not use them.

Of the 14 objects, one is the known object 2025 NX551. Another matches unpublished detections already held by the MPC, so I do not claim it. A third is SLLTNX26, already on this page. I hold back a fourth, the weakest, because 11 links as good as its own, in chi-square and signal, appeared in the 40 shifted skies. The other ten are new here:

| Object | Magnitude (VR) | a (au) | e | i (°) | Chi-square (10 degrees of freedom) |
|---|---|---|---|---|---|
| SLLTNX32 | 25.3 | 44.17 ± 0.05 | 0.091 ± 0.005 | 1.75 | 2.9 |
| SLLTNX33 | 25.6 | 39.28 ± 0.14 | 0.183 ± 0.010 | 5.26 | 3.0 |
| SLLTNX34 | 25.7 | 42.31 ± 0.19 | 0.169 ± 0.014 | 2.77 | 2.1 |
| SLLTNX35 | 25.5 | 39.52 ± 0.13 | 0.210 ± 0.008 | 11.56 | 3.6 |
| SLLTNX36 | 24.4 | 42.77 ± 0.14 | 0.046 ± 0.026 | 1.56 | 0.4 |
| SLLTNX37 | 26.0 | 44.92 ± 0.25 | 0.117 ± 0.019 | 2.12 | 5.2 |
| SLLTNX38 | 24.7 | 39.30 ± 0.02 | 0.203 ± 0.001 | 1.30 | 1.4 |
| SLLTNX39 | 24.9 | 39.37 ± 0.15 | 0.185 ± 0.008 | 1.35 | 0.6 |
| SLLTNX40 | 24.5 | 44.02 ± 0.07 | 0.084 ± 0.006 | 3.38 | 0.7 |
| SLLTNX41 | 25.5 | 43.50 ± 0.07 | 0.032 ± 0.013 | 2.31 | 4.2 |

I measured each object separately in the two halves of each night, 8 positions in all. If I leave out one night of 2021, the other three nights only give a line on the sky, 37 to 97 arcsec long (1 sigma) and 0.1 to 0.2 arcsec wide. In the best fit of each test, the mean position of the night left out falls within 0.12 arcsec of that line. Where it falls along the line says little, because three nights do not fix the orbit. The errors in the table are formal and hold only if all four nights show the same object. SLLTNX37 is the faintest and least certain. I put its chance of being real and correctly linked at about 96 percent, and the others higher. This is my own estimate.

**SLLTNX26** now has an orbit from three seasons. I had seen it on three nights of July 2019. The orbit fitted to 2021 and 2022 alone predicts a line about 22 arcsec long (1 sigma) for 2019, and the mean of its 2019 positions lies about 0.1 arcsec from that line, and within about 1 arcsec of the best prediction. All 13 positions together give a 39.378 ± 0.004 au, e 0.288 and i 4.85°, with chi-square 10.5 for 20 degrees of freedom.

Five of these eleven objects, SLLTNX26, SLLTNX33, SLLTNX35, SLLTNX38 and SLLTNX39, have a near 39.4 au. That is where objects go round the Sun twice while Neptune goes round three times, like Pluto. I have not tested whether they are really locked in this resonance.

**SLLTNX42** comes from the same 2022 field. I linked its two nights of August 2022 to 8-9 and 11-12 August 2021 in the field next to it, then found it where the orbit predicted on 15 June 2021 (UTC), in images I had not searched. The orbit has a 110.2 ± 0.3 au, e 0.712 and i 21.86°, with a closest distance to the Sun of 31.7 au. It has [its own page](https://skydex.org/slltnx42).

**SLLTNX43 and SLLTNX44** come from a deeper look at the same field. I added all 100 exposures of each 2021 night instead of 40, and joined them again with the 2022 tracks. With 2021 search peaks above 10 times the noise on both nights and search chi-square below 6, 14 distinct tracks find a partner, against 0.85 on average in 40 shifted skies. Most were already on this page. I had held back one of the new ones (SLLTNX43) and rejected the other as a possible chance match, because 40 exposures did not show them well enough. SLLTNX43 has a 45.09 ± 0.08 au, e 0.070 ± 0.009 and i 6.77° (magnitude 25.9, chi-square 4.8 for 10 degrees of freedom). SLLTNX44 has a 43.71 ± 0.13 au, e 0.067 ± 0.015 and i 0.83° (magnitude 25.9, chi-square 3.8 for 8 degrees of freedom). SLLTNX44 passes both cuts. SLLTNX43 does not: its search peaks are 11.2 and 9.1 times the noise and its search chi-square is 7.0, so its link between the years is less secure. For SLLTNX44 I left out the first half of one 2021 night, because the position there is 0.75 arcsec off and the brightness is wrong. The errors of both orbits assume that the links are right. I looked at six other new links and left them out, after checking their positions in the two halves of each night and their orbits.

**A CFHT field in Aquarius.** SLLTNX45 to SLLTNX72 are in MegaCam images of one square degree around right ascension 334.6° and declination −12.3°, taken in run 22BP34 and public since February 2023. I used 32 exposures of 5 minutes on each of five nights in 2022: 5 August, 20, 23 and 29 August, and 20 September (UTC). I first searched the three nights of 20 to 29 August, adding the exposures of each night along many possible motions and then joining the nights. Twenty-four tracks scored above 9, against 1.0 in shifted skies. I kept 26 tracks of 30 after measuring them on the single exposures. The same measurement at 102 empty places never gave a similar result. These 26 are SLLTNX45 to SLLTNX70.

I then searched 5 August and 20 September on their own, without using the first three nights. For each track I listed all the orbits that fit August and looked for a source on the predicted strip, about 20 arcsec long, with the right motion. I found 23 of the 26 on 5 August and 22 on 20 September, 25 different objects in all. The last one, SLLTNX53, was found on 20 September only in the first pass described below. The same comparison on 20 shifted skies gives 0.85 chance matches per sky on 5 August and 0.35 on 20 September, for all the objects together. I had loosened the star calibration for these two nights after a first pass, because half of the detectors had too few usable stars, so the first pass and the second are not independent tests.

SLLTNX71 and SLLTNX72 were too weak in the August search alone. I took all the fainter August tracks, looked for sources on both 5 August and 20 September, and kept those where one orbit fits everything. Among tracks with search peaks above 7 times the noise on both of those nights, and with chi-square below the degrees of freedom plus four, 21 pass, against none in four repeats with independently shifted sources. Nineteen of the 21 were already in the list, and the other two are these.

**Seventeen of them again in 2023.** I looked for the same objects in MegaCam images of 13 August, 15 September and 18 September 2023 (UTC), 32 exposures per night, now public. Each night was searched on its own. The 2022 orbit of each object, with its uncertainty (about 100 to 180 arcsec for most, 600 to 750 arcsec for SLLTNX63 and SLLTNX68), says where to look and how fast the object should move. As a test of the method I hid the night of 20 September 2022: 24 of the 28 objects were found again, against 0.03 expected by chance.

On the two September nights together, 12 objects have a source on both nights that fits one orbit with 2022. In 300 pairs of shifted skies, 11 of them never have a chance pair as strong. SLLTNX68 has one in 4 of the 300. I then searched 13 August, using orbits already fixed by 2022 and September, with errors of about 1 arcsec. Nine objects appear there, seven of them among those 12, at the predicted place, against 0.02 expected by chance. This settled SLLTNX56, SLLTNX63 and SLLTNX68, which I had left in doubt. SLLTNX70 rests on 13 August and 15 September. SLLTNX52 rests on 15 September alone, with a signal of 16 times the noise. SLLTNX57 and SLLTNX69 were seen without help on 15 September and then measured at the predicted place on 18 September.

| Object | Magnitude | Nights | a (au) | e | i (°) | q (au) | Chi-square / degrees of freedom |
|---|---|---|---|---|---|---|---|
| SLLTNX46 | 25.2 | 7 | 43.790 ± 0.089 | 0.0640 ± 0.0132 | 3.67 | 41.0 | 10.9 / 22 |
| SLLTNX47 | 25.8 | 7 | 43.516 ± 0.086 | 0.0595 ± 0.0137 | 2.11 | 40.9 | 9.1 / 22 |
| SLLTNX48 | 25.7 | 8 | 44.7540 ± 0.0053 | 0.0208 ± 0.0022 | 2.10 | 43.8 | 9.8 / 26 |
| SLLTNX50 | 25.7 | 8 | 44.0374 ± 0.0044 | 0.0592 ± 0.0006 | 1.80 | 41.4 | 26.9 / 26 |
| SLLTNX51 | 26.1 | 6 | 43.94 ± 0.17 | 0.0778 ± 0.0258 | 2.30 | 40.5 | 10.3 / 18 |
| SLLTNX52 | 25.2 | 6 | 42.77 ± 0.11 | 0.0663 ± 0.0147 | 3.81 | 39.9 | 14.9 / 18 |
| SLLTNX54 | 25.4 | 7 | 43.722 ± 0.079 | 0.0589 ± 0.0124 | 2.31 | 41.1 | 9.3 / 22 |
| SLLTNX55 | 24.8 | 8 | 39.376 ± 0.011 | 0.1157 ± 0.0012 | 15.12 | 34.8 | 7.4 / 26 |
| SLLTNX56 | 25.6 | 7 | 45.4359 ± 0.0073 | 0.1284 ± 0.0005 | 1.77 | 39.6 | 20.5 / 20 |
| SLLTNX57 | 25.4 | 8 | 42.9292 ± 0.0042 | 0.0279 ± 0.0014 | 2.23 | 41.7 | 34.5 / 26 |
| SLLTNX60 | 26.0 | 7 | 43.302 ± 0.064 | 0.0456 ± 0.0109 | 2.00 | 41.3 | 9.6 / 22 |
| SLLTNX63 | 26.3 | 8 | 42.9565 ± 0.0066 | 0.0522 ± 0.0013 | 1.88 | 40.7 | 18.4 / 24 |
| SLLTNX65 | 25.6 | 8 | 45.5672 ± 0.0039 | 0.0295 ± 0.0010 | 1.71 | 44.2 | 10.4 / 26 |
| SLLTNX68 | 26.1 | 8 | 43.862 ± 0.034 | 0.1921 ± 0.0020 | 8.04 | 35.4 | 14.5 / 24 |
| SLLTNX69 | 25.7 | 7 | 39.299 ± 0.092 | 0.2649 ± 0.0036 | 9.23 | 28.9 | 8.1 / 22 |
| SLLTNX70 | 26.2 | 7 | 43.844 ± 0.011 | 0.0429 ± 0.0022 | 1.90 | 42.0 | 17.3 / 20 |
| SLLTNX72 | 25.9 | 8 | 45.0420 ± 0.0072 | 0.1057 ± 0.0008 | 2.50 | 40.3 | 38.0 / 22 |

The uncertainties are the formal ones of the fit. They assume that the images show the same object and that my position errors are right, so the true ones are larger. These are provisional orbits over two oppositions, and a third year would test them. SLLTNX63 and SLLTNX68 change most: with 24 days of 2022 their orbits could have been much longer, and with 2023 they are ordinary, with a near 43 and 44 au. For SLLTNX56 I left out the night of 15 September, where another source disturbs it. For SLLTNX72 I left out the first half of 5 August 2022, and the fit is still the poorest of the 17. SLLTNX69 comes inside the orbit of Neptune at its nearest point (q 28.9 au). With a near 39.3 au it is probably in the 3:2 resonance with Neptune, like SLLTNX55, but I have not tested this.

For SLLTNX45, SLLTNX58 and SLLTNX66 I have a possible source in 2023 on one night only, or one that a second night does not support, so I do not give an orbit. The 2023 images were taken in runs 23BP34, 23BT05 and 23BF10.

**What 2022 alone says about the other 11:**

| Object | Magnitude | Nights | Days | Approximate barycentric distance (au) | a (au) | e | i (°) |
|---|---|---|---|---|---|---|---|
| SLLTNX45 | 25.6 | 5 | 46 | 42.8 to 43.4 | 40.4 to 45.9 | 0.01 to 0.10 | 2.8 to 3.0 |
| SLLTNX49 | 25.7 | 5 | 46 | 38.2 to 38.8 | 42.1 to 49.6 | 0.11 to 0.27 | 10.1 to 10.9 |
| SLLTNX53 | 25.4 | 4 | 31 | not determined | not determined | not determined | not determined |
| SLLTNX58 | 26.2 | 5 | 46 | 41.3 to 42.2 | 39.1 to 47.7 | 0.01 to 0.16 | 3.1 to 3.5 |
| SLLTNX59 | 25.0 | 5 | 46 | 45.9 to 46.6 | 40.9 to 47.0 | 0.02 to 0.15 | 1.2 to 1.3 |
| SLLTNX61 | 25.0 | 4 | 31 | not determined | not determined | not determined | not determined |
| SLLTNX62 | 26.3 | 5 | 46 | 34.7 to 35.3 | 71.6 to 94.9 | 0.52 to 0.64 | 21.7 to 23.5 |
| SLLTNX64 | 25.8 | 5 | 46 | 44.2 to 44.8 | 41.0 to 46.2 | 0.01 to 0.14 | 2.1 to 2.1 |
| SLLTNX66 | 25.2 | 5 | 46 | 46.4 to 47.1 | 41.0 to 45.0 | 0.06 to 0.25 | 1.9 to 1.9 |
| SLLTNX67 | 24.4 | 5 | 46 | 38.1 to 38.5 | 61.5 to 74.2 | 0.40 to 0.52 | 28.4 to 29.9 |
| SLLTNX71 | 25.7 | 4 | 46 | 26.1 to 26.4 | 47.7 to 53.8 | 0.45 to 0.51 | 6.5 to 6.7 |

The ranges hold the central 95 percent of the weight on a fine grid of orbits bound to the Sun. The grid is uniform in the inverse of the distance from the observer (20 to 95 au) and in the radial speed as a fraction of the escape speed. A full numerical integration gives almost the same ranges. They depend on the errors I assumed for the positions, so take them as approximate: I have not calibrated how often they hold the true value. They are shown only for objects followed for 46 days. With one season these orbits are only sketched, and I do not count them among the fitted ones. Magnitudes are in the r and gri filters, calibrated on Pan-STARRS1 r, and can be wrong by about 0.2.

Some of them do not look like ordinary belt objects:

- **SLLTNX71** (magnitude 25.7) was only about 26 au from the Sun in 2022, closer than Neptune, and close to its nearest point. Its orbit is long, with a between 48 and 54 au. It was seen on four nights.
- **SLLTNX62** (magnitude 26.3) is on a wide orbit tilted by about 23°, with a between 72 and 95 au and a closest distance of about 34 au.
- **SLLTNX67** (magnitude 24.4) has a between 61 and 74 au, a tilt of about 29° and a closest distance of about 36 au.
- **SLLTNX61** (magnitude 25.0) is tilted by 28° to 40°. It was seen on four nights over 31 days, too few to know the size of its orbit.

I did not find these four in 2023: they were outside the three fields, or, for SLLTNX61, there were too many possible matches. These orbits need images from another year.

These images were taken to find Kuiper belt objects, by the Classical and Large-a Distant Solar System (CLASSY) survey. That team has probably already seen many of these objects, so I present them as independent recoveries from public images and not as first detections. Six of the 28 (SLLTNX46, SLLTNX54, SLLTNX61, SLLTNX68, SLLTNX70 and SLLTNX72) have an MPC designation from the same images, and are listed among the rediscovered objects. For the other 22 I found no public identification. The nearest object in the MPC orbit catalogue is about 12 arcmin from any of them. Some unidentified detections in the MPC file lie near the possible paths, but where they have a magnitude they are clearly brighter. Four objects listed near this field (1999 KL17, 2002 PN147, 2002 PT152 and 2002 PW152) were followed for 90 days or less, and their orbits are too poor to say where they were in 2022. I cannot exclude that some of the 22 are among them. If the CLASSY team reports them, the credit for the discovery is theirs, and I will say so here.

**SLLTNX73 and SLLTNX74** are in DECam images of 11 June, 4 August and 5 August 2023 (UTC), near right ascension 307° and declination −28.5°. I found them on the two August nights, which gave a narrow strip of possible positions for June, and in June each has a source on that strip with the right motion. The signal-to-noise on the three nights runs from 8 to 12. In 200 shifted skies a source as strong and as well placed appears 14 times for SLLTNX73 and 7 times for SLLTNX74, so the June link is likely but not certain. The magnitudes, near 25.0 and 25.1, agree between the nights, but SLLTNX74 is about 0.4 brighter in June, perhaps because of a nearby source. The orbit of SLLTNX74 is not determined.

[SLLTNX73](https://skydex.org/slltnx73) was then found again on 26 August 2022, at 14 and 15 times the noise in the two halves of the night and with the same brightness. Its provisional orbit is long: a 89.0 ± 0.7 au (formal), e 0.64, i 13.1°, perihelion 31.7 au. The size of the orbit depends on the night of June 2023, which is the weakest. It has its own page, with the details. For SLLTNX74 the same search gave no acceptable source.

The same search found again four objects published by others: E23L01, E23L02, E23L04 of the [DECam and Euclid survey](https://skydex.org/outer-solar-system-decam-euclid-survey) and C792 of Huang et al.

**A CFHT field in Taurus.** SLLTNX75 to SLLTNX88 are in MegaCam r-band images of one square degree around right ascension 60.1° and declination +19.9°, also from run 22BP34. I used about 30 exposures of 5 minutes on each of four nights: 31 October, 1 November, 24 November and 25 November 2022 (UTC). I searched the two pairs of nights separately, with the same method as in the Aquarius field. I then asked which tracks of late November lie where the orbits allowed by the first pair would put them, with the right motion and similar brightness. Twenty tracks have a match on a single orbit. In 20 repeats with the November tracks shifted by 2 to 12 arcminutes there is no match at all.

I measured the 20 again on the single exposures, separately for each half of every night, at the position given by one orbit. All of them appear on all four nights, and the positions agree with one orbit within 0.25 arcsec. As a check, I repeated the measurement at 38 other places, 35 to 55 arcsec away: none has a signal above 4 times the noise on more than one night, while the 14 objects listed here have one on all four. This uses the same images as the search, so it tests the measurement and does not replace new nights. One of the 20 is the known object 2015 VX169. Three were published before by Cerati: GCT0450, GCT0471 and GCT0472. The other 16 have no published counterpart that I could find. I list 14 of them, and I keep back two that are too weak on the last night. Two more tracks seen only on the first pair of nights are GCT0477 and GCT0484, also by Cerati.

**SLLTNX89** was in the same images, and my first search missed it. The program that links two nights tried too few distances. It had a gap around 78 au and a narrow one near 52 au, which hid this object. After I corrected it, the pair of 24 and 25 November showed one more track. The orbits it allows led to a source on 31 October and 1 November. On the single exposures it has a signal of 7 to 9 times the noise on each of the four nights, the positions agree with one orbit within 0.2 arcsec, and six control places nearby show nothing. It was about 52 au away if its orbit is nearly circular. I repeated the linking on 15 fields already searched, and no other new object came out.

A 25-day arc gives the distance and roughly the tilt of the orbit, not its size or shape. If their orbits are not very elongated, they were between about 28 and 52 au away. SLLTNX81 is the nearest, at 28 to 31 au: it may be about as far as Neptune, and not beyond it. The faintest, SLLTNX83, SLLTNX84, SLLTNX85 and SLLTNX88, have a signal of 4.6 to 8.2 times the noise on single nights and are the least certain. Images of the same field from October 2022 and October 2023 are public, and I am using them to look for real orbits.

**SLLTNU30 and SLLTNU31** move faster than the other Taurus objects, 4.3 and 4.1 arcsec per hour, so they are probably closer to the Sun than most of the belt. Both are in all 9 exposures of November 2015. On the other nights, the 36 measurements at their positions never exceed 2.1 times the noise. For these two I fitted closed orbits with no assumption about their size or shape.

- **SLLTNU30** (r 23.8) moves almost parallel to the equator, not along the plane of the planets. With all closed orbits allowed equal weight in distance and radial speed, its inclination is above 25° in 97 percent of the solutions. The full range that fits is about 23° to 129°, so a backward orbit is not excluded. The distance is 26 to 38 au from Earth.
- **SLLTNU31** (r 22.6) is the brighter one, with signal-to-noise 52 to 100 on each night of November 2015. After those three nights its orbit could still be almost anything. I then found it in Subaru images of 6 January 2016, in 4 of 5 exposures. In the fifth it falls in a gap between detectors. It is 20 arcsec from the center of the predicted area (about 15 arcsec of uncertainty on each axis), with the same brightness and the expected motion. No equally strong match appeared in 1000 overlapping offset searches, although their image coverage varied. One orbit fits all 13 positions, with chi-square 3.2 for 20 degrees of freedom. The approximate 95 percent ranges are: semi-major axis 35 to 47 au, eccentricity 0.21 to 0.42, inclination 3.2° to 3.4°, perihelion 27.2 to 28.1 au. In 2015 it was 27.9 au from the center of the solar system, close to perihelion and a little inside the orbit of Neptune. The fit strongly favors a forward orbit with a semi-major axis larger than Neptune's. A 3:2 resonance with Neptune, like that of Pluto, remains possible but unconfirmed. CFHT images of 3 and 4 November 2010 cover about half of the sampled orbital predictions, and I did not find it there.

**SLLTNU1** now has 17 positions in two seasons, on five nights from November 2014 to January 2016. The 2015 track had led to one faint source in three CFHT images of 18 November 2014. The orbit then predicted where to look on 6 January 2016. In all five Subaru exposures of that night a source lies 3.6 arcsec from the predicted place, with an expected error of 3.8 arcsec, and it follows the predicted 11 arcsec of motion in 4.6 hours. None of 400 shifted positions gave as much. As a check, the 2015 and 2016 positions alone predict a strip 0.9 arcsec wide for November 2014, and the CFHT source is 0.5 arcsec from its centre line. The orbit has a 53 ± 6 au, e 0.39 ± 0.10 and i 1.651°, at 41.8 au from the Sun. Chi-square is 57 for 28 degrees of freedom, so the measured errors are too small. I widened the uncertainties by 1.43 to allow for it.

**SLLTNU14** now has 17 positions in two seasons, on five nights. I found it in six Subaru i-band exposures of 24 January 2015, moving at the expected speed, with a combined signal-to-noise of 29. The next night it appears within 0.1 arcsec of the predicted place in two z-band exposures. The two seasons are linked by one orbit (chi-square 19 for 28 degrees of freedom), with i 4.39° and a distance of 40.7 au from the Sun. The size of the orbit is still loose: a is between 43 and 53 au and e between 0.06 and 0.44 (95% ranges). The three nights of November 2015 leave a strip about 36 by 1 arcmin for January 2015. By position alone, another distant object could fall there by chance about 7 times in 100. The matching speed and brightness make that less likely.

**SLLTNU8** now has 26 positions from March 2011 to January 2016, in four oppositions: a 43.2961 ± 0.0006 au, e 0.1442, i 24.851°, chi-square 24.0 for 46 degrees of freedom. The uncertainties are formal: they hold if all the images show the same object. Starting from the three nights of November 2015, I found it in all seven Subaru exposures of 24 and 25 January 2015 that cover it, with signal-to-noise 53 and 38 for the two nights. The same search at 100 shifted positions gave nothing above 30. The new orbit then led to two CFHT images of 2 October 2013 and three of 30 and 31 March 2011. It is also in all five Subaru exposures of 6 January 2016, within 0.1 arcsec of the predicted place. With any one group of nights left out, the orbit predicts a middle position of that group within 0.13 arcsec. No object in the MPC catalogue lies within 85 arcmin of it, and the closest orbital plane in the lists of Giorgi and Huang et al. is 3.8° away.

**SLLTNU19** gains three positions from 6 January 2016, in three of five exposures, 2.9 arcsec from the predicted place (expected error 4.4). Two of the three detections are faint, with signal-to-noise near 5. Its orbit is still not determined.

**SLLTNV1 to SLLTNV3** have magnitudes near 24.6, 25.0 and 24.9 in the wide VR filter. The six positions of each are stacks of half a night, measured against Pan-STARRS1 stars. One low-eccentricity orbit fits all six within 0.2 arcsec. With such orbits assumed, the distances are about 40 to 43 au and the inclinations about 2.3°, 3.3° and 0.5°. The shape and size of the orbits are not determined. The images were taken by a team that was searching for distant objects, so they may have seen these three without publishing them.

I compared the positions and orbital planes with the published lists named above and found no compatible identification for the 160 objects. For SLLTNX75 to SLLTNX88 I compared positions with the Isolated Tracklet File, the Skydex tables and the Huang et al. orbits, I moved the 16 objects of Cerati in this field back to 2022, and I tested 61 MPC objects with uncertain orbits nearby. None matches these 14. SLLTNX89 passed the same comparisons, with 79 MPC objects of uncertain orbit. For SLLTNX32 to SLLTNX42 I also compared the orbital planes with the MPC catalogue, Cerati, and Giorgi, and compared them with 80 known objects that have short arcs and similar planes: none comes close to the new orbits. As a check, two objects already published by Cerati matched the planes listed there within 0.0012°. Among the first 21 orbits, the closest plane in those lists is 0.028° away (SLLTNN4 and GCT0591), and its perihelion points elsewhere. For SLLTNE3, no listed orbit matches. The CFHT images come from the Outer Solar System Origins Survey (OSSOS), so I also checked its full release, including its uncharacterised detections: neither SLLTNN26 nor SLLTNN1 is there. SLLTNN26 is close to the faint limit of that field (r 24.1). Among the 9,689 distant objects in the MPC catalogue, none comes within 9 arcmin of either on the three dates I tested. The first 9 single-season objects could be compared only through positions. For the eight from 2022, I also compared the orbital planes where no positions are published; for SLLTNW6 that check is not conclusive. For SLLTNW8 to SLLTNW10 I compared positions only. For the objects of July 2019 I compared positions, and for SLLTNZ3 also the orbital planes. For SLLTNZ1 to SLLTNZ6 I compared positions, and also the orbits listed by Cerati for the 121 objects without public positions: none matches these six. For the Taurus objects, I also refitted the orbits of the unnumbered objects near the field. Only 2000 YW1, observed for two days in 2000, could formally be linked to one of them (SLLTNU3), but its orbit is too uncertain to say.

In the 3D view, red is the lead object, SLLTNN26, with the years of its observations. Amber marks four orbits in resonance with Neptune (SLLTNR16, SLLTNN2, SLLTNN5 and SLLTNN27), and grey-blue the other 56. Each dot shows where an object was when it was first photographed, so the groups of dots mark the parts of the sky that I searched. The view includes the 17 rediscovered objects. There are 94 dots: for the other 83 objects the distance is not known or not plotted.

The images show SLLTNN26 on 30 April 2014. The three exposures cover the same patch of sky: the stars stay in place and the object shifts by 4.9 arcsec in 1.7 hours.

## Discussion

- **Candidates only:** the MPC has not accepted or designated any of the 160. I have not measured the false-discovery rate of the whole list.
- **Weakest cases:** the 112 objects without a determined orbit, then SLLTNN13, SLLTNS12, SLLTNV8, SLLTNU1, SLLTNU14, SLLTNX6, SLLTNX20, SLLTNX30, SLLTNX32 to SLLTNX44, SLLTNX73 and the 12 CFHT objects with orbits, which have only two oppositions. Among these, SLLTNX30, SLLTNX6, SLLTNX37 and SLLTNX43 are the least certain. SLLTNE3 narrowly missed a confirmation test that I had set beforehand. SLLTNU3 lies beside a very bright star in one of its three nights, and SLLTNU4 is faint in the first. SLLTNU4 was too faint for CFHT images of 7 December 2015, which neither confirm nor exclude it.
- **SLLTNU1 and SLLTNU14:** each orbit rests on two seasons only. If one season showed a different object, the orbit would be wrong. An image from another year would settle it.
- **Orbits to treat with caution:** with one year left out, the orbit misses that year by 14.6 arcsec for SLLTNQ31 (2016) and by 0.18 arcsec for SLLTNQ32 (2014). This is 2.5 and 3 times the expected error.
- **Possible earlier reports:** Cerati withholds the positions of about 110 objects.
- **Already published objects left out:** SLLTNR48 is GCT0070 (Cerati) and NSC0769 (Giorgi). SLLTNN17 is F4-TNO-2 (N. V. Sharma).
- **Next test:** new detections at the predicted positions, in images not used here. State vectors are in catalog.csv. Covariances for the first 32 objects are on [Zenodo](https://doi.org/10.5281/zenodo.25697852) (version 1.1).

Search software, measurements and text were produced with the AI assistant Claude Code (Anthropic).

## Corrections

- **2026-12-30, sixth update:** 17 objects that have an MPC designation now have their own table, as rediscoveries with longer arcs. Earlier versions counted them among the new candidates. The total is now 160 candidates, 48 of them with orbits. IDs added for SLLTNX89, and replaced for 281 positions that I sent again to the MPC on 30 December: the first files had been returned for a format problem or an expired station code. CFHT positions after 3 October 2022 now carry the station code T14. No coordinates changed.
- **2026-12-30, fifth update:** SLLTNX89 added, from the same CFHT images of Taurus, without an orbit. The total is now 177 candidates, 61 of them with orbits. IDs added for the 111 positions of SLLTNX75 to SLLTNX88 sent to the MPC on 30 December. No earlier position changed.
- **2026-12-30, fourth update:** 14 objects added from CFHT images of Taurus, SLLTNX75 to SLLTNX88, without orbits. The total is now 176 candidates, 61 of them with orbits. IDs added for the 96 positions sent to the MPC on 30 December (SLLTNX73, SLLTNX74 and 82 CFHT positions). No earlier position changed.
- **2026-12-30, third update:** SLLTNX73 found again in August 2022, with two new positions and a provisional orbit. It now has its own page. The total stays at 162 candidates, 61 of them with orbits.
- **2026-12-30, second update:** orbits for 17 of the 28 CFHT objects, found again in August and September 2023, with 82 new positions. SLLTNX73 and SLLTNX74 added. The total is now 162 candidates, 60 of them with orbits. One position of SLLTNX72 (5 August 2022, first half of the night) is now marked as not used. IDs added for the 280 positions sent to the MPC in the early hours of 30 December (UTC). The values of the earlier positions have not changed.
- **2026-12-30:** 30 objects added: SLLTNX43 and SLLTNX44, with orbits, and SLLTNX45 to SLLTNX72 from CFHT images of 2022, without. The total is now 160 candidates, 43 of them with orbits. IDs added for the 97 positions sent to the MPC on the evening of 29 December. No earlier position changed.
- **2026-12-29, fifth update:** SLLTNX42 added, with an orbit and [its own page](https://skydex.org/slltnx42). The total is now 130 candidates, 41 of them with orbits. No earlier position changed.
- **2026-12-29, fourth update:** ten objects added, SLLTNX32 to SLLTNX41, all with orbits. The total is now 129 candidates, 40 of them with orbits. SLLTNX26 now has an orbit from three seasons. IDs added for the 26 positions sent to the MPC later on 29 December. No earlier position changed.
- **2026-12-29, third update:** SLLTNX14 is the same object as SLLTNV8, so its rows now carry the name SLLTNV8. They were sent to the MPC as SLLTNX14, and I told the MPC on the same day. Two objects added, SLLTNX30 and SLLTNX31, for a total of 119. New orbits for SLLTNV8, SLLTNX6 and SLLTNX20. IDs added for the 201 positions sent to the MPC on 29 December. My earlier comparison with the other tables of Skydex skipped about 760 tables: I repeated it for every object on this page, and nothing matches. No earlier position changed.
- **2026-12-29, second update:** 29 objects added, SLLTNX1 to SLLTNX29, for a total of 118. IDs added for the 33 positions sent to the MPC on 29 December. No earlier position changed.
- **2026-12-29:** probable images of SLLTNZ3 from June 2005 described on [its own page](https://skydex.org/slltnz3), its orbit here is unchanged. Five objects added, SLLTNV5 to SLLTNV8 and SLLTNU36, for a total of 89. IDs added for the 86 positions sent to the MPC on 28 December. No earlier position changed.
- **2026-12-28:** five objects added, SLLTNV4 and SLLTNZ7 to SLLTNZ10, for a total of 84. SLLTNZ2 and SLLTNZ3 now have orbits from three seasons. I had written that SLLTNZ1 to SLLTNZ6 are at about 40 to 47 au on nearly circular orbits: SLLTNZ3 is at 45 au, but its orbit is very elongated. IDs added for the 52 positions sent to the MPC on 28 December. No earlier position changed.
- **2026-12-28:** six objects added from DECam images of June 2018, SLLTNZ1 to SLLTNZ6, for a total of 79. No earlier position changed.
- **2026-12-28:** three objects added from the 2022 DECam field, SLLTNW8 to SLLTNW10, for a total of 73. No earlier position changed.
- **2026-12-28:** four objects added from the Subaru fields in Taurus, SLLTNU32 to SLLTNU35, for a total of 70. My first search had rejected them. No earlier position changed.
- **2026-12-28:** SLLTNU31 found again on 6 January 2016: four new positions and a first orbit estimate. MPC submission ID added for the 22 positions of SLLTNU30 and SLLTNU31. No earlier position changed.
- **2026-12-28:** two objects with unusual motion added, SLLTNU30 and SLLTNU31, for a total of 66. MPC submission ID added for the 47 positions of SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29. No position changed.
- **2026-12-28:** six objects added from three more Subaru fields in Taurus, SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29, for a total of 64. MPC submission IDs added for the 103 positions of the other SLLTNU objects sent on 28 December. No position changed.
- **2026-12-28:** SLLTNU1 and SLLTNU14 now have orbits, and SLLTNU8 and SLLTNU19 have more positions: 21 new positions in all. The positions already listed did not change.
- **2026-12-28:** ten objects added from four more Subaru fields in Taurus, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, for a total of 58. MPC submission IDs added for the 90 positions of SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10. Two magnitudes of SLLTNU8 (CFHT, 2 October 2013) removed: they had been calibrated to the r band but labelled i. No position changed.
- **2026-12-28:** three faint objects added from DECam images of 2021, SLLTNV1 to SLLTNV3, for a total of 48.
- **2026-12-28:** SLLTNU8 now has an orbit (21 positions from 2011 to 2015 instead of 9 over two days). The positions already listed did not change.
- **2026-12-28:** four more objects added from the same Subaru images, SLLTNU6 and SLLTNU8 to SLLTNU10, for a total of 45.
- **2026-12-28:** five objects added, SLLTNU1 to SLLTNU5, for a total of 41. MPC submission IDs added for the 30 newer positions of SLLTNN26 and SLLTNN1. The other rows did not change.
- **2026-12-27:** five objects are no longer counted, because Huang et al. had published them first: SLLTNN29, SLLTNP2, SLLTNP9, SLLTNS18 and SLLTNY32. The earlier version of this page said that no match had been found, but that catalogue had not been searched. The total goes from 41 to 36, and the lead object is now SLLTNN26 instead of SLLTNS18.
- **2026-12-27:** SLLTNN26 now has an orbit (42 positions instead of 17), and SLLTNN1 has 22 positions over 51 days instead of 17 over 11. The positions already listed did not change.
- **2026-12-27:** nine objects added, for a total of 41: SLLTNE3 and SLLTNW0 to SLLTNW7. The rows of the first 32 did not change. New colours and dots in the 3D view.
- **2026-12-27:** close-up images replaced with wider ones that show the motion. No measurement changed.
