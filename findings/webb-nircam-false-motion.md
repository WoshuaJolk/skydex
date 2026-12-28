---
id: webb-nircam-false-motion
name: A detector change can mimic motion beside bright stars in Webb images
short_description: A spot near bright stars appears to move when Webb changes detectors. Its position depends on where the star lands.
claim: A fixed 0.30″ shift between NIRCam B4 and B2 describes bright stars in UDS but fails in COSMOS. A position-dependent rule predicted both residual signs for 10 of 10 usable stars in separate COSMOS exposures, compared with 3 of 10 for the fixed rule.
claim_type: instrumental effect
kind: NIRCam image artifact
uat:
- Astronomy image processing
- Near infrared astronomy
- Space telescopes
moving: false
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-28'
viewer: figure
identifiers: []
summary_rows:
- label: Apparent shift in UDS
  value: 9.57 pixels, about 0.30″
- label: MINERVA test stars
  value: 13 of 13 bright stars, 24 of 31 overall
- label: PRIMER repeat observations
  value: 16 of 16, including 7 with B2 first
- label: Additional COSMOS test
  value: 3/10 fixed, 10/10 position-dependent
credit:
  observed_by: NASA, ESA and CSA JWST NIRCam. MINERVA GO 7814 (PI Adam Muzzin) and PRIMER GO 1837 (PI James S. Dunlop). Two JADES GO 1180 images entered the coverage check.
  measured_by: Wentao Li and collaborators using public calibrated MAST images.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST NIRCam MINERVA and PRIMER
  release: Public calibrated short-wave images from MAST. The detector tests use F162M with F150W2 and PRIMER F150W.
  usage_rules: NASA, ESA and CSA public JWST observations via STScI MAST. Derived contrasts, display cutouts and exposure IDs are provided.
known_check:
  date: '2026-12-28'
  sources:
  - STScI NIRCam documentation
  - Crossref
  - Skydex
  - OpenAlex (rate limited)
  result: NIRCam scattered light and field-dependent point spread functions are known. This test quantifies a specific detector offset. The optical cause and priority of this measurement remain unresolved.
reported_to: not yet
images:
  cutout: findings/assets/webb-nircam-false-motion/blink.webp
  cutout_label: MINERVA visits 001 and 002. Each frame averages 12 registered exposures on one NIRCam detector. Ticks track the apparent spot near a bright star. The field spans about 1.9″ in the B4 orientation.
  crosshair: false
  fov_arcsec: 1.9
  figure: findings/assets/webb-nircam-false-motion/test.webp
  figure_caption: A different star observed by two Webb programs. The colored images show B4 minus B2. Circles mark the predicted excess and deficit. The graph compares the fixed predictions at zero degrees with rotated pairs.
reproduce:
  command: python3 -B findings/code/webb-nircam-false-motion/replay.py
  data_inputs: Signed detector responses at 360 orientations and star selections for UDS and COSMOS. The linked supplement includes the MAST receipts and image reconstruction.
  files:
  - path: findings/code/webb-nircam-false-motion/README.md
    label: Methods, limitations, sources and reconstruction instructions
  - path: findings/code/webb-nircam-false-motion/replay.py
    label: Offline numerical checks
  - path: findings/code/webb-nircam-false-motion/checkghost.py
    label: Filter the star cutouts and rotate the two offsets
  - path: findings/code/webb-nircam-false-motion/diagnostic.py
    label: Alternative offset using the star position on each chip
  - path: findings/code/webb-nircam-false-motion/hold-checks.csv
    label: hold-checks.csv
  - path: findings/code/webb-nircam-false-motion/hold-responses.csv
    label: Both detector contrasts at all 360 angles for the test stars
  - path: findings/code/webb-nircam-false-motion/pilot-adjusted.csv
    label: pilot-adjusted.csv
  - path: findings/code/webb-nircam-false-motion/pilot-fixed.csv
    label: pilot-fixed.csv
  - path: findings/code/webb-nircam-false-motion/pilot-objects.csv
    label: pilot-objects.csv
  - path: findings/code/webb-nircam-false-motion/primer-checks.csv
    label: primer-checks.csv
  - path: findings/code/webb-nircam-false-motion/primer-responses.csv
    label: PRIMER contrasts at all 360 angles
  - path: findings/code/webb-nircam-false-motion/replication.txt
    label: Recorded selection and adjusted rule before the new image test
  - path: findings/code/webb-nircam-false-motion/sample.csv
    label: sample.csv
  - path: findings/code/webb-nircam-false-motion/screened.csv
    label: screened.csv
  - path: findings/code/webb-nircam-false-motion/summary.csv
    label: Sample sizes, signs and rotated controls
  - path: findings/code/webb-nircam-false-motion/targets.csv
    label: targets.csv
  - path: findings/code/webb-nircam-false-motion/test-adjusted.csv
    label: test-adjusted.csv
  - path: findings/code/webb-nircam-false-motion/test-fixed.csv
    label: test-fixed.csv
  - path: findings/code/webb-nircam-false-motion/test-objects.csv
    label: test-objects.csv
  - path: findings/code/webb-nircam-false-motion/train-checks.csv
    label: train-checks.csv
  - path: findings/code/webb-nircam-false-motion/train-responses.csv
    label: train-responses.csv
  - path: findings/code/webb-nircam-false-motion/visitlist.csv
    label: visitlist.csv
  repo: https://github.com/VictorLiwentao/skydex/tree/1b116930212916c62e7d8ad556b6c0f87b34ec5a/findings/code/webb-nircam-false-motion
---

## Plain-language summary

A small spot near a bright star appeared to move by almost ten pixels between two Webb visits. The direction followed the detector, and the distance depended on where the star landed on each chip.

## Introduction

We searched 144 public NIRCam exposures in six paired fields for distant Solar System objects. In one example the spot jumped between visits 9.15 hours apart, yet barely moved during either visit. That mismatch prompted a test of the camera.

## Methods

We used two pairs of MINERVA fields to predict where the feature would appear relative to a bright star on detectors B4 and B2. We aligned the images on the star, subtracted B2 from B4 and required a positive residual at the B4 prediction and a negative one at the B2 prediction. We then rotated both offsets together through 337 control angles and repeated the test using a different filter in [PRIMER](https://www.stsci.edu/jwst/science-execution/program-information?id=1837).

## Results

In the UDS field the two predicted locations are 9.57 pixels apart. The brighter subset required peaks on both detectors above 5,000 times the robust image scatter. The median of the weaker signed contrast exceeded every rotated median in both programs.

| Test sample | Both signs correct | Median contrast | Largest rotated median |
| --- | --- | --- | --- |
| MINERVA, all test stars | 24/31 | 0.26 | −0.02 |
| MINERVA, bright subset | 13/13 | 4.08 | 0.09 |
| PRIMER, paired stars | 16/16 | 3.61 | 0.05 |
| PRIMER, excluding stars in the two original pairs | 12/12 | 3.90 | 0.17 |

PRIMER observed the same stars at other dates, with B2 first in seven pairs. The programs share targets and the rotated controls are correlated. The values measure filtered image contrast and have no direct conversion to statistical significance.

The fixed rule failed in a different field, COSMOS, where only 3 of 5 usable stars showed both signs. After that test we adjusted the second offset using the star’s position on B2 and recorded the revised rule before retrieving images of 16 other targets. Ten passed the selection, all in COSMOS. The revised rule predicted both signs for **10 of 10**, compared with **3 of 10** for the fixed shift. The revised median contrast was 2.18, above all 337 rotations (maximum 0.15).

## Discussion

Before accepting a two-visit moving object near a bright star, check motion within each visit and compare positions relative to the star on each detector. [Scattered light](https://jwst-docs.stsci.edu/known-issues/nircam-known-issues/nircam-scattered-light-artifacts) or changes in the [point spread function](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-performance/nircam-point-spread-functions) could contribute. Other roll angles and detectors would further test the model. We claim no Solar System discovery or first identification of the optical cause.

[Full image reconstruction and public exposure identifiers](https://github.com/VictorLiwentao/skydex/tree/1b116930212916c62e7d8ad556b6c0f87b34ec5a/findings/code/webb-nircam-false-motion)
