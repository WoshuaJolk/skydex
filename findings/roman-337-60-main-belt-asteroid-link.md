---
id: roman-337-60-main-belt-asteroid-link
name: "337-60"
short_description: "One asteroid hiding behind ten sets of unidentified sightings since 2007"
claim: "Ten unidentified one-night sightings in the Minor Planet Center's file (2007 to 2026) and positions from Roman (October 25, 2026) and Rubin (October 30, 2026) fit a single main-belt orbit, a = 2.864 au, with a typical offset of 0.5 arcsec over 19 years. It matches no asteroid in the Center's catalog. It is a candidate link, not yet confirmed."
claim_type: link
kind: asteroid
uat:
  - Main belt asteroids
  - Small Solar System bodies
moving: true
discoverer: "Daniel Murphy (@spulet)"
discovered_date: "2026-12-25"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/roman-337-60-main-belt-asteroid-link/image1.webp
      label: "Roman F062, 2026-10-25 03:55 UTC"
      crosshair: [0.703, 0.418]
    - src: findings/assets/roman-337-60-main-belt-asteroid-link/image2.webp
      label: "Roman F087, 2026-10-25 06:09 UTC"
      crosshair: [0.297, 0.582]
  fov_arcsec: 14
coords:
  ra_deg: 337.12665
  dec_deg: -8.297592
  epoch_mjd: 61338.20139
identifiers: ["337-60 (own label)", "7T89262", "7U9CA43", "TTAC8A3", "TV884CE", "P10ESJY", "P10Fk77", "P110h81", "P11ksFQ", "CER8GV2", "P22pOSz"]
summary_rows:
  - label: nights
    value: "12, in six seasons"
    dim: "October 7, 2007 to October 30, 2026"
  - label: orbit
    value: "a 2.864 au, e 0.073, i 1.24 deg"
    dim: "main belt; one turn in 4.85 years"
  - label: typical offset from the orbit
    value: "0.5 arcsec per axis"
    dim: "39 positions; largest 2.0 arcsec"
viewer_data:
  el: {a: 2.8641155, e: 0.0734717, i: 1.240831, node: 217.544871, peri: 172.892320, M0: 328.015604, n: 0.2033370, epoch: 2461338.7022}
  obs_jd: [2454380.84, 2454391.81, 2456208.91, 2456234.84, 2458075.0, 2458095.78, 2458984.96, 2459465.82, 2461289.77, 2461293.88, 2461338.7, 2461343.52]
reproduce:
  command: "python findings/code/roman-337-60-main-belt-asteroid-link/check_orbit.py"
  files:
    - path: findings/code/roman-337-60-main-belt-asteroid-link/check_orbit.py
      label: "Fits one orbit to every sighting, with the pulls of the planets"
    - path: findings/code/roman-337-60-main-belt-asteroid-link/sightings.csv
      label: "All 39 positions, with telescope and label"
    - path: findings/code/roman-337-60-main-belt-asteroid-link/roman-images.csv
      label: "Position in each of 27 Roman images, and where the spacecraft was"
    - path: findings/code/roman-337-60-main-belt-asteroid-link/orbit.csv
      label: "The orbit the check starts from"
  repo: null
  data_inputs: "Minor Planet Center isolated tracklet file; public Roman program 1020 source lists; public Rubin alerts of 2026-10-30"
credit:
  observed_by: "Mount Lemmon Survey (G96), Pan-STARRS 1 and 2 (F51, F52), Rubin Observatory (X05), and NASA Nancy Grace Roman Space Telescope, commissioning program 1020 'CAR-168: Backgrounds' (PI Thomas Barclay), served by STScI"
  measured_by: "The observers above for the ground sightings; this analysis for the link and the use of Roman's source lists"
  found_by: "First seen by the Mount Lemmon Survey on October 7, 2007. Linked in a search directed by Daniel Murphy"
data:
  survey: "MPC isolated tracklet file, Roman WFI, Rubin alerts"
  release: "Tracklet file of 2027-01-01; public Roman files, read December 2026"
  usage_rules: "public"
known_check:
  date: "2027-01-01"
  sources: ["MPC orbit catalog of 1.6 million objects (2027-01-01)", "MPC isolated tracklet file (2027-01-01)", "IMCCE SkyBoT, two dates (2027-01-01)", "Skydex (2027-01-01)"]
  result: "No catalogued orbit matches: the nearest asteroid on October 25, 2026 is about 0.011 au away. All 36 ground positions are still in the file of unidentified sightings, and none of their labels appears in Skydex. SkyBoT lists nothing within 1 arcmin in November 2017. Reports sent privately to the Center cannot be seen."
reported_to: "not yet"
---

## Plain-language summary
Telescopes have caught the same asteroid on and off since 2007, and nobody had joined the dots. Roman's sharp images in October 2026 gave the clue that ties them together.

## Introduction
The Minor Planet Center keeps a public file of moving objects seen on one night and never identified. Joining several of them into one orbit turns loose sightings into a real, trackable asteroid.

## Methods
An asteroid found in 27 Roman images was linked to unidentified sightings from September 2026 and to a Rubin alert pair, and the orbit was then followed back through the whole file. The same search at seven shifted places found nothing within 5 arcsec. A second, separately written program (`check_orbit.py`) fitted the orbit again. Analysis and writing were done with Super Intelligence (SI) assistance.

## Results
One orbit fits all 39 positions from 12 nights, with a typical offset of 0.5 arcsec per axis and a largest of 2.0. Once the 2020 and 2021 sightings and one from December 2017 were in, the orbit predicted the November 2017 place to 0.2 arcsec and the 2007 places to about 1 arcsec. It is an ordinary main-belt asteroid.

## Discussion
Other telescopes saw it before Roman did, so this is a link and not a first sighting. The 2007 and 2012 positions are the roughest. The orbit leaves out the small pulls of other asteroids, and the Minor Planet Center would fit its own. Its acceptance of the link, or a new sighting at the predicted place, would settle it.

## Corrections
