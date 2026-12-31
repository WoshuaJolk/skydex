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
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-1400-n71-four-image-lens-candidates/cutout.webp"
      label: "N71, Roman F158 (N up, E left)"
    - src: "findings/assets/roman-1400-n71-four-image-lens-candidates/cutout_galaxy_removed.webp"
      label: "N71, Roman F158, smooth galaxy light subtracted, center masked"
  fov_arcsec: 6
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
  - label: The other three
    value: "1.23, 0.59 and 0.44 arcsec"
    dim: "N147, N55 and N45"
  - label: Missing
    value: "spectra"
    dim: "Until the images are shown to be farther away than the galaxy, all four are candidates"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1400-n71-four-image-lens-candidates/misses.csv", "x": "ring_radius_arcsec", "y": ["miss_percent_of_ring"], "by": "group", "log": "y"}
    mode: "scatter"
    x_label: "Ring radius (arcsec)"
    y_label: "Position miss (percent of ring radius)"
    y_log: true
    series:
      - label: "N71"
        style: points
        points:
          [[1.711, 0.69]]
      - label: "N147, N55 and N45"
        style: points
        points:
          [[1.228, 1.83], [0.591, 2.26], [0.437, 2.37]]
      - label: "Proven lenses (Hubble)"
        style: points
        points:
          [[0.711, 2.82], [0.808, 1.49], [0.631, 4.65], [1.221, 0.83], [0.481, 2], [0.641, 4.61], [1.073, 5.12], [1.514, 3.83],
           [1.823, 6.05], [1.193, 3.7], [1.186, 2.53], [0.4, 22.26], [0.896, 0.5], [0.883, 1.48], [1.868, 4.01], [0.682, 1.81],
           [0.685, 3.11], [1.202, 5.56]]
reproduce:
  command: "python3 findings/code/roman-1400-n71-four-image-lens-candidates/verify.py"
  files:
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/misses.csv
      label: The numbers in the chart
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/verify.py
      label: "Fits the lens model and recomputes the quoted numbers (numpy, scipy)"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/candidates.csv
      label: "Positions, ring radii, model and light shapes, redshift estimates, Roman image names"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/image_positions.csv
      label: "Measured positions of the four images in each system"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/proven_lenses_castles.csv
      label: "Image positions of the 18 proven lenses (CASTLES, Hubble)"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/review_counts.csv
      label: "How the hidden controls were graded, per batch"
    - path: findings/code/roman-1400-n71-four-image-lens-candidates/n71_arc_color.csv
      label: "Arc color of N71 against its galaxy"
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
  sources: ["SIMBAD", "NED", "Skydex", "lenscat", "SuGOHI lists", "Euclid DR1 lens lists", "DESI lens lists", "arXiv:2612.29317", "arXiv:2612.33956 (field positions)", "OpenAlex", "arXiv", "Zenodo"]
  result: "None of the four is listed as a lens within 25 arcsec. NED lists all four galaxies as infrared sources, and none as a lens. The nearest published lens candidate is 271 arcsec away (from N45). VizieR did not answer on 31 December, so its full catalog search was not done."
reported_to: "not yet"
---

## Plain-language summary

In new pictures from NASA's Roman Space Telescope we found four galaxies that each seem to have four copies of a more distant galaxy around them. Gravity can do this, but only measured distances can prove it.

![The four candidates. Top: Roman image. Bottom: the same with the smooth light of the front galaxy subtracted and its center masked.](assets/roman-1400-n71-four-image-lens-candidates/four.webp)

North is up and east is left. The pictures are 6.0, 4.6, 3.0 and 2.4 arcsec wide, from left to right.

## Introduction

Four-image lenses are rare and useful, because the four positions tightly limit how mass is spread in the front galaxy. Roman resolves rings under 1 arcsec that ground surveys cannot.

## Methods

We ranked about 517,000 galaxies in 97 square degrees of public Roman images with four small neural networks, then an AI model (Claude) looked at pictures of 1,540 new high-ranked ones and graded each without seeing its score. Hidden controls were mixed in: 104 of 147 pictures of published candidates (91 systems, some shown more than once) and 3 of 227 ordinary galaxies were graded possible or strong. We fitted one elliptical lens to the four positions, and ran the same fit on 18 proven lenses with Hubble positions (CASTLES).

## Results

| Name | RA, Dec (deg) | Ring radius (arcsec) | Position miss (arcsec) | Miss / ring | Galaxy redshift (estimate) |
|---|---|---:|---:|---:|---:|
| N71 | 39.29151, -8.87708 | 1.71 | 0.012 | 0.7% | 0.28 |
| N147 | 37.02546, -22.99112 | 1.23 | 0.022 | 1.8% | 0.74 |
| N55 | 32.62365, -17.47029 | 0.59 | 0.013 | 2.3% | 0.52 |
| N45 | 37.20566, -4.93350 | 0.44 | 0.010 | 2.4% | 1.3 (uncertain) |

The proven lenses miss by 0.5% to 22% of the ring radius (median 3.4%). In N71 the fitted mass and the galaxy light have the same shape and direction (axis ratio 0.74 and 0.73, 14 and 13 degrees), and the arcs are bluer than the galaxy: compared with the galaxy, they are 3.9 ± 0.7 times stronger in Legacy Survey g than in Roman F158.

## Discussion

A good fit is not proof: an automatic version of the test also passed some ring galaxies. The images of N71 and N147 are stretched into arcs, so the fit uses the peak of each. In N147 the fitted mass is flatter than the light (0.61 against 0.85) and turned by about 12 degrees, so other mass nearby may be pulling too. N55 is faint, and N45 could be clumps in one galaxy. No astronomer has reviewed these four yet. The deciding test is a spectrum showing the images are farther away than the galaxy. Not found in the published lens lists we checked, NED, SIMBAD or Skydex on 30 and 31 December 2026.
