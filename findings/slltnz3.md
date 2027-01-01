---
id: slltnz3
name: SLLTNZ3
short_description: "SLLTNZ3: a faint world beyond Neptune, now 48 times farther than Earth, on an orbit reaching about 380 times"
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
    label: "The three positions together · SLLTNZ3 is the bright dot in each circle (times in UTC). Joined from the three images before, stars removed"
    crosshair: false
summary_rows:
  - label: orbit
    value: "a 212 ± 15 au · e 0.80 · i 13.5°"
    dim: "barycentric · one turn takes about 3,000 years"
  - label: distance
    value: "about 48 au from the Sun now (45 au in 2018)"
    dim: "closest 41.7 au, farthest about 380 au"
  - label: size
    value: "about 60 to 140 km"
    dim: "for a reflectivity of 20% to 4%"
  - label: observations
    value: "7 positions on 6 nights, 2018 to 2021"
    dim: "3 oppositions · magnitude about 24.9"
  - label: MPC
    value: "submitted 28 December 2026"
    dim: "receipt only, no designation yet"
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
    - path: findings/code/slltnz3/probable_2005.json
      label: "The two probable positions of June 2005, and the orbit if they are real"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive (programmes 2018A-0177, 2019A-0915 and 2021A-0062), public CFHT MegaCam images from CADC (programme 05AF14), Gaia DR3 and Pan-STARRS1"
credit:
  observed_by: "Observers and investigators of DECam programmes 2018A-0177, 2019A-0915 and 2021A-0062, and of CFHT programme 05AF14"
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
reported_to: "The 7 positions of 2018 to 2021 were sent to the Minor Planet Center on 28 December 2026 (submission 2026-12-28T21:37:42.239_0000CSnV). Receipt only, no designation yet. The two probable positions of 2005 were not sent"
---

## Plain-language summary

SLLTNZ3 is a faint icy body beyond Neptune, seen when it was 45 times farther from the Sun than Earth is. Today it is at about 48 times. Its orbit is very long: at the far end it will be about 380 times farther than Earth, and one turn takes about 3,000 years. I found it in public images taken for other projects in 2018, 2019 and 2021.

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

- **June 2005, probable:** the orbit passes through CFHT images of 3 and 15 June 2005 (UTC), taken 13 years before the first DECam ones. Its predicted place was uncertain by 28 by 2 arcsec (1 sigma). On both nights there is a faint source 1.5 arcsec from the predicted centre, at 8 and 10 times the noise in the r and i images together. Between the two nights it moves by about 800 arcsec, as the orbit predicts within a few tenths of an arcsec. It also moves inside each night. On both nights the best speed is 1.0 to 1.25 times the predicted one, and a fixed source fits much worse. Among star residues of similar strength, 6 percent (first night) and 3 percent (second night) imitate this motion as well.
- **Orbit with 2005:** if the 2005 source is SLLTNZ3, the orbit has a 214 ± 1 au (formal error), e 0.805 and perihelion 41.7 au, with chi-square 4.8 for 12 degrees of freedom. The values at the top of this page do not use 2005.
- **Future of the orbit:** I followed 200 copies of the orbit, spread over its uncertainty, for one billion years with the Sun and the four giant planets. All of them stay bound to the Sun. The size of the orbit typically changes by 1 percent in 100 million years and by 4 percent in one billion, and by 78 percent in the most extreme copy.

## Discussion

- **Weak points:** there are only 7 positions, and the July 2019 ones are faint. On 6 July 2019 one of four exposures had a bright streak across the object, so I left it out. Without that night the orbit is the same. The August 2021 position is essential: without it, the size of the orbit is almost unknown.
- **2005 is not certain:** I put the chance that the 2005 source is SLLTNZ3 at about 90 to 95 percent. This is my own estimate. On 3 June 2005 a bright star lies close to the predicted path, and what is left after removing it could imitate a source. I also chose some of the criteria after seeing the source. In the z images it is not clear: there is a weak signal on 3 June and none on 15 June.
- **Neptune still acts, slowly:** in the simulation Neptune changes the orbit a little at a time. It does not explain how the object got there. I left out the pull of the Galaxy, passing stars and any unknown planet.
- **Possible earlier reports:** the images were taken by teams that were looking for distant objects, so they may have seen it without publishing it. Some published lists do not give positions.
- **Next test:** a new deep image. If 2005 is right, the area of sky to search becomes much smaller.

## Names and citation
Names: SLLTNZ3.

To cite this entry: Landi, S. (2026), "SLLTNZ3: a faint world beyond Neptune, now 48 times farther than Earth, on an orbit reaching about 380 times", Skydex, https://skydex.org/slltnz3

The object is part of the [Landi survey](https://skydex.org/decam-archive-32-tnos-landi), whose data set is at [doi:10.5281/zenodo.25679172](https://doi.org/10.5281/zenodo.25679172).

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.

## Corrections

- **2026-12-29:** added the probable images of June 2005, the simulation of the orbit, and the submission to the Minor Planet Center. The orbit at the top and the 7 positions did not change.
- **2026-12-29, second update:** the fourth image now shows the object in its three positions. Before, it showed the star field, where the object is too faint to see. The distance today was added.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the analysis.
