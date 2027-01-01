---
id: slltnx42
name: SLLTNX42
short_description: "SLLTNX42: a faint world beyond Neptune, near the Sun end of an orbit reaching 189 times Earth's distance"
claim: "SLLTNX42 is a trans-Neptunian object candidate on a very elongated orbit, measured at 9 positions on 5 nights in public DECam images of June 2021, August 2021 and August 2022. One orbit fits them all: barycentric a = 110.2 ± 0.3 au, e = 0.712, i = 21.9°, perihelion 31.7 au. We found no counterpart in the catalogues and published lists we searched."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords:
  ra_deg: 294.187957
  dec_deg: -20.374744
  epoch_mjd: 59819.063036
identifiers:
  - "SLLTNX42"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left'
  cutouts:
  - src: findings/assets/slltnx42/motion1.webp
    label: "2021-06-15 · around 05:12 UTC · 13 exposures of 180 s, DECam VR, stars removed. The other bright spots are residues of stars"
    crosshair: [0.299, 0.48]
  - src: findings/assets/slltnx42/motion2.webp
    label: "2021-06-15 · around 05:57 UTC · next 13 exposures, same patch of sky. The object has moved west (right)"
    crosshair: [0.379, 0.482]
  - src: findings/assets/slltnx42/nights.webp
    label: "Four other nights, each centred on SLLTNX42 (circle) · each panel is 15 arcsec across · 34 to 40 exposures of 120 s"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 110.2 ± 0.3 au · e 0.712 · i 21.9°"
    dim: "barycentric · one turn takes about 1,160 years"
  - label: distance
    value: "about 31.8 au from the Sun in 2021 and 2022"
    dim: "closest 31.7 au, farthest about 189 au"
  - label: size
    value: "about 35 to 85 km"
    dim: "for a reflectivity of 20% to 4%"
  - label: observations
    value: "9 positions on 5 nights, June 2021 to August 2022"
    dim: "2 oppositions · magnitude about 24.4"
  - label: MPC
    value: "submitted 29 December 2026"
viewer_data:
  export_pill: "SLLTNX42 · elongated trans-Neptunian orbit · archival DECam"
  el:
    a: 112.60094
    e: 0.718288
    i: 21.83365
    node: 290.91468
    peri: 7.42507
    M0: 359.5072
    n: 0.000824881
    epoch: 2459818.059722
  obs_jd:
  - 2459380.749682
  - 2459435.571911
  - 2459435.686713
  - 2459438.513187
  - 2459438.649169
  - 2459816.526815
  - 2459816.646861
  - 2459819.502177
  - 2459819.563036
reproduce:
  command: null
  files:
    - path: findings/code/slltnx42/positions.csv
      label: "The 9 positions, with uncertainties"
    - path: findings/code/slltnx42/orbit.json
      label: "Orbit, uncertainties and state vector"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive (programmes 2021A-0062 and 2022A-998307), and Pan-STARRS1 star positions"
credit:
  observed_by: "Observers and investigators of DECam programmes 2021A-0062 and 2022A-998307"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi (@simonlucalandi)"
data:
  survey: "DECam archival images"
  release: "Public archive images"
  usage_rules: "Public data"
known_check:
  date: "2026-12-29"
  sources:
    - "MPCORB and the MPC Isolated Tracklet File"
    - "Skydex positions, as of 29 December 2026"
    - "Published lists of Cerati, Giorgi and Huang et al."
  result: "No match found. The nearest unidentified detections in the MPC file are 63 arcsec away. The nearest orbital plane of a known object is 0.4° away (2025 ML398), but that orbit is very different (a 40 au, e 0.20)."
reported_to: "Minor Planet Center, 9 positions sent on 29 December 2026 (submission 2026-12-29T18:39:17.183_0000CT0m), no reply on the object yet"
---

## Plain-language summary

SLLTNX42 is a faint icy body beyond Neptune. I found it in public images taken for another project in 2021 and 2022. It was then almost at its closest point to the Sun, about 32 times farther than Earth. Its orbit is long and tilted: at the far end it will be about 189 times farther than Earth, and one turn takes about 1,160 years.

## Introduction

Some icy bodies come close enough to Neptune to feel its pull, then travel far beyond the Kuiper belt. We can usually see them only near their closest point, as here. SLLTNX42 is also listed in my [main catalogue](https://skydex.org/decam-archive-32-tnos-landi), which holds all my candidates. It is the same object, not a second one.

## Methods

I added exposures along many possible motions, so that a faint moving object builds up while the stars blur. This gave a clear track on 24-25 and 27-28 August 2022 (UTC). I then asked whether any orbit joins it to one source on each of two nights of 2021 in the field next to it, 8-9 and 11-12 August.

One pair of sources fits. To test it, I fitted an orbit to those four nights and predicted the place on 15 June 2021, in images that my searches had not used. The prediction was uncertain by 2.9 by 0.4 arcsec (1 sigma).

## Results

- **June 2021:** in 78 exposures added along the predicted motion, a source lies 0.7 arcsec from the predicted place. Its signal is 10 times the noise, and 13 times when I hide even the faint stars. I repeated the same search at 1,000 random places in the same images, many of them overlapping. The highest signals there are 3.9 and 2.9.
- **Motion:** the first two images show it moving across the sky that night. Later it passes over a faint star, so for the orbit I use only the first 39 exposures.
- **August 2021 and 2022:** the signal in each night is 15 to 24 times the noise. On 9 and 10 August 2021 the object is lost among brighter stars, so I left those nights out.
- **Orbit:** a 110.2 ± 0.3 au, e 0.712 ± 0.001, i 21.86°, perihelion 31.7 au, with chi-square 4.6 for 12 degrees of freedom. The formal error on a is 0.15 au. I quote twice as much to allow for small errors in the positions. Without June 2021 the orbit is the same within its errors: a 109.6 ± 1.1 au.
- **Future of the orbit:** I followed 96 copies of the orbit, spread over three times its formal errors, for 10 million years with the Sun and the four giant planets, and checked them every 10,000 years. All were still bound to the Sun at every check. In half of them the size of the orbit stayed within about 1 au of its starting value. In about a quarter it changed by more than 1.5 au, a limit often used to say that Neptune is scattering an object. So its class is still open.

## Discussion

- **Weak points:** the positions cover only 14 months and two oppositions. The errors hold only if all five nights show the same object. I put the chance that it is real and correctly linked above 99 percent. This is my own estimate.
- **Brightness:** it looks about half a magnitude fainter in June 2021 than in August. That field is crowded and I only calibrated it roughly, so this does not show a real change.
- **Possible earlier reports:** the images were taken by teams that were looking for distant objects, so they may have seen it without publishing it. Some published lists do not give positions.
- **Next test:** an image from a third year. For July 2023 the position is predicted to about 10 by 4 arcsec (1 sigma, with the errors doubled).

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.

## Names and citation
Names: SLLTNX42.

To cite this entry: Landi, S. (2026), "SLLTNX42: a faint world beyond Neptune, near the Sun end of an orbit reaching 189 times Earth's distance", Skydex, https://skydex.org/slltnx42

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
