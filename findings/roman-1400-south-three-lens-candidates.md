---
id: roman-1400-south-three-lens-candidates
name: "J020307.6-224359 and two more strong-lens candidates in Roman program 1400 South"
batch_count: 3
short_description: "Three galaxies in new Roman images have curved arcs that may be distant galaxies bent by gravity."
claim: "Three candidate galaxy-scale strong lenses in public Roman program 1400 images. In J020307.6-224359, a 150-degree arc and an opposite counter-image fit one source behind an elliptical mass (Einstein radius 1.315 ± 0.010 arcsec; BIC better by 100 than the best unlensed model tried); a model fitted to the arc alone predicts the counter-image's place, and its flux within the 95% range. J011424.6-335839 fails the same flux test and J020310.0-224608 has no confirmed counter-image. No redshift is measured for any galaxy or arc."
claim_type: candidate
status: candidate
kind: strong-gravitational-lens-candidates
uat:
  - Strong gravitational lensing
  - Gravitational lensing
  - Elliptical galaxies
hunt: strong-lenses-roman
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2027-01-01"

viewer: figure
images:
  cutouts:
    - src: "findings/assets/roman-1400-south-three-lens-candidates/cutout.webp"
      label: "J020307.6-224359, Roman F158 (N up, E left)"
    - src: "findings/assets/roman-1400-south-three-lens-candidates/cutout_galaxy_removed.webp"
      label: "J020307.6-224359, Roman F158, smooth galaxy light subtracted"
  fov_arcsec: 6
  figure: "findings/assets/roman-1400-south-three-lens-candidates/figure.webp"
  figure_caption: "One row per candidate; north up, east left, each panel 6 arcsec wide. Columns: Roman image; the same with the galaxy's smooth light removed; best lens model with its critical curve (dashed); data minus model. The feature marked 'unconfirmed' differs between detectors and is missing in a separate visit. Patterns in the galaxy cores are subtraction residue. Images: NASA/STScI/MAST (Roman program 1400)."

coords:
  ra_deg: 30.78167
  dec_deg: -22.73295
  epoch_mjd: null

identifiers:
  - "J020307.6-224359"
  - "DES 1230039965"
  - "DESJ020307-224358"
  - "WISEA J020307.61-224358.2"
  - "J020310.0-224608"
  - "DES 1230043382"
  - "WISEA J020310.04-224607.9"
  - "J011424.6-335839"
  - "DES 1150565927"
  - "WISEA J011424.62-335838.6"

summary_rows:
  - label: Strongest candidate
    value: "J020307.6-224359"
    dim: "Einstein radius 1.315 ± 0.010″; arc and counter-image seen on two detectors"
  - label: Blind test, counter-image / arc flux
    value: "0.39 predicted, 0.32 ± 0.02 seen"
    dim: "J020307.6-224359, fitted to the arc alone; p = 0.18"
  - label: Earlier inspection
    value: "scored as a non-lens from the ground"
    dim: "J020307.6-224359 in DES Y6 Space Warps (González et al. 2026, Table 5)"
  - label: The other two
    value: "1.007 ± 0.032″ and 0.773 ± 0.010″"
    dim: "J020310.0-224608: lens allowed, not required. J011424.6-335839: blind flux test failed"
  - label: Missing
    value: "all redshifts"
    dim: "Two or three exposures each; our preset confirmation rule needs four"

viewer_data: {}

reproduce:
  command: "python3 findings/code/roman-1400-south-three-lens-candidates/analyze.py"
  files:
    - path: findings/code/roman-1400-south-three-lens-candidates/analyze.py
      label: "Checks the tables and recomputes model comparisons, detector agreement, blind-test ratios and example masses (standard library, about a second; does not refit images)"
    - path: findings/code/roman-1400-south-three-lens-candidates/measurements.json
      label: "Lens models, unlensed alternatives, blind tests, detector tests, color checks, example masses, catalog distances"
    - path: findings/code/roman-1400-south-three-lens-candidates/candidates.csv
      label: "Positions, arcs and lens-model values of the three candidates"
  repo: null
  data_inputs: "Roman WFI level 3 images r01400_p_v01142047001016_031m24x55y70_f158 and r01400_p_v01140093001003_017m34x35y55_f129, and the level 2 exposures listed in measurements.json (MAST, program 1400); Dark Energy Survey catalog; Legacy Surveys DECam g, r, i, z images"

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, program 1400 (High Latitude Wide Area Survey); Dark Energy Camera at NOIRLab's Cerro Tololo (DES, Legacy Surveys)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Roman High Latitude Wide Area Survey (program 1400); Dark Energy Survey; Legacy Surveys"
  release: "Roman program 1400, public at MAST, December 2026; DES and Legacy Surveys public data"
  usage_rules: "Roman images are public at MAST. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555. DECam images: Dark Energy Survey, NOIRLab/NSF/AURA; Legacy Surveys / D. Lang (Perimeter Institute)."

known_check:
  date: "2027-01-01"
  sources:
    - "González et al. 2026 (arXiv:2501.15679), DES Y6 Space Warps: Table 4 (2,606 expert-graded candidates) and Table 5 (20,551 inspected subjects)"
    - "Legacy Surveys lens searches: Huang+20, Huang+21, Dawes+23, Storfer+24, Inchausti+25"
    - "DESI lens searches: arXiv:2509.16033, arXiv:2512.04275, arXiv:2509.18089 (21 of 73 systems readable)"
    - "SuGOHI with HOLISMOKES; lenscat (32,838 rows); Euclid DR1 lens candidates"
    - "SIMBAD (IDIA mirror) and NED, 15″ cones"
    - "Skydex, all live findings"
  result: "J020307.6-224359 is in González et al. Table 5 as DESJ020307-224358 (0.05″ away): network score 0.956, Space Warps score 1.65e-7, ensemble score 0.000, and absent from expert Table 4. No list we checked gives any of the three as a lens candidate within 30″. The nearest published candidate, DESJ020307-224708, is a different galaxy 71″ from J020310.0-224608 and 190″ from J020307.6-224359. SIMBAD has no object within 15″; NED lists the galaxies as survey sources, with no references. Not done: a direct check of the Master Lens Database (reached only through lenscat) or of the lists in arXiv:2612.29317 and arXiv:2612.33956, which other Skydex entries say cover other fields."

reported_to: "not yet"
---

## Plain-language summary

Three galaxies in new images from NASA's Roman Space Telescope have thin curved arcs beside them. Each arc may be a more distant galaxy whose light is bent by gravity, but only measured distances can prove it.

## Introduction

Ground-based images blur lenses this small into the galaxy in front. Our best candidate was inspected in Dark Energy Survey images and scored as a non-lens (González et al. 2026); Roman separates its arc from the galaxy.

## Methods

We searched 85 Roman images (0.49 deg², program 1400) around 6,841 red galaxies, of which 6,516 could be scored. The search recovered 70% of simulated arcs at 22 AB and 44% at 23 AB, and flagged 1 of 267 ordinary galaxies. It flagged 64 galaxies, and seven remained after review by eye.

We fitted the best four with an elliptical isothermal mass, outside shear and one source, and compared this with unlensed arcs. As a blind test, we hid the far side of the galaxy, fitted the arc alone, and compared the predicted counter-image with the real one (only the galaxy's shape, the sky level and the noise level came from both sides). We also applied each model to separate detectors.

## Results

| | J020307.6−224359 | J020310.0−224608 | J011424.6−335839 |
|---|---|---|---|
| RA, Dec (°) | 30.78167, −22.73295 | 30.79187, −22.76887 | 18.60264, −33.97749 |
| Filter, exposures | F158, 2 | F158, 3 | F129, 2 |
| Galaxy i, g − r (mag) | 18.98, 1.38 | 18.13, 1.39 | 20.54, 0.83 |
| Arc radius, length | 1.20″, 150° | 1.35″, 75° | 0.99″, 104° |
| Einstein radius | 1.315 ± 0.010″ | 1.007 ± 0.032″ | 0.773 ± 0.010″ |
| Mass axis ratio | 0.78 ± 0.07 | 0.60 ± 0.11 | 0.70 ± 0.04 |
| Shear | 0.047 ± 0.019 | 0.045 ± 0.038 | 0.100 ± 0.014 |
| Magnification | 15.4 ± 1.5 | 5.0 ± 1.0 | 6.5 ± 0.5 |
| ΔBIC over smooth galaxy / best unlensed model | +734 / +100 | +960 / −13 (+1 without shear) | +2,933 / +131 |
| Lensed flux / model, two detector sets | 1.06 ± 0.04, 1.02 ± 0.03 | 1.10 ± 0.03, 1.09 ± 0.03 | 1.08 ± 0.03, 1.04 ± 0.02 |
| Blind counter/arc flux: predicted, seen | 0.392, 0.320 ± 0.023 (p = 0.18) | no secure counter-image | 0.165, 0.373 ± 0.015 (p = 0.007) |
| Reading | **lens preferred** | lens allowed, not required | lens preferred, blind flux test failed |

Positive ΔBIC favors the lens.

- **J020307.6−224359** is the strongest: an arc on one side and a compact counter-image 1.60″ out on the other. The mass follows the light (centers separated by 0.009″, axes within 5°). The blind fit puts the counter-image 0.17″ from where it is seen, as far as 68% of predictions scatter. Its flux agrees at 95% but not at 68%. With both images in the fit, the counter-image lies 0.006 ± 0.030″ from the model, which shows consistency, not prediction.
- **J020310.0−224608** has a smooth arc, bluer than its galaxy by 7.5σ in DECam images (7.3σ in the worst of 14 checks). An unlensed arc fits equally well. A faint spot 0.48″ from the center is not a confirmed counter-image: the detector sets disagree by 5.0σ (noise only), and a separate visit shows the arc but not the spot.
- **J011424.6−335839** has an arc and a curved inner feature about 0.5″ from the center, repeated on both detectors. The inner feature is 2.3 times brighter than the arc alone predicts.

![J020307.6-224359: Roman image, subtraction, lens model, residual, separate detectors and DECam color](assets/roman-1400-south-three-lens-candidates/detail_j020307.webp)

![J020310.0-224608: the same panels; the possible counter-image is not confirmed](assets/roman-1400-south-three-lens-candidates/detail_j020310.webp)

![J011424.6-335839: the same panels](assets/roman-1400-south-three-lens-candidates/detail_j011424.webp)

## Discussion

None of the three passed our preset confirmation rule, which needs four exposures. Separate detectors rule out a detector fault for the arcs, but do not show lensing, and most of these exposures probably also went into the images we searched. J011424.6−335839 could be a ringed or interacting galaxy. Its arc is bluer by at least 6.2σ, but two color checks could not separate arc and galaxy; the color of J020307.6−224359's arc also failed one check.

We left out a fourth modeled galaxy because an unlensed arc fits it better (ΔBIC = −70, shear at its limit), and three fainter ones that we did not model or fully check against earlier work. Masses in the attached file assume redshifts and are examples only. Spectra of the arcs and galaxies, J020307.6−224359 first, would decide.
