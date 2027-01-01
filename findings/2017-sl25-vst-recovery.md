---
id: 2017-sl25-vst-recovery
name: 2017 SL25 on two more nights
short_description: Fifteen VST exposures trace 2017 SL25 in 2019 and 2025.
claim: The 2025 recovery extends the observation arc in the December 2026 reference history by 1,446 days.
claim_type: recovery
kind: Asteroid
uat: [Asteroids, Astrometry, Orbit determination]
moving: true
discoverer: "Conrad Kutsch (@kutschenator)"
contact: "astro@kutschenator.de"
discovered_date: '2026-12-17'
viewer: figure
images:
  figure: findings/assets/2017-sl25-vst-recovery/vst.webp
  figure_caption: VST/OmegaCAM. Circles follow the measured track in 2019 and the predicted track in 2025. North up, east left.
coords: {ra_deg: 178.661251962, dec_deg: 6.092768888, epoch_mjd: 58551.18732875}
identifiers: ["2017 SL25", "K17S25L"]
reproduce:
  files:
    - path: findings/code/2017-sl25-vst-recovery/vst.psv
      label: 15 preliminary positions with UTC midpoints and ESO exposure IDs
  data_inputs: ESO Science Archive, OmegaCAM r-band exposures on CCD 85 (2019) and CCD 87 (2025)
credit:
  observed_by: VST teams of Prusti et al. (2019) and INAF / Iodice (2025)
  measured_by: Conrad Kutsch
  found_by: Conrad Kutsch (archival recovery)
data:
  survey: VLT Survey Telescope / OmegaCAM (X11)
  release: ESO programmes 0102.B-0174(A) and 114.27TP.001
  usage_rules: Public ESO archive observations
known_check:
  date: '2026-12-17'
  sources: [MPC observation history, ESO Science Archive]
  result: Neither VST night was present in the 38-position history retrieved on 16 December 2026.
reported_to: "MPC help desk, request for feedback on draft measurements only."
---

## Plain-language summary
We recovered 2017 SL25 on 9 March 2019 and 20 August 2025. The reference observations ended on 4 September 2021.

## Introduction
The [six Subaru measurements from 2015](https://skydex.org/parallax-175-asteroid-linkages) helped predict where to look in the VST images.

## Methods
We calibrated the images against Gaia DR3. In 2019 the first and last exposures set the search offset. Across the middle eight, the source moved 8.22″ against 8.24″ predicted.

## Results
In 2025 the five exposures stacked along the predicted path gave a signal-to-noise ratio of 9.37, compared with 0.68 at a fixed position and 0.56 in reverse. A joint fit retained all 38 historical and 15 individual VST positions. The VST residuals were 0.167″ RMS in 2019 and 0.520″ in 2025.

## Discussion
The 2025 track measured 13.60″ against 14.76″ predicted. Other moving sources showed offsets along their trails. The preliminary positions retain the recorded exposure midpoints.

Based on observations collected at the European Southern Observatory under ESO programmes 0102.B-0174(A) and 114.27TP.001.

[astro@kutschenator.de](mailto:astro@kutschenator.de)
