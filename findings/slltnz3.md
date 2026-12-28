---
id: slltnz3
name: SLLTNZ3
short_description: "A faint icy world whose long orbit goes out to almost 400 times the Earth-Sun distance, found in old telescope images"
claim: "SLLTNZ3 is an extreme trans-Neptunian object candidate in public DECam images, measured at 7 positions on 6 nights in June 2018, July 2019 and August 2021. One orbit fits them all: barycentric a = 212 ± 15 au, e = 0.80, i = 13.5°, perihelion 41.7 au. We found no counterpart in the catalogues and published lists we searched."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Detached objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-28"
viewer: solar-orbit
coords:
  ra_deg: 292.230034
  dec_deg: -20.537170
  epoch_mjd: 59436.114473
identifiers:
  - "SLLTNZ3"
images:
  fov_arcsec: 30
  scale_label: '30" across, north up, east left. Same patch of sky in every image'
  cutouts:
  - src: findings/assets/slltnz3/motion1.webp
    label: "2021-08-10 · around 00:49 UTC · 45 exposures of 120 s, DECam VR, stars removed"
    crosshair: [0.352, 0.485]
  - src: findings/assets/slltnz3/motion2.webp
    label: "2021-08-10 · around 02:59 UTC · 45 exposures of 120 s, DECam VR, stars removed"
    crosshair: [0.519, 0.502]
  - src: findings/assets/slltnz3/motion3.webp
    label: "2021-08-10 · around 04:54 UTC · 44 exposures of 120 s, DECam VR, stars removed"
    crosshair: [0.666, 0.517]
  - src: findings/assets/slltnz3/field.webp
    label: "Where it passed · the same patch with its stars. Circles mark the three positions (UTC). The object itself is too faint to see here"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 212 ± 15 au · e 0.80 · i 13.5°"
    dim: "barycentric · one turn takes about 3,000 years"
  - label: distance
    value: "45 au from the Sun in 2018"
    dim: "closest 41.7 au, farthest about 380 au"
  - label: size
    value: "about 60 to 140 km"
    dim: "for a reflectivity of 20% to 4%"
  - label: observations
    value: "7 positions on 6 nights, 2018 to 2021"
    dim: "3 oppositions · magnitude about 24.9"
  - label: MPC
    value: "not submitted yet"
    dim: "28 December 2026"
viewer_data:
  export_pill: "SLLTNZ3 · extreme trans-Neptunian candidate · archival DECam"
  el:
    a: 222.75117
    e: 0.812758
    i: 13.46432
    node: 285.92595
    peri: 327.58085
    M0: 2.10412
    n: 0.000296465
    epoch: 2458286.796774
  obs_jd:
  - 2458285.826667
  - 2458286.802764
  - 2458287.760891
  - 2458669.689263
  - 2458669.719952
  - 2458670.577628
  - 2459436.614473
reproduce:
  command: null
  files:
    - path: findings/code/slltnz3/positions.csv
      label: "The 7 positions, with uncertainties"
    - path: findings/code/slltnz3/orbit.json
      label: "Orbit, uncertainties, state vector, and the fit quality at other orbit sizes"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive (programmes 2018A-0177, 2019A-0915 and 2021A-0062), Gaia DR3 and Pan-STARRS1"
credit:
  observed_by: "Observers and investigators of DECam programmes 2018A-0177, 2019A-0915 and 2021A-0062"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic)"
  found_by: "Simonluca Landi (@simonlucalandi)"
data:
  survey: "DECam archival images"
  release: "Public archive images"
  usage_rules: "Public data"
known_check:
  date: "2026-12-28"
  sources:
    - "MPCORB and the MPC Isolated Tracklet File"
    - "Skydex positions, as of 28 December 2026"
    - "Published lists of Cerati, Giorgi and Huang et al."
  result: "No match found. No known object with a semi-major axis above 80 au has an orbital plane within 1.1° of this one."
reported_to: "Not sent to the Minor Planet Center yet"
---

## Plain-language summary

SLLTNZ3 is a faint icy body beyond Neptune, seen when it was 45 times farther from the Sun than Earth is. Its orbit is very long: at the far end it is almost 400 times farther than Earth, and one turn takes about 3,000 years. I found it in public images taken for other projects in 2018, 2019 and 2021.

## Introduction

Few known objects have orbits this large that also stay well outside Neptune's path. They are interesting because Neptune alone does not easily explain how they got there. SLLTNZ3 is also listed in my [main catalogue](https://skydex.org/decam-archive-32-tnos-landi), which holds all my candidates. It is the same object, not a second one.

## Methods

I found a faint moving source in images of 16 to 18 June 2018, by adding exposures along many possible motions. A separate search of images from July 2019 gave a list of 19 tracks. I compared the two lists, and one pair fitted a single orbit with a very elongated shape.

Two seasons are not enough to trust such a pair. In the whole comparison, about 0.25 good pairs were expected by chance. So I used the two seasons to predict where the object should be on another night, in images that my searches had not used. The prediction for 10 August 2021 (UTC) was a strip 92 arcsec long (1 sigma) and only 0.2 arcsec wide.

## Results

- **August 2021:** in 134 exposures added along the predicted motion, one good source lies on the strip, 37 arcsec from the centre (0.4 sigma) and within 0.1 arcsec of its middle line. Its signal is 18 times the noise. The first 36 exposures gave 6, and it grew as I added more. Elsewhere in the searched area no other good source exceeds 5.6.
- **Motion:** the images above show it crossing the same patch of sky during that night. A star lies near one end of its path. Hiding that star does not change the result.
- **Three more nights:** 14 exposures from 8, 10 and 11 August 2021 were not used for the orbit. At the place given by the orbit their sum has a signal of 4.2. Among 791 control places, 1 percent do as well.
- **Orbit:** a 212 ± 15 au, e 0.80, i 13.49°, perihelion 41.7 au, chi-square 4.5 for 8 degrees of freedom. The formal error on a is 5 au. I quote a larger one to allow for small errors in the positions, up to 0.3 arcsec. An orbit of 160 au fits much worse (chi-square 183), and so does one of 300 au (138).

## Discussion

- **Weak points:** there are only 7 positions, and the July 2019 ones are faint. On 6 July 2019 one of four exposures had a bright streak across the object, so I left it out. Without that night the orbit is the same. The August 2021 position is essential: without it, the size of the orbit is almost unknown.
- **Orbit class not settled:** I do not know whether Neptune still changes this orbit. That needs a long simulation, which I have not done.
- **Possible earlier reports:** the images were taken by teams that were looking for distant objects, so they may have seen it without publishing it. Some published lists do not give positions.
- **Next test:** a new image. The orbit gives a small area of sky where to look.

## Corrections

None.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.
