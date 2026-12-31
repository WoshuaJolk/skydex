---
id: spherex-dr1-ten-interstellar-ice-sightlines
name: Ten Interstellar Ice Sightlines in SPHEREx DR1
batch_count: 10
short_description: Ten stars dimmed by frozen water, carbon dioxide and carbon monoxide in nearby dark clouds
claim: SPHEREx DR1 spectra of ten heavily reddened stars behind or within six nearby molecular clouds show 3.05
  um H2O, 4.27 um CO2 and 4.67 um CO ice absorption (H2O optical depth 0.69 to 2.74). H2O repeats within 17% between
  two scans; no earlier ice spectrum was found for any of the ten.
claim_type: measurement
status: candidate
kind: interstellar-ice
uat:
- Astrochemistry
- Interstellar absorption
- Dense interstellar clouds
- Molecular clouds
moving: false
discoverer: Brian Jordan (@bcjordan)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/spherex-dr1-ten-interstellar-ice-sightlines/cutout.webp
  cutout_label: ICE-06 · Spitzer IRAC 8.0/4.5/3.6 um · N up, E left · masked pixels filled
  fov_arcsec: 180
  scale_label: 3' across
  figure: findings/assets/spherex-dr1-ten-interstellar-ice-sightlines/ice_barcodes.webp
  figure_caption: SPHEREx spectra of the ten stars, 2.6 to 5.0 um. Dark bars are light absorbed by ice.
coords:
  ra_deg: 277.326358
  dec_deg: -1.869794
identifiers:
- WISE J182918.32-015211.2
- WISE J041942.39+271446.4
- WISE J053937.49-072557.8
- WISE J183356.64+003252.9
- WISE J053911.60-071309.7
- WISE J160133.08-415223.6
- WISE J162841.77-241616.3
- WISE J182932.07-014453.0
- WISE J182932.41-014029.5
- WISE J034431.57+315728.8
- DOI 10.5281/zenodo.25664862
summary_rows:
- label: 'lead: ICE-06, Serpens'
  value: H2O 2.01 ± 0.09, CO2 1.17 ± 0.06, CO 0.63 ± 0.07
  dim: optical depths; extinction about 47 mag from H-Ks
- label: lead, scan 1 / scan 2
  value: H2O 2.01 / 2.09, CO2 0.98 / 0.73
  dim: two separate passes, 6.15 arcsec images
- label: all ten
  value: H2O 0.69-2.74, CO2 0.54-1.55, CO 0.33-0.91
  dim: CO at 4.4 to 11.6 sigma; OCN- not detected
- label: parent search
  value: 102,240 stars, 996 ice detections in ten clouds
  dim: 0 strong detections when the spectra are sign-flipped
viewer_data:
  export_pill: SPHEREx DR1 ice spectrum of ICE-06, two scans
  plot:
    mode: spectrum
    x_label: Wavelength (um)
    y_label: Optical depth
    y_ref: 0
    series:
    - label: Scan 1
      style: points
      color: '#1d4ed8'
      points:
      - [2.646, -0.101, 0.055]
      - [2.794, 0.032, 0.055]
      - [3.033, 2.025, 0.057]
      - [3.204, 1.066, 0.056]
      - [3.293, 0.715, 0.055]
      - [3.476, 0.391, 0.055]
      - [3.57, 0.19, 0.055]
      - [3.667, 0.098, 0.055]
      - [3.768, -0.011, 0.055]
      - [3.867, -0.023, 0.055]
      - [3.901, 0.026, 0.055]
      - [4.04, 0.002, 0.055]
      - [4.076, 0.011, 0.055]
      - [4.112, -0.044, 0.055]
      - [4.148, -0.028, 0.055]
      - [4.184, -0.022, 0.055]
      - [4.22, 0.023, 0.055]
      - [4.257, 1.262, 0.056]
      - [4.294, 0.73, 0.055]
      - [4.331, 0.149, 0.055]
      - [4.405, 0.086, 0.055]
      - [4.435, 0.078, 0.055]
      - [4.533, 0.054, 0.055]
      - [4.669, 0.739, 0.056]
      - [4.704, 0.316, 0.056]
      - [4.773, 0.046, 0.055]
      - [4.808, 0.007, 0.055]
      - [4.843, -0.025, 0.055]
      - [4.879, -0.015, 0.055]
      - [4.915, -0.013, 0.055]
      - [4.951, -0.011, 0.055]
      - [4.988, -0.055, 0.055]
    - label: Scan 2
      style: points
      color: '#c2410c'
      points:
      - [2.951, 1.919, 0.056]
      - [3.033, 1.934, 0.056]
      - [3.204, 0.796, 0.056]
      - [3.293, 0.65, 0.055]
      - [3.383, 0.581, 0.055]
      - [3.57, 0.129, 0.055]
      - [3.667, 0.081, 0.055]
      - [3.768, 0.018, 0.055]
      - [3.867, -0.01, 0.055]
      - [3.901, -0.011, 0.055]
      - [3.97, 0.006, 0.055]
      - [4.005, -0.0, 0.055]
      - [4.076, -0.027, 0.055]
      - [4.112, -0.051, 0.055]
      - [4.184, -0.11, 0.055]
      - [4.22, 0.077, 0.055]
      - [4.257, 1.041, 0.056]
      - [4.294, 0.339, 0.055]
      - [4.331, 0.022, 0.055]
      - [4.405, 0.01, 0.055]
      - [4.435, 0.024, 0.055]
      - [4.467, 0.048, 0.055]
      - [4.5, 0.072, 0.055]
      - [4.566, 0.069, 0.055]
      - [4.6, 0.068, 0.055]
      - [4.635, 0.136, 0.055]
      - [4.669, 0.704, 0.056]
      - [4.704, 0.163, 0.055]
      - [4.773, -0.03, 0.055]
      - [4.808, -0.051, 0.055]
      - [4.843, -0.057, 0.055]
    annotations:
    - x: 3.08
      y: 2.0
      text: H2O ice
      align: left
    - x: 4.2
      y: 1.25
      text: CO2 ice
      align: right
    - x: 4.7
      y: 0.78
      text: CO ice
      align: left
reproduce:
  command: python3 findings/code/spherex-dr1-ten-interstellar-ice-sightlines/check_numbers.py
  files:
  - path: findings/code/spherex-dr1-ten-interstellar-ice-sightlines/catalog.csv
    label: 'Ten stars: positions, photometry, ice depths, scan checks, known neighbours'
  - path: findings/code/spherex-dr1-ten-interstellar-ice-sightlines/spectra.csv
    label: 102-channel spectra of the ten stars (mosaic, scan 1, scan 2, both scans)
  - path: findings/code/spherex-dr1-ten-interstellar-ice-sightlines/ten_cloud_summary.csv
    label: Ten-cloud counts, ice onset fits and CO2/H2O ratios
  - path: findings/code/spherex-dr1-ten-interstellar-ice-sightlines/check_numbers.py
    label: Recomputes the numbers quoted on this page
  repo: null
  data_inputs: SPHEREx DR1 at IRSA; report and tables at https://doi.org/10.5281/zenodo.25664862
credit:
  observed_by: NASA/JPL-Caltech SPHEREx
  measured_by: Brian Jordan
  found_by: Brian Jordan, with AI-assisted code and analysis
data:
  survey: SPHEREx, Spitzer, 2MASS, AllWISE
  release: SPHEREx DR1; Spitzer Enhanced Imaging Products; 2MASS PSC; AllWISE
  usage_rules: Public archive data. Credit NASA/JPL-Caltech/SPHEREx, NASA/JPL-Caltech/Spitzer and NASA/IPAC IRSA.
known_check:
  date: '2026-12-31'
  sources:
  - SIMBAD, CfA mirror (3 arcmin cones, 2026-12-31)
  - 'VizieR, CfA mirror: young-star catalogues and VSX (2026-12-26)'
  - Published background-star ice tables (Boogert+2011, Boogert+2013, Noble+2013, Chiar+2011)
  - 'arXiv full text: 27 SPHEREx and JWST ice papers from 2024-2026 (2026-12-26)'
  result: 'No earlier ice spectrum found for any of the ten. SIMBAD already lists three of the stars: ICE-04 (young
    star), ICE-06 (AGB candidate) and ICE-09 (star). Known dense cores and young stars lie near several of them;
    the catalogue gives the separations.'
reported_to: not yet
---

## Plain-language summary
Dark clouds between the stars are full of dust grains coated in ice, and that ice blocks particular infrared colours of any star shining through it. We picked out ten stars whose light shows clear marks of frozen water, carbon dioxide and carbon monoxide, the raw materials of planets and of more complex chemistry.

## Introduction
Ice spectra toward stars seen through dense clouds show what the ice is like away from the heat of newborn stars. SPHEREx now maps these ices widely ([Cygnus X maps](https://arxiv.org/abs/2603.12390), [survey plan](https://doi.org/10.3847/1538-4357/ae53e0)), so single stars with deep, repeatable absorption make useful follow-up targets.

## Methods
We measured optical depths in 102-channel SPHEREx spectra of 102,240 isolated stars toward ten nearby clouds. The method recovered 23 of 27 published water-ice stars (correlation 0.88), and flipping the sign of every spectrum gave no strong detections. We re-measured the deepest cases separately in two scans, in images with 6.15 arcsec pixels, then checked SIMBAD around each star.

## Results
All ten stars show the three ices. Water-ice depths agree between scans within 17%, and CO is detected at 4.4 to 11.6 sigma. OCN- is not detected (at most 3.2 sigma).

| Star | Cloud | H2O | CO2 | CO | Nearest known young star |
|---|---|---|---|---|---|
| ICE-01 | Taurus | 0.69 | 0.65 | 0.33 | 71 arcsec |
| ICE-02 | Orion | 2.32 | 0.97* | 0.63 | 26 arcsec |
| ICE-03 | Serpens | 2.74 | 1.19* | 0.74 | none within 180 arcsec |
| ICE-04 | Orion | 2.22 | 1.11 | 0.65 | the star itself is a candidate |
| ICE-06 | Serpens | 2.01 | 1.17 | 0.63 | none within 180 arcsec |
| ICE-08 | Lupus | 1.96 | 0.94* | 0.57 | none within 180 arcsec |
| ICE-09 | Ophiuchus | 1.35 | 0.54* | 0.73 | 136 arcsec |
| ICE-10 | Serpens | 1.83 | 0.95* | 0.67 | 30 arcsec |
| ICE-11 | Serpens | 1.61 | 1.17 | 0.66 | 107 arcsec |
| ICE-12 | Perseus | 1.18 | 1.55* | 0.91 | 48 arcsec |

\* CO2 depth seen in one scan only, or differing by more than a factor of two between scans.

## Discussion
The linked Zenodo record calls these "novel starless ice cores". That wording is too strong, and this page replaces it. SIMBAD was offline when the record was made, and it now shows that ICE-04 is an X-ray source listed as a young star ([Fang et al. 2013](https://doi.org/10.1088/0067-0049/207/1/5)), ICE-01 lies 71 arcsec from the protostar IRAS 04166+2706, and ICE-06, 08, 09 and 11 lie within 31 arcsec of dense cores already catalogued. What is new is the ice measurement along each line of sight, not the clouds.

The CO2 depths are the weakest numbers: two of ten were sampled in only one scan, and four more differ by over a factor of two between scans. Two rejected candidates, ICE-05 (a corrupted scan) and ICE-07 (an embedded young star), are left out. A higher-resolution 2.8 to 5 um spectrum, for example with JWST NIRSpec, would settle the CO2 depths and test whether each star really lies behind its cloud.
