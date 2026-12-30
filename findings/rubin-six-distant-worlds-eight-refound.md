---
id: rubin-six-distant-worlds-eight-refound
name: "6 unlisted distant worlds and 8 found again in Rubin alerts"
batch_count: 14
short_description: "Six unlisted worlds near and beyond Neptune, and eight lost ones found again, in Rubin Observatory alerts"
claim: "Six distant Solar System candidates, 29 to 42 au from the Sun and roughly 75 to 165 km wide, that match no known object we could check, in public Rubin alerts of 2026. COS1 has 80 sightings on eight nights; DW1 to DW5 have four or five on three nights each, and DW5 is weaker. Also second-year recoveries of eight objects Rubin discovered in 2025 and tracked for only weeks: one orbit fits both years to 0.65 arcseconds or better."
claim_type: new discovery
status: candidate
kind: trans-Neptunian object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Small Solar System bodies
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-29'
viewer: solar-orbit
coords:
  ra_deg: 149.3458967
  dec_deg: 2.3798183
  epoch_mjd: 61389.298242
identifiers: [COS1, DW1, DW2, DW3, DW4, DW5, 2025 ML387, 2025 NK191, 2025 NP552, 2025 NS546, 2025 NT548, 2025 NU546, 2025 NW547, 2025 NY547]
images:
  cutouts:
  - src: findings/assets/rubin-six-distant-worlds-eight-refound/cos1-stack.webp
    label: "COS1 · Rubin · 24 frames, 8 Dec 2026"
    crosshair: [0.51, 0.51]
  - src: findings/assets/rubin-six-distant-worlds-eight-refound/cos1-before.webp
    label: "Same spots in Rubin's older pictures"
  fov_arcsec: 6
  scale_label: 6″ across, detector orientation
  cutout_label: "COS1, 24 Rubin frames stacked on the object"
summary_rows:
- label: unlisted
  value: "6 candidates"
  dim: "COS1 strong, DW1 to DW4 good, DW5 weaker"
- label: distances
  value: "29 to 42 au"
  dim: "loose for DW2 to DW5, up to about 50 au"
- label: widths
  value: "about 75 to 165 km"
  dim: "guessed from brightness, assuming 12% reflection"
- label: found again
  value: "8 objects from 2025"
  dim: "tracks now a year long; NASA listed 2 to 28 days"
- label: control
  value: "0 of 1,324 false places"
  dim: "gave an object on three nights"
viewer_data:
  export_pill: "6 unlisted distant worlds + 8 found again · lead COS1"
  el:
    a: 47.4988
    e: 0.2081
    i: 20.5229
    node: 175.3931
    peri: 339.7288
    M0: 355.24086
    n: 0.0030128
    epoch: 2461389.268683
  obs_jd: [2461380.78408, 2461382.79903, 2461383.83048, 2461389.7762, 2461391.80107, 2461393.80371, 2461395.75565, 2461396.7672]
  orbits_file: findings/code/rubin-six-distant-worlds-eight-refound/catalog.csv
reproduce:
  command: python3 findings/code/rubin-six-distant-worlds-eight-refound/refit.py
  files:
  - path: findings/code/rubin-six-distant-worlds-eight-refound/README.md
    label: How the search and the checks were done, and the known gaps
  - path: findings/code/rubin-six-distant-worlds-eight-refound/catalog.csv
    label: The 14 objects, with orbits, distances and widths
  - path: findings/code/rubin-six-distant-worlds-eight-refound/sightings.csv
    label: All 144 sightings of 2026, with Rubin's ID numbers
  - path: findings/code/rubin-six-distant-worlds-eight-refound/sightings-2025.csv
    label: The 2025 sightings of the eight, from the Minor Planet Center
  - path: findings/code/rubin-six-distant-worlds-eight-refound/tests.csv
    label: Left-out nights and shifted fakes
  - path: findings/code/rubin-six-distant-worlds-eight-refound/refit.py
    label: Refits the orbits
  repo: null
  data_inputs: Rubin alerts and cutouts through the ALeRCE broker's open services, 2025 positions from the Minor Planet Center, all public
credit:
  observed_by: NSF-DOE Vera C. Rubin Observatory (X05)
  measured_by: Rubin Observatory's alert pipeline. Orbits by Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic). The eight 2025 objects were discovered by Rubin
data:
  survey: Rubin Observatory alert stream
  release: Alerts of November 2025 to December 2026, as served by ALeRCE on 29 December 2026
  usage_rules: Public alert data; derived measurements and small cutouts only
known_check:
  date: '2026-12-29'
  sources:
  - Minor Planet Center checker, one date per request
  - NASA JPL list of 11,348 distant objects, with joint orbit fits to the nearby ones
  - Cerati, arXiv:2611.38833, all tables, and Alfaro, community.lsst.org/t/13100, by Rubin ID number
  - Pages and tables of Skydex, by name, place and Rubin ID number
  result: "None of the six matches, and none of the 144 sightings is in those tables. Seven other recoveries were already at least partly published and are left out. The Minor Planet Center's file of isolated sightings was not checked, and Rubin's own database may already link some."
reported_to: not yet
---

## Plain-language summary

We found six small worlds near and beyond Neptune in the Rubin Observatory's public data that match nothing on the lists we could check. We also found eight others that Rubin discovered in 2025 and that had since become hard to locate.

## Introduction

Rubin normally needs three nights to link a moving object, so slow ones seen less often stay unlinked in its public alerts. Gioele Cerati, Ezequiel Alfaro and others have searched the same alerts; the seven objects we share with them are left out here.

## Methods

Near the point opposite the Sun, the Earth's motion makes distant objects drift in a way that gives away their distance within one night. We searched the unmatched alerts of November 2025 to December 2026 for that drift, then followed each object to other nights.

Repeating the hunt at 1,324 false places never gave an object on three nights. We also tried to fit one orbit through each object and the known ones nearby.

## Results

| Object | Distance (au) | Range | Width (guess) | Sightings | Nights |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **COS1** | **37.7** | **37.5-37.7** | **115 km** | **80** | **8** |
| DW1 | 29.0 | 28-30 | 75 km | 5 | 3 |
| DW2 | 42 | 37-50 | 150 km | 4 | 3 |
| DW3 | 39 | 35-46 | 165 km | 4 | 3 |
| DW4 | 39 | 36-46 | 150 km | 4 | 3 |
| DW5 (weaker) | 42 | 38-49 | 160 km | 4 | 3 |

**Found again:** 2025 ML387, NK191, NP552, NS546, NT548, NU546, NW547 and NY547 were 5 to 69 arcminutes from where NASA's orbits put them. Each new orbit, fitted without one 2026 night, predicted that night to 0.23 arcseconds or better.

Some orbits change a lot. NASA had 2025 NP552 at 131 au on average; it is really at 43.7. 2025 NK191 goes from 41 to 55.6 au. All are in the [catalog](https://github.com/macrogrants/skydex/blob/main/findings/code/rubin-six-distant-worlds-eight-refound/catalog.csv).

## Discussion

None of these is a dwarf planet. DW1 to DW5 rest on four or five sightings each, fewer than the Minor Planet Center asks for, so they are candidates until someone sees them again. The ranges assume ordinary forward orbits.

Rubin's team may already have some of these, and official credit would normally go to the observatory. The [README](https://github.com/macrogrants/skydex/blob/main/findings/code/rubin-six-distant-worlds-eight-refound/README.md) lists the checks and the gaps. New Rubin nights on the COS1 field would settle its orbit.

## Corrections

None yet.
