---
id: grb-250118b-tess-optical
name: TESS recorded a possible optical counterpart to GRB 250118B
short_description: Near the edge of the burst’s sky region, a point of light roughly halved in brightness as elapsed time doubled.
claim: A TESS exposure spanning the long gamma-ray burst GRB 250118B shows a transient near the edge of the IPN 90% region. The light curve is consistent with an optical afterglow. The association lacks independent confirmation.
claim_type: remeasurement
kind: gamma-ray-burst-optical-counterpart-candidate
uat:
- Gamma-ray bursts
- Photometry
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: figure
coords:
  ra_deg: 105.43852967
  dec_deg: -29.22263159
  epoch_mjd: 60693.15129072413
identifiers:
- GRB 250118B
- GRB250118_T13107
summary_rows:
- label: Brightest TESS frame
  value: T ≈ 14.49
  dim: Excess light averaged over retained samples from 67 to 267 seconds after the trigger reached TESS
- label: Candidate position
  value: 105.43853°, −29.22263°
  dim: ICRS with a 3″ working search radius, near the edge of the IPN 90% region
- label: Optical decline
  value: F ∝ t⁻¹·⁰⁰
  dim: Fit to the exposure averages after the burst frame. Only TESS detected the transient.
images:
  cutout: findings/assets/grb-250118b-tess-optical/trigger.webp
  cutouts:
  - src: findings/assets/grb-250118b-tess-optical/trigger.webp
    label: TESS burst frame · −133 to +67 s
  - src: findings/assets/grb-250118b-tess-optical/next.webp
    label: TESS · +1.1 to 4.5 min
  - src: findings/assets/grb-250118b-tess-optical/third.webp
    label: TESS · +4.5 to 7.8 min
  - src: findings/assets/grb-250118b-tess-optical/fade.webp
    label: TESS · +7.8 to 14.5 min
  - src: findings/assets/grb-250118b-tess-optical/later.webp
    label: TESS · +14.5 to 31 min
  - src: findings/assets/grb-250118b-tess-optical/before.webp
    label: TESS · −8.9 to −2.2 min
  cutout_label: 18 January 2025. Orange and blue show excess and missing TESS light against a fixed ZTF r image from 20.6 hours earlier. The final frame precedes the burst. North up, east left. ZTF / Caltech / IPAC.
  fov_arcsec: 124
  crosshair: true
  figure: findings/assets/grb-250118b-tess-optical/diagnostic.webp
  figure_caption: TESS difference images and optical light curve with a fit excluding the burst frame. Bars span exposure windows and statistical errors. The circle on the earlier ZTF image marks a 3″ working radius.
credit:
  observed_by: NASA’s TESS mission, the Interplanetary Network and the Zwicky Transient Facility at Palomar Observatory. ZTF / Caltech / IPAC.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe measured the archival images. The IPN and Konus-Wind teams reported the burst localization and timing in GCN 39017 and 39019.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: TESS, IPN, Gaia DR3 and ZTF
  release: TESS sector 88, camera 2, CCD 1 and eight comparison sectors. Public IPN map and ZTF science images via IRSA.
  usage_rules: Public archival measurements and derived numerical cutouts. ZTF / Caltech / IPAC. The README gives source receipts, acknowledgments and processing details.
known_check:
  date: '2026-12-27'
  sources:
  - GCN
  - Skydex
  - arXiv
  - Zenodo
  - VizieR
  - NED
  - ALeRCE
  - AAVSO VSX
  - Gaia
  - Pan-STARRS
  - MAST
  - IRSA
  - Swift
  result: GCN 39017 and 39019 describe the known burst. We found no prior optical counterpart report in the material checked. The literature and host searches are incomplete. We make no priority claim. See papers.csv and the README.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/grb-250118b-tess-optical/replay.py
  data_inputs: Offline with NumPy, SciPy, pandas and Astropy. The README explains optional public archive downloads, comparison-field tests and figure regeneration.
  files:
  - path: findings/code/grb-250118b-tess-optical/README.md
    label: README.md
  - path: findings/code/grb-250118b-tess-optical/replay.py
    label: replay.py
  - path: findings/code/grb-250118b-tess-optical/archive.py
    label: archive.py
  - path: findings/code/grb-250118b-tess-optical/astrometry.py
    label: astrometry.py
  - path: findings/code/grb-250118b-tess-optical/curve.py
    label: curve.py
  - path: findings/code/grb-250118b-tess-optical/field.py
    label: field.py
  - path: findings/code/grb-250118b-tess-optical/ground.py
    label: ground.py
  - path: findings/code/grb-250118b-tess-optical/photometry.py
    label: photometry.py
  - path: findings/code/grb-250118b-tess-optical/recurrence.py
    label: recurrence.py
  - path: findings/code/grb-250118b-tess-optical/render.py
    label: render.py
  - path: findings/code/grb-250118b-tess-optical/screen.py
    label: screen.py
  - path: findings/code/grb-250118b-tess-optical/before-r.csv
    label: before-r.csv
  - path: findings/code/grb-250118b-tess-optical/before-wcs.txt
    label: before-wcs.txt
  - path: findings/code/grb-250118b-tess-optical/broad-peaks.csv
    label: broad-peaks.csv
  - path: findings/code/grb-250118b-tess-optical/broad-tests.csv
    label: broad-tests.csv
  - path: findings/code/grb-250118b-tess-optical/curve.csv
    label: curve.csv
  - path: findings/code/grb-250118b-tess-optical/decays.csv
    label: decays.csv
  - path: findings/code/grb-250118b-tess-optical/detector-wcs.txt
    label: detector-wcs.txt
  - path: findings/code/grb-250118b-tess-optical/drift-injections.csv
    label: drift-injections.csv
  - path: findings/code/grb-250118b-tess-optical/ffi.csv
    label: ffi.csv
  - path: findings/code/grb-250118b-tess-optical/field.csv
    label: field.csv
  - path: findings/code/grb-250118b-tess-optical/frames.csv
    label: frames.csv
  - path: findings/code/grb-250118b-tess-optical/gaia.csv
    label: gaia.csv
  - path: findings/code/grb-250118b-tess-optical/geometry.csv
    label: geometry.csv
  - path: findings/code/grb-250118b-tess-optical/ground.csv
    label: ground.csv
  - path: findings/code/grb-250118b-tess-optical/independent.csv
    label: independent.csv
  - path: findings/code/grb-250118b-tess-optical/local-1.csv
    label: local-1.csv
  - path: findings/code/grb-250118b-tess-optical/local.csv
    label: local.csv
  - path: findings/code/grb-250118b-tess-optical/local1.csv
    label: local1.csv
  - path: findings/code/grb-250118b-tess-optical/map-1.csv
    label: map-1.csv
  - path: findings/code/grb-250118b-tess-optical/map-2.csv
    label: map-2.csv
  - path: findings/code/grb-250118b-tess-optical/map-3.csv
    label: map-3.csv
  - path: findings/code/grb-250118b-tess-optical/moc.csv
    label: moc.csv
  - path: findings/code/grb-250118b-tess-optical/motion.csv
    label: motion.csv
  - path: findings/code/grb-250118b-tess-optical/neighbors.csv
    label: neighbors.csv
  - path: findings/code/grb-250118b-tess-optical/notices.csv
    label: notices.csv
  - path: findings/code/grb-250118b-tess-optical/observation.json
    label: observation.json
  - path: findings/code/grb-250118b-tess-optical/paired.csv
    label: paired.csv
  - path: findings/code/grb-250118b-tess-optical/papers.csv
    label: papers.csv
  - path: findings/code/grb-250118b-tess-optical/peaks.csv
    label: peaks.csv
  - path: findings/code/grb-250118b-tess-optical/peaks13.csv
    label: peaks13.csv
  - path: findings/code/grb-250118b-tess-optical/position.csv
    label: position.csv
  - path: findings/code/grb-250118b-tess-optical/prf-1-45.csv
    label: prf-1-45.csv
  - path: findings/code/grb-250118b-tess-optical/prf-1-557.csv
    label: prf-1-557.csv
  - path: findings/code/grb-250118b-tess-optical/prf-513-45.csv
    label: prf-513-45.csv
  - path: findings/code/grb-250118b-tess-optical/prf-513-557.csv
    label: prf-513-557.csv
  - path: findings/code/grb-250118b-tess-optical/prompt.csv
    label: prompt.csv
  - path: findings/code/grb-250118b-tess-optical/recurrence.csv
    label: recurrence.csv
  - path: findings/code/grb-250118b-tess-optical/regions.csv
    label: regions.csv
  - path: findings/code/grb-250118b-tess-optical/search.csv
    label: search.csv
  - path: findings/code/grb-250118b-tess-optical/sector-1.csv
    label: sector-1.csv
  - path: findings/code/grb-250118b-tess-optical/sector-2.csv
    label: sector-2.csv
  - path: findings/code/grb-250118b-tess-optical/sector-3.csv
    label: sector-3.csv
  - path: findings/code/grb-250118b-tess-optical/sha256.txt
    label: sha256.txt
  - path: findings/code/grb-250118b-tess-optical/sources.csv
    label: sources.csv
  - path: findings/code/grb-250118b-tess-optical/stack-pixels.csv
    label: stack-pixels.csv
  - path: findings/code/grb-250118b-tess-optical/stacks.csv
    label: stacks.csv
  - path: findings/code/grb-250118b-tess-optical/stars-1.csv
    label: stars-1.csv
  - path: findings/code/grb-250118b-tess-optical/stars.csv
    label: stars.csv
  - path: findings/code/grb-250118b-tess-optical/stars0.csv
    label: stars0.csv
  - path: findings/code/grb-250118b-tess-optical/stars1.csv
    label: stars1.csv
  - path: findings/code/grb-250118b-tess-optical/template.csv
    label: template.csv
  - path: findings/code/grb-250118b-tess-optical/ztf-1.csv
    label: ztf-1.csv
  - path: findings/code/grb-250118b-tess-optical/ztf-2.csv
    label: ztf-2.csv
  - path: findings/code/grb-250118b-tess-optical/ztf-4.csv
    label: ztf-4.csv
  - path: findings/code/grb-250118b-tess-optical/ztf-5.csv
    label: ztf-5.csv
  - path: findings/code/grb-250118b-tess-optical/ztf.csv
    label: ztf.csv
---

## Plain-language summary

The TESS space telescope recorded a new point of light in a 200-second exposure spanning a gamma-ray burst. Its fading resembles the afterglow of an explosion, although a flaring star in this crowded field could mimic it.

## Introduction

On 18 January 2025, four spacecraft detected the long gamma-ray burst GRB 250118B. The Interplanetary Network (IPN) used arrival times to narrow the search to [4.5 square degrees](https://gcn.nasa.gov/circulars/39017). The [main gamma-ray pulses](https://gcn.nasa.gov/circulars/39019) lasted about nine seconds.

## Methods

We searched 117,694 usable detector positions in the part of that area covered by the Transiting Exoplanet Survey Satellite (TESS). We fitted the telescope’s response to a point source, tied the position to seven Gaia stars and measured the light curve against separate sets of earlier exposures. We also shifted the trigger time, checked eight other TESS observing sectors and compared images from the Zwicky Transient Facility (ZTF).

## Results

The optical source lies at right ascension 105.43853° and declination −29.22263° (ICRS), near the edge of the [IPN 90% region](https://www.ioffe.ru/LEA/GRBs/GRB250118_T13107/IPN/GRB250118B_IPN_map_hpx_moc.fits.gz). Map cells at least as dense as the source position contain 88.6% of the probability. The first three excess rates were 201 ± 5, 259 ± 5 and 110 ± 5 electrons per second. After the first exposure the light faded approximately as time to the power −1.00 ± 0.02, with a measurable excess in a stack spanning 31–114 minutes.

## Discussion

The first exposure began 133 seconds before the trigger, so the brighter second frame does not establish when the optical light peaked. A test requiring a rise and sustained emission scored 26.43 here versus a maximum of 4.40 in 536,893 overlapping local comparisons. We searched multiple burst fields and time windows, so these scores give no formal probability of association. The weak apparent drift was matched or exceeded in 71 of 700 simulations of a stationary source, leaving slow motion unresolved. Two ZTF images taken about 27 hours later were too shallow to test the extrapolated decline. Images from another telescope near 03:38 UTC would offer the most useful check.
