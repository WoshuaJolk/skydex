---
id: grb-230309a-tess-optical
name: A candidate optical counterpart to GRB 230309A in TESS images
short_description: A point of light in the gamma-ray burst’s sky region faded over the next few hours.
claim: TESS recorded a fading optical transient within the IPN localization of the long gamma-ray burst GRB 230309A. Its timing, position and persistence support a candidate association that lacks independent optical confirmation.
claim_type: new discovery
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
  ra_deg: 88.72365236
  dec_deg: -62.54789931
  epoch_mjd: 60012.52335228431
identifiers:
- GRB 230309A
- GRB230309_T45138
summary_rows:
- label: First TESS exposure
  value: T ≈ 15.55
  dim: Excess light averaged over the retained samples in a 200-second frame
- label: Optical position
  value: 05h 54m 53.68s   −62° 32′ 52.4″
  dim: ICRS, with a 4″ working search radius in a crowded field
- label: Repeat search
  value: 19 sectors at 200 s cadence
  dim: No comparable rise and fading at this position in 225,345 other overlapping windows
images:
  cutout: findings/assets/grb-230309a-tess-optical/trigger.webp
  cutouts:
  - src: findings/assets/grb-230309a-tess-optical/trigger.webp
    label: TESS burst frame · −21 to +179 s
  - src: findings/assets/grb-230309a-tess-optical/next.webp
    label: TESS next frame · +3 to 6 min
  - src: findings/assets/grb-230309a-tess-optical/third.webp
    label: TESS · +6 to 10 min
  - src: findings/assets/grb-230309a-tess-optical/ten-minutes.webp
    label: TESS · +10 to 16 min
  - src: findings/assets/grb-230309a-tess-optical/twenty-minutes.webp
    label: TESS · +16 to 33 min
  - src: findings/assets/grb-230309a-tess-optical/before.webp
    label: TESS · preceding 7 min
  cutout_label: TESS, 9 Mar 2023. Orange shows excess light and blue shows deficits against a fixed, earlier grz field from Legacy Surveys / D. Lang (Perimeter Institute). The final frame precedes the burst.
  fov_arcsec: 302
  crosshair: true
  figure: findings/assets/grb-230309a-tess-optical/light-curve.webp
  figure_caption: TESS differences and count rates. The fit excludes the burst frame. Bars show time spans and scatter from shifted exposures.
credit:
  observed_by: NASA’s TESS mission and the Interplanetary Network. Static sky from Legacy Surveys / D. Lang (Perimeter Institute).
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe measured the TESS images. Waratkar et al., Kozyrev et al. and Ridnaia et al. reported the burst, triangulation and Konus-Wind timing.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: TESS, IPN, Gaia DR3, Legacy Surveys DR10 and DELVE-MC DR3
  release: Public TESS sector 62, camera 4, CCD 2 plus 43 comparison sectors. Public IPN probability map.
  usage_rules: Derived measurements and numerical cutouts. Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. Attribution and processing notes accompany the images.
known_check:
  date: '2026-12-27'
  sources:
  - GCN
  - Skydex
  - arXiv
  - OpenAlex
  - Zenodo
  - ExoFOP
  - NED
  - VizieR
  - AAVSO VSX
  - Gaia
  - MAST
  - IRSA
  - Legacy Surveys
  - NOIRLab
  result: The burst is known from GCN 33464, 33484 and 33511. We found no earlier optical association in the sources checked. The checks were incomplete, including SIMBAD and TNS, and do not establish priority. See literature.csv and the README.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/grb-230309a-tess-optical/replay.py
  data_inputs: Offline with NumPy, SciPy, pandas and Astropy. The README explains optional public archive downloads, comparison-field tests and figure regeneration.
  files:
  - path: findings/code/grb-230309a-tess-optical/README.md
    label: README.md
  - path: findings/code/grb-230309a-tess-optical/replay.py
    label: replay.py
  - path: findings/code/grb-230309a-tess-optical/alternatives.py
    label: alternatives.py
  - path: findings/code/grb-230309a-tess-optical/archive.py
    label: archive.py
  - path: findings/code/grb-230309a-tess-optical/field.py
    label: field.py
  - path: findings/code/grb-230309a-tess-optical/lightcurve.py
    label: lightcurve.py
  - path: findings/code/grb-230309a-tess-optical/photometry.py
    label: photometry.py
  - path: findings/code/grb-230309a-tess-optical/recurrence.py
    label: recurrence.py
  - path: findings/code/grb-230309a-tess-optical/render.py
    label: render.py
  - path: findings/code/grb-230309a-tess-optical/screen.py
    label: screen.py
  - path: findings/code/grb-230309a-tess-optical/visits.py
    label: visits.py
  - path: findings/code/grb-230309a-tess-optical/230309A_visit61.json
    label: 230309A_visit61.json
  - path: findings/code/grb-230309a-tess-optical/230309A_visit63.json
    label: 230309A_visit63.json
  - path: findings/code/grb-230309a-tess-optical/centroids.csv
    label: centroids.csv
  - path: findings/code/grb-230309a-tess-optical/controls.csv
    label: controls.csv
  - path: findings/code/grb-230309a-tess-optical/covariance.csv
    label: covariance.csv
  - path: findings/code/grb-230309a-tess-optical/delve-photometry.csv
    label: delve-photometry.csv
  - path: findings/code/grb-230309a-tess-optical/delve.csv
    label: delve.csv
  - path: findings/code/grb-230309a-tess-optical/detector-wcs.txt
    label: detector-wcs.txt
  - path: findings/code/grb-230309a-tess-optical/examples.csv
    label: examples.csv
  - path: findings/code/grb-230309a-tess-optical/extra-field-peaks.csv
    label: extra-field-peaks.csv
  - path: findings/code/grb-230309a-tess-optical/extra-field-tests.csv
    label: extra-field-tests.csv
  - path: findings/code/grb-230309a-tess-optical/extremes.csv
    label: extremes.csv
  - path: findings/code/grb-230309a-tess-optical/failed-repeats.csv
    label: failed-repeats.csv
  - path: findings/code/grb-230309a-tess-optical/ffi.csv
    label: ffi.csv
  - path: findings/code/grb-230309a-tess-optical/field-stacks.csv
    label: field-stacks.csv
  - path: findings/code/grb-230309a-tess-optical/fixed-positions.csv
    label: fixed-positions.csv
  - path: findings/code/grb-230309a-tess-optical/frames.csv
    label: frames.csv
  - path: findings/code/grb-230309a-tess-optical/gaia.csv
    label: gaia.csv
  - path: findings/code/grb-230309a-tess-optical/gaussian-tie.csv
    label: gaussian-tie.csv
  - path: findings/code/grb-230309a-tess-optical/geometry.csv
    label: geometry.csv
  - path: findings/code/grb-230309a-tess-optical/injections.csv
    label: injections.csv
  - path: findings/code/grb-230309a-tess-optical/ipn.csv
    label: ipn.csv
  - path: findings/code/grb-230309a-tess-optical/legacy-credit.txt
    label: legacy-credit.txt
  - path: findings/code/grb-230309a-tess-optical/legacy.csv
    label: legacy.csv
  - path: findings/code/grb-230309a-tess-optical/literature.csv
    label: literature.csv
  - path: findings/code/grb-230309a-tess-optical/model-tests.csv
    label: model-tests.csv
  - path: findings/code/grb-230309a-tess-optical/motion-pixels.csv
    label: motion-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/motion.csv
    label: motion.csv
  - path: findings/code/grb-230309a-tess-optical/notices.csv
    label: notices.csv
  - path: findings/code/grb-230309a-tess-optical/observation.json
    label: observation.json
  - path: findings/code/grb-230309a-tess-optical/operators.csv
    label: operators.csv
  - path: findings/code/grb-230309a-tess-optical/other-catalogs.csv
    label: other-catalogs.csv
  - path: findings/code/grb-230309a-tess-optical/peaks.csv
    label: peaks.csv
  - path: findings/code/grb-230309a-tess-optical/predictions.csv
    label: predictions.csv
  - path: findings/code/grb-230309a-tess-optical/prf-1536-1069.csv
    label: prf-1536-1069.csv
  - path: findings/code/grb-230309a-tess-optical/prf-1536-557.csv
    label: prf-1536-557.csv
  - path: findings/code/grb-230309a-tess-optical/prf-2048-1069.csv
    label: prf-2048-1069.csv
  - path: findings/code/grb-230309a-tess-optical/prf-2048-557.csv
    label: prf-2048-557.csv
  - path: findings/code/grb-230309a-tess-optical/rates.csv
    label: rates.csv
  - path: findings/code/grb-230309a-tess-optical/recurrence.csv
    label: recurrence.csv
  - path: findings/code/grb-230309a-tess-optical/regions.csv
    label: regions.csv
  - path: findings/code/grb-230309a-tess-optical/search.csv
    label: search.csv
  - path: findings/code/grb-230309a-tess-optical/sector-1.csv
    label: sector-1.csv
  - path: findings/code/grb-230309a-tess-optical/sector-2.csv
    label: sector-2.csv
  - path: findings/code/grb-230309a-tess-optical/sector-3.csv
    label: sector-3.csv
  - path: findings/code/grb-230309a-tess-optical/sha256.txt
    label: sha256.txt
  - path: findings/code/grb-230309a-tess-optical/short-samples.csv
    label: short-samples.csv
  - path: findings/code/grb-230309a-tess-optical/sources.csv
    label: sources.csv
  - path: findings/code/grb-230309a-tess-optical/spatial.csv
    label: spatial.csv
  - path: findings/code/grb-230309a-tess-optical/stack-pixels.csv
    label: stack-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/star-pixels.csv
    label: star-pixels.csv
  - path: findings/code/grb-230309a-tess-optical/stars.csv
    label: stars.csv
  - path: findings/code/grb-230309a-tess-optical/tiles.csv
    label: tiles.csv
  - path: findings/code/grb-230309a-tess-optical/time-positions.csv
    label: time-positions.csv
  - path: findings/code/grb-230309a-tess-optical/training.csv
    label: training.csv
  - path: findings/code/grb-230309a-tess-optical/visits.csv
    label: visits.csv
  - path: findings/assets/grb-230309a-tess-optical/localization.webp
    label: localization.webp
  - path: findings/assets/grb-230309a-tess-optical/legacy-field.webp
    label: legacy-field.webp
---

## Plain-language summary

A space telescope watching a crowded star field caught a point of light as several spacecraft recorded a gamma-ray burst. The light faded in the following hours, making it a candidate for the optical glow of the explosion.

## Introduction

AstroSat recorded a bright, long burst on 9 March 2023 ([GCN 33464](https://gcn.nasa.gov/circulars/33464)). The Interplanetary Network (IPN) narrowed its origin to a strip nearly three degrees long ([GCN 33484](https://gcn.nasa.gov/circulars/33484)), leaving many stars inside the search area.

## Methods

We searched 6,652 usable pixel positions in that strip in full-frame images from the Transiting Exoplanet Survey Satellite (TESS). We fitted the telescope’s response to a point source, checked the position against 13 Gaia stars and measured later images with separate reference exposures. To test for false matches, we shifted the burst time across the field and checked the same sky position in 44 observing sectors.

## Results

The optical position lies inside the IPN 90% probability region, at right ascension 88.72365° and declination −62.54790° (ICRS). The excess fell from 95.3 ± 2.8 to 54.5 ± 2.7 electrons per second in consecutive 200-second frames and remained visible in stacks covering 0.55–2.55 and 2.55–10.05 hours. A test requiring both an initial rise and sustained emission scored 29.14 here versus a maximum of 18.94 in 79,303,888 overlapping position and time comparisons.

## Discussion

The comparisons share pixels and exposures, so they give no formal probability of association. Two faint sources lie within a working 4″ search radius, a stellar flare remains possible, and all optical detections come from one instrument in one band. The first frame spans the entire [Konus-Wind burst](https://gcn.nasa.gov/circulars/33511) and almost two more minutes, so separate, faster images around 12:32 UTC would be the best test of whether any light arrived during the gamma rays.
