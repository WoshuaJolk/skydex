---
id: cfht-d1tnoa
name: D1TNOA
short_description: "Distant object candidate beyond Neptune, about 33-58 km, seen in two seasons of archival CFHT images"
subtitle: "TNO candidate · a = 36.5 AU · e = 0.14 · i = 17.8 deg · CFHT MegaCam 2005-2007"
claim: "Trans-Neptunian object candidate (D1TNOA), by its orbit a Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 14 nights in 2005, 2006 and 2007. One orbit fits all 24 reported positions: a = 36.5 AU, e = 0.14, i = 17.8 deg (barycentric), H_V ~ 10.1 (roughly 33-58 km for albedo 0.15 to 0.05)."
claim_type: candidate
status: reported
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2027-01-02"
viewer: solar-orbit
coords:
  ra_deg: 36.933979
  dec_deg: -4.527751
  epoch_mjd: 53639.53107
identifiers:
  - D1TNOA
  - "MPC submission 2027-01-02T09:17:00.768_0000CUPC"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d1tnoa/20050926.webp
      label: "2005-09-26 · r+i · exposures added along the motion · S/N 13.2 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnoa/20051024.webp
      label: "2005-10-24 · r+i · exposures added along the motion · S/N 12.8 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnoa/20061226.webp
      label: "2006-12-26 · r+i · exposures added along the motion · S/N 8.0 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnoa/20070117.webp
      label: "2007-01-17 · r+i · exposures added along the motion · S/N 8.8 · at the place given by the other nights"
  cutout_label: "CFHT MegaCam archival images, 11 arcsec wide, north up, east left · dark is bright · everything that stands still taken away, the exposures of one night added along the motion and smoothed to the size of a star · two short lines point at the computed place"
summary_rows:
  - label: orbit
    value: "a 36.5 AU · e 0.14 · i 17.8 deg"
    dim: "q 31.5 AU · Q 41.5 AU · P ~ 220 yr"
  - label: data
    value: "14 nights, 2005, 2006 and 2007"
    dim: "24 positions reported to the MPC · residuals rms 0.09\", max 0.23\""
  - label: brightness
    value: "r about 25.1 · H_V ~ 10.1"
    dim: "r and i exposures together, r - i = 0.25 assumed · roughly 33-58 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2027-01-02 · some lists could not be read"
  - label: reported
    value: "sent to the MPC, 2027-01-02, held until the MPC verifies the submitter of archival data"
    dim: "submission 2027-01-02T09:17:00.768_0000CUPC"
viewer_data:
  export_pill: "a = 36.5 AU · e = 0.14 · i = 17.8 deg · H_V ~ 10.1"
  el:
    a: 36.5078
    e: 0.13619
    i: 17.8122
    node: 129.6911
    peri: 358.0824
    M0: 280.5914
    n: 0.004471211
    epoch: 2453674.90221
  obs_jd:
    - 2453640.031066
    - 2453640.063536
    - 2453648.022593
    - 2453648.082778
    - 2453651.913288
    - 2453651.937553
    - 2453655.923013
    - 2453655.988534
    - 2453667.931433
    - 2453667.967772
    - 2453670.818892
    - 2453670.842468
    - 2453674.901464
    - 2453674.980701
    - 2453675.924124
    - 2453678.867323
    - 2454092.783664
    - 2454095.737331
    - 2454095.770955
    - 2454117.760536
    - 2454117.782807
    - 2454120.765904
    - 2454123.729433
    - 2454123.755889
  nights:
    - [2453640.031066, 0, T14]
    - [2453640.063536, 0, T14]
    - [2453648.022593, 0, T14]
    - [2453648.082778, 0, T14]
    - [2453651.913288, 0, T14]
    - [2453651.937553, 0, T14]
    - [2453655.923013, 0, T14]
    - [2453655.988534, 0, T14]
    - [2453667.931433, 0, T14]
    - [2453667.967772, 0, T14]
    - [2453670.818892, 0, T14]
    - [2453670.842468, 0, T14]
    - [2453674.901464, 0, T14]
    - [2453674.980701, 0, T14]
    - [2453675.924124, 0, T14]
    - [2453678.867323, 0, T14]
    - [2454092.783664, 0, T14]
    - [2454095.737331, 0, T14]
    - [2454095.770955, 0, T14]
    - [2454117.760536, 0, T14]
    - [2454117.782807, 0, T14]
    - [2454120.765904, 0, T14]
    - [2454123.729433, 0, T14]
    - [2454123.755889, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d1tnoa/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (24 CFHT positions)"
    - path: findings/code/cfht-d1tnoa/orbit.json
      label: "Fitted barycentric state vector and covariance"
  data_inputs: "CFHT MegaCam images of field D1 from the Canadian Astronomy Data Centre (CADC)"
credit:
  observed_by: "CFHT Legacy Survey, deep field D1 (CFHT QSO Team)"
  measured_by: "Danielius Stasiulis with Claude (Anthropic)"
  found_by: "Danielius Stasiulis with Claude (Anthropic)"
data:
  survey: "CFHT MegaCam, CFHT Legacy Survey field D1 (T14)"
  release: "Public archive, CADC"
  usage_rules: "Public archival data"
known_check:
  date: "2027-01-02"
  sources:
    - "MPC list of distant orbits, 1 Jan 2027 (10,687 orbits), by orbit and by place"
    - "MPC Isolated Tracklet File, 2 Jan 2027 (750,353 rows in this part of the sky)"
    - "Skydex, 2027-01-02, version of 09:08 UTC: every public position table in this part of the sky and every orbit written on a page. In the same field Frank Liao has reported DSO0933, DSO0936 and DSO0937, which have other orbits; DSO0933 stays 11 arcmin away at the nearest"
    - "Giorgi 2026, Kuiper Belt Catalog (preprint 202612.1731, tables in Zenodo 25157200): S1, S2, S4 and S5, by orbit and by place"
    - "Huang (lists on Skydex and of 4 Dec 2026, 1,237 rows, some bodies listed twice), by orbit; 15 rows have no full orbit"
  result: "We found no earlier report in these lists. Not checked: Giorgi's table S3 (weaker candidates), because we could not download it. Not checked, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object. Single papers were not searched."
reported_to: "IAU Minor Planet Center, 2027-01-02, submission 2027-01-02T09:17:00.768_0000CUPC, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights in the season 2005-06 were joined into one orbit, and the object was then looked for in other seasons by a rule written beforehand.
- **Measured on 14 nights** in 2005, 2006 and 2007. Where the signal allows, a night gives two positions, one from each half of the exposures.
- **One orbit fits all 24 positions:** chi2 17.5 for 42 degrees of freedom, typical miss 0.09", largest 0.23".
- **Could the link between seasons be chance?** We put random sightings, as many as each night really has, into the area that the season 2005-06 allows. In 1,000 trials no false chain was as long as the real one.
- **In the pictures.** At the place given by the other nights the object stands out (S/N 3.5 or more, and at most 2 of 100 empty places as strong) on 19 of 21 nights that could be judged.
- **It moves like a body beyond Neptune:** 1.3 to 3.5 arcsec per hour on these nights.
- **Half-night positions** were measured within 0.9 arcsec of the computed place and with the computed motion, so they are not fully independent of the orbit.
- **Nights not reported.** On 2005-10-23 and 2006-12-17 two measurements of the same pictures differ by 0.15 arcsec or more. The object is faint there, so these positions are left out. The orbit fits with them too.
- All images come from one telescope.

Each season left out in turn and predicted from the rest:

| Season left out | Largest distance of its positions from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2005-06 | 20.8" | 13.4 for 32 numbers |
| 2006-07 | 5.9" | 7.7 for 16 numbers |

A large distance means that the other nights alone leave the place loosely known. The test is the rise of chi2: for the right object it is not much larger than the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. Magnitudes are given only for nights with one position and one filter, and may be off by 0.1 to 0.3.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2005-09-26T12:44:44.1Z | 36.933979 | -4.527751 | 0.064 | 0.064 | - | - |
| 2005-09-26T13:31:29.5Z | 36.933451 | -4.528122 | 0.094 | 0.094 | - | - |
| 2005-10-04T12:32:32.0Z | 36.787958 | -4.611455 | 0.121 | 0.112 | - | - |
| 2005-10-04T13:59:12.0Z | 36.786805 | -4.612070 | 0.139 | 0.130 | - | - |
| 2005-10-08T09:55:08.1Z | 36.711620 | -4.650722 | 0.112 | 0.094 | - | - |
| 2005-10-08T10:30:04.6Z | 36.711125 | -4.650967 | 0.078 | 0.086 | - | - |
| 2005-10-12T10:09:08.3Z | 36.629884 | -4.689870 | 0.078 | 0.071 | - | - |
| 2005-10-12T11:43:29.3Z | 36.628487 | -4.690480 | 0.094 | 0.086 | - | - |
| 2005-10-24T10:21:15.8Z | 36.371715 | -4.796722 | 0.064 | 0.064 | - | - |
| 2005-10-24T11:13:35.5Z | 36.370917 | -4.797026 | 0.071 | 0.064 | - | - |
| 2005-10-27T07:39:12.3Z | 36.307775 | -4.819687 | 0.086 | 0.078 | - | - |
| 2005-10-27T08:13:09.2Z | 36.307255 | -4.819861 | 0.078 | 0.071 | - | - |
| 2005-10-31T09:38:06.5Z | 36.216734 | -4.849986 | 0.086 | 0.086 | - | - |
| 2005-10-31T11:32:12.6Z | 36.214893 | -4.850544 | 0.103 | 0.112 | - | - |
| 2005-11-01T10:10:44.3Z | 36.193880 | -4.857182 | 0.094 | 0.103 | 25.1 | Sr |
| 2005-11-04T08:48:56.7Z | 36.128247 | -4.876920 | 0.071 | 0.071 | - | - |
| 2006-12-23T06:48:28.6Z | 36.829908 | -4.457446 | 0.149 | 0.149 | - | - |
| 2006-12-26T05:41:45.4Z | 36.795941 | -4.446438 | 0.121 | 0.130 | - | - |
| 2006-12-26T06:30:10.5Z | 36.795591 | -4.446274 | 0.086 | 0.094 | - | - |
| 2007-01-17T06:15:10.3Z | 36.657258 | -4.309019 | 0.086 | 0.078 | - | - |
| 2007-01-17T06:47:14.5Z | 36.657203 | -4.308823 | 0.094 | 0.103 | - | - |
| 2007-01-20T06:22:54.1Z | 36.654894 | -4.283343 | 0.094 | 0.094 | - | - |
| 2007-01-23T05:30:23.0Z | 36.656694 | -4.256599 | 0.094 | 0.103 | - | - |
| 2007-01-23T06:08:28.8Z | 36.656675 | -4.256326 | 0.112 | 0.130 | - | - |

## Inferred
- **Orbit** (barycentric): a = 36.508 +/- 0.027 AU, e = 0.1362 +/- 0.0028, i = 17.81 deg, perihelion 31.54 +/- 0.08 AU, aphelion 41.5 AU, period about 220 years. The MPC will refit it.
- **Class:** Kuiper belt object, from a, e and i. Its a lies near the 4:3 resonance with Neptune (36.5 AU). We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 10.1 (from r and i exposures together, with r - i = 0.25 and V - r = 0.5 assumed, no phase correction). That is roughly 33-58 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several lists could not be read.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2005 to 2007. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
