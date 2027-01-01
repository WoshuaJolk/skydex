---
id: gct-one-season-objects
name: "GCS objects"
batch_count: 164
short_description: "164 distant Solar System objects, each seen in one season only"
claim: "164 candidate distant objects found in public archival images (79 in Subaru HSC, 35 in CFHT MegaCam, 50 in DECam), each seen on 4 to 11 nights of a single season. Distance and tilt are estimated; the full orbits are not known. 15 were first published by Huang et al. and are marked; I could not identify the other 149 with any object I could check."
claim_type: candidate-detection
status: candidate
kind: trans-neptunian-object-candidates
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-31"
viewer: figure
identifiers:
  - "GCS survey numbers, listed in catalog.csv"
images:
  figure: findings/assets/gct-one-season-objects/figure.webp
  figure_caption: "Distance and tilt of the 164 objects. Thin vertical lines: uncertainty of the distance, where it is large enough to see."
summary_rows:
  - label: objects
    value: "164, from 2009 to 2026"
    dim: "Subaru HSC 79 · CFHT MegaCam 35 · DECam 50"
  - label: nights
    value: "4 to 11 each, in one season"
    dim: "arcs of 3 to 158 days"
  - label: distance
    value: "12 to 56 au from the Sun"
    dim: "154 beyond 30 au"
  - label: size
    value: "13 to 472 km"
    dim: "for albedo 0.15 to 0.05"
reproduce:
  command: null
  files:
    - path: findings/code/gct-one-season-objects/catalog.csv
      label: "The 164 objects: telescope, year, nights, distance, tilt, H, size, and the SHA-256 of each file of positions"
  repo: "https://github.com/gioelecerati/OrbitSift"
  data_inputs: "Public images and catalogues of Subaru HSC, CFHT MegaCam and DECam; Gaia DR3; JPL DE440"
credit:
  observed_by: "Subaru HSC (T09), CFHT MegaCam (568) and DECam/Blanco (W84) programmes in public archives"
  measured_by: "Gioele Cerati, on public images and source catalogues"
  found_by: "Gioele Cerati (@gioelecerati)"
data:
  survey: "Subaru HSC, CFHT MegaCam, DECam"
  release: "Public archives: HSC-SSP and SMOKA, CADC, NOIRLab Astro Data Archive"
  usage_rules: "Distance, tilt and size only; no positions in this entry."
known_check:
  date: "2027-01-01"
  sources:
    - "MPC list of distant objects: predicted places of all known orbits compared for every object, joint fits with those that pass nearby for 80 of them; no match"
    - "Positions published in Skydex findings and the catalogue of F. M. Giorgi: joint fits with the objects that pass nearby, no match; some published objects could not be tested"
    - "Catalogue of Huang et al.: 15 matches, marked in catalog.csv. No other match among its 499 bodies with positions or a complete orbit; the other 11 have a partial orbit or none, so they are not settled"
  result: "15 first published by Huang et al. The other 149 not identified with any object I could check."
reported_to: "MPC: not submitted yet."
---

## Plain-language summary
These are 164 small icy worlds, almost all beyond Neptune. I have seen each of them on 4 to 11 nights, but only within a few months. For most of them that is enough to tell how far away they are and how tilted their orbits are. It is not enough to know the whole orbit, or to find them again years later without searching for them.

## Introduction
My [main survey](https://skydex.org/gct-archive-407-tnos) lists objects followed over at least two seasons, with precise orbits. The objects here have not reached that point. I list them so that there is a dated record, and I will move them to the survey if I find them in other years.

## Methods
I linked sources in catalogues made from public images, night by night, keeping those that move like a distant object. Then I looked at the images: each source is there on the nights of the link. The ranges of distance and tilt hold 90 percent of the bound orbits that fit the positions, and my best fit where it falls outside them.

## Results
- The largest is GCS0059, 273 to 472 km across, 42 au away.
- The farthest is GCS0132, about 55 au away, on an orbit tilted by 33 degrees.
- The nearest is GCS0207, about 12 au away, between Saturn and Uranus.
- The steepest best-fit orbit is that of GCS0100, about 46 degrees.
- 71 of the 164 have orbits tilted by less than 5 degrees, like most of the known Kuiper belt.

The full list is in catalog.csv. For each object the list also gives a fingerprint (hash) of my file of positions. If I publish the positions later, anyone can check that the file has not changed since this date.

## Discussion
The weak points:
- One season is short. I leave out the semi-major axis and the closest point to the Sun, because for most objects they are poorly known.
- The searches differ from one telescope to the other, so I have no single rate of false detections for the whole list. A few entries could be wrong.
- GCS0259 (2015) and GCS0260 (2016) may be the same object. My test could not decide.
- For 6 objects the tilt is almost free: the range is wider than 15 degrees.
- 15 objects were first published by Huang et al. Their names are in the column first_published_as, and the credit is theirs.
- I do not claim to be the first to record these sources. Some may be in other people's unpublished or unlinked data.
- Sizes come from the brightness alone.

I am not posting the positions for now.

The search and the checks were run with AI agents under my direction.

Based in part on data collected at Subaru Telescope and obtained from the SMOKA, which is operated by the Astronomy Data Center, National Astronomical Observatory of Japan.

## Corrections
- 2026-12-31: GCS0238 removed. It is SLLTNP9 in the [survey of Simonluca Landi](https://skydex.org/decam-archive-32-tnos-landi), where it has positions in 2014, 2015 and 2016, and it was first published by Huang et al. as C001. The first version of this page listed it as not identified.

## Updates
- 2027-01-01: 84 objects added, found earlier in the survey, most of them in DECam images. I compared 148 such objects with Skydex, Giorgi and Huang et al. and left out those already published on Skydex or by Giorgi.
- 2027-01-01: GCS0467, GCS0468, GCS0469 and GCS0470 added, all from Subaru images of 2019-2020. The comparisons with Skydex, Giorgi and Huang et al. are finished for the whole list. The only match was GCS0238, already removed.
- 2026-12-31: GCS0061 added, after its comparison with 11 poorly observed MPC objects gave no match.
- 2026-12-31: first version, 76 objects.
