---
id: decam-archive-32-tnos-landi
name: "Landi survey (lead: SLLTNN26)"
batch_count: 208
short_description: "Landi survey: candidate Kuiper belt objects found in archival telescope images"
claim: "Two hundred and eight trans-Neptunian object candidates measured in public archival images (1774 positions: 1261 from DECam, 206 from CFHT MegaCam, 288 from Subaru HSC and 19 from VST OmegaCAM). Orbits are fitted for 55 of them, seen in 2 to 5 oppositions between 2011 and 2024. The other 153 have no determined orbit: they were seen in one season only, over 2 to 64 days. The same search made 44 independent discoveries of objects that now have an MPC designation, based on the observations of another team. They have their own table. It also found 18 objects reported earlier by others: 12 with an MPC designation, one with observations at the MPC but no designation, and five published by Huang et al. None of these 62 objects is counted among the 208."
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
  - "SLLTNX1 to SLLTNX13 and SLLTNX15 to SLLTNX99"
  - "SLLTNG1 to SLLTNG43 (SLLTNG33 is 2025 NS88)"
  - "SLLTNG45 to SLLTNG75 (SLLTNG71 is the same object as SLLTNV6)"
  - "SLLTNG76 to SLLTNG81"
  - "doi:10.5281/zenodo.25679172 (all versions of the data set)"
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
    value: "208: 55 with orbits, 153 without"
    dim: "1774 positions · 4 to 25 nights for each object with an orbit"
  - label: arcs
    value: "0.8 to 10.0 years, median 2.0"
    dim: "for the 55 objects with orbits"
  - label: lead object
    value: "SLLTNN26: a 45.08 au, e 0.118, i 7.16°"
    dim: "42 positions on 25 nights, 2013 to 2016 · mag 24.0"
  - label: MPC
    value: "205 of 208 submitted, 25 December 2026 to 2 January 2027"
    dim: "receipts only, no designation yet · not sent yet: SLLTNG78, SLLTNG79 and SLLTNG81, two positions of SLLTNZ2, four of SLLTNG63, six of SLLTNG73 and two of SLLTNG74"
viewer_data:
  export_pill: "208 TNO candidates · archival images · 55 with orbits"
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
  - {x: -35.7755, y: 15.1848, z: -7.4099}
  - {x: -26.0304, y: -36.1079, z: -1.7557}
  - {x: 11.6045, y: -30.4151, z: -0.2034}
  - {x: -37.5121, y: 14.5318, z: -8.0741}
  - {x: 10.9023, y: -39.3738, z: 0.2126}
  - {x: 18.7466, y: 35.3592, z: -0.3821}
  - {x: 22.3327, y: 41.8203, z: -0.8254}
  - {x: 22.5127, y: 41.6792, z: -0.6900}
  - {x: 39.2253, y: -20.9692, z: -1.5881}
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
      label: "89 objects with orbits: barycentric elements, uncertainties and state vectors. The column earlier_report marks the 33 also reported by others: 28 with an MPC designation and five published by Huang et al. (one of these also has a designation)"
    - path: findings/code/decam-archive-32-tnos-landi/objects_group_B.csv
      label: "179 objects without an orbit from my positions alone. The column earlier_report marks the 27 also reported by others, not always before me"
    - path: findings/code/decam-archive-32-tnos-landi/positions.csv
      label: "2575 positions (801 of them belong to the 62 objects also reported by others) with errors, magnitudes and MPC submission IDs"
    - path: findings/code/decam-archive-32-tnos-landi/object_notes.md
      label: "Notes on single fields and objects: how each was searched, the tests, the cautions, and the full list of changes"
    - path: findings/code/decam-archive-32-tnos-landi/leave_one_year_out.csv
      label: "Test of the orbits, leaving out one year (for some, one season) at a time and predicting it from the others. For SLLTNZ2, SLLTNZ3, SLLTNV4, SLLTNV5, for the year 2018 of SLLTNV8, SLLTNX20 and SLLTNX26, and for the CFHT objects seen in 2022 and again in 2023 or 2024: distance between the prediction and the source found afterwards"
    - path: findings/code/decam-archive-32-tnos-landi/orbits.json
      label: "Heliocentric elements, for the 3D view only"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive, Subaru HSC images from SMOKA for SLLTNA2, SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, SLLTNU22, SLLTNU23, SLLTNU26 to SLLTNU29, SLLTNU30, SLLTNU31, and SLLTNU32 to SLLTNU36, CFHT MegaCam images from CADC for SLLTNN26, SLLTNN1, SLLTNU1, SLLTNU8, SLLTNX45 to SLLTNX72 and SLLTNX75 to SLLTNX91 and SLLTNG6 to SLLTNG17, VST OmegaCAM images from the ESO Science Archive for SLLTNG73 and SLLTNG74, and Gaia and Pan-STARRS1 stars. Dataset of the first 32 objects, with covariances: https://doi.org/10.5281/zenodo.25679173"
credit:
  observed_by: "The observers and investigators of the public DECam programmes (17 listed in the Zenodo record for the first 32 objects; 2014B-0608, PI Jaffe, for SLLTNG80 and SLLTNG81; 2015A-0610, 2016A-0189, 2016A-0302 and 2018A-0393 for SLLTNE3; 2019A-0308 for SLLTNW0 to SLLTNW10; 2025B-428601, PI Lee, for SLLTNX92 to SLLTNX99, SLLTNG1 to SLLTNG5 and SLLTNG18 to SLLTNG29; 2021A-0062 for SLLTNX1 to SLLTNX13, SLLTNX20, SLLTNX26, SLLTNX30 to SLLTNX44, SLLTNV1 to SLLTNV8, SLLTNZ2, SLLTNZ3, SLLTNZ4 and SLLTNG43 to SLLTNG52, and for SLLTNX25 and SLLTNZ9 in 2021; 2018A-0177 for SLLTNZ1 to SLLTNZ6, SLLTNV4, SLLTNV5, SLLTNV6, SLLTNV8, SLLTNX20, SLLTNX26, SLLTNG30 to SLLTNG40, SLLTNG53, and SLLTNX19, SLLTNX25, SLLTNX27 and SLLTNX28 in June 2018; 2019A-0915 for SLLTNZ2, SLLTNZ3, SLLTNZ4, SLLTNZ7 to SLLTNZ10, SLLTNV4, SLLTNV5, SLLTNV6, SLLTNV8, SLLTNX15 to SLLTNX30, SLLTNG37, SLLTNG41, SLLTNG42 and SLLTNG67 to SLLTNG72; 2014A-0313, PI Vivas, for SLLTNG54 to SLLTNG66; 2013A-0609 and 2013A-0611 for SLLTNG63 and SLLTNG75 in 2013; 2015A-0608, 2015A-0615, 2014A-0608, 2022B-297190, 2023A-881453, 2014B-0404, 2021B-0909, 2019A-0305, 2021A-0149 and 2021A-0922 for SLLTNG75; 2015A-0608 and 2015A-0615 for SLLTNG76, and 2015A-0608 for SLLTNG77 to SLLTNG79; 2013A-9999, 2014B-0375, 2019A-0272, 2019A-0305, 2019B-0323 and 2021A-0149 for SLLTNG73; 2022A-998307 for SLLTNX6, SLLTNX26 and SLLTNX32 to SLLTNX44 in August 2022), of the ESO VST OmegaCAM images of SLLTNG73 and SLLTNG74 (ESO programmes 110.25A9, 110.25AC, 110.25AE and 110.25AK), of the archival Subaru HSC images (programme o15321 for all the SLLTNU objects, o14197 for SLLTNU8 and SLLTNU14 in January 2015, and o15322 for SLLTNU1, SLLTNU8 and SLLTNU19 in January 2016), and of the CFHT images of SLLTNN26 and SLLTNN1 (runs 13AP05, 13AP06, 13BP05, 14AP05 and 16AP05, PI Brett Gladman) of SLLTNU1 (run 14BH07) and of SLLTNU8 (runs 11AC99, PI Brendan Sinnott, and 12BD94, PI Jean-Charles Cuillandre), and of SLLTNX45 to SLLTNX72 and SLLTNX75 to SLLTNX91 and SLLTNG6 to SLLTNG17 (run 22BP34, PI Wesley Fraser, CLASSY survey; 2023 and 2024 images from runs 23BP34 and 24BP34, PI Wesley Fraser, 23BT05, PI Edward Ashton, and 23BF10, PI Jean-Marc Petit), and of SLLTNG37, SLLTNG41, SLLTNG42 and SLLTNZ3 (run 19AC24, PI Edward Ashton)"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi, with Claude Code (Anthropic)"
data:
  survey: "DECam archival images (NOIRLab), with Subaru HSC for thirty-one of the 208 objects, CFHT MegaCam for nineteen and VST OmegaCAM for two"
  release: "Public archive images, 2011 to 2025"
  usage_rules: "Public data. Positions and tables: CC BY 4.0"
known_check:
  date: "2027-01-01"
  sources:
    - "MPC orbit catalogue (MPCORB) and Isolated Tracklet File"
    - "MPC Check Near-Duplicates service: all published observations, on every night with positions listed here (30 December 2026 to 1 January 2027; repeated for all the objects and all their nights on 2 January)"
    - "Cerati, arXiv:2611.14330v6: positions, and orbits in the Skydex catalogue"
    - "Giorgi, doi:10.5281/zenodo.25157200"
    - "Skydex tables with readable positions or orbits"
    - "Huang et al., DECam distant-body candidates, https://huggingface.co/datasets/huangzs/decam-tno-candidates (release of 4 December 2026)"
    - "Huang et al., the two candidate lists added to Skydex on 29 December 2026 (451 DECam and 276 Rubin orbits), for SLLTNX43 to SLLTNX72, SLLTNX75 to SLLTNX99 and SLLTNG1 to SLLTNG81"
    - "OSSOS full data release, arXiv:1805.11740 (SLLTNN26 and SLLTNN1)"
  result: "Five objects match entries of Huang et al., published before this page: SLLTNN29 (C002), SLLTNP2 (C814), SLLTNP9 (C001), SLLTNS18 (C684) and SLLTNY32 (C762). Fifty-six more have an MPC designation and are listed in two tables: 44 independent discoveries in CFHT images, 38 of them recognised on 2 January 2027, and 12 others. SLLTNX89 matches observations at the MPC that have no designation yet. No compatible identification found for the other 208. Earlier reports could have been missed: observations not yet published by the MPC, or made only on other nights, cannot be seen. A few entries of Huang et al. give no positions or orbit and could not be compared, and many Rubin orbits of Huang et al. are too uncertain in 2019 to exclude a match with SLLTNG67 to SLLTNG70 and SLLTNG72."
reported_to: "Minor Planet Center, 25 December 2026 to 1 January 2027 (submission IDs in positions.csv). Receipts only, no designation yet. Positions without an ID have not been sent"
---

## Plain-language summary

**[See the image evidence for all 208 candidates](https://github.com/dexes-org/skydex/blob/main/findings/code/decam-archive-32-tnos-landi/evidence.md)**

Public telescope archives hold thousands of images taken for other purposes. I search them for faint points that move slowly from night to night: icy bodies beyond Neptune. So far I have 208 candidates with no earlier report that I could find. For 55 of them, images from different years are linked by a single orbit. I also made 44 independent discoveries: objects that another team found separately, and that now have an official designation based on the observations of that team. The search also found 12 more objects with a designation. For 30 of these 56, my positions extend the published observations to other years.

## Introduction

Fewer than ten thousand objects are known beyond Neptune, and most are too faint for the surveys that cover the whole sky. Large cameras have often looked at the same field many times in one night. One image may show nothing, but many images added together along the motion of an object can show it.

This page collects all the candidates of my search, and I update it when I find new ones. Three of them have unusual orbits and pages of their own: [SLLTNZ3](https://skydex.org/slltnz3), [SLLTNX42](https://skydex.org/slltnx42) and [SLLTNX73](https://skydex.org/slltnx73).

## Images

All the images are public. The table counts each candidate once, under the images where it was found.

| Images | Sky region | Years of the discovery images | Candidates | With an orbit |
|---|---|---|---|---|
| DECam, Chile | Near the ecliptic, mostly right ascension 14 to 15 h | 2014 to 2016 | 17 | 10 |
| DECam, Chile | Sextans, right ascension 10.1 to 10.3 h | 2014 | 13 | 1 |
| DECam, Chile | Sagittarius and nearby | 2018 to 2023 | 86 | 29 |
| DECam, Chile | Field A763 | 2022 | 11 | 0 |
| DECam, Chile | Near the celestial equator, right ascension 1.2 to 1.4 h | 2025 | 25 | 0 |
| Subaru HSC, Hawaii | Taurus | 2015 | 32 | 3 |
| CFHT MegaCam, Hawaii | Aquarius | 2022 | 4 | 3 |
| CFHT MegaCam, Hawaii | Taurus | 2022 | 10 | 6 |
| VST OmegaCAM, Chile | Libra, right ascension 15.5 h | 2023 | 2 | 1 |

I also used images of other years, from the first three of these cameras, to find the objects again. The programmes and their investigators are listed in the credits.

## Methods

**1. Preparing the images.** I check the coordinates of every detector against Gaia and Pan-STARRS1 stars, and measure its brightness scale, sharpness and sky background. Bad pixels are masked. Then I subtract the fixed sky, so that stars and galaxies mostly disappear.

**2. Finding moving points.** For fields with many exposures a night, I shift the images along many possible motions and add them. An object moving that way becomes a single point. In eight fields I also add two to five nights together, along possible motions, to reach fainter objects. For fields with few exposures, I look for sources in each image and join those that move.

**3. Joining the nights.** Candidates from different nights are kept if one orbit around the Sun can explain them. To learn how often chance does the same, I repeat this step with one of the nights shifted on the sky, where no real link can exist. In most of the recent fields I also add artificial objects to the images, to see what the search finds and what it misses.

**4. Measuring.** I measure each candidate again on the original exposures, usually in two halves of each night, and look at the images. I drop it if a star or a defect could explain it.

**5. Fitting the orbit.** Orbits include the pull of the Sun and the planets. I give an orbit only if the object is seen in at least two oppositions, that is, in two separate seasons. With a single season I give only approximate distances.

**6. Looking in other years.** Each orbit predicts where the object was in other images. I search there, and repeat the search at shifted places as a control.

**7. Comparing with known objects.** I compare each candidate with the orbit catalogue of the Minor Planet Center (MPC), its file of unidentified detections, its service that compares positions with all the published observations, the Skydex tables, and the lists of Cerati, Giorgi and Huang et al.

The search improved with time, so the fields were not all treated in the same way. Some limits were chosen after seeing the data. The [notes on single objects](https://github.com/dexes-org/skydex/blob/main/findings/code/decam-archive-32-tnos-landi/object_notes.md) say where, and give the tests for each field.

## Results

### Orbits

| Group | Objects | What is known |
|---|---|---|
| Semi-major axis between 42 and 48 au | 36 | The main Kuiper belt. For 32 of them the eccentricity is below 0.15 |
| Semi-major axis near 39.4 au | 7 | The distance of the 3:2 resonance with Neptune, like Pluto. SLLTNG6 is probably in it; I have not tested the others |
| Other orbits | 12 | See the table below |
| One season only | 153 | Seen over 2 to 64 days: an approximate distance at best, no orbit |

The orbits rest on 768 positions. Twenty-two objects were seen in three to five oppositions, the other 33 in two. The magnitudes of all the candidates run from 22.2 to 26.3, in different filters.

### Objects that stand out

| Object | Semi-major axis (au) | Eccentricity | Tilt (°) | Why it is interesting |
|---|---|---|---|---|
| [SLLTNZ3](https://skydex.org/slltnz3) | 213 ± 4 | 0.80 | 13.5 | Goes much farther than all the others, and never comes closer than 41.7 au. Confirmed with a second telescope |
| [SLLTNX42](https://skydex.org/slltnx42) | 110.2 ± 0.3 | 0.71 | 21.9 | Long and tilted orbit |
| [SLLTNX73](https://skydex.org/slltnx73) | 89.0 ± 0.7 | 0.64 | 13.1 | Long orbit, still provisional |
| SLLTNX25 | 62.2 ± 0.1 | 0.47 | 2.1 | Elongated orbit, seen in three different years: from about 33 au to about 92 au from the Sun |
| SLLTNU1 | 53 ± 6 | 0.39 | 1.7 | Elongated orbit in the plane of the planets |
| SLLTNG8 | 51.4 ± 0.4 | 0.28 | 5.1 | Elongated orbit beyond the main belt, never closer than 37.3 au |
| SLLTNU8 | 43.296 ± 0.001 | 0.14 | 24.9 | Strongly tilted, followed from 2011 to 2016 |
| SLLTNG6 | 39.54 ± 0.06 | 0.216 | 17.9 | Probably in the 3:2 resonance with Neptune, like Pluto: in a simulation of 400,000 years, all of 48 possible orbits stay in it |
| SLLTNN26 | 45.081 ± 0.002 | 0.12 | 7.2 | The best measured: 42 positions on 25 nights |
| SLLTNG73 | 41.604 | 0.092 | 13.5 | Just inside the main belt and tilted. Seen in five oppositions, the most on this page |
| SLLTNG75 | 41.238 | 0.063 | 11.4 | Followed over ten years, and found again in images chosen in advance as a test |
| SLLTNV6 | 42.138 | 0.232 | 5.1 | Moderately elongated, now close to its closest point to the Sun, at 32.3 au |
| SLLTNU30 | not determined | not determined | 23 to 129 | Moves almost across the plane of the planets, in three nights of data |
| SLLTNX29 | not determined | not determined | not determined | Moves two to three times faster than the others: perhaps a Centaur, closer than Neptune |
| SLLTNG53 | not determined | not determined | not determined | Bright (22.5) and about 20 to 35 au away now: a Centaur, or a longer orbit near its closest point to the Sun |

The uncertainties come from the fit alone. They assume that all the positions belong to the same object.

### Independent discoveries and rediscovered objects

**Independent discoveries that now have an MPC designation.** I found these 44 objects in the public CFHT images of 2022 and sent them to the MPC on 30 December 2026. They were not in the lists I had checked before sending them: the MPC orbit catalogue of 24 December and the Isolated Tracklet File. On the afternoon of 30 December I also compared the objects then on this page with all the observations published by the MPC on the same nights. Six of the Aquarius objects were already there with a designation: SLLTNX46, SLLTNX54, SLLTNX61, SLLTNX68, SLLTNX70 and SLLTNX72. The other 20 Aquarius objects and the 10 Taurus objects compared that day were not. The designations of all 44 are based on observations reported under the MPC program code of W. Fraser. The archive lists the same person as principal investigator of the CFHT programmes that took the images, including the CLASSY survey. Two teams found them independently.

The last two columns give the dates of the two submissions, from the MPC service that reports the status of submitted observations. MPC submission records show that my first submissions preceded theirs by approximately 27 to 32 hours for the 17 objects in Taurus, and followed theirs by approximately 22 to 40 hours for the 27 objects in Aquarius. My observations are still awaiting processing at the MPC and have not yet been published. The MPC determines discovery credit.

| My label | MPC designation | Published observations | My positions | a (au) | Sent by me | Sent by others |
|---|---|---|---|---|---|---|
| SLLTNX45 | 2022 PJ47 | 5 nights, 2022-08-05 to 2022-08-26 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX46 | 2022 PV45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.79 | 30 Dec | 29 Dec |
| SLLTNX47 | 2022 PY45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.52 | 30 Dec | 29 Dec |
| SLLTNX48 | 2022 PC47 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 44.75 | 30 Dec | 29 Dec |
| SLLTNX49 | 2022 PA46 | 6 nights, 2022-08-05 to 2022-09-20 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX51 | 2022 PT46 | 6 nights, 2022-08-05 to 2022-09-20 | 6 nights, 2022 to 2023 | 43.94 | 30 Dec | 29 Dec |
| SLLTNX52 | 2022 PA47 | 6 nights, 2022-08-05 to 2022-09-20 | 6 nights, 2022 to 2023 | 42.77 | 30 Dec | 29 Dec |
| SLLTNX53 | 2022 QD302 | 4 nights, 2022-08-22 to 2022-09-20 | 4 nights, 31 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX54 | 2022 PK45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.72 | 30 Dec | 29 Dec |
| SLLTNX55 | 2022 PS46 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 39.38 | 30 Dec | 29 Dec |
| SLLTNX56 | 2022 PL47 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 45.44 | 30 Dec | 29 Dec |
| SLLTNX57 | 2022 PK46 | 5 nights, 2022-08-05 to 2022-08-26 | 8 nights, 2022 to 2023 | 42.93 | 30 Dec | 29 Dec |
| SLLTNX58 | 2022 PL46 | 4 nights, 2022-08-05 to 2022-09-20 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX59 | 2022 PP46 | 6 nights, 2022-08-05 to 2022-09-20 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX60 | 2022 PE47 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.30 | 30 Dec | 29 Dec |
| SLLTNX61 | 2022 QO301 | 5 nights, 2022-08-22 to 2022-09-20 | 4 nights, 31 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX62 | 2022 PN46 | 5 nights, 2022-08-05 to 2022-08-26 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX63 | 2022 PM46 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 42.96 | 30 Dec | 29 Dec |
| SLLTNX64 | 2022 PN47 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 43.35 | 30 Dec | 29 Dec |
| SLLTNX65 | 2022 PZ45 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 45.57 | 30 Dec | 29 Dec |
| SLLTNX66 | 2022 PV46 | 6 nights, 2022-08-05 to 2022-09-20 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX67 | 2022 PD47 | 6 nights, 2022-08-05 to 2022-09-20 | 5 nights, 46 days in 2022 | not determined | 30 Dec | 29 Dec |
| SLLTNX68 | 2022 PO45 | 5 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 43.86 | 30 Dec | 29 Dec |
| SLLTNX69 | 2022 PH46 | 5 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 39.30 | 30 Dec | 29 Dec |
| SLLTNX70 | 2022 PU45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.84 | 30 Dec | 29 Dec |
| SLLTNX72 | 2022 PT45 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 45.04 | 30 Dec | 29 Dec |
| SLLTNX75 | 2022 QF305 | 13 nights, 2022-08-28 to 2022-11-26 | 6 nights, 2022 to 2024 | 43.81 | 30 Dec | 31 Dec |
| SLLTNX77 | 2022 QK305 | 13 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX79 | 2022 QM304 | 13 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX81 | 2022 QO303 | 8 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX83 | 2022 QE305 | 9 nights, 2022-08-28 to 2022-11-26 | 6 nights, 2022 to 2024 | 44.09 | 30 Dec | 31 Dec |
| SLLTNX84 | 2022 QY304 | 11 nights, 2022-08-28 to 2022-11-26 | 6 nights, 2022 to 2024 | 47.15 | 30 Dec | 31 Dec |
| SLLTNX85 | 2022 QP304 | 11 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX86 | 2022 QD303 | 13 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX87 | 2022 QJ303 | 13 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX88 | 2022 QT304 | 12 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNX90 | 2022 PM47 | 5 nights, 2022-08-05 to 2022-09-20 | 6 nights, 2022 to 2023 | 44.20 | 30 Dec | 29 Dec |
| SLLTNG9 | 2022 TK59 | 8 nights, 2022-10-05 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG11 | 2022 QW303 | 13 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG12 | 2022 QR305 | 12 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG13 | 2022 QF303 | 10 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG15 | 2022 QS305 | 8 nights, 2022-08-29 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG16 | 2022 QJ304 | 11 nights, 2022-08-28 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |
| SLLTNG17 | 2022 QZ303 | 9 nights, 2022-08-29 to 2022-11-26 | 4 nights, 25 days in 2022 | not determined | 30 Dec | 31 Dec |

**Rediscovered objects.** Twelve more objects found by this search have an MPC designation from other observations. The search did not use that information, so they are a blind check: the method finds real objects, at the right place. My positions typically agree with the published ones within 0.2 arcsec (0.6 in the worst case).

For 30 of the 56 objects in the two tables the published observations cover only one season, and my positions link them to other years. This gives an orbit to objects that would otherwise be hard to find again. SLLTNN2 (2014 HF209), for example, had two published nights, and is now followed from 2014 to 2022. SLLTNN27 links two designations, 2014 HJ209 and 2014 HZ210, that appear to be the same object.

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
| SLLTNG33 | 2025 NS88 | 13 nights, 2025-07-01 to 2025-08-11 | 3 nights in 2018, 3 in 2019 | 39.41 |

The credit for these objects is decided by the MPC, and I do not count them among the 208. The published observations are those in the MPC database on 30 December 2026, and on 2 January 2027 for the 38 objects recognised that day. Those 38 are in the same CFHT images of 2022 that I used, and were also reported by others, apparently the team that took the images. SLLTNX89 is an independent discovery of the same kind: it is in those observations, without a designation, and is not counted either. These objects were not in the copy of the MPC orbit catalogue that I use. I found them with the MPC service that compares positions with all the published observations, which is now part of my checks before every update. SLLTNG33 was missed by that service, because the published observations are of 2025 and mine of 2018: I recognised it on 2 January 2027 by fitting one orbit to both.

Five other objects were published first by [Huang et al.](https://huggingface.co/datasets/huangzs/decam-tno-candidates): SLLTNP9 (C001), SLLTNN29 (C002, also 2014 HX208), SLLTNS18 (C684), SLLTNY32 (C762) and SLLTNP2 (C814). They are not counted either.

### All the candidates

Every candidate has its own card with small images, up to three nights each, in the [evidence gallery](https://github.com/dexes-org/skydex/blob/main/findings/code/decam-archive-32-tnos-landi/evidence.md). SLLTNG40, SLLTNG46 and SLLTNZ5 are weak: only one night is clear in those images. SLLTNG40 and SLLTNZ5 need a new measurement.

**The 55 with an orbit.** The closest distance is the perihelion of the orbit. Elements are barycentric. The errors come from the fit alone: for SLLTNU14, for example, the semi-major axis could be anywhere from 43 to 53 au. The first orbit of SLLTNZ4 was published by Frank Liao on 30 December 2026, from CFHT images of 2019; mine adds another telescope in 2019 and the year 2021.

| Object | Magnitude | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) | Nights | Seen |
|---|---|---|---|---|---|---|---|
| SLLTNE3 | 24.0 | 45.951 ± 0.005 | 0.081 | 11.7 | 42.2 | 9 | 2015 to 2018 |
| SLLTNG7 | 25.9 | 45.30 ± 0.12 | 0.103 | 2.2 | 40.6 | 6 | 2022 to 2024 |
| SLLTNG8 | 25.8 | 51.4 ± 0.4 | 0.275 | 5.1 | 37.3 | 6 | 2022 to 2024 |
| SLLTNG37 | 24.1 | 46.8 ± 1.5 | 0.180 | 6.9 | 38.4 | 7 | 2018 to 2019 |
| SLLTNZ4 | 24.2 | 43.90 ± 0.09 | 0.078 | 1.0 | 40.5 | 8 | 2018 to 2021 |
| SLLTNG63 | 24.7 | 44.848 ± 0.008 | 0.178 | 10.9 | 36.9 | 12 | 2013 to 2015 |
| SLLTNG73 | 23.6 | 41.604 ± 0.002 | 0.092 | 13.5 | 37.8 | 16 | 2015 to 2023 |
| SLLTNG75 | 24.2 | 41.238 ± 0.007 | 0.063 | 11.4 | 38.7 | 16 | 2013 to 2023 |
| SLLTNV6 | 24.2 | 42.138 ± 0.003 | 0.232 | 5.1 | 32.3 | 9 | 2018 to 2021 |
| SLLTNN13 | 23.8 | 44.73 ± 0.08 | 0.085 | 0.8 | 40.9 | 6 | 2014 to 2015 |
| SLLTNN16 | 23.7 | 44.740 ± 0.008 | 0.060 | 1.4 | 42.1 | 9 | 2014 to 2022 |
| SLLTNN26 | 24.0 | 45.081 ± 0.002 | 0.118 | 7.2 | 39.8 | 25 | 2013 to 2016 |
| SLLTNQ31 | 23.8 | 46.312 ± 0.006 | 0.162 | 24.0 | 38.8 | 6 | 2014 to 2016 |
| SLLTNR16 | 23.8 | 34.873 ± 0.003 | 0.068 | 2.4 | 32.5 | 8 | 2014 to 2016 |
| SLLTNR59 | 23.8 | 45.949 ± 0.008 | 0.108 | 1.7 | 41.0 | 6 | 2014 to 2016 |
| SLLTNR70 | 24.1 | 41.356 ± 0.003 | 0.129 | 17.9 | 36.0 | 7 | 2014 to 2016 |
| SLLTNS12 | 22.9 | 43.77 ± 0.08 | 0.066 | 2.5 | 40.9 | 9 | 2014 to 2015 |
| SLLTNT8 | 24.1 | 47.474 ± 0.009 | 0.057 | 20.2 | 44.7 | 7 | 2014 to 2016 |
| SLLTNU1 | 22.8 | 53 ± 6 | 0.390 | 1.7 | 32.2 | 5 | 2014 to 2016 |
| SLLTNU8 | 22.2 | 43.296 ± 0.001 | 0.144 | 24.9 | 37.1 | 9 | 2011 to 2016 |
| SLLTNU14 | 23.6 | 43.3 ± 2.9 | 0.077 | 4.4 | 40.0 | 5 | January and November 2015 |
| SLLTNV4 | 24.7 | 45.959 ± 0.010 | 0.112 | 1.9 | 40.8 | 9 | 2018 to 2021 |
| SLLTNV5 | 24.3 | 42.705 ± 0.003 | 0.038 | 4.7 | 41.1 | 7 | 2018 to 2021 |
| SLLTNV8 | 24.4 | 36.479 ± 0.003 | 0.137 | 12.4 | 31.5 | 10 | 2018 to 2021 |
| SLLTNX6 | 25.0 | 43.9 ± 0.3 | 0.044 | 3.6 | 42.0 | 6 | 2021 to 2022 |
| SLLTNX19 | 25.1 | 43.4 ± 0.7 | 0.110 | 1.7 | 38.6 | 7 | 2018 to 2019 |
| SLLTNX20 | 23.9 | 43.95 ± 0.05 | 0.041 | 2.7 | 42.1 | 9 | 2018 to 2021 |
| SLLTNX25 | 24.1 | 62.23 ± 0.12 | 0.475 | 2.1 | 32.7 | 9 | 2018 to 2021 |
| SLLTNX26 | 24.5 | 39.379 ± 0.003 | 0.288 | 4.8 | 28.0 | 9 | 2018 to 2022 |
| SLLTNX27 | 24.0 | 39.43 ± 0.19 | 0.035 | 5.4 | 38.1 | 6 | 2018 to 2019 |
| SLLTNX28 | 25.1 | 44.0 ± 0.4 | 0.074 | 1.8 | 40.8 | 7 | 2018 to 2019 |
| SLLTNX30 | 24.2 | 43.95 ± 0.07 | 0.065 | 2.1 | 41.1 | 6 | 2019 to 2021 |
| SLLTNX32 | 25.3 | 44.17 ± 0.05 | 0.091 | 1.7 | 40.1 | 4 | 2021 to 2022 |
| SLLTNX33 | 25.6 | 39.28 ± 0.14 | 0.183 | 5.3 | 32.1 | 4 | 2021 to 2022 |
| SLLTNX34 | 25.7 | 42.31 ± 0.19 | 0.169 | 2.8 | 35.2 | 4 | 2021 to 2022 |
| SLLTNX35 | 25.5 | 39.52 ± 0.13 | 0.210 | 11.6 | 31.2 | 4 | 2021 to 2022 |
| SLLTNX36 | 24.4 | 42.77 ± 0.14 | 0.046 | 1.6 | 40.8 | 4 | 2021 to 2022 |
| SLLTNX37 | 26.0 | 44.92 ± 0.25 | 0.117 | 2.1 | 39.7 | 4 | 2021 to 2022 |
| SLLTNX38 | 24.7 | 39.305 ± 0.015 | 0.203 | 1.3 | 31.3 | 4 | 2021 to 2022 |
| SLLTNX39 | 24.9 | 39.37 ± 0.15 | 0.185 | 1.4 | 32.1 | 4 | 2021 to 2022 |
| SLLTNX40 | 24.5 | 44.02 ± 0.07 | 0.084 | 3.4 | 40.3 | 4 | 2021 to 2022 |
| SLLTNX41 | 25.5 | 43.50 ± 0.07 | 0.032 | 2.3 | 42.1 | 4 | 2021 to 2022 |
| [SLLTNX42](https://skydex.org/slltnx42) | 24.4 | 110.18 ± 0.30 | 0.712 | 21.9 | 31.7 | 5 | 2021 to 2022 |
| SLLTNX43 | 25.9 | 45.09 ± 0.08 | 0.070 | 6.8 | 41.9 | 4 | 2021 to 2022 |
| SLLTNX44 | 25.9 | 43.71 ± 0.13 | 0.067 | 0.8 | 40.8 | 4 | 2021 to 2022 |
| SLLTNX50 | 25.7 | 44.037 ± 0.004 | 0.059 | 1.8 | 41.4 | 8 | 2022 to 2023 |
| [SLLTNX73](https://skydex.org/slltnx73) | 25.0 | 89.0 ± 0.7 | 0.644 | 13.1 | 31.7 | 4 | 2022 to 2023 |
| SLLTNX76 | 24.7 | 44.81 ± 0.04 | 0.058 | 2.5 | 42.2 | 6 | 2022 to 2024 |
| SLLTNX91 | 25.5 | 44.142 ± 0.006 | 0.049 | 1.8 | 42.0 | 8 | 2022 to 2023 |
| SLLTNZ2 | 24.7 | 44.16 ± 0.20 | 0.057 | 5.0 | 41.7 | 9 | 2018 to 2021 |
| [SLLTNZ3](https://skydex.org/slltnz3) | 24.9 | 213 ± 4 | 0.804 | 13.5 | 41.7 | 8 | 2018 to 2021 |
| SLLTNZ9 | 24.6 | 42.96 ± 0.03 | 0.049 | 2.7 | 40.9 | 8 | 2019 to 2021 |
| SLLTNG6 | 24.9 | 39.54 ± 0.06 | 0.216 | 17.9 | 31.0 | 13 | 2022 to 2024 |
| SLLTNX78 | 25.3 | 45.64 ± 0.14 | 0.040 | 1.6 | 43.8 | 10 | 2022 to 2024 |
| SLLTNX82 | 25.2 | 45.55 ± 0.22 | 0.080 | 2.7 | 41.9 | 10 | 2022 to 2024 |

**The 153 seen in one season only.** They have no orbit yet.

| Object | Magnitude | Nights | First seen | Days followed |
|---|---|---|---|---|
| SLLTNB1 | 24.0 | 3 | 2014-04-23 | 2 |
| SLLTNC0 | 23.9 | 3 | 2015-04-18 | 3 |
| SLLTNG1 | 24.6 | 4 | 2025-11-13 | 13 |
| SLLTNG2 | 24.9 | 3 | 2025-11-23 | 3 |
| SLLTNG3 | 25.0 | 3 | 2025-11-23 | 3 |
| SLLTNG4 | 24.4 | 4 | 2025-11-13 | 13 |
| SLLTNG5 | 24.7 | 4 | 2025-11-13 | 13 |
| SLLTNG10 | 25.6 | 4 | 2022-10-31 | 25 |
| SLLTNG14 | 26.3 | 4 | 2022-10-31 | 25 |
| SLLTNG18 | 24.5 | 4 | 2025-11-13 | 13 |
| SLLTNG19 | 25.6 | 4 | 2025-11-13 | 13 |
| SLLTNG20 | 24.0 | 3 | 2025-11-23 | 3 |
| SLLTNG21 | 25.6 | 3 | 2025-11-23 | 3 |
| SLLTNG22 | 25.2 | 3 | 2025-11-23 | 3 |
| SLLTNG23 | 24.7 | 4 | 2025-11-13 | 13 |
| SLLTNG24 | 25.6 | 4 | 2025-11-13 | 13 |
| SLLTNG25 | 25.4 | 3 | 2025-11-23 | 3 |
| SLLTNG26 | 25.7 | 3 | 2025-11-23 | 3 |
| SLLTNG27 | 24.6 | 4 | 2025-11-13 | 13 |
| SLLTNG28 | 25.6 | 3 | 2025-11-23 | 3 |
| SLLTNG29 | 24.7 | 3 | 2025-11-23 | 3 |
| SLLTNG30 | 24.8 | 3 | 2018-06-16 | 2 |
| SLLTNG31 | 23.6 | 3 | 2018-06-16 | 2 |
| SLLTNG32 | 24.6 | 3 | 2018-06-16 | 2 |
| SLLTNG34 | 24.8 | 3 | 2018-06-16 | 2 |
| SLLTNG35 | 24.2 | 3 | 2018-06-16 | 2 |
| SLLTNG36 | 25.2 | 3 | 2018-06-16 | 2 |
| SLLTNG38 | 24.7 | 3 | 2018-06-16 | 2 |
| SLLTNG39 | 24.5 | 3 | 2018-06-16 | 2 |
| SLLTNG40 | 24.3 | 3 | 2018-06-16 | 2 |
| SLLTNG41 | 24.7 | 4 | 2019-07-03 | 3 |
| SLLTNG42 | 25.1 | 3 | 2019-07-03 | 2 |
| SLLTNG43 | 24.4 | 4 | 2021-08-09 | 3 |
| SLLTNG45 | 24.9 | 6 | 2021-06-15 | 59 |
| SLLTNG46 | 24.5 | 4 | 2021-06-15 | 58 |
| SLLTNG47 | 25.4 | 3 | 2021-08-09 | 3 |
| SLLTNG48 | 24.0 | 3 | 2021-08-09 | 3 |
| SLLTNG49 | 25.2 | 3 | 2021-08-09 | 3 |
| SLLTNG51 | 25.2 | 3 | 2021-08-09 | 3 |
| SLLTNG52 | 24.8 | 3 | 2021-08-09 | 3 |
| SLLTNG53 | 22.5 | 3 | 2018-06-16 | 2 |
| SLLTNG54 | 24.9 | 3 | 2014-03-08 | 2 |
| SLLTNG55 | 25.5 | 3 | 2014-03-08 | 2 |
| SLLTNG56 | 25.1 | 3 | 2014-03-08 | 2 |
| SLLTNG57 | 25.1 | 3 | 2014-03-08 | 2 |
| SLLTNG58 | 25.4 | 3 | 2014-03-08 | 2 |
| SLLTNG59 | 25.0 | 3 | 2014-03-08 | 2 |
| SLLTNG60 | 24.6 | 3 | 2014-03-08 | 2 |
| SLLTNG61 | 24.6 | 3 | 2014-03-08 | 2 |
| SLLTNG62 | 25.0 | 3 | 2014-03-08 | 2 |
| SLLTNG64 | 24.6 | 3 | 2014-03-08 | 2 |
| SLLTNG65 | 25.1 | 3 | 2014-03-08 | 2 |
| SLLTNG66 | 24.8 | 3 | 2014-03-08 | 2 |
| SLLTNG67 | 24.0 | 3 | 2019-07-03 | 3 |
| SLLTNG68 | 24.2 | 3 | 2019-07-03 | 3 |
| SLLTNG69 | 24.4 | 3 | 2019-07-03 | 3 |
| SLLTNG70 | 23.8 | 3 | 2019-07-03 | 3 |
| SLLTNG72 | 24.3 | 3 | 2019-07-03 | 2 |
| SLLTNG74 | 24.3 | 9 | 2023-02-24 | 64 |
| SLLTNG76 | 24.7 | 6 | 2015-02-17 | 33 |
| SLLTNG77 | 23.7 | 4 | 2015-02-17 | 5 |
| SLLTNG78 | 24.5 | 4 | 2015-02-17 | 5 |
| SLLTNG79 | 24.5 | 3 | 2015-02-17 | 2 |
| SLLTNG80 | 24.8 | 3 | 2014-08-20 | 2 |
| SLLTNG81 | 25.3 | 3 | 2014-08-20 | 2 |
| SLLTNN7 | 24.1 | 4 | 2014-04-23 | 11 |
| SLLTNN14 | 24.0 | 5 | 2014-04-23 | 11 |
| SLLTNN15 | 24.0 | 5 | 2014-04-23 | 11 |
| SLLTNN22 | 24.2 | 5 | 2014-04-24 | 10 |
| SLLTNN31 | 23.7 | 5 | 2014-04-24 | 10 |
| SLLTNU2 | 24.2 | 3 | 2015-11-16 | 2 |
| SLLTNU3 | 24.0 | 3 | 2015-11-16 | 2 |
| SLLTNU4 | 24.4 | 3 | 2015-11-16 | 2 |
| SLLTNU5 | 24.3 | 3 | 2015-11-16 | 2 |
| SLLTNU6 | 24.1 | 3 | 2015-11-16 | 2 |
| SLLTNU9 | 23.9 | 3 | 2015-11-16 | 2 |
| SLLTNU10 | 24.0 | 3 | 2015-11-16 | 2 |
| SLLTNU11 | 24.0 | 3 | 2015-11-16 | 2 |
| SLLTNU12 | 24.3 | 3 | 2015-11-16 | 2 |
| SLLTNU15 | 23.3 | 3 | 2015-11-16 | 2 |
| SLLTNU16 | 23.4 | 3 | 2015-11-16 | 2 |
| SLLTNU17 | 23.6 | 3 | 2015-11-16 | 2 |
| SLLTNU18 | 23.9 | 3 | 2015-11-16 | 2 |
| SLLTNU19 | 23.7 | 4 | 2015-11-16 | 51 |
| SLLTNU20 | 24.2 | 3 | 2015-11-16 | 2 |
| SLLTNU21 | 24.1 | 3 | 2015-11-16 | 2 |
| SLLTNU22 | 24.2 | 3 | 2015-11-16 | 2 |
| SLLTNU23 | 23.9 | 3 | 2015-11-16 | 2 |
| SLLTNU26 | 23.2 | 3 | 2015-11-16 | 2 |
| SLLTNU27 | 24.4 | 3 | 2015-11-16 | 2 |
| SLLTNU28 | 23.8 | 3 | 2015-11-16 | 2 |
| SLLTNU29 | 23.8 | 3 | 2015-11-16 | 2 |
| SLLTNU30 | 23.8 | 3 | 2015-11-16 | 2 |
| SLLTNU31 | 22.6 | 4 | 2015-11-16 | 51 |
| SLLTNU32 | 23.4 | 3 | 2015-11-16 | 2 |
| SLLTNU33 | 24.1 | 3 | 2015-11-16 | 2 |
| SLLTNU34 | 24.9 | 3 | 2015-11-16 | 2 |
| SLLTNU35 | 24.4 | 3 | 2015-11-16 | 2 |
| SLLTNU36 | 23.6 | 3 | 2015-11-16 | 2 |
| SLLTNV1 | 24.6 | 3 | 2021-06-15 | 58 |
| SLLTNV2 | 25.0 | 3 | 2021-06-15 | 58 |
| SLLTNV3 | 24.9 | 3 | 2021-06-15 | 58 |
| SLLTNV7 | 24.0 | 3 | 2021-06-15 | 58 |
| SLLTNW0 | 24.2 | 6 | 2022-01-30 | 37 |
| SLLTNW1 | 24.6 | 6 | 2022-01-30 | 37 |
| SLLTNW2 | 24.4 | 5 | 2022-01-30 | 37 |
| SLLTNW3 | 24.8 | 6 | 2022-01-30 | 37 |
| SLLTNW4 | 24.6 | 6 | 2022-01-30 | 37 |
| SLLTNW5 | 24.4 | 6 | 2022-01-30 | 37 |
| SLLTNW6 | 24.5 | 5 | 2022-01-30 | 36 |
| SLLTNW7 | 24.8 | 5 | 2022-01-30 | 36 |
| SLLTNW8 | 24.2 | 5 | 2022-01-30 | 37 |
| SLLTNW9 | 24.2 | 6 | 2022-01-30 | 37 |
| SLLTNW10 | 24.3 | 5 | 2022-01-30 | 37 |
| SLLTNX1 | 23.9 | 4 | 2021-06-12 | 62 |
| SLLTNX2 | 24.2 | 4 | 2021-06-12 | 62 |
| SLLTNX3 | 24.4 | 4 | 2021-06-12 | 62 |
| SLLTNX4 | 24.8 | 4 | 2021-06-12 | 62 |
| SLLTNX5 | 24.6 | 4 | 2021-06-12 | 62 |
| SLLTNX7 | 24.7 | 4 | 2021-06-12 | 62 |
| SLLTNX8 | 25.4 | 4 | 2021-06-12 | 62 |
| SLLTNX9 | 25.3 | 4 | 2021-06-12 | 62 |
| SLLTNX10 | 24.9 | 4 | 2021-06-12 | 62 |
| SLLTNX11 | 25.6 | 4 | 2021-06-12 | 62 |
| SLLTNX12 | 25.3 | 4 | 2021-06-12 | 62 |
| SLLTNX13 | 25.5 | 4 | 2021-06-12 | 62 |
| SLLTNX15 | 24.4 | 4 | 2019-07-03 | 3 |
| SLLTNX16 | 24.7 | 3 | 2019-07-03 | 3 |
| SLLTNX17 | 24.4 | 4 | 2019-07-03 | 3 |
| SLLTNX18 | 24.1 | 4 | 2019-07-03 | 3 |
| SLLTNX21 | 25.1 | 4 | 2019-07-03 | 3 |
| SLLTNX22 | 24.9 | 3 | 2019-07-03 | 2 |
| SLLTNX23 | 25.0 | 4 | 2019-07-03 | 3 |
| SLLTNX24 | 24.7 | 3 | 2019-07-04 | 2 |
| SLLTNX29 | 24.5 | 3 | 2019-07-03 | 3 |
| SLLTNX31 | 24.0 | 3 | 2021-08-09 | 3 |
| SLLTNX71 | 25.7 | 4 | 2022-08-05 | 46 |
| SLLTNX74 | 25.1 | 3 | 2023-06-12 | 55 |
| SLLTNX80 | 24.6 | 4 | 2022-10-31 | 25 |
| SLLTNX92 | 24.9 | 4 | 2025-11-13 | 13 |
| SLLTNX93 | 25.1 | 4 | 2025-11-13 | 13 |
| SLLTNX94 | 24.7 | 4 | 2025-11-13 | 13 |
| SLLTNX95 | 24.7 | 3 | 2025-11-23 | 3 |
| SLLTNX96 | 23.9 | 4 | 2025-11-13 | 13 |
| SLLTNX97 | 24.3 | 4 | 2025-11-13 | 13 |
| SLLTNX98 | 25.3 | 3 | 2025-11-23 | 3 |
| SLLTNX99 | 24.6 | 4 | 2025-11-13 | 13 |
| SLLTNZ1 | 24.5 | 3 | 2018-06-16 | 2 |
| SLLTNZ5 | 24.7 | 3 | 2018-06-16 | 2 |
| SLLTNZ6 | 24.7 | 3 | 2018-06-16 | 2 |
| SLLTNZ7 | 24.0 | 3 | 2019-07-03 | 3 |
| SLLTNZ8 | 24.5 | 3 | 2019-07-03 | 3 |
| SLLTNZ10 | 24.8 | 3 | 2019-07-03 | 3 |

Magnitudes are medians in different filters. All positions, with their errors, are in positions.csv.

## Discussion

- **These are candidates.** The MPC has not accepted or designated any of the 208. I have not measured how many of them could be false, nor how many real objects the search misses.
- **The least certain** are the 153 seen in one season only. Among those with an orbit, the least certain are SLLTNX6, SLLTNX19, SLLTNX27, SLLTNX28, SLLTNX30, SLLTNX37, SLLTNX43, SLLTNX78, SLLTNX82, SLLTNG7, SLLTNG37 and SLLTNZ9. Any orbit based on two years needs a third one to confirm it.
- **Others may have seen some of them.** Several fields were photographed by teams looking for the same kind of object. The Aquarius and Taurus fields of CFHT, for example, belong to the CLASSY survey, and most of what I found there turned out to be already reported to the MPC from the same images. If a team reported an object before me, the credit is theirs, and I will say so here.
- **What I cannot check:** observations sent to the MPC but not yet published, and about 110 objects of Cerati without public positions.
- **What would help most:** new images at the predicted places. The orbits needed to compute them are in catalog.csv. Covariances, for all the orbits except the newest and the three updated on 31 December, are on [Zenodo](https://doi.org/10.5281/zenodo.25679172).

In the 3D view, red is SLLTNN26, amber marks four orbits near resonances with Neptune, and grey-blue the others. The view includes the rediscovered objects. Each dot shows where an object was when it was first photographed. The images show SLLTNN26 on 30 April 2014: the stars stay in place, and the object moves by 4.9 arcsec in 1.7 hours.

Search software, measurements and text were produced with the AI assistant Claude Code (Anthropic).

## Names and citation
Each object has an internal name, SLLTN plus a letter and a number, which is also the tracking name used in the reports to the Minor Planet Center. The full list is in catalog.csv and objects_group_B.csv, with the image cards in the [evidence gallery](https://github.com/dexes-org/skydex/blob/main/findings/code/decam-archive-32-tnos-landi/evidence.md).

To cite this entry: Landi, S. (2026), "Landi survey: candidate Kuiper belt objects found in archival telescope images", Skydex, https://skydex.org/decam-archive-32-tnos-landi

To cite the data: [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry, above all images at the predicted places of the objects that have an orbit.

## Corrections

- **2027-01-02, thirty-sixth update:** one new candidate, SLLTNG81, in the same images of August 2014 as SLLTNG80. It has no orbit and has not been sent to the MPC yet. SLLTNG80 has now been sent.
- **2027-01-02, thirty-fifth update:** one new candidate, SLLTNG80, seen on three nights of August 2014 in the field of Abell 2670. It has no orbit and has not been sent to the MPC yet. SLLTNX64 is now 2022 PN47 and moves to the independent discoveries, which are now 44. The candidates stay at 207, 55 of them with an orbit. The table of positions now gives the MPC submission of the four CFHT positions of SLLTNZ3.
- **2027-01-02, thirty-fourth update:** SLLTNZ3, the most distant orbit of this page, is confirmed in 80 CFHT exposures of July 2019 that I had not used before, at 37 times the noise and at the predicted place. Its orbit is better known. SLLTNG15 is now 2022 QS305, from the observations of another team sent a day after mine: it moves to the independent discoveries, which are now 43. The candidates are 207. The table of positions now gives the MPC submission of SLLTNG6, SLLTNX64, SLLTNX78 and SLLTNX82 in CFHT images.
- **2027-01-02, thirty-third update:** the 42 independent discoveries are now named in the summary, with the result of the comparison of 30 December. The previous text implied that all 42 had been designated after I found them. For six objects I cannot say this: they already had a designation on the afternoon of 30 December. No count has changed.
- **2027-01-02, thirty-second update:** the dates of the other submissions now come from MPC records. They were an estimate in the previous update, and the order is unchanged.
- **2027-01-02, thirty-first update:** the 42 objects from CFHT images that now have an MPC designation are presented as independent discoveries, in their own table, with the dates of the two submissions. The twenty-ninth update said that they had been reported by others before me. The MPC identifiers suggest this for 26 of them, and the opposite for 16. No count of candidates has changed.
- **2027-01-02, thirtieth update:** four candidates have an orbit. SLLTNG6, SLLTNX78 and SLLTNX82 were followed back to August 2022 and found again in November and December 2024; SLLTNX64 was found again in September 2023. SLLTNG6 is probably in the 3:2 resonance with Neptune. The new positions have not been sent to the MPC yet. SLLTNG12 is no longer counted as new: it is 2022 QR305, a designation that became visible at the MPC on 2 January.
- **2027-01-02, twenty-ninth update:** an important correction. Thirty-five objects that I had listed as new already have an MPC designation, from CFHT observations of 2022 reported by others, and SLLTNX89 is in the same set of observations. They are no longer counted: the candidates go from 245 to 209, and those with an orbit from 67 to 52. Most CFHT objects of 2022 are affected. I found this by repeating the comparison with the MPC observations for every object on the page.
- **2027-01-02, twenty-eighth update:** SLLTNZ4 and SLLTNG50 are the same object, now listed as SLLTNZ4 with an orbit from 2018, 2019 and 2021, so the candidates go from 246 to 245. Its first orbit was published by Frank Liao on 30 December. New positions of SLLTNG76 and SLLTNG77 were sent to the MPC and received.
- **2027-01-02, twenty-seventh update:** four new candidates, SLLTNG76 to SLLTNG79, in DECam images of February and March 2015. None has an orbit, and their positions have not been sent to the MPC yet.
- **2027-01-02, twenty-sixth update:** two corrections, and the candidates go from 244 to 242. SLLTNG33 is not new: it is 2025 NS88, observed by others in 2025. SLLTNG71 is not a separate object: it is SLLTNV6, which I had listed twice. The notes explain how I found both mistakes. I also corrected the number of objects given in the labels of the two tables.
- **2027-01-01, twenty-fifth update:** a new candidate, SLLTNG75, found in DECam images of February and March 2015 and followed from 2013 to 2023. Its positions, the nine of SLLTNV6 and six of SLLTNG73 were sent to the MPC and received.
- **2027-01-01, twenty-fourth update:** SLLTNV6 has an orbit. I found it again in public DECam images of June 2018, and then in July 2019 at the place predicted from 2018 and 2021.
- **2027-01-01, twenty-third update:** SLLTNG73 has an orbit. I found it again in public DECam images of 2015, 2019, 2021 and 2022: with the VST images of 2023 the orbit covers five oppositions. The station code of the VST positions is corrected from 309 to X11. SLLTNG74 was searched in the same way and not found.
- **2027-01-01, twenty-second update:** two new candidates, SLLTNG73 and SLLTNG74, in ESO VST images of February to April 2023, each followed for 64 days. Their distances are known, at 44.6 and 43.1 au, but their orbits are still open. SLLTNG63 is found again in images of February 2013: with a third year its orbit is about 25 times more precise. The positions of SLLTNG73 and SLLTNG74 were sent to the MPC and received.
- **2027-01-01, twenty-first update:** SLLTNG63 has an orbit. I found it again in images of February and March 2015 by adding several nights together: it is too faint to see on one. The orbit rests on two years only and needs a third. The positions of SLLTNG67 to SLLTNG72 were sent to the MPC and received.
- **2027-01-01, twentieth update:** six new candidates, SLLTNG67 to SLLTNG72, in the DECam images of July 2019, missed or held back by my first search because the nights are short. Each is measured on three nights and none has an orbit. SLLTNG72 is the least certain, and some of them could match very uncertain orbits of Huang et al. The positions of SLLTNG53 to SLLTNG66 were sent to the MPC on 31 December and 1 January and received. SLLTNX27 was found independently by Frank Liao (DSO0252).
- **2027-01-01, nineteenth update:** after an independent review, SLLTNG58 and SLLTNG59 are marked as weak in the notes. SLLTNG59 could be a Centaur instead of a TNO. The notes on the checks, positions and distances of SLLTNG54 to SLLTNG66 are more cautious. No position has changed.
- **2027-01-01, eighteenth update:** 13 new candidates, SLLTNG54 to SLLTNG66, in two DECam fields of March 2014, each measured on three nights. None has an orbit yet. The same search found 11 objects already known or reported by others, seven of them by Cerati: they are listed in the notes and not counted.
- **2027-01-01, seventeenth update:** the evidence gallery now has one card per candidate, grouped by observing campaign, in place of the ten sheets. A faint second night, 17 June 2018, is added for SLLTNZ5, which stays marked as weak. No position or orbit has changed.
- **2026-12-31, sixteenth update:** images of all the candidates added in an evidence gallery. SLLTNG40 and SLLTNZ5 are marked as weak. No position or orbit has changed.
- **2026-12-31, fifteenth update:** one new candidate, SLLTNG53, in DECam images of June 2018, seen on three nights, also in the single images. The three positions of June 2021 were sent to the MPC on 31 December and received.
- **2026-12-31, fourteenth update:** SLLTNG44 is the same object as SLLTNZ9, seen in July 2019. It keeps the name SLLTNZ9 and now has an orbit. SLLTNG45 and SLLTNG46 are found in June 2021 too. The positions of the thirteenth update were sent to the MPC on 31 December and received.
- **2026-12-31, thirteenth update:** ten new candidates, SLLTNG43 to SLLTNG52, in DECam images of August 2021, found by adding five nights together. SLLTNX25 is found in the same images, at a place allowed by its published orbit: it now has three years of positions and a much better orbit. The positions of the eleventh and twelfth updates were sent to the MPC on 31 December and received.
- **2026-12-31, twelfth update:** two new candidates, SLLTNG41 and SLLTNG42, seen by two telescopes, CFHT and DECam, in July 2019. SLLTNG37, found in June 2018, is found again in the same images and has a first orbit.
- **2026-12-31, eleventh update:** 11 new candidates, SLLTNG30 to SLLTNG40, in DECam images of June 2018, found by adding three nights together. In the same images I found SLLTNX19, SLLTNX25, SLLTNX27 and SLLTNX28, until now seen only in July 2019: they now have a first orbit over two years. The positions of the tenth update were sent to the MPC on 31 December (Italian time) and received.
- **2026-12-31, tenth update:** 12 new candidates, SLLTNG18 to SLLTNG29, in the two DECam fields of November 2025, found by adding three nights together. Fourteen objects of these fields, five of them new, were then found on a fourth night, 12 November 2025, not used in the search. SLLTNV8, SLLTNX20 and SLLTNX26 were found in images of June 2018, one season earlier, and their orbits are updated. In the notes, the sentence on how many artificial objects the search in Taurus recovers was too pessimistic and is replaced by measured values.
- **2026-12-30, ninth update:** 12 new candidates, SLLTNG6 to SLLTNG17, in the CFHT field in Taurus, each measured on four nights between 31 October and 25 November 2022. They came out when pairs of nights were added together. Orbits for six objects of the same field, found again on 29 November and 1 December 2024: SLLTNX75, SLLTNX76, SLLTNX83, SLLTNX84, SLLTNG7 and SLLTNG8. MPC submission IDs added for SLLTNX90 to SLLTNX99 and SLLTNG1 to SLLTNG17, and for the 2024 positions.
- **2026-12-30, eighth update:** 15 new candidates. SLLTNX90 and SLLTNX91 have orbits: they are in the CFHT field in Aquarius, came out when three nights were added together, and were then found on other nights of 2022 and in 2023. SLLTNX92 to SLLTNX99 and SLLTNG1 to SLLTNG5 were seen on three nights of November 2025. SLLTNN26 was seen on 25 nights, not 24. The test that leaves out one year at a time was repeated with several starting points, because some fits had stopped too early: most distances changed little, some grew, and the rows of two objects without a stable result are gone. The complete data set is on Zenodo, version 2.0.
- **2026-12-30, seventh update:** page rewritten to be shorter. The details of each field and object, and the full list of changes, are now in object_notes.md. No object, position or orbit changed.
- **2026-12-30, sixth update:** 17 objects that have an MPC designation now have their own table, as rediscoveries with longer arcs. Earlier versions counted them among the new candidates. The total is now 160 candidates, 48 of them with orbits. IDs added for SLLTNX89, and replaced for 281 positions that I sent again to the MPC on 30 December: the first files had been returned for a format problem or an expired station code. CFHT positions after 3 October 2022 now carry the station code T14. No coordinates changed.
- **Earlier updates (25 to 30 December 2026):** listed in object_notes.md. Two of them matter for anyone using older copies: SLLTNX14 is now SLLTNV8, and five objects published first by Huang et al. are no longer counted.
