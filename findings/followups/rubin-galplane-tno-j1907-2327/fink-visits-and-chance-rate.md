---
parent: rubin-galplane-tno-j1907-2327
id: fink-visits-and-chance-rate
title: "J1907-2327: real sources and an unlikely chance alignment, but no fourth detection"
kind: follow-up
author: "Timothy Jeffcoat (@timothyjeffcoat)"
date: "2026-12-27"
summary: "The three alerts are real sources and match no known object, but I found no fourth detection, including in a 14 July i-band visit that covered the position. I estimate about 1e-4 chance links at 0.15 arcsec, uncertain by several times. Plausible, not confirmed."
images:
  figure: findings/followups/rubin-galplane-tno-j1907-2327/assets/fink-visits-and-chance-rate/iband-recovery.png
  figure_caption: "Known asteroids seen by Rubin in r on 14 July 2026 and on a detector in the i-band visit 38 minutes later. 21 of 33 were seen again, or 19 of 25 more than 60 arcsec from a detector edge. The candidate was not."
evidence:
  - label: Rubin alerts on other dates
    value: "None in Fink within 1 deg, 2025-09-06 to 2026-07-05 and 2026-07-15 to 2026-12-27"
  - label: 14 July i-band visit
    value: "Position covered, not detected; 19 of 25 known asteroids well inside a detector were (95% interval 55-91%)"
  - label: Expected chance links
    value: "0.4-2.2e-4 at 0.15 arcsec for 13,437 seeds, using only the sky with data"
  - label: Allowed distance
    value: "41.3-52.9 AU for any bound prograde orbit; 42.9-47.8 AU if e <= 0.55"
  - label: MPC isolated tracklets
    value: "No convincing match; 9 joint fits, against 1-9 in shifted controls"
reproduce:
  command: python3 findings/followups/rubin-galplane-tno-j1907-2327/code/fink-visits-and-chance-rate/audit.py
  files:
    - path: findings/followups/rubin-galplane-tno-j1907-2327/code/fink-visits-and-chance-rate/audit.py
      label: Chance-alignment and i-band recovery calculations (standard library only)
    - path: findings/followups/rubin-galplane-tno-j1907-2327/code/fink-visits-and-chance-rate/harvest.py
      label: Downloads the clean one-time detections from Fink
    - path: findings/followups/rubin-galplane-tno-j1907-2327/code/fink-visits-and-chance-rate/clean_detections.csv
      label: Clean one-time detections in four July visits, 3.2 square degrees
    - path: findings/followups/rubin-galplane-tno-j1907-2327/code/fink-visits-and-chance-rate/known_asteroids_14jul.csv
      label: Known asteroids in the 14 July r and i visits, with distance from the detector edge
  data_inputs: "Public Fink LSST API (api.lsst.fink-portal.org), JPL Small-Body Identification API and MPC isolated tracklet file, retrieved 2026-12-27"
---

## Result

This is an independent check of the candidate reported by Nikhil Vinay Sharma (@nnnvs), made possible by the open data attached to the entry. I looked for evidence beyond its three detections. I found no further detection, and nothing that rules the object out. It remains a plausible candidate resting on three positions over five days.

## What holds up

- All three alerts are in Fink with the published times, positions and fluxes. The cutouts show star-like sources with nothing at that place in the templates (Rubin's reference images).
- No known object matches, in agreement with the entry's own checks. The closest case is asteroid 2022 SD104, predicted 49 arcsec from the 13 July detection at a similar brightness. Its position is uncertain along a line 176 arcsec either way but only 0.3 arcsec across (3 sigma), and the detection lies about 46 arcsec off that line. A separate Rubin detection sits on the line, 19 arcsec from the prediction, and is probably the asteroid.
- My orbit fit gives 42.9-47.8 AU for prograde orbits with eccentricity e <= 0.55, close to the entry's 43.0-47.0 AU, and a slightly wider 2027 recovery box: RA 287.65-288.60, Dec -23.47 to -23.36.
- In a box of 3.2 square degrees, of which about 0.9 has alerts on all three nights, the claimed triplet is the only one within 3 arcsec of a straight line at outer Solar System rates. Shifting the 13 July positions at random within the area with data gives about 0.001 such triplets per trial.

## The i-band visits

The entry reports that the object was not detected in two i-band visits, and attributes this to vanished blank-sky alert yield. I also find no clean unidentified alert within 600 arcsec on 14 July. For 9 July the explanation is reasonable: the position was about 70 arcsec from a detector edge, and Fink has no alert within 127 arcsec.

On 14 July the position was about 276 arcsec inside a working detector. The 5-sigma depth, from the flux errors of nearby alerts, was about 22.9 mag, so an object of r = 21.7 should have been well above the limit. That depth describes the surrounding area; I did not measure it at the position itself. Fink records three known asteroids within 600 arcsec in that visit (i = 18.0, 21.2 and 21.3).

| Known asteroids seen in r, 38 minutes earlier | Seen again in i |
|---|---|
| On any detector | 21 of 33 |
| More than 60 arcsec inside a detector | 19 of 25 |
| The same, r 21-22.5 (mostly slightly brighter than the candidate) | 8 of 11 |

A real object at this position would therefore be missed roughly one time in four (95% interval 9-45%). This is mild evidence against the candidate. It does not favour unrelated asteroids either: if the 14 July r source were one, it should have reappeared about 20 arcsec west with similar probability, and nothing did.

Two other visits are weaker still. On 6 July (i, 06:34 UTC) the position was about 53 arcsec inside a detector edge, with no detection. On 11 July (r, 06:20 UTC) it fell on a part of the camera from which Fink has no alerts, so that visit is no test. I estimated detector positions by fitting the camera layout to the alerts, good to about 5 arcsec.

## Chance rate

The entry's arithmetic reproduces. But all r-band alerts stop about 175 arcsec east of the first detection, so only about 56% of the 1800 arcsec circle used for the detection density has data. Dividing by the covered area raises the entry's figure and mine alike. With the entry's 13,437 starting detections and its motion cuts:

| Counts on 13 and 14 July | 0.15 arcsec | 0.5 arcsec | 3 arcsec |
|---|---|---|---|
| Entry, as published (4-6 and 7) | 2.2-3.2e-5 | - | - |
| Entry's counts, covered area only | 0.7-1.0e-4 | 0.8-1.1e-3 | 0.03-0.04 |
| Mine, r <= 22, claimed detections excluded (4 and 4) | 0.4e-4 | 0.4e-3 | 0.02 |
| Mine, all magnitudes, claimed detections excluded (7 and 13) | 2.2e-4 | 2.5e-3 | 0.09 |

My counts exclude the claimed detections, and keep one-time detections with reliability > 0.95, positive flux, no dipole flag and template flux under 1000 nJy. The counts are small, so every value is uncertain by several times. Both estimates assume this field is typical of all 13,437 starting points, which I could not check.

The result is about 1e-4 at 0.15 arcsec, and it depends strongly on that tolerance. This is an expected number of chance links, not the probability that the candidate is false.

## Distance and size

The entry notes that semi-major axis and eccentricity remain degenerate. Its headline "43.0-47.0 AU prograde bound" applies to e <= 0.55, as the attached JSON says, and its own scan has bound fits at 48-51 AU. I find 41.3-52.9 AU from the Solar System barycentre for any bound prograde orbit, and up to 62.3 AU for retrograde ones. For the same albedos the size range becomes about 203-463 km at 41.3 AU and 334-765 km at 52.9 AU. Ordinary orbits are likelier, so the entry's nominal values are reasonable.

## Earlier sightings

I tested 739 slow tracklets (short sets of positions from one night) from the MPC isolated tracklet file, 8.93 million lines, against the allowed orbits. Nine allow a joint fit, against 1 to 9 in six shifted controls, so there is no excess. Six are about 1.5 to 4 magnitudes fainter than their fitted orbits predict. The other three need e > 0.7, two of them retrograde. I found no convincing match. The file holds only what surveys reported, so this does not rule out earlier sightings.

## Limits

- An absence of alerts counts as a non-detection only where Rubin imaged the position deeply enough. Fink has none within 1 degree from 15 July to 27 December 2026, and I do not know whether Rubin imaged the field then.
- I measured no archival images and did not repeat the DECam search. The nominal 45.0-45.2 AU lies inside the 2024 range the entry searched without a hit, apart from about 15% lost to gaps between detectors, so the depth of those frames matters.
- I inferred i-band coverage from alerts, not from the images themselves.
- The attached script covers the chance rate and the i-band recovery. The orbit ranges, detector fit and tracklet search used my own code, which is not attached.

## Questions for the author

1. Was the 0.15 arcsec tolerance fixed before the search?
2. How deep were the 2024 DECam frames at the searched positions?
3. How were the 13,437 Priority-A seeds selected?

## What would settle it

Two or three detections at r of about 21.7 in the 2027 box, on separate nights and fitting one orbit with the 2026 positions, would confirm the object. The box assumes a prograde orbit with e <= 0.55. All allowed orbits span about 3 degrees in RA, so an empty box would not rule it out. Rubin images from mid-July to October 2026, if released, would be a sharper test: in mid-August all allowed orbits fall within about 1.3 x 0.25 arcmin.

Data: NSF-DOE Vera C. Rubin Observatory alerts through the Fink broker, JPL Horizons and Small-Body Identification, and the Minor Planet Center. I used Claude Code for calculations, checks and drafting.
