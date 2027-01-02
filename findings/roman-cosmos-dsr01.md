---
id: roman-cosmos-dsr01
name: "DSR01"
short_description: "A faint candidate object about 41 au from the Sun, on two dates in Roman's COSMOS images"
claim: "DSR01 is a candidate trans-Neptunian object of about AB 25.8 in public Roman images of 7 and 15 December 2026. If both dates show the same object, it is 38 to 44 au from the Sun. We found no earlier report of it. Nobody else has confirmed it, and the shape of its orbit is unknown."
claim_type: candidate-detection
status: candidate
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Devanshi Singh (@devanshi-s04)"
discovered_date: "2026-12-29"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/roman-cosmos-dsr01/2026-12-15-there.webp
      label: "15 Dec 2026, images added along its path"
    - src: findings/assets/roman-cosmos-dsr01/2026-12-15-gone.webp
      label: "The same sky on 7 Dec"
    - src: findings/assets/roman-cosmos-dsr01/2026-12-07-there.webp
      label: "7 Dec 2026, images added along its path"
    - src: findings/assets/roman-cosmos-dsr01/2026-12-07-gone.webp
      label: "The same sky on 15 Dec"
  fov_arcsec: 4.8
  scale_label: "4.8 arcsec across, north up, east left"
  crosshair: false
coords:
  ra_deg: 150.170524
  dec_deg: 2.138608
  epoch_mjd: 61389.34724
identifiers: [DSR01]
summary_rows:
  - label: distance
    value: "38-44 au from the Sun"
    dim: "if the two dates, 8 days apart, show one object"
  - label: orbit tilt
    value: "9-11 degrees"
    dim: "size and shape of the orbit not known"
  - label: brightness
    value: "about AB 25.8"
    dim: "uncertain by about 0.2; roughly 40-75 km wide if it reflects 4-15% of the light"
  - label: seen in single images
    value: "10 of 13 on 15 Dec, 8 of 9 on 7 Dec"
    dim: "above 3 sigma; at most 2 at 40 places beside it"
viewer_data:
  dots:
    - [150.170524, 2.138608, 41.0]
reproduce:
  command: python3 findings/code/roman-cosmos-dsr01/verify.py
  files:
    - path: findings/code/roman-cosmos-dsr01/verify.py
      label: Rechecks the detections, motion and distance (Python 3, no packages)
    - path: findings/code/roman-cosmos-dsr01/positions.csv
      label: The 16 positions behind the distance, with Roman's own location
    - path: findings/code/roman-cosmos-dsr01/images.csv
      label: Signal in every Roman image that covers it, 7, 8 and 15 December
    - path: findings/code/roman-cosmos-dsr01/controls.csv
      label: The same measurements beside it and with shuffled times
    - path: findings/code/roman-cosmos-dsr01/same_tests_15_december.csv
      label: The same tests on 15 published objects and 14 false detections
    - path: findings/code/roman-cosmos-dsr01/search_scores.csv
      label: Every detection of the real and mirrored searches
    - path: findings/code/roman-cosmos-dsr01/rules.md
      label: Rules, later changes and results
  repo: null
  data_inputs: "Public Roman WFI level-2 images of COSMOS, programs 1091, 1095 and 1049, from MAST (names in the tables); JPL Horizons positions of Roman"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, programs 1049, 1091 and 1095"
  measured_by: "Devanshi Singh with Claude (Anthropic)"
  found_by: "Devanshi Singh with Claude (Anthropic)"
data:
  survey: Roman WFI commissioning images
  release: Public level-2 images at MAST, December 2026
  usage_rules: Public data
known_check:
  date: "2027-01-02"
  sources:
    - Minor Planet Center orbit catalogue, 1.6 million orbits, 1 January 2027
    - Minor Planet Center file of unlinked detections, 1 January 2027
    - Skydex, every table and page, by place and date, 2 January 2027
    - Skydex, 2,300 orbits of distant objects, carried to 15 December 2026
  result: "No match. The nearest catalogued object is 184 arcsec away, and none within 30 arcmin has a similar motion. The nearest distant-object orbit on Skydex is 35 arcmin away."
reported_to: "not yet"
---

## Plain-language summary

DSR01 is a faint dot that creeps across Roman's pictures of a well-studied patch of sky called COSMOS. We see it on 15 December 2026 and eight days earlier, and each place is empty on the other date. Its motion suggests it is about 41 times as far from the Sun as the Earth is, beyond Neptune. It is a candidate, not a confirmed discovery.

## Introduction

@sfjc, @pmcao, @obergnick, @KammaKamma and others have found distant objects in these images. Adding the images along the paths such objects can take reaches fainter ones.

## Methods

Roman program 1091 took 84 exposures of the field over 4.9 hours on 15 December. We removed everything that stays in place and added the exposures along every path that a bound orbit from 28 to 200 au allows. The same search with the motion mirrored, a direction no such orbit takes, shows what chance can do.

We then downloaded the original images again and measured DSR01 with new code, using tests from earlier Skydex entries: each image measured where the *other* images place the object, 40 places and 120 paths beside it, a fixed place against a straight line, and the same sky on other dates. Fifteen published objects and the 14 strongest mirrored detections took the same tests.

## Results

| | 15 December | 7 December |
|---|---|---|
| Images above 3 sigma | 10 of 13 | 8 of 9 |
| Most at 40 places beside it | 2 | 2 |
| Signal added along the path | 16.8 | 10.8 |
| Best of 120 displaced paths | 6.6 | 7.6 |
| Detectors | 2 | 3 |
| Same sky on other dates | empty | empty |

**Search.** DSR01 scored 15.4. The strongest of 407 mirrored detections scored 12.0.

**Motion.** On 15 December it moved 0.95 arcsec per hour west and 0.21 south. Nine single-image positions fit a straight line (chi-square 16 for 14 degrees of freedom) and rule out a fixed source (chi-square above 40,000).

**Distance.** Sixteen positions from both dates fit one orbit. @sfjc's published program gives 39 to 43 au from the Sun and @pmcao's gives 38 to 43; our own gives 39 to 44. The tilt is 9 to 11 degrees. No bound orbit nearer than 30 au fits both dates, which rules out an ordinary asteroid.

**Brightness.** In the filters used on both dates the brightness agrees within about 2 sigma.

**The same tests on other objects.** All 15 published objects pass the image and stack tests, and 12 also pass the straight-line test. None of the 14 mirrored detections passes all three.

## Discussion

**Not seen on every date.** DSR01 is not detected on 8 December: none of 8 images shows it, and 17 of 120 displaced paths score as high. Those images are about twice as noisy as the ones of 15 December, so a source this faint would be at their limit. It is not detected on 24 October or 12 November either. No position from these dates is used.

**Orbit.** Eight days do not show whether the orbit is round or stretched, and they are too short to predict where DSR01 will be in later months.

**One telescope, one team.** Everything here comes from Roman images measured by us, with an AI system writing the code. We could have missed an earlier report. An independent measurement, or deep images from another month, would confirm DSR01 or rule it out, and we would welcome either.

**Changed settings.** Some test settings changed after a first run. The rules file lists each change; all were applied to every object.

## Corrections

None yet.
