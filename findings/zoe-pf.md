---
id: zoe-pf
name: Zoe-PF
short_description: A 140-260 km icy world beyond Neptune on a 500-year orbit, followed for seven years
claim: A trans-Neptunian object candidate that we could not find in any list checked on 1 January 2027, measured 21 times on 16 nights between December 2015 and December 2022 in public DECam images. One orbit fits every position to 0.13 arcsec rms (barycentric a 63.730 AU, e 0.4280, i 30.364 deg, q 36.452 AU). One candidate without published positions, C629 of Huang et al., cannot be ruled out as the same object.
claim_type: new discovery
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Scattered disk objects, Astrometry]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-31'
viewer: solar-orbit
coords: {ra_deg: 73.383691, dec_deg: -5.518862, epoch_mjd: 58396.28714}
identifiers: [PF26A02]
summary_rows:
- label: orbit
  value: a 63.730 AU, e 0.4280, i 30.364 deg
  dim: barycentric, epoch 2018-10-08, closest to the Sun 36.45 AU, farthest 91 AU
- label: arc
  value: 7.0 yr (December 2015 to December 2022)
  dim: 21 positions on 16 nights, 0.13 arcsec rms
- label: brightness
  value: r 22.4 to 22.9
  dim: H_r about 7.0, or 140-260 km for reflectivity 0.15 to 0.04
- label: next closest to the Sun
  value: April 2028
  dim: one lap takes about 508 years
images:
  cutouts:
  - src: findings/assets/zoe-pf/2018-10-05.webp
    label: DECam r, 5 October 2018, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2018-10-05_same_spot.webp
    label: DECam r, 7 October 2018, same sky, object gone
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2020-02-29.webp
    label: DECam i, 29 February 2020, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2020-02-29_same_spot.webp
    label: DECam i, 7 December 2019, same sky, empty (a shallower image)
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2020-11-26.webp
    label: DECam i, 26 November 2020, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2020-11-26_same_spot.webp
    label: DECam i, 7 December 2019, same sky, empty
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2022-12-30.webp
    label: DECam r, 30 December 2022, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/zoe-pf/2022-12-30_same_spot.webp
    label: DECam r, 26 December 2022, same sky, empty
    crosshair: [0.5, 0.5]
  fov_arcsec: 24
viewer_data:
  export_pill: Distant icy world, 508-year orbit
  el: {a: 63.190324, e: 0.4233467, i: 30.382864, node: 187.076769, peri: 264.528551, M0: 353.111383, n: 0.00196213, epoch: 2458399.82}
  obs_jd: [2457383.697079, 2458394.865875, 2458396.78714, 2458397.882703, 2458398.814241, 2458406.796814, 2458408.799586, 2458423.833498, 2458765.872212, 2458824.742227, 2458908.536863, 2459148.787767, 2459179.706053, 2459599.649382, 2459939.724017, 2459943.713129]
credit:
  observed_by: DECam on the Blanco 4 m at Cerro Tololo. DECaLS (2014B-0404, PIs David Schlegel and Arjun Dey), 12 positions. DELVE (2019A-0305, PI Alex Drlica-Wagner), 6 positions. DeROSITAS (2019B-0323 and 2020A-0399, PI Alfredo Zenteno), 3 positions.
  measured_by: NSC DR2 (Nidever et al. 2021) for the first detections. Paul Friend, with AI assistance, for all 21 positions listed here, measured from the images against Gaia stars.
  found_by: Paul Friend, with AI assistance from Claude (Anthropic)
data:
  survey: NOIRLab Source Catalog DR2, NOIRLab Astro Data Archive, Gaia
  release: Public archive data, retrieved 31 December 2026 and 1 January 2027
  usage_rules: Public research data, with attribution to the observers, facilities and archives
known_check:
  date: '2027-01-01'
  sources: [MPC Distant list, MPChecker, MPC Isolated Tracklet File, MPC observation database (public copy at LIneA), SkyBoT, Skydex pages and comments, OrbitSift/GCT list, "Huang et al. DECam candidates", GitHub, recent MPML posts]
  result: No match on 1 January 2027. Nothing in the Isolated Tracklet File lies within 9 arcmin of its path on any date from 2009 to 2026. Huang et al. candidate C629 (a 64.4, e 0.506, i 28.66, a two-month arc) has no published positions or node, so we cannot test it. Reports that the MPC has not processed or has rejected are not public.
reported_to: Not reported to the Minor Planet Center as of 1 January 2027.
reproduce:
  command: python3 findings/code/zoe-pf/fit.py
  data_inputs: astrometry.csv holds every position used, with its exposure, detector (CCDNUM) and programme. The images are public at the NOIRLab Astro Data Archive.
  files:
  - {path: findings/code/zoe-pf/astrometry.csv, label: All 21 positions}
  - {path: findings/code/zoe-pf/fit.py, label: Orbit fit and night-by-night predictions}
  - {path: findings/code/zoe-pf/start.json, label: Starting orbit}
  - {path: findings/code/zoe-pf/results.json, label: Fit results}
---

## Plain-language summary
Zoe-PF, our unofficial nickname, is a small icy world beyond Neptune. It was recorded in public sky-survey pictures for seven years, and on 1 January 2027 we could find no record of anybody listing it. It takes about 508 years to go round the Sun and will be at its closest in 2028.

## Introduction
Survey telescopes photograph the same sky many times for other purposes. An object this far away shifts only a little each night, so it can sit in their public catalogues as a handful of unconnected specks. We searched one such catalogue for specks that fit a single distant orbit.

## Methods
We linked one-night detections in NSC DR2 and found six from October 2018 that fit one orbit. We then predicted where the object should be in other public DECam images, looked there, and measured each position against Gaia stars. The fit includes the Sun, the eight planets and light-travel time, with 0.07 arcsec added to each error. A separate program, using a simpler Sun-and-planets model, gave the same orbit.

## Results
The object was found near the predicted place on 12 more nights, from December 2015 to December 2022. One orbit fits all 21 positions to 0.13 arcsec rms (chi-squared 30.1 for 36 degrees of freedom), and the largest miss is 0.32 arcsec. With any one night left out, the others predict it to 0.40 arcsec or better. In the four pairs shown, the object is at the centre on one night and that spot is empty on another. The images are lightly smoothed. On two other nights the view is poorer: a bright star and a detector trail lie near the object on 17 October 2018, and it is smeared on 26 December 2022. Both positions still fit the orbit.

## Discussion
The October and December 2019 images were searched over a wider area, because the orbit was still uncertain. The sightings from 2020 to 2022 are the stronger test. The weakest single position, one of two from December 2015, has a signal-to-noise of 4.5. We found no usable public DECam image after December 2022, and have not searched other telescopes' archives.

The size assumes a reflectivity of 0.04 to 0.15. We have not run the orbit forward over millions of years, so we don't say whether Neptune still disturbs it. A new image would be a useful further test.

AI (Claude) did the searching, measuring and drafting, directed by Paul Friend.

**Acknowledgements.** This uses data obtained by the Legacy Surveys (DECaLS, 2014B-0404), DELVE (2019A-0305) and DeROSITAS. DECam was built by the Dark Energy Survey collaboration. Cerro Tololo is part of NSF NOIRLab, operated by AURA.
