---
id: cfht-d1tnod
name: D1TNOD
short_description: "Distant object candidate beyond Neptune, about 36-62 km, seen in three seasons of archival CFHT images"
subtitle: "TNO candidate · a = 40.3 AU · e = 0.04 · i = 18.1 deg · CFHT MegaCam 2004-2007"
claim: "Trans-Neptunian object candidate (D1TNOD), by its orbit a Kuiper belt object, found by an AI-run shift-and-stack search of public CFHT MegaCam images (T14) and measured on 15 nights in 2004, 2005, 2006 and 2007. One orbit fits all 26 reported positions: a = 40.3 AU, e = 0.04, i = 18.1 deg (barycentric), H_V ~ 9.9 (roughly 36-62 km for albedo 0.15 to 0.05)."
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
  ra_deg: 36.062378
  dec_deg: -4.700958
  epoch_mjd: 53210.60069
identifiers:
  - D1TNOD
  - "MPC submission 2027-01-02T09:17:00.768_0000CUPC"
images:
  crosshair: false
  cutouts:
    - src: findings/assets/cfht-d1tnod/20040724.webp
      label: "2004-07-24 · i · exposures added along the motion · S/N 7.9 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnod/20040817.webp
      label: "2004-08-17 · i · exposures added along the motion · S/N 8.4 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnod/20051012.webp
      label: "2005-10-12 · r+i · exposures added along the motion · S/N 10.4 · at the place given by the other nights"
    - src: findings/assets/cfht-d1tnod/20070117.webp
      label: "2007-01-17 · r+i · exposures added along the motion · S/N 8.2 · at the place given by the other nights"
  cutout_label: "CFHT MegaCam archival images, 11 arcsec wide, north up, east left · dark is bright · everything that stands still taken away, the exposures of one night added along the motion and smoothed to the size of a star · two short lines point at the computed place"
summary_rows:
  - label: orbit
    value: "a 40.3 AU · e 0.04 · i 18.1 deg"
    dim: "q 38.6 AU · Q 42.0 AU · P ~ 256 yr"
  - label: data
    value: "15 nights, 2004, 2005, 2006 and 2007"
    dim: "26 positions reported to the MPC · residuals rms 0.13\", max 0.35\""
  - label: brightness
    value: "r about 25.3 · H_V ~ 9.9"
    dim: "r and i exposures together, r - i = 0.25 assumed · roughly 36-62 km for albedo 0.15 to 0.05"
  - label: known check
    value: "no match in the lists we could read"
    dim: "2027-01-02 · some lists could not be read"
  - label: reported
    value: "sent to the MPC, 2027-01-02, held until the MPC verifies the submitter of archival data"
    dim: "submission 2027-01-02T09:17:00.768_0000CUPC"
viewer_data:
  export_pill: "a = 40.3 AU · e = 0.04 · i = 18.1 deg · H_V ~ 9.9"
  el:
    a: 40.2880
    e: 0.04156
    i: 18.1057
    node: 113.1880
    peri: 235.7030
    M0: 39.9928
    n: 0.003856915
    epoch: 2453670.83314
  obs_jd:
    - 2453211.100691
    - 2453211.117529
    - 2453232.073174
    - 2453235.094611
    - 2453235.116330
    - 2453237.062177
    - 2453237.075037
    - 2453240.029858
    - 2453240.065904
    - 2453655.927029
    - 2453656.002139
    - 2453667.928034
    - 2453667.967075
    - 2453670.832398
    - 2453674.905965
    - 2453674.979022
    - 2453675.925657
    - 2454095.732566
    - 2454095.768050
    - 2454113.763133
    - 2454117.760483
    - 2454117.782649
    - 2454120.741713
    - 2454120.788568
    - 2454123.729986
    - 2454123.756080
  nights:
    - [2453211.100691, 0, T14]
    - [2453211.117529, 0, T14]
    - [2453232.073174, 0, T14]
    - [2453235.094611, 0, T14]
    - [2453235.116330, 0, T14]
    - [2453237.062177, 0, T14]
    - [2453237.075037, 0, T14]
    - [2453240.029858, 0, T14]
    - [2453240.065904, 0, T14]
    - [2453655.927029, 0, T14]
    - [2453656.002139, 0, T14]
    - [2453667.928034, 0, T14]
    - [2453667.967075, 0, T14]
    - [2453670.832398, 0, T14]
    - [2453674.905965, 0, T14]
    - [2453674.979022, 0, T14]
    - [2453675.925657, 0, T14]
    - [2454095.732566, 0, T14]
    - [2454095.768050, 0, T14]
    - [2454113.763133, 0, T14]
    - [2454117.760483, 0, T14]
    - [2454117.782649, 0, T14]
    - [2454120.741713, 0, T14]
    - [2454120.788568, 0, T14]
    - [2454123.729986, 0, T14]
    - [2454123.756080, 0, T14]
reproduce:
  command: null
  files:
    - path: findings/code/cfht-d1tnod/astrometry.psv
      label: "ADES PSV astrometry as reported to the MPC (26 CFHT positions)"
    - path: findings/code/cfht-d1tnod/orbit.json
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
    - "Skydex, 2027-01-02, version of 09:08 UTC: every public position table in this part of the sky and every orbit written on a page. In the same field Frank Liao has reported DSO0933, DSO0936 and DSO0937, which have other orbits; DSO0933 stays 6.9 arcmin away at the nearest"
    - "Giorgi 2026, Kuiper Belt Catalog (preprint 202612.1731, tables in Zenodo 25157200): S1, S2, S4 and S5, by orbit and by place"
    - "Huang (lists on Skydex and of 4 Dec 2026, 1,237 rows, some bodies listed twice), by orbit; 15 rows have no full orbit"
  result: "We found no earlier report in these lists. Not checked: Giorgi's table S3 (weaker candidates), because we could not download it. Not checked, because the positions are not public: about 110 objects of Cerati, 34 of Brian Jordan, 23 of Yoran Scholiers and 36 of Yevhenii Tarnopolskyi. Cerati also searched CFHT images, so one of these lists may already hold this object. Single papers were not searched."
reported_to: "IAU Minor Planet Center, 2027-01-02, submission 2027-01-02T09:17:00.768_0000CUPC, held until the MPC verifies the submitter of archival data"
---

## Evidence
- **How it was found.** A shift-and-stack search (run by Claude, Anthropic, under my direction) adds the exposures of one night along many possible motions and lists what stands out. Sightings of different nights in the season 2005-06 were joined into one orbit, and the object was then looked for in other seasons by a rule written beforehand.
- **Measured on 15 nights** in 2004, 2005, 2006 and 2007. Where the signal allows, a night gives two positions, one from each half of the exposures.
- **One orbit fits all 26 positions:** chi2 35.6 for 46 degrees of freedom, typical miss 0.13", largest 0.35".
- **Could the link between seasons be chance?** We put random sightings, as many as each night really has, into the area that the season 2005-06 allows. In 1,000 trials no false chain was as long as the real one.
- **In the pictures.** At the place given by the other nights the object stands out (S/N 3.5 or more, and at most 2 of 100 empty places as strong) on 17 of 21 nights that could be judged.
- **It moves like a body beyond Neptune:** 1.2 to 3.3 arcsec per hour on these nights.
- **Half-night positions** were measured within 0.9 arcsec of the computed place and with the computed motion, so they are not fully independent of the orbit.
- **Nights not reported.** On 2005-10-23 and 2006-12-20 two measurements of the same pictures differ by 0.15 arcsec or more. The object is faint there, so these positions are left out. The orbit fits with them too.
- All images come from one telescope.

Each season left out in turn and predicted from the rest:

| Season left out | Largest distance of its positions from the prediction | Rise of chi2 when the season is put back |
|---|---|---|
| 2004-05 | 0.7" | 7.9 for 18 numbers |
| 2005-06 | 0.3" | 9.1 for 16 numbers |
| 2006-07 | 0.5" | 25.0 for 18 numbers |

A large distance means that the other nights alone leave the place loosely known. The test is the rise of chi2: for the right object it is not much larger than the number of measured values.

## Measured
Positions as reported to the MPC (UTC). Errors are 1 sigma in arcsec. Sr and Si are the r and i filters. Magnitudes are given only for nights with one position and one filter, and may be off by 0.1 to 0.3.

| UTC | RA (deg) | Dec (deg) | rmsRA (") | rmsDec (") | mag | band |
|---|---|---|---|---|---|---|
| 2004-07-24T14:24:59.7Z | 36.062378 | -4.700958 | 0.094 | 0.094 | - | - |
| 2004-07-24T14:49:14.5Z | 36.062468 | -4.701071 | 0.086 | 0.094 | - | - |
| 2004-08-14T13:45:22.2Z | 36.107858 | -4.849330 | 0.094 | 0.094 | - | - |
| 2004-08-17T14:16:14.4Z | 36.099939 | -4.874855 | 0.103 | 0.086 | - | - |
| 2004-08-17T14:47:30.9Z | 36.099889 | -4.875058 | 0.086 | 0.086 | - | - |
| 2004-08-19T13:29:32.1Z | 36.092908 | -4.891933 | 0.149 | 0.130 | - | - |
| 2004-08-19T13:48:03.2Z | 36.092804 | -4.892071 | 0.103 | 0.103 | - | - |
| 2004-08-22T12:42:59.7Z | 36.079340 | -4.918349 | 0.112 | 0.103 | - | - |
| 2004-08-22T13:34:54.1Z | 36.079178 | -4.918658 | 0.149 | 0.158 | - | - |
| 2005-10-12T10:14:55.3Z | 36.822680 | -4.813923 | 0.078 | 0.078 | - | - |
| 2005-10-12T12:03:04.8Z | 36.821188 | -4.814548 | 0.121 | 0.094 | - | - |
| 2005-10-24T10:16:22.1Z | 36.581165 | -4.909091 | 0.086 | 0.086 | - | - |
| 2005-10-24T11:12:35.3Z | 36.580365 | -4.909409 | 0.086 | 0.086 | - | - |
| 2005-10-27T07:58:39.2Z | 36.520939 | -4.929514 | 0.078 | 0.071 | - | - |
| 2005-10-31T09:44:35.4Z | 36.435891 | -4.956224 | 0.112 | 0.103 | - | - |
| 2005-10-31T11:29:47.5Z | 36.434358 | -4.956703 | 0.130 | 0.112 | - | - |
| 2005-11-01T10:12:56.8Z | 36.414546 | -4.962515 | 0.103 | 0.103 | 25.5 | Sr |
| 2006-12-26T05:34:53.7Z | 36.887947 | -4.442662 | 0.139 | 0.112 | - | - |
| 2006-12-26T06:25:59.5Z | 36.887599 | -4.442487 | 0.103 | 0.112 | - | - |
| 2007-01-13T06:18:54.7Z | 36.764373 | -4.339192 | 0.094 | 0.094 | - | - |
| 2007-01-17T06:15:05.7Z | 36.754652 | -4.308629 | 0.094 | 0.086 | - | - |
| 2007-01-17T06:47:00.9Z | 36.754721 | -4.308496 | 0.130 | 0.103 | - | - |
| 2007-01-20T05:48:04.0Z | 36.751800 | -4.284129 | 0.168 | 0.121 | - | - |
| 2007-01-20T06:55:32.3Z | 36.751803 | -4.283694 | 0.121 | 0.130 | - | - |
| 2007-01-23T05:31:10.8Z | 36.752742 | -4.258200 | 0.112 | 0.112 | - | - |
| 2007-01-23T06:08:45.3Z | 36.752777 | -4.257996 | 0.121 | 0.112 | - | - |

## Inferred
- **Orbit** (barycentric): a = 40.288 +/- 0.003 AU, e = 0.0416 +/- 0.0005, i = 18.11 deg, perihelion 38.61 +/- 0.02 AU, aphelion 42.0 AU, period about 256 years. The MPC will refit it.
- **Class:** Kuiper belt object, from a, e and i. We have not tested whether a resonance with Neptune holds it.
- **Size:** H_V ~ 9.9 (from r and i exposures together, with r - i = 0.25 and V - r = 0.5 assumed, no phase correction). That is roughly 36-62 km for albedo 0.15 to 0.05.

## Confidence
Our own AI estimate: checked to depth 6 of 10, strength of the evidence 9 of 10. We found no earlier report in the lists named above, but several lists could not be read.

## Open questions
- The MPC has not yet designated the object. It holds reports of archival data until the submitter is verified.
- The images are from 2004 to 2007. A later sighting would make the orbit much better.

Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii. This work uses data products of the Canadian Astronomy Data Centre as part of the CFHT Legacy Survey.
