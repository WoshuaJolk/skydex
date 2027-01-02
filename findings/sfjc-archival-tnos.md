---
id: "sfjc-archival-tnos"
name: "SDO Hunter Phoenix (lead: SFJC0010)"
batch_count: 42
short_description: "42 faint worlds beyond Neptune found by one amateur in public telescope archives"
claim: "42 trans-Neptunian object candidates found in archival DECam images (plus CFHT MegaCam and VST where available), each measured on 3-6 nights over 4.2-86 days, at 32-54 AU, none identified with a known or posted object (an identification needs a chance coincidence below 1%); 41 of 42 submitted to the MPC."
claim_type: "new discovery"
status: "candidate"
kind: "trans-neptunian-object-candidates"
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Astrometry"
  - "Orbit determination"
moving: true
discoverer: "J. Cody (@sfjc)"
discovered_date: "2026-12-18"
viewer: "solar-orbit"
coords:
  ra_deg: 26.173887
  dec_deg: 0.28879
  epoch_mjd: 59500.13418
identifiers:
  - "SFJC0001 (MPC trkSub S17748E)"
  - "SFJC0006 (MPC trkSub S02328A)"
  - "SFJC0007 (MPC trkSub S02343A)"
  - "SFJC0009 (MPC trkSub S02310A)"
  - "SFJC0010 (MPC trkSub S02322A)"
  - "SFJC0013 (MPC trkSub S02334A)"
  - "SFJC0014 (MPC trkSub S02349A)"
  - "SFJC0017 (MPC trkSub S02436D)"
  - "SFJC0019 (MPC trkSub S02304B)"
  - "SFJC0020 (MPC trkSub S02320A)"
  - "SFJC0021 (MPC trkSub S02349B)"
  - "SFJC0023 (MPC trkSub S01533A)"
  - "SFJC0024 (MPC trkSub S15018B)"
  - "SFJC0029 (MPC trkSub S15020C)"
  - "SFJC0030 (MPC trkSub S03735E)"
  - "SFJC0031 (MPC trkSub S00713C)"
  - "SFJC0032 (MPC trkSub S00730I)"
  - "SFJC0033 (MPC trkSub S12553C)"
  - "SFJC0034 (MPC trkSub S31616B)"
  - "SFJC0035"
  - "SFJC0036 (MPC trkSub S13322B)"
  - "SFJC0037 (MPC trkSub S13335A)"
  - "SFJC0038 (MPC trkSub S20421B)"
  - "SFJC0039 (MPC trkSub S20166A)"
  - "SFJC0040 (MPC trkSub S06458B)"
  - "SFJC0041 (MPC trkSub S21450I)"
  - "SFJC0042 (MPC trkSub S30119C)"
  - "SFJC0043 (MPC trkSub S30127I)"
  - "SFJC0044 (MPC trkSub S21910A)"
  - "SFJC0045 (MPC trkSub S19879A)"
  - "SFJC0046 (MPC trkSub S03816B)"
  - "SFJC0047 (MPC trkSub S31115B)"
  - "SFJC0048 (MPC trkSub S18136L)"
  - "SFJC0049 (MPC trkSub S18126M)"
  - "SFJC0050 (MPC trkSub S04010A)"
  - "SFJC0051 (MPC trkSub S13837D)"
  - "SFJC0052 (MPC trkSub SPD52A)"
  - "SFJC0053 (MPC trkSub SSP2B)"
  - "SFJC0054 (MPC trkSub SSP3D)"
  - "SFJC0055 (MPC trkSub SSP3E)"
  - "SFJC0056 (MPC trkSub S21020J)"
  - "SFJC0057 (MPC trkSub S21028O)"
summary_rows:
  - label: "objects"
    value: "42 TNO candidates"
    dim: "3-6 nights over 4.2-86 days each, 2003-2025"
  - label: "distances"
    value: "32-54 AU from the Sun"
    dim: "H_r 6.8-9.8, about 40-260 km"
  - label: "lead object"
    value: "SFJC0010: 54.4 AU, i 15.1 deg"
    dim: "4 nights over 58 days, 2021"
  - label: "MPC"
    value: "41 of 42 submitted (Dec 2026-Jan 2027)"
    dim: "41 waiting for the MPC to verify our archival station code; the rest not yet"
viewer_data:
  export_pill: "42 TNO candidates · archival DECam · SDO Hunter Phoenix"
  orbits_file: "findings/code/sfjc-archival-tnos/catalog.csv"
  el:
    a: 50.11724
    e: 0.292049
    i: 15.19973
    node: 63.08482
    peri: 83.09708
    M0: 268.67134
    n: 0.0027779434
    epoch: 2459516.408991
  obs_jd:
    - 2459500.63418
    - 2459500.694165
    - 2459502.639252
    - 2459502.73222
    - 2459503.654008
    - 2459503.699262
    - 2459558.574596
    - 2459558.644248
reproduce:
  command: null
  files:
    - path: "findings/code/sfjc-archival-tnos/catalog.csv"
      label: "One row per object: nights, typical orbit and 10-90% ranges, H_r, MPC state, dating"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0001.psv"
      label: "SFJC0001: ADES 2022 positions as submitted to the MPC (2026-12-18T10:11:02.421_0000CQaS)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0006.psv"
      label: "SFJC0006: ADES 2022 positions as submitted to the MPC (2026-12-18T10:10:50.931_0000CQaP)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0007.psv"
      label: "SFJC0007: ADES 2022 positions as submitted to the MPC (2026-12-13T18:15:01.484_0000CP35)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0009.psv"
      label: "SFJC0009: ADES 2022 positions as submitted to the MPC (2026-12-13T18:14:52.653_0000CP33)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0010.psv"
      label: "SFJC0010: ADES 2022 positions as submitted to the MPC (2026-12-13T18:15:18.055_0000CP39)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0013.psv"
      label: "SFJC0013: ADES 2022 positions as submitted to the MPC (2026-12-13T18:15:22.641_0000CP3A)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0014.psv"
      label: "SFJC0014: ADES 2022 positions as submitted to the MPC (2026-12-13T18:15:05.876_0000CP36)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0017.psv"
      label: "SFJC0017: ADES 2022 positions as submitted to the MPC (2026-12-18T10:10:58.613_0000CQaR)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0019.psv"
      label: "SFJC0019: ADES 2022 positions as submitted to the MPC (2026-12-13T18:14:48.243_0000CP32)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0020.psv"
      label: "SFJC0020: ADES 2022 positions as submitted to the MPC (2026-12-18T10:10:46.293_0000CQaO)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0021.psv"
      label: "SFJC0021: ADES 2022 positions as submitted to the MPC (2026-12-16T15:06:55.966_0000CQ6l)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0023.psv"
      label: "SFJC0023: ADES 2022 positions as submitted to the MPC (2026-12-16T06:53:39.161_0000CQ1m)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0024.psv"
      label: "SFJC0024: ADES 2022 positions as submitted to the MPC (2026-12-26T09:23:52.383_0000CSDE)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0029.psv"
      label: "SFJC0029: ADES 2022 positions as submitted to the MPC (2026-12-21T09:06:33.376_0000CRMG)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0030.psv"
      label: "SFJC0030: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:25.163_0000CTVE)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0031.psv"
      label: "SFJC0031: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:18.278_0000CTVC)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0032.psv"
      label: "SFJC0032: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:21.739_0000CTVD)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0033.psv"
      label: "SFJC0033: ADES 2022 positions as submitted to the MPC (2026-12-22T08:55:18.315_0000CRUY)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0034.psv"
      label: "SFJC0034: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:39.673_0000CTVI)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0035.psv"
      label: "SFJC0035: ADES 2022 positions (not yet submitted)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0036.psv"
      label: "SFJC0036: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:28.551_0000CTVF)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0037.psv"
      label: "SFJC0037: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:32.763_0000CTVG)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0038.psv"
      label: "SFJC0038: ADES 2022 positions as submitted to the MPC (2026-12-16T10:05:16.162_0000CQ3s)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0039.psv"
      label: "SFJC0039: ADES 2022 positions as submitted to the MPC (2026-12-31T09:57:36.215_0000CTVH)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0040.psv"
      label: "SFJC0040: ADES 2022 positions as submitted to the MPC (2026-12-31T09:59:14.815_0000CTVK)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0041.psv"
      label: "SFJC0041: ADES 2022 positions as submitted to the MPC (2026-12-31T14:55:49.018_0000CTi3)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0042.psv"
      label: "SFJC0042: ADES 2022 positions as submitted to the MPC (2026-12-31T15:10:24.208_0000CTiG)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0043.psv"
      label: "SFJC0043: ADES 2022 positions as submitted to the MPC (2026-12-31T12:33:07.603_0000CTYP)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0044.psv"
      label: "SFJC0044: ADES 2022 positions as submitted to the MPC (2026-12-31T16:31:16.054_0000CTjs)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0045.psv"
      label: "SFJC0045: ADES 2022 positions as submitted to the MPC (2026-12-31T22:15:57.558_0000CTpR)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0046.psv"
      label: "SFJC0046: ADES 2022 positions as submitted to the MPC (2026-12-31T23:20:57.128_0000CTqX)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0047.psv"
      label: "SFJC0047: ADES 2022 positions as submitted to the MPC (2027-01-01T00:00:18.160_0000CTqt)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0048.psv"
      label: "SFJC0048: ADES 2022 positions as submitted to the MPC (2027-01-01T00:23:49.879_0000CTrV)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0049.psv"
      label: "SFJC0049: ADES 2022 positions as submitted to the MPC (2027-01-01T00:23:46.503_0000CTrU)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0050.psv"
      label: "SFJC0050: ADES 2022 positions as submitted to the MPC (2027-01-01T04:31:29.249_0000CTvk)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0051.psv"
      label: "SFJC0051: ADES 2022 positions as submitted to the MPC (2027-01-01T09:04:32.316_0000CU0l)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0052.psv"
      label: "SFJC0052: ADES 2022 positions as submitted to the MPC (2027-01-01T16:28:41.793_0000CU9g)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0053.psv"
      label: "SFJC0053: ADES 2022 positions as submitted to the MPC (2027-01-01T16:56:24.069_0000CU9o)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0054.psv"
      label: "SFJC0054: ADES 2022 positions as submitted to the MPC (2027-01-01T17:29:33.685_0000CUA9)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0055.psv"
      label: "SFJC0055: ADES 2022 positions as submitted to the MPC (2027-01-01T17:12:04.225_0000CU9x)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0056.psv"
      label: "SFJC0056: ADES 2022 positions as submitted to the MPC (2027-01-02T07:35:06.586_0000CUN1)"
    - path: "findings/code/sfjc-archival-tnos/ades/SFJC0057.psv"
      label: "SFJC0057: ADES 2022 positions as submitted to the MPC (2027-01-02T05:31:45.675_0000CUKJ)"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-12_list.txt"
      label: "Dated fingerprint list of 2026-12-12"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-14_list.txt"
      label: "Dated fingerprint list of 2026-12-14"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-18_list.txt"
      label: "Dated fingerprint list of 2026-12-18"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-21_list.txt"
      label: "Dated fingerprint list of 2026-12-21"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-22_list.txt"
      label: "Dated fingerprint list of 2026-12-22"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-26_list.txt"
      label: "Dated fingerprint list of 2026-12-26"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-29_list.txt"
      label: "Dated fingerprint list of 2026-12-29"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2026-12-30_list.txt"
      label: "Dated fingerprint list of 2026-12-30"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2027-01-01_list.txt"
      label: "Dated fingerprint list of 2027-01-01"
    - path: "findings/code/sfjc-archival-tnos/timestamps/2027-01-02_list.txt"
      label: "Dated fingerprint list of 2027-01-02"
  repo: null
  data_inputs: "NOIRLab Astro Data Archive (DECam InstCal images), CADC (CFHT MegaCam), ESO archive (VST OmegaCAM)"
credit:
  observed_by: "Archival public programmes on DECam/Blanco 4 m (W84), CFHT MegaCam (T14) and VST/OmegaCAM (X11); programme IDs per object in catalog.csv"
  measured_by: "J. Cody (positions and magnitudes on stacks of archival images, Gaia DR3)"
  found_by: "J. Cody (SDO Hunter Phoenix)"
data:
  survey: "Archival DECam, CFHT MegaCam and VST images"
  release: "Public archive data as of 2026"
  usage_rules: "Public archival data; credit to the original programmes and to NOIRLab, CADC and ESO"
known_check:
  date: "2027-01-02"
  sources:
    - "MPC orbit file (MPCORB) and unlinked-observation file (ITF), JPL"
    - "Skydex positions and orbits, including Cerati's GCT catalogue and web list"
    - "GitHub, Zenodo, Hugging Face and arXiv postings"
  result: "No identification with a known or posted object at a chance below 1%. Objects matched to another searcher's posting are left out. Open possible matches or remarks are stated under Results: SFJC0046, SFJC0051, SFJC0052, SFJC0053, SFJC0054, SFJC0055."
reported_to: "MPC: 41 of 42 submitted in December 2026 to January 2027 (submission IDs and states in catalog.csv); 41 held by the MPC pending verification of our archival station code. The other 1: not yet."
---

## Plain-language summary
These are 42 small icy bodies orbiting the Sun beyond Neptune, found by one amateur in old images from public telescope archives. None was in any public list when checked; each was seen on at least three nights over four days or more, enough to show how far away it is.

## Introduction
Public archives of large survey cameras hold many faint trans-Neptunian objects that nobody has reported. This entry lists every SDO Hunter Phoenix candidate whose positions span four days or more. It is updated in place as arcs grow and new candidates pass their checks.

## Methods
Archival DECam images (and CFHT MegaCam and VST images where available) are shifted and stacked along trial motions of distant bodies, night by night. A candidate must recur on several nights along one orbit and look like a point source on each night's stack. Positions and magnitudes are measured on the stacks against Gaia DR3. A match to a known or posted body counts only when chance gives it under 1%.

## Results
The 42 candidates were seen in 2003-2025 on 3-6 nights over 4.2-86 days. They lie 32-54 AU from the Sun, with H_r 6.8-9.8 (about 40-260 km across for albedos 0.15-0.05). The lead object, SFJC0010, is 54 AU away. 41 have been submitted to the MPC. Orbits with their ranges are in catalog.csv, and positions in ades/.

SFJC0046: A possible match we could not settle: GCT0105 in G. Cerati's catalog of trans-Neptunian objects from archival images. Its orbit, from a single night, puts it near our object's orbital plane and distance (about 35-36 au), while its inclination (21.5 deg) lies outside our range (17-20 deg). No positions or dates of GCT0105 are published, so the two cannot be compared directly.

SFJC0051: The three positions of 1 January 2016 are single exposures (60 s, r), each detected at S/N 15-16 in a difference image made with a template from other nights; the positions of 6 and 8 January 2016 are stacks of 2-5 exposures (the wide gri filter, so no magnitudes).

SFJC0052: All seven positions are single exposures of archival Subaru Hyper Suprime-Cam images of the HSC Subaru Strategic Program (Public Data Release 3): two or three exposures a night on 9 and 11 January and 5 April 2019, each detected at S/N 11-20; the body was first seen in DECam images of March 2017, too few a night to report.

SFJC0053: All nine positions are single exposures of archival Subaru Hyper Suprime-Cam images of the HSC Subaru Strategic Program (Public Data Release 3), two or three a night on 8, 9 and 11 January and 4 February 2019, found by linking single-exposure detections. Two HSC tracklets among the MPC's unlinked detections (H369650, 15 March 2019; H293169, 5 April 2019) fit the same orbit; none of their positions is in our report.

SFJC0054: All eight positions are single exposures of archival Subaru Hyper Suprime-Cam images of the HSC Subaru Strategic Program (Public Data Release 3), two a night on 4 December 2019 and 2, 20 and 22 January 2020, found by linking single-exposure detections. An HSC tracklet among the MPC's unlinked detections (H487960, made of exposures of 30 January 2020) fits the same orbit; none of its positions is in our report.

SFJC0055: All six positions are single exposures of archival Subaru Hyper Suprime-Cam images of the HSC Subaru Strategic Program (Public Data Release 3), two a night on 20, 22 and 30 January 2020, found by linking single-exposure detections.

## Discussion
These are candidates until someone confirms them independently. Arcs of weeks fix distance and inclination well but leave a and e loose, and arcs under a week leave them looser still: catalog.csv gives 10-90% ranges, and the orbit view shows one typical orbit for each. Some candidates are not listed yet: those still being compared with other searchers or observing teams, and those waiting to be measured. New images at the predicted places would confirm each orbit.

## Reproduce
Every number in catalog.csv comes from the attached report files alone (two-body barycentric orbit samples). Each day, the position files are fingerprinted and the list of fingerprints is dated in the Bitcoin blockchain with OpenTimestamps (folder timestamps/; the catalog's dated_in column names the first list holding each file). Observers' names were added to some files after their date; those files are dated as they were without the observers lines. Each fingerprint mixes in a private number per file, which J. Cody gives to anyone who wants to check a file's date. The search, fits and checks are run with AI agents (Claude) under J. Cody's direction.

## Corrections
- 2026-12-18: first posting: 24 objects.
- 2026-12-19: Bitcoin dating updated for SFJC0001, SFJC0002, SFJC0003, SFJC0004, SFJC0005, SFJC0015, SFJC0022; renamed from "SFJC survey" to "SDO Hunter Phoenix" (the address and the SFJC codes are unchanged).
- 2026-12-21: added 5 objects (SFJC0025, SFJC0026, SFJC0027, SFJC0028, SFJC0029); SFJC0004 withdrawn as a discovery: it is 2026 GZ131, designated by others in 2026 (one orbit fits their 2026 positions and our 2019 ones; the chance of a coincidence is far below 1%); its row and positions stay here marked withdrawn, and the positions are now listed in the SDO Hunter Phoenix precoveries entry.
- 2026-12-22: added 4 objects (SFJC0030, SFJC0031, SFJC0032, SFJC0033); SFJC0027 withdrawn as a reported discovery: likely a real body, but a frame-by-frame check after posting found some of its positions too faint to stand, and the nights measured well enough (20 and 22 Aug 2019) make too short an arc to report; its row and positions stay here marked withdrawn, its MPC submission (S33834G) is being withdrawn too, and it can return if more images strengthen it; SFJC0028 withdrawn as a reported discovery: probably a real body but faint on every night; a frame-by-frame check after posting found some of its positions too faint to stand, and the nights measured well enough (20 and 22 Aug 2019) make too short an arc to report; its row and positions stay here marked withdrawn, its MPC submission (S33855M) is being withdrawn too, and it can return if more images strengthen it.
- 2026-12-22: SFJC0021 corrected: its two 27 Oct 2021 positions are removed because a frame-by-frame check found one of them too faint to stand; 6 positions on 3 nights over 11 days remain, and the same correction is being asked of the MPC (S02349B); SFJC0024 corrected: its two 10 May 2023 positions are removed because a frame-by-frame check found them too faint to stand; 8 positions on 4 nights over 19 days remain (not yet sent to the MPC); Bitcoin dating updated for SFJC0029, SFJC0030, SFJC0031, SFJC0032, SFJC0033; SFJC0005 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found each of its half-night positions too faint to stand on its own; its row and positions stay here marked withdrawn, its MPC submission (S20418I) is being withdrawn too, and it can return if more images strengthen it; SFJC0026 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found its 6 May 2018 positions too faint to stand, leaving two nights; it was never sent to the MPC, its row and positions stay here marked withdrawn, and it can return if more images strengthen it; SFJC0025 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found its 24 May 2018 position too faint to stand, leaving two nights; it was never sent to the MPC, its row and positions stay here marked withdrawn, and it can return if more images strengthen it; SFJC0022 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found its 16 and 27 Oct 2021 positions too faint to stand, leaving one night; it was never sent to the MPC, its row and positions stay here marked withdrawn, and it can return if more images strengthen it; SFJC0012 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found its 13 and 16 Oct and 10 Dec 2021 positions too faint to stand, leaving one night; its row and positions stay here marked withdrawn, its MPC submission (S02322B) is being withdrawn too, and it can return if more images strengthen it.
- 2026-12-22: MPC state updated for SFJC0033; SFJC0002 withdrawn as a reported discovery: likely a real body (its whole nights agree in brightness), but a frame-by-frame check after posting found its 8 Mar, 6 Apr and 7 Apr 2019 positions too faint to stand, leaving one night; its row and positions stay here marked withdrawn, its MPC submission (S20410C) is being withdrawn too, and it can return if more images strengthen it.
- 2026-12-23: SFJC0007 corrected: its two 13 Oct 2021 positions are removed because a frame-by-frame check found them too faint to stand; 6 positions on 3 nights over 56 days remain, and the same correction is being asked of the MPC (S02343A); SFJC0009 corrected: its two 13 Oct 2021 positions are removed because a frame-by-frame check found that night too faint to stand; 8 positions on 4 nights over 56 days remain, and the same correction is being asked of the MPC (S02310A); SFJC0017 corrected: its two 27 Oct 2021 positions are removed because a frame-by-frame check found that night too faint to stand; 6 positions on 3 nights over 56 days remain, and the same correction is being asked of the MPC (S02436D); SFJC0029 corrected: its two 8 Apr 2023 positions are removed because a frame-by-frame check found that night too faint to stand; 6 positions on 3 nights over 27 days remain, and the same correction is being asked of the MPC (S15020C); Bitcoin dating updated for SFJC0024, SFJC0030, SFJC0031, SFJC0032, SFJC0033; SFJC0011 withdrawn as a reported discovery: too faint to stand; a frame-by-frame check after posting found its 13 and 16 Oct 2021 positions too faint, leaving two nights, and its nights do not agree in brightness; its row and positions stay here marked withdrawn, its MPC submission (S02318A) is being withdrawn too, and it can return if more images strengthen it; SFJC0003 withdrawn as a reported discovery: likely real but too faint to report; a frame-by-frame check after posting found its 6 Apr and 10 May 2019 positions too faint, leaving one night; its row and positions stay here marked withdrawn, its MPC submission (S20444D) is being withdrawn too, and it can return if more images strengthen it; SFJC0008 withdrawn as a reported discovery: likely real but too faint to report; a frame-by-frame check after posting found its 13 Oct 2021 positions too faint, leaving two nights (15 Oct and 10 Dec 2021); its row and positions stay here marked withdrawn, its MPC submission (S02304A) is being withdrawn too, and it can return if more images strengthen it; SFJC0016 withdrawn as a reported discovery: likely real but too faint to report; a frame-by-frame check after posting found its 27 Oct 2021 positions too faint, leaving three nights spanning only two days; its row and positions stay here marked withdrawn, its MPC submission (S02434B) is being withdrawn too, and it can return if more images strengthen it; SFJC0018 withdrawn as a reported discovery: likely real but too faint to report; a frame-by-frame check after posting found its 14 Oct and 9 Dec 2021 positions too faint, leaving one night; its row and positions stay here marked withdrawn, its MPC submission (S02454F) is being withdrawn too, and it can return if more images strengthen it; SFJC0015 withdrawn as a reported discovery: likely real but too faint to report; a frame-by-frame check after posting found its 13 and 16 Oct 2021 positions too faint, leaving two nights; its row and positions stay here marked withdrawn, its MPC submission (S02359A) is being withdrawn too, and it can return if more images strengthen it.
- 2026-12-25: H_r and size corrected for SFJC0030 (our page's brightness for H037-e was re-measured after the per-frame S/N cap correction of 23 December: H 8.6 -> 8.5, within the errors; its positions are unchanged).
- 2026-12-26: MPC state updated for SFJC0024.
- 2026-12-27: MPC state updated for SFJC0024.
- 2026-12-30: added 6 objects (SFJC0034, SFJC0035, SFJC0036, SFJC0037, SFJC0038, SFJC0039); the observers named in the image headers are now credited for SFJC0001, SFJC0006, SFJC0007, SFJC0009, SFJC0010, SFJC0013, SFJC0014, SFJC0017, SFJC0019, SFJC0020, SFJC0021, SFJC0023, SFJC0024, SFJC0029, SFJC0030, SFJC0031, SFJC0032, SFJC0033.
- 2026-12-31: added 1 objects (SFJC0040).
- 2027-01-01: added 5 objects (SFJC0041, SFJC0042, SFJC0043, SFJC0044, SFJC0045); MPC state updated for SFJC0030, SFJC0031, SFJC0032, SFJC0034, SFJC0036, SFJC0037, SFJC0039, SFJC0040.
- 2027-01-01: added 4 objects (SFJC0046, SFJC0047, SFJC0048, SFJC0049); MPC state updated for SFJC0045; Bitcoin dating updated for SFJC0041, SFJC0042, SFJC0043, SFJC0044, SFJC0045.
- 2027-01-01: added 1 objects (SFJC0050); MPC state updated for SFJC0048.
- 2027-01-01: added 1 objects (SFJC0051).
- 2027-01-01: added 1 objects (SFJC0052).
- 2027-01-02: added 3 objects (SFJC0053, SFJC0054, SFJC0055); the observers' names corrected for SFJC0052 (as the image headers give them, without observing-site tags such as "@ Mitaka").
- 2027-01-02: added 1 objects (SFJC0056); Bitcoin dating updated for SFJC0041, SFJC0042, SFJC0043, SFJC0044, SFJC0045, SFJC0046, SFJC0047, SFJC0048, SFJC0049, SFJC0050, SFJC0051, SFJC0052, SFJC0053, SFJC0054, SFJC0055.
- 2027-01-02: added 1 objects (SFJC0057).
