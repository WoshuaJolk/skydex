---
id: annwn
name: Annwn
short_description: A 95-180 km icy world just beyond Neptune that laps the Sun four times for every five of Neptune's
claim: A trans-Neptunian object candidate that we could not find in any list checked on 2 January 2027, measured 14 times on 12 nights between September 2017 and January 2022 in public DECam images. One orbit fits every position to 0.09 arcsec rms (barycentric a 34.819 AU, e 0.1295, i 3.236 deg, q 30.31 AU). In a 300,000-year simulation it stays in the 5:4 resonance with Neptune. Two of the images come from another team's own programme, and they may have noticed it already without publishing it.
claim_type: new discovery
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Resonant Kuiper belt objects, Astrometry]
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2027-01-02'
viewer: solar-orbit
coords: {ra_deg: 42.8790908, dec_deg: 13.2547083, epoch_mjd: 59166.150434}
identifiers: [PF27A01]
summary_rows:
- label: orbit
  value: a 34.819 AU, e 0.1295, i 3.236 deg
  dim: barycentric, epoch 2019-10-18, closest to the Sun 30.3 AU, farthest 39.3 AU
- label: arc
  value: 4.4 yr (September 2017 to January 2022)
  dim: 14 positions on 12 nights, 0.09 arcsec rms
- label: brightness
  value: r about 23
  dim: H_r about 7.8, or 95-180 km for reflectivity 0.15 to 0.04
- label: link to Neptune
  value: 5:4 resonance
  dim: held for 300,000 years in the best orbit and 12 variations of it
images:
  cutouts:
  - src: findings/assets/annwn/2020-11-13.webp
    label: DECam VR, 13 November 2020, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2020-11-13_same_spot.webp
    label: DECam VR, 14 November 2020, same sky, object gone
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2018-10-03.webp
    label: DECam g, 3 October 2018, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2018-10-03_same_spot.webp
    label: DECam g, 5 October 2018, same sky, empty
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2018-09-08.webp
    label: DECam g, 8 September 2018, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2018-09-08_same_spot.webp
    label: DECam r, 7 September 2018, same sky, empty (another filter, shallower)
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2022-01-31.webp
    label: DECam r, 31 January 2022, object at centre
    crosshair: [0.5, 0.5]
  - src: findings/assets/annwn/2022-01-31_same_spot.webp
    label: DECam i, 28 January 2022, same sky, centre empty (another filter; the faint dot nearby is a different source)
    crosshair: [0.5, 0.5]
  fov_arcsec: 24
viewer_data:
  export_pill: Icy world in step with Neptune
  el: {a: 34.721784, e: 0.1266866, i: 3.236478, node: 158.837531, peri: 313.077989, M0: 303.727457, n: 0.00481727, epoch: 2458774.50}
  obs_jd: [2458018.850193, 2458070.685783, 2458367.859865, 2458369.772901, 2458394.733334, 2458396.692417, 2458397.676917, 2458435.721767, 2459166.650434, 2459167.656569, 2459607.548640, 2459607.558970, 2459610.550710, 2459610.563081]
credit:
  observed_by: DECam on the Blanco 4 m at Cerro Tololo. DECaLS (2014B-0404, PIs David Schlegel and Arjun Dey), 8 positions. Programme 2020B-0300 (PI Sheppard), 2 positions. Programme 2019A-0308 (PI Ian Dell'Antonio), 4 positions.
  measured_by: NSC DR2 (Nidever et al. 2021) for the first detections. Paul Friend, with AI assistance, for all 14 positions listed here, measured from the images against Gaia stars.
  found_by: Paul Friend, with AI assistance from Claude (Anthropic)
data:
  survey: NOIRLab Source Catalog DR2, NOIRLab Astro Data Archive, Gaia
  release: Public archive data, retrieved 2 January 2027
  usage_rules: Public research data, with attribution to the observers, facilities and archives
known_check:
  date: '2027-01-02'
  sources: [MPC Distant list, MPC Isolated Tracklet File, MPC observation database (public copy at LIneA), SkyBoT, Skydex pages and comments, OrbitSift/GCT list, "Huang et al. DECam candidates", GitHub, MPML archive search]
  result: No match on 2 January 2027. The nearest unrelated sighting in the Isolated Tracklet File is 109 arcsec from its path. Reports that the MPC has not processed or has rejected are not public, and neither are unpublished finds by the teams who took the images.
reported_to: Not reported to the Minor Planet Center as of 2 January 2027.
reproduce:
  command: python3 findings/code/annwn/fit.py
  data_inputs: astrometry.csv holds every position used, with its exposure, detector (CCDNUM) and programme. The images are public at the NOIRLab Astro Data Archive.
  files:
  - {path: findings/code/annwn/astrometry.csv, label: All 14 positions}
  - {path: findings/code/annwn/fit.py, label: Orbit fit and night-by-night predictions}
  - {path: findings/code/annwn/start.json, label: Starting orbit}
  - {path: findings/code/annwn/results.json, label: Fit results}
  - {path: findings/code/annwn/resonance.py, label: Neptune resonance test}
  - {path: findings/code/annwn/resonance_start.json, label: Orbits used in the resonance test}
---

## Plain-language summary
Annwn, our unofficial nickname after the Welsh otherworld, is a small icy world just beyond Neptune. It was recorded in public telescope pictures between 2017 and 2022, and on 2 January 2027 we could find no record of anybody listing it. It seems to move in step with Neptune, going round the Sun four times while Neptune goes round five times.

## Introduction
Survey telescopes photograph the same sky many times for other purposes. An object this far away shifts only a little each night, so it can sit in their public catalogues as a handful of unconnected specks. We searched one such catalogue for specks that fit a single distant orbit.

## Methods
We linked one-night detections in NSC DR2 from September and October 2018. We then wrote down where the object should be on 3 and 4 October 2018, before opening those images. Each new sighting narrowed the prediction for the next, in 2018, 2020, 2017 and 2022. Positions were measured against Gaia stars. The fit includes the Sun, the eight planets and light-travel time, with 0.07 arcsec added to each error. For the resonance test we followed the best orbit and 12 variations for 300,000 years with the Sun and the four giant planets.

## Results
One orbit fits all 14 positions to 0.09 arcsec rms (chi-squared 7.8 for 22 degrees of freedom), and the largest miss is 0.18 arcsec. With any one night left out, the others predict it to 0.21 arcsec or better. The clearest images, from 13 and 14 November 2020, have signal-to-noise of 34 and 27.

In the four pairs shown, the object is at the centre on one night and that spot is empty on another. The images are lightly smoothed.

In all 13 simulated orbits the angle that describes the 5:4 resonance swings between about 130 and 230 degrees instead of circulating, and the object never comes closer to the Sun than about 30.2 AU.

## Discussion
The 2020 images were taken by programme 2020B-0300 (PI Sheppard). The object is bright in them, so that team may have found it first. If so, the credit is theirs and we will correct this page.

The 4 October 2018 image was our main planned test, but it was too shallow to decide. The object was clear on 3 October, where the catalogue had nothing. Two positions are weak, from 22 September 2017 (signal-to-noise 4.8) and 13 November 2018 (4.3). We left out five sightings: the faint hint on 4 October, one blended with a star on 7 September 2018, one near a detector edge on 6 October 2018, and two on 29 January 2022 that sit on a faint fixed source and fitted badly.

The size assumes a reflectivity of 0.04 to 0.15. The resonance has been tested over 300,000 years only. We have not looked for images after January 2022 or in other telescopes' archives.

AI (Claude) did the searching, measuring and drafting, directed by Paul Friend.

**Acknowledgements.** This uses data obtained by the Legacy Surveys (DECaLS, 2014B-0404) and programmes 2020B-0300 and 2019A-0308. DECam was built by the Dark Energy Survey collaboration. Cerro Tololo is part of NSF NOIRLab, operated by AURA.
