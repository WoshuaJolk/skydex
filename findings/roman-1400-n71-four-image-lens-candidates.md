---
id: roman-1400-n71-four-image-lens-candidates
name: "N71 (J023709.9-085237) and 3 more four-image lens candidates"
batch_count: 4
short_description: "One hidden galaxy may appear four times around a nearer one, in new Roman telescope pictures."
claim: "Four candidate four-image gravitational lenses in public Roman program 1400 images. For N71 a singular isothermal ellipse with no external shear reproduces the four image positions to 0.012 arcsec rms (Einstein radius 1.71 arcsec, 3 degrees of freedom). No spectroscopic redshifts yet."
claim_type: candidate
kind: gravitational-lens
uat:
  - Strong gravitational lensing
  - Gravitational lensing
hunt: strong-lenses-roman
moving: false
discoverer: "Bryan Helmig (@bryanhelmig), with AI agents (Claude)"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/roman-1400-n71-four-image-lens-candidates/cutout.webp"
      label: "N71, Roman F158 (N up, E left)"
    - src: "findings/assets/roman-1400-n71-four-image-lens-candidates/cutout_galaxy_removed.webp"
      label: "N71, Roman F158, smooth galaxy light subtracted, center masked"
  fov_arcsec: 6
  figure: "findings/assets/roman-1400-n71-four-image-lens-candidates/figure.webp"
  figure_caption: "Rows: the four candidates. Columns: Roman image (dashed circle: ring radius), the same with the front galaxy's smooth light subtracted and center masked, the best-fitting lens model blurred to Roman sharpness, and data minus model on the same brightness scale. Colors show brightness in one filter (F158; F146 for N45). North up, east left. Data: NASA Roman, MAST, program 1400."
coords:
  ra_deg: 39.29151
  dec_deg: -8.87708
  epoch_mjd: null
identifiers:
  - "J023709.9-085237"
  - "WISEA J023709.97-085237.4"
  - "J022806.1-225928"
  - "WISEA J022806.10-225928.2"
  - "J021029.6-172813"
  - "WISEA J021029.65-172813.1"
  - "J022849.3-045600"
  - "WISEA J022849.33-045600.9"
summary_rows:
  - label: N71 ring radius
    value: "1.71 arcsec"
    dim: "Position miss 0.012 arcsec, no external shear"
  - label: N71 whole-picture test
    value: "0 of 12"
    dim: "Scrambled controls that fit a lens as well"
  - label: The other three
    value: "1.23, 0.59 and 0.44 arcsec"
    dim: "N147, N55 and N45"
  - label: Missing
    value: "spectra"
    dim: "Until the images are shown to be farther away than the galaxy, all four are candidates"
viewer_data: {}
reproduce:
  command: "python3 findings/code/roman-1400-n71-four-image-lens-candidates/verify.py"
  files:
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/verify.py
      label: "Fits the lens model and recomputes the quoted fit, mass and control numbers (numpy, scipy)"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/picture_fit.py
      label: "Whole-picture fit: lens against no lens, with turned and scrambled controls"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/scrambled_controls.csv
      label: "Results of picture_fit.py with 12 scrambled controls each"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/visits.csv
      label: "Strength of each image in every separate Roman visit"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/n45_colors.csv
      label: "Brightness of the four spots of N45 in five Roman filters, relative to F146"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/n71_arc_color.csv
      label: "Arc color of N71 against its galaxy"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/candidates.csv
      label: "Positions, ring radii, model and light shapes, redshift estimates, Roman image names"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/image_positions.csv
      label: "Measured positions of the four images in each system"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/arcs_N71.csv
      label: "N71: Roman image with the galaxy light subtracted, as numbers"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/arcs_N147.csv
      label: "N147: Roman image with the galaxy light subtracted, as numbers"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/arcs_N55.csv
      label: "N55: Roman image with the galaxy light subtracted, as numbers"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/arcs_N45.csv
      label: "N45: Roman image with the galaxy light subtracted, as numbers"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/proven_lenses_castles.csv
      label: "Image positions of the 18 proven lenses (CASTLES, Hubble)"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/misses.csv
      label: "Position miss of the four and of the 18 proven lenses"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/review_counts.csv
      label: "How the hidden controls were graded, per batch"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/README.md
      label: "Method, limits, checks and acknowledgements"
  data_inputs: "Roman WFI level 3 images of program 1400 at MAST (image names in candidates.csv); Legacy Surveys DR10 g, r, i, z images; Legacy Surveys DR10 photometric redshifts through Astro Data Lab"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, program 1400 (High Latitude Wide Area Survey); Legacy Surveys DR10 (color and redshift estimates)"
  measured_by: "Bryan Helmig, with AI agents (Claude), from public data"
  found_by: "Bryan Helmig, with AI agents (Claude)"
data:
  survey: "Roman High Latitude Wide Area Survey; Legacy Surveys"
  release: "Roman program 1400, public at MAST, December 2026; Legacy Surveys DR10"
  usage_rules: "Roman images are public at MAST without login. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555. Legacy Surveys / D. Lang (Perimeter Institute)."
known_check:
  date: "2026-12-31"
  sources: ["SIMBAD", "NED", "Skydex", "lenscat", "SuGOHI lists", "Euclid DR1 lens lists", "Euclid Q1 lens list (2,584 entries)", "DESI lens lists", "arXiv:2612.29317", "arXiv:2612.33956 (field positions)", "OpenAlex", "arXiv", "Zenodo"]
  result: "None of the four is listed as a lens within 25 arcsec. NED lists all four galaxies as infrared sources, and none as a lens. The nearest published lens candidate is 271 arcsec away (from N45). VizieR did not answer on 31 December, so its full catalog search was not done."
reported_to: "not yet"
---

## Plain-language summary

In new pictures from NASA's Roman Space Telescope we found four galaxies that each seem to have four copies of a more distant galaxy around them. Gravity can do this, but only measured distances can prove it.

![N71. Left: the Roman image. Middle: the same with the light of the front galaxy removed. Right: the best-fitting lens model.](assets/roman-1400-n71-four-image-lens-candidates/hero.webp)

## Introduction

Four-image lenses are rare, and the four positions tightly limit how mass is spread in the front galaxy. Roman resolves rings too small for ground surveys.

## Methods

Four small neural networks ranked about 517,000 galaxies in 97 square degrees of public images. An AI model (Claude) graded 1,540 of the best without seeing scores. Hidden controls: 104 of 147 pictures of published candidates and 3 of 227 ordinary galaxies were graded possible or strong.

We ran two tests. First, one elliptical lens was fitted to the four positions, as for 18 proven lenses (CASTLES). Second, the whole picture was fitted with a lens and a free-form source, and compared with the same free light and no lens. As controls, four sectors of each picture were moved to random angles, 12 times.

## Results

| Name | RA, Dec (deg) | Ring (arcsec) | Position miss | Scrambled controls as good | Galaxy redshift (estimate) |
|---|---|---:|---:|---:|---:|
| N71 | 39.29151, -8.87708 | 1.71 | 0.7% | 0 of 12 | 0.28 |
| N147 | 37.02546, -22.99112 | 1.23 | 1.8% | 2 of 12 | 0.74 |
| N55 | 32.62365, -17.47029 | 0.59 | 2.3% | 2 of 12 | 0.52 |
| N45 | 37.20566, -4.93350 | 0.44 | 2.4% | 8 of 12 | 1.3 (uncertain) |

Position miss is a share of the ring radius; proven lenses miss by 0.5% to 22% (median 3.4%).

**N71 is the strongest.** The fitted mass and the galaxy light have the same shape and direction (axis ratio 0.74 and 0.73, 14 and 13 degrees). Its arcs are bluer than the galaxy: 3.9 ± 0.7 times stronger, relative to it, in Legacy Survey g than in Roman F158. The ring needs stars moving at about 276 km/s (source at redshift 2), normal for a massive galaxy.

All four images appear in each separate Roman visit we could measure for N71 (two), N147 (two) and N55 (three).

## Discussion

A good fit is not proof: we picked these four partly because they fit, and ring galaxies can pass the position test. For N147 and N55 the scrambled controls leave room for chance. N45 is the weakest: scrambled pictures often fit as well, and one spot is too faint in F213 to share the others' color. It could be clumps in one galaxy.

No astronomer has reviewed these four yet. The deciding test is a spectrum showing the images are farther away than the galaxy, for N71 first. None is in the published lens lists we checked, NED, SIMBAD or Skydex (30 and 31 December 2026).
