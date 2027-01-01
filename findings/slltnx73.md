---
id: slltnx73
name: SLLTNX73
short_description: "SLLTNX73: a faint world beyond Neptune, near the Sun end of an orbit reaching about 146 times Earth's distance"
claim: "SLLTNX73 is a trans-Neptunian object candidate on an elongated orbit, measured at 8 positions on 4 nights in public DECam images of August 2022, June 2023 and August 2023. One provisional orbit fits them all: barycentric a = 89.0 ± 1.5 au, e = 0.64, i = 13.1°, perihelion 31.7 au. We found no counterpart in the catalogues and published lists we searched."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-30"
viewer: solar-orbit
coords:
  ra_deg: 306.372503
  dec_deg: -28.961668
  epoch_mjd: 60162.145617
identifiers:
  - "SLLTNX73"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left'
  cutouts:
  - src: findings/assets/slltnx73/motion1.webp
    label: "2022-08-26 · around 23:51 UTC · 24 exposures of 120 s, DECam VR, stars removed"
    crosshair: [0.41, 0.5]
  - src: findings/assets/slltnx73/motion2.webp
    label: "2022-08-27 · around 00:49 UTC · 23 exposures of 120 s, DECam VR, stars removed. Same patch of sky: the object has moved west (right)"
    crosshair: [0.502, 0.5]
  - src: findings/assets/slltnx73/motion3.webp
    label: "2022-08-27 · around 01:46 UTC · 23 exposures of 120 s, DECam VR, stars removed. Same patch of sky: the object has moved west (right)"
    crosshair: [0.593, 0.5]
  - src: findings/assets/slltnx73/nights.webp
    label: "The four nights, each centred on SLLTNX73 (circle) · each panel is 15 arcsec across · 60 to 70 exposures of 120 s. June 2023 is the weakest"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 89.0 ± 1.5 au · e 0.64 · i 13.1°"
    dim: "provisional, barycentric · one turn takes about 840 years"
  - label: distance
    value: "about 31.7 au from the Sun in 2022 and 2023"
    dim: "closest 31.7 au, farthest about 146 au"
  - label: size
    value: "about 30 to 65 km"
    dim: "for a reflectivity of 20% to 4%"
  - label: observations
    value: "8 positions on 4 nights, August 2022 to August 2023"
    dim: "2 oppositions · magnitude about 25.0"
  - label: MPC
    value: "not submitted yet"
viewer_data:
  export_pill: "SLLTNX73 · elongated trans-Neptunian orbit · archival DECam"
  el:
    a: 89.92953
    e: 0.647097
    i: 13.06972
    node: 346.01427
    peri: 316.99914
    M0: 359.72779
    n: 0.001155715
    epoch: 2460162.084173
  obs_jd:
  - 2459818.503823
  - 2459818.563705
  - 2460107.764854
  - 2460107.876333
  - 2460161.523325
  - 2460161.642760
  - 2460162.524990
  - 2460162.645617
reproduce:
  command: null
  files:
    - path: findings/code/slltnx73/positions.csv
      label: "The 8 positions, with uncertainties"
    - path: findings/code/slltnx73/orbit.json
      label: "Orbit, uncertainties and state vector"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive (programme 2022A-998307 for August 2022, 2023A-423737 for 2023), and Pan-STARRS1 star positions"
credit:
  observed_by: "Observers and investigators of DECam programmes 2022A-998307 and 2023A-423737"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi (@simonlucalandi)"
data:
  survey: "DECam archival images"
  release: "Public archive images"
  usage_rules: "Public data"
known_check:
  date: "2026-12-30"
  sources:
    - "MPCORB and the MPC Isolated Tracklet File"
    - "Skydex positions, as of 30 December 2026"
    - "Published lists of Cerati and Huang et al."
  result: "No match found. The nearest object of Huang et al. is more than 1 degree away. No orbital plane in the list of Cerati is compatible. A report without positions could have been missed."
reported_to: "Not reported to the Minor Planet Center yet"
---

## Plain-language summary

SLLTNX73 is a faint icy body beyond Neptune. I found it in public images taken for another project in 2022 and 2023. It was then almost at its closest point to the Sun, about 32 times farther than Earth. If the four nights show the same object, its orbit is long: at the far end it will be about 146 times farther than Earth, and one turn takes about 840 years.

## Introduction

Most Kuiper belt objects stay between 39 and 48 au from the Sun. A few come close to the orbit of Neptune and then travel far beyond the belt. We can usually see them only near their closest point, as here. SLLTNX73 is also listed in my [main catalogue](https://skydex.org/decam-archive-32-tnos-landi). I first published it there earlier today without an orbit. It is the same object, not a second one.

## Methods

I added the exposures of each night along many possible motions, so that a faint moving object builds up while the stars blur. SLLTNX73 first appeared on two nights, 4 and 5 August 2023. These two nights allow a narrow strip of possible positions on 11 June 2023, and one source on that strip has the right motion.

I then used the three nights of 2023 to say where the object could be on 26 August 2022. The area was large, a strip about 485 arcsec long and 5 arcsec wide (1 sigma).

## Results

- **August 2022:** eight sources lie in the allowed area with an allowed motion, as many as in empty sky. Seven are very faint. The brightest, 25 times the noise in the search, has the brightness expected from 2023. It is visible in both halves of the night, at 14 and 15 times the noise, and the first three images show it moving.
- **Brightness:** magnitude 25.1 in 2022, and 24.9 to 25.0 on the three nights of 2023.
- **Orbit:** one orbit fits all 8 positions, with chi-square 7.5 for 10 degrees of freedom: a 89.0 au, e 0.64, i 13.09°, perihelion 31.7 au. The formal error on a is 0.7 au. I quote 1.5 au, to allow for errors that the fit does not include. This larger value is a judgement, not a measurement.

## Discussion

- **How sure is the link:** I put the chance that all four nights show the same object at about 95 percent. This is my own estimate, not a calibrated one. Four objects were searched in 2022, and only this one was found.
- **The weak night is June 2023.** The signal is about 10 times the noise in total, and the two halves differ by one magnitude. In 200 shifted skies, a source as strong and as well placed appears 14 times. This night matters: without it, the size of the orbit is not determined, and values near 170 au or more fit as well. The other three nights predict the June position within 16 by 0.8 arcsec (1 sigma), and the source is where they say.
- **What kind of object:** the orbit comes close to that of Neptune, so the planet may be scattering it. I have not simulated its future, so its class is open.
- **Possible earlier reports:** the images were probably taken by teams looking for distant objects. They may have seen it without publishing it.
- **Next test:** an image from a third year.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.

## Names and citation
Names: SLLTNX73.

To cite this entry: Landi, S. (2026), "SLLTNX73: a faint world beyond Neptune, near the Sun end of an orbit reaching about 146 times Earth's distance", Skydex, https://skydex.org/slltnx73

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
