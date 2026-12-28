---
id: siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate
name: "Four 2004 Siding Spring tracklets linked into a distant, retrograde, near-parabolic object"
short_description: "Four orphaned 2004 sightings link into a probable Oort cloud comet, 8 au from the Sun and orbiting backwards"
claim: "Candidate linkage: four Siding Spring Survey (E12) tracklets of 2004 Mar 17 to Apr 24 in the MPC Isolated Tracklet File (4F40F85, 4F40FD3, 4F000C8, 4H42A71; 20 positions) fit one orbit with q 7.68 au, e 1.000 +/- 0.006 and i 144.5 deg to 0.77 arcsec rms, and stacked LONEOS images of 2004 Mar 28 show a source 1 arcsec from the predicted place at S/N 7.6. Probably a long-period comet: the eccentricity is consistent with 1, so this is no evidence of an unbound or interstellar orbit, and the linkage is not confirmed by the Minor Planet Center."
claim_type: link
kind: long-period-comet-candidate
uat:
  - Long period comets
  - Oort cloud objects
  - Astrometry
  - Orbit determination
moving: true
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-26"
viewer: solar-orbit
images:
  cutout: "findings/assets/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/cutout.webp"
  cutout_label: "LONEOS, four 45 s exposures stacked along the predicted motion, 2004-03-28 (S/N map, N up, E left)"
  crosshair: true
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 187.67901
  dec_deg: -28.98829
  epoch_mjd: 53092.34
identifiers:
  - "4F40F85 (MPC Isolated Tracklet File, E12)"
  - "4F40FD3 (MPC Isolated Tracklet File, E12)"
  - "4F000C8 (MPC Isolated Tracklet File, E12)"
  - "4H42A71 (MPC Isolated Tracklet File, E12)"
summary_rows:
  - label: "linked sightings"
    value: "20 positions on 4 nights"
    dim: "Siding Spring Survey, 38-day arc"
  - label: "perihelion distance"
    value: "7.680 au"
    dim: "+/- 0.006; perihelion 2002-12-27"
  - label: "eccentricity"
    value: "0.9997"
    dim: "+/- 0.0057, consistent with 1"
  - label: "inclination"
    value: "144.54 deg"
    dim: "retrograde"
  - label: "distance when seen"
    value: "8.2 au from the Sun"
    dim: "magnitude 18.1 to 20.1"
  - label: "independent detection"
    value: "LONEOS 2004-03-28, S/N 7.6"
    dim: "0 of 3,328 random places as strong"
viewer_data:
  export_pill: "q 7.68 au, e 1.000 +/- 0.006, i 144.5 deg, seen in 2004"
  default_r_au: 8.2
  dots:
    - [189.67000, -29.98249, 8.16]
    - [189.49739, -29.90223, 8.16]
    - [188.35584, -29.34434, 8.17]
    - [187.67901, -28.98829, 8.18]
    - [182.94341, -25.88668, 8.24]
    - [180.18519, -23.34557, 8.29]
reproduce:
  command: "python3 findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/recompute.py"
  files:
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/recompute.py
      label: "Recomputes the quoted counts, arc, scatter and orbit numbers from the tables (standard Python only)"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/positions.csv
      label: "The 20 Siding Spring positions and the 2 LONEOS stack positions, with their distance from the orbit"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/orbit.json
      label: "The orbit: elements with 1-sigma errors, state vector and covariance"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/identification_links.json
      label: "The link as submitted to the Minor Planet Center (tracklets and orbit)"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/checks.csv
      label: "Every control and null test quoted, with the script that ran it"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/nbody.py
      label: "Orbit fit with the pull of the planets"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/capt.py
      label: "Search of the unlinked file for bound orbits tilted more than 60 degrees"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/lstack2.py
      label: "LONEOS stacking along the predicted motion"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/lcheck.py
      label: "Trial-motion and random-area tests of the LONEOS detections"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/refine.py
      label: "Orbit refit with the LONEOS positions"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/known.py
      label: "Known comets and unusual asteroids wound back to 2004"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/known2004_refresh.py
      label: "Orbital-plane check against the MPC files of 2026-12-27"
    - path: findings/code/siding-spring-2004-tracklets-linked-distant-retrograde-comet-candidate/wise_neighbour_check.py
      label: "Test of the catalogued galaxy 4.7 arcsec from the LONEOS position"
  repo: null
  data_inputs: "MPC Isolated Tracklet File (file of 2026-12-27); LONEOS survey images from the NASA PDS Small Bodies Node (gbo.ast.loneos.survey, nights 040328 and 040515); Pan-STARRS1 DR2 reference stars; MPC comet and orbit files; JPL Small-Body Database; IMCCE SkyBoT"
credit:
  observed_by: "Siding Spring Survey (E12); LONEOS (699)"
  measured_by: "Siding Spring Survey (tracklet astrometry, from the MPC Isolated Tracklet File); LONEOS stack positions by Matthew Adkisson"
  found_by: "First observed by the Siding Spring Survey in March 2004; linked by Matthew Adkisson"
data:
  survey: "MPC Isolated Tracklet File, LONEOS"
  release: "ITF file of 2026-12-27; LONEOS PDS4 archive (lois_3_2_0_beta)"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["MPC comet orbit files (2026-12-27)", "MPCORB (2026-12-27)", "JPL Small-Body Database, comets (2026-12-26)", "IMCCE SkyBoT", "MPC Isolated Tracklet File (2026-12-27)", "Skydex findings (repository copy of 2026-12-27)"]
  result: "No match. On 2026-12-26 all MPC and JPL comets with usable orbits and 30,056 MPCORB asteroids with inclination above 60 deg, e above 0.7 or a above 5 au were propagated to 2004: none within 3 deg. In the files of 2026-12-27 no comet shares the orbital plane; asteroids 2016 XK24 and 2022 HB5 do, but with perihelion distances of 1.3 and 3.5 au and perihelia 145 and 71 deg away. SkyBoT lists no known object at the LONEOS positions. All four tracklets are still unlinked in the ITF of 2026-12-27. Skydex: no entry names these tracklets and none of 14,419 posted orbits shares the plane and node. Not checked: unpublished identifications, MPChecker."
reported_to: "Minor Planet Center: ITF identification uploaded 2026-12-26 15:27 UTC (no submission ID was issued) and Helpdesk ticket MPCHLP-7789; pending"
---

## Plain-language summary
Four faint sightings made by the Siding Spring Survey in 2004 were never tied to any known object. They fit a single path: a body about 8 times the Earth-Sun distance away, travelling backwards around the Sun on a nearly open orbit, most likely a comet from the Oort cloud that was never catalogued. An independent set of images from the LONEOS survey shows it where that path says it should be.

## Introduction
The Minor Planet Center keeps millions of single-night sightings that no orbit explains. Linking searches normally assume ordinary orbits, so a distant object on a steep, backwards path can sit there for decades.

## Methods
We searched the unlinked file for groups of tracklets that fit bound orbits tilted by more than 60 degrees, with rules fixed before the real data were examined; 4,624 of 5,053 planted fakes were recovered and a scrambled control gave no false group. The orbit is a least-squares fit with planetary perturbations. To test it, we took public LONEOS images of 2004, solved their positions from star patterns, removed the fixed sky and stacked each night along the predicted motion.

## Results
| Night (UTC) | Source | Positions | Result |
|---|---|---|---|
| 2004-03-17 | Siding Spring 4F40F85 | 4 | largest distance from orbit 1.7 arcsec |
| 2004-03-18 | Siding Spring 4F40FD3 | 4 | largest distance from orbit 1.4 arcsec |
| 2004-03-24 | Siding Spring 4F000C8 | 8 | largest distance from orbit 1.6 arcsec |
| 2004-03-28 | LONEOS stack | 1 | S/N 7.6, 0.8 arcsec from the orbit |
| 2004-04-24 | Siding Spring 4H42A71 | 4 | largest distance from orbit 1.4 arcsec |
| 2004-05-15 | LONEOS stack | 1 | S/N 4.6, 0.4 arcsec from the orbit |

The 20 Siding Spring positions fit to 0.77 arcsec per coordinate; leaving out any one night, the other three predict it to about 1.2 sigma, and no orbit tilted by less than 60 degrees fits. The orbit has q = 7.680 +/- 0.006 au, e = 0.9997 +/- 0.0057, i = 144.54 deg, with perihelion on 2002-12-27. On 2004-03-28 the LONEOS stack shows a source 1 arcsec from the place predicted by the Siding Spring orbit alone, at S/N 7.6 and about magnitude 19.4; none of 3,328 random places is as strong, and of 441 trial motions the signal peaks at the predicted one.

## Discussion
- **Not interstellar:** the eccentricity is within one sigma of 1, so the data cannot say whether the orbit is bound. A 38-day arc at 8 au never could.
- **Weaker evidence:** the 2004-05-15 LONEOS signal is only S/N 4.6 (about 1 in 5,000 random areas matches it). On 2004-04-16 a dead detector column covers the predicted place.
- **Nearby galaxy:** NED lists WISEA J123043.13-285921.9 4.7 arcsec from the 2004-03-28 LONEOS position. It cannot be the detection: the object moved 49 arcsec across the four exposures and the signal follows it, the galaxy is only 1.6 sigma in the fixed-sky image, and fixed sources are subtracted before stacking.
- **Not recovered in 2006:** Sloan images cover half the predicted area and our Spacewatch search was too shallow at the expected brightness, so this says little.
- **No activity test:** we have not checked the images for a coma, so "comet" rests on the orbit alone.
- **Credit:** the observations are the Siding Spring Survey's. Under the Minor Planet Center's rules, discovery credit follows the earliest reported observation.
- **Decisive test:** Minor Planet Center processing of the linkage, or the object in another archive from 2003 to 2006.
