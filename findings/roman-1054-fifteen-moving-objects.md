---
id: roman-1054-fifteen-moving-objects
name: "15 faint moving objects toward the Milky Way's center"
batch_count: 15
short_description: "15 faint specks, probably asteroids, crossing Roman's view of the Milky Way's center"
claim: "15 moving objects of F146 magnitude 23.3 to 24.2 (AB) are seen in 7 to 22 public Roman images each on 2026-09-29 and 30, moving 27 to 57 arcsec per hour. No catalogued orbit was found to match them. Each was seen on one night only, so none has an orbit, and all are candidates."
claim_type: new discovery
kind: moving-object-tracklet
uat:
  - Main belt asteroids
  - Small Solar System bodies
moving: true
discoverer: "Daniel Murphy (@spulet)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/roman-1054-fifteen-moving-objects/lead.webp
  cutout_label: "Object 15, Roman F146: 12 images added along its path, stars removed"
  fov_arcsec: 6
  crosshair: false
coords:
  ra_deg: 267.886997
  dec_deg: -29.403587
  epoch_mjd: 61312.95221
identifiers: ["own labels: unmatched 1 to 5, 8, 10 to 12 and 14 to 19"]
summary_rows:
  - label: objects
    value: "15, one night each"
    dim: "2026-09-29 to 30, 1.4 to 5.2 hours each"
  - label: speed
    value: "27 to 57 arcsec/h"
  - label: magnitude (F146, AB)
    value: "23.3 to 24.2"
  - label: left out
    value: "5 of 20"
    dim: "3 too weak or doubtful, 2 probably known asteroids"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1054-fifteen-moving-objects/chart15.csv", "x": "east", "y": ["uncatalogued", "catalogued"]}
    mode: "scatter"
    x_label: "Motion toward the east (arcsec per hour)"
    y_label: "Motion toward the north (arcsec per hour)"
    series:
      - label: "The 15 objects"
        style: points
        points:
          [[32.1, 6.72], [27.37, -0.44], [38.08, 4.29], [31.5, 5.77], [55.72, -6.21], [55.38, 12.14], [51.05, -3.2], [36.05, -0.41],
           [37.98, 4.71], [49.98, 16.94], [42.93, -7.86], [43.99, -5.53], [37.66, 4.34], [32.65, 2.69], [29.71, 6.92]]
      - label: "Catalogued asteroids, same images"
        style: points
        points:
          [[33.61, 1.04], [31.95, -3.13], [68.71, 0.88], [50.82, 3.41], [37.93, 7.82], [45.1, 3.64], [28.81, 2.9], [43.87, 1.78],
           [55.02, -18.41], [48.27, 10.93], [37.96, 1.69], [37.96, 0.43], [33.61, 3.04], [46.14, -0.65], [69.42, 5.61], [69.2, 5.61],
           [40.21, 3.99], [52.93, 2.22], [53.24, 2.26], [41.15, 19.62], [71.53, 8.68], [27, -3.41], [52.6, 18.51], [29.4, 4.75],
           [33.06, 4.21], [43.14, 10.16], [35.67, -1.87], [57.38, 20.4], [44.99, 2.4], [32.82, 8.03], [36.52, 2.13], [41.66, 5.81],
           [24.97, -2.8], [37.32, 3.35], [38.97, 7.48], [41.85, 4.43], [35.3, 6.17], [60.22, -12.24], [32.13, 0.6], [32.2, 0.61],
           [38.79, -1.52], [42.56, 4.03], [40.87, 3.47], [23.7, -2.84], [50.99, -0.13], [40.05, 1.95], [44.46, 3.78], [30.13, 3.35],
           [23.32, -2.68], [30.7, -1.92], [53.74, 6.98], [58.7, 4.05], [33.59, 7.75], [66.8, 5.39], [47.49, 3.67], [50.88, 7.94],
           [35.35, 1.25], [46.75, 1.39], [39.85, -0.1], [44.32, -7.21], [51.57, 9.04], [50.43, -1.25], [36.11, 5.19], [31.24, -0.58],
           [34.66, -0.69], [38.24, 3.8], [27.76, 4.02], [25.12, -5.48], [65.05, 12.2], [39.66, 10.51], [43.03, 1.76], [47.63, 4.81],
           [77.17, -0.56], [36.24, 3.56], [62.1, -1.65], [67.89, 5.65], [48.78, 4.83], [55.34, 7.42], [42.93, 2.27]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-1054-fifteen-moving-objects/chart15.csv
      label: The numbers in the chart
    - path: findings/code/roman-1054-fifteen-moving-objects/objects.csv
      label: "The 15 objects: place, motion, brightness and checks"
    - path: findings/code/roman-1054-fifteen-moving-objects/positions.csv
      label: "Every position, with its Roman image"
    - path: findings/code/roman-1054-fifteen-moving-objects/left-out.csv
      label: "The 5 left out, and why"
  repo: null
  data_inputs: "Public Roman images and source lists, program 1054, F146, 2026-09-29 to 30"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, commissioning program 1054 'CAR-910 Early GBTDS observations' (PI Thomas Barclay), served by STScI"
  measured_by: "this analysis, from the Roman project's own source lists"
  found_by: "a search directed by Daniel Murphy"
data:
  survey: "Roman Space Telescope, Wide Field Instrument, F146"
  release: "public archive (stpubdata), as of December 2026"
  usage_rules: "public"
known_check:
  date: "2027-01-01"
  sources: ["MPC orbit catalog of 1.6 million objects, as seen from Roman (2027-01-01)", "MPC isolated tracklet file, 25 days either side (2027-01-01)", "Skydex (2027-01-01)"]
  result: "No confident match. Six well-known asteroids in the same images land within 2 arcsec of their catalogue places. Asteroids with poorly known orbits were searched up to 3 degrees away: two of the 20 objects probably match one and were left out, and object 1 could be 2022 QM286 (1.4 degrees away, similar motion), which may be chance. The tracklet file holds nothing in this crowded area. Other moving objects posted from these images are far slower."
reported_to: "not yet"
---

## Plain-language summary
While Roman stared at the crowded center of the Milky Way, small bodies in our own solar system drifted through the picture. These 15 match no known asteroid, but one night is too short to know their orbits.

## Introduction
Roman watched these fields in September 2026 to practice its planet survey. Other moving objects from the same images, much slower and farther away, were posted by Gioele Cerati (`gct-roman-bulge-tnos`), Henry Paradiz and James Guillochon.

## Methods
Sources in Roman's public lists that appear at a new place in each image were joined into straight paths and compared with every catalogued orbit, as seen from Roman. For each object, up to 12 images were then added along its path with the steady stars removed, and again along a reversed path as a control. Analysis and writing were done with Super Intelligence (SI) assistance.

## Results
Every object shows a short trail at its expected place, 7 to 28 times the usual noise, against at most 3.4 on the reversed paths. The positions follow straight paths to about 0.1 arcsec or better. They move like the catalogued asteroids in the same images, so most are probably ordinary main-belt asteroids.

## Discussion
Distances are unknown, and the objects may be lost: a few hours do not allow a useful prediction for later dates. Some may be known asteroids with poor orbits. In the added image of object 17, a stray spot elsewhere scores almost as high as the object. Three weak or doubtful objects and two probable known asteroids were left out and are listed in `left-out.csv`. Sightings on a second night would help most.

## Corrections
