---
id: infrared-flash-2020-steady-visible-light
name: "An infrared flash on a steady star in Cygnus, November 2020 (WISEA J205932.78+414919.3)"
short_description: "A star became 4.5 times brighter in infrared for months while its visible light stayed constant"
claim: "Candidate, cause unknown: Gaia DR4 2065651640411368192 (865 pc), flat in NEOWISE for 13 visits from 2014 to May 2020, was 4.5 times brighter at 4.6 micron and 2.2 times at 3.4 micron on 7 November 2020, 1.9 and 1.3 times in May 2021, and normal again by May 2022. ZTF g and r were normal two days before and four days after the peak visit and stayed within 0.06 mag throughout, perhaps 2 % brighter in the following month. The added light fits dust cooling from about 850 to 650 K with a peak luminosity of 0.4 solar. The star is not Sun-like and its type is not established."
claim_type: candidate
kind: unexplained-infrared-flash
uat:
  - Circumstellar dust
  - Infrared excess
  - Time domain astronomy
moving: false
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 314.88657
  dec_deg: 41.82202
  epoch_mjd: 59161.0
identifiers:
  - "Gaia DR4 2065651640411368192"
  - "Gaia DR3 2065651640411368192"
  - "WISEA J205932.78+414919.3"
  - "2MASS J20593278+4149193"
summary_rows:
  - label: peak, 7 November 2020
    value: "4.5 times at 4.6 micron"
    dim: "2.2 times at 3.4 micron; 17 clean exposures"
  - label: before
    value: "flat for 13 visits"
    dim: "2014.4 to 2020.4, scatter 0.018 mag"
  - label: decay
    value: "1.9 times after 6 months"
    dim: "1.2 times after 12, normal after 18"
  - label: visible light (ZTF)
    value: "within 0.06 mag"
    dim: "701 points, 2020.3 to 2022.6; normal 2 days before the peak visit"
  - label: colour temperature
    value: "850 K, falling to 650 K"
    dim: "peak dust luminosity 0.4 solar at 865 pc"
  - label: photocentre
    value: "no shift"
    dim: "0.05 ± 0.03 arcsec against 76 comparison stars"
viewer_data:
  export_pill: "Infrared flash, 2020"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Change in brightness (%)"
    y_ref: 0
    series:
      - label: "4.6 micron (NEOWISE W2)"
        color: "#dc2626"
        style: points
        points:
          - [2014.414, 1.3, 1.4]
          - [2014.902, 3.2, 1.6]
          - [2015.404, 0.7, 1.3]
          - [2015.891, 1.6, 1.3]
          - [2016.405, -0.9, 1.2]
          - [2016.876, 1.9, 1.5]
          - [2017.406, -1.5, 1.5]
          - [2017.863, -0.1, 1.3]
          - [2018.403, 0.3, 1.4]
          - [2018.850, 0.0, 1.9]
          - [2019.409, -2.6, 1.5]
          - [2019.855, -0.2, 1.5]
          - [2020.406, -2.5, 1.3]
          - [2020.853, 352.5, 5.4]
          - [2021.403, 93.9, 2.3]
          - [2021.851, 21.3, 1.6]
          - [2022.408, 3.2, 1.3]
          - [2022.854, 1.0, 1.4]
          - [2023.405, -0.5, 1.4]
          - [2023.851, 2.3, 1.4]
          - [2024.403, 6.4, 2.2]
      - label: "3.4 micron (NEOWISE W1)"
        color: "#d97706"
        style: points
        points:
          - [2014.414, 0.0, 1.3]
          - [2014.902, 1.8, 1.5]
          - [2015.404, 0.7, 1.2]
          - [2015.891, 0.0, 1.4]
          - [2016.405, -1.7, 1.2]
          - [2016.876, 0.5, 1.2]
          - [2017.406, -0.9, 1.2]
          - [2017.863, 0.1, 1.3]
          - [2018.403, -1.2, 1.2]
          - [2018.850, 0.2, 1.2]
          - [2019.409, -2.0, 1.2]
          - [2019.855, -0.3, 1.2]
          - [2020.406, -1.5, 1.2]
          - [2020.853, 122.8, 2.9]
          - [2021.403, 26.2, 1.5]
          - [2021.851, 5.0, 1.4]
          - [2022.408, -0.5, 1.4]
          - [2022.854, 0.1, 1.3]
          - [2023.405, -0.8, 1.4]
          - [2023.851, 0.9, 1.4]
          - [2024.403, 0.8, 1.2]
      - label: "Visible light (ZTF r, 30-day medians)"
        color: "#2563eb"
        style: line
        points:
          - [2018.366, -0.9]
          - [2018.431, -0.8]
          - [2018.507, -1.0]
          - [2018.588, -0.8]
          - [2018.670, -1.0]
          - [2018.736, -1.2]
          - [2018.854, -1.1]
          - [2018.921, -1.1]
          - [2018.985, -2.0]
          - [2019.325, -0.9]
          - [2019.425, -0.7]
          - [2019.487, -1.2]
          - [2019.574, -1.4]
          - [2019.659, -0.7]
          - [2019.750, -1.1]
          - [2019.831, 0.5]
          - [2020.341, -0.5]
          - [2020.394, 0.0]
          - [2020.480, 0.2]
          - [2020.570, 0.1]
          - [2020.651, -0.1]
          - [2020.730, -0.1]
          - [2020.807, -0.5]
          - [2020.897, 0.6]
          - [2020.965, 2.0]
          - [2021.247, 0.6]
          - [2021.304, 0.8]
          - [2021.391, 0.8]
          - [2021.462, 1.6]
          - [2021.550, 0.0]
          - [2021.634, 1.9]
          - [2021.710, 0.0]
          - [2021.788, -0.4]
          - [2021.866, -0.6]
          - [2022.277, 0.5]
          - [2022.371, 0.3]
          - [2022.447, 0.3]
          - [2022.536, 0.8]
          - [2022.617, 1.0]
          - [2022.704, 0.1]
          - [2022.777, -0.7]
          - [2022.864, 0.6]
          - [2022.953, 0.1]
          - [2023.277, 0.7]
          - [2023.374, 0.3]
          - [2023.443, 0.6]
          - [2023.524, 0.8]
          - [2023.597, 0.3]
          - [2023.684, 0.9]
          - [2023.766, 0.3]
          - [2023.842, 0.6]
          - [2023.938, 0.6]
          - [2024.337, 0.4]
          - [2024.422, 0.7]
          - [2024.508, 1.2]
          - [2024.584, 1.0]
          - [2024.663, 1.3]
          - [2024.764, 1.5]
          - [2024.831, 1.4]
          - [2024.908, 1.6]
          - [2024.986, 1.6]
          - [2025.253, 1.5]
          - [2025.337, 1.6]
          - [2025.419, 0.7]
          - [2025.492, 1.2]
          - [2025.573, 1.6]
          - [2025.661, 0.7]
          - [2025.739, 1.7]
reproduce:
  command: "python3 findings/code/infrared-flash-2020-steady-visible-light/recompute.py"
  files:
    - path: findings/code/infrared-flash-2020-steady-visible-light/recompute.py
      label: Recomputes the quoted numbers from the tables (standard Python only)
    - path: findings/code/infrared-flash-2020-steady-visible-light/visits.csv
      label: NEOWISE brightness per visit at 3.4 and 4.6 micron
    - path: findings/code/infrared-flash-2020-steady-visible-light/exposures.csv
      label: The NEOWISE single exposures behind the visits, with quality flags
    - path: findings/code/infrared-flash-2020-steady-visible-light/ztf.csv
      label: ZTF g and r light curve, 2018 to 2025
    - path: findings/code/infrared-flash-2020-steady-visible-light/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry (G, BP, RP), 2014.6 to 2020.0
    - path: findings/code/infrared-flash-2020-steady-visible-light/spherex.csv
      label: SPHEREx fluxes 0.75 to 5 micron, 2025-2026, our own fits to Level 2 cutouts
    - path: findings/code/infrared-flash-2020-steady-visible-light/image_difference.csv
      label: Position and size of the added light in differenced NEOWISE images, per visit
    - path: findings/code/infrared-flash-2020-steady-visible-light/comparison_stars.csv
      label: Photocentre shift and 4.6 micron change of 76 comparison stars at the peak visit
    - path: findings/code/infrared-flash-2020-steady-visible-light/visits.py
      label: Reduction of the single-exposure table to per-visit medians
    - path: findings/code/infrared-flash-2020-steady-visible-light/search.py
      label: The search rule that flagged the star
  repo: null
  data_inputs: "NEOWISE-R single-exposure source table (IRSA; public Amazon copy), AllWISE, 2MASS, Gaia DR3 and DR4, ZTF public light curves and SPHEREx DR1 and QR3 Level 2 images (IRSA)"
credit:
  observed_by: "WISE/NEOWISE, ZTF, Gaia, 2MASS, SPHEREx"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson. Reddening and age estimate: Wilson et al. 2023 (VizieR VII/293)"
data:
  survey: "NEOWISE-R, AllWISE, ZTF, Gaia, SPHEREx"
  release: "NEOWISE-R 2024 final, Gaia DR4, SPHEREx DR1 and QR3"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["GitHub code search", "Zenodo", "OpenAlex", "Skydex", "VarWISE", "VSX (VizieR copy)", "GCVS", "Gaia DR3 variables", "Gaia DR4 variability flag", "ASAS-SN variables", "ATLAS variables", "ZTF periodic variables", "Gaia Science Alerts", "ALeRCE"]
  result: "No earlier report found: the Gaia identifiers return nothing in GitHub code search, Zenodo or OpenAlex, and the star is in none of the variable-star lists checked or the Gaia Science Alerts. Gaia DR4 flags it as not variable (its data end before the flash). We could not reach SIMBAD or the VSX web site and did not query TNS or ADS, so other reports may exist."
reported_to: "not yet"
---

## Plain-language summary
A star in Cygnus that had been perfectly steady for six years was suddenly 4.5 times brighter in infrared light in November 2020, and then faded back over a year and a half. Its visible light never changed, so something hot and dusty appeared beside the star without getting in front of it; we do not know what.

## Introduction
Infrared rises that last years have been reported on several Sun-like stars and read as collision dust. This event is shorter and stronger, and the star is probably hotter than the Sun.

## Methods
The star was flagged in a search of the NEOWISE single-exposure table for 228 million stars. We checked its single exposures and photocentre against 76 comparison stars within 7 arcmin, and took ZTF and Gaia DR4 photometry and our own fits to SPHEREx Level 2 cutouts.

## Results
| Visit | 3.4 micron | 4.6 micron | colour temperature |
|---|---|---|---|
| 2014.4 to 28 May 2020 (13 visits) | 11.23 mag | 11.25 mag | |
| 7 November 2020 | × 2.23 | × 4.52 | 850 K |
| 27 May 2021 | × 1.26 | × 1.94 | 730 K |
| 7 November 2021 | × 1.05 | × 1.21 | 650 K |
| 29 May 2022 to 2023.9 | × 1.00 | × 1.00 to 1.03 | |

The peak visit has 17 exposures over 1.4 days, all unflagged and constant to 0.05 mag. ZTF observed on 5 and 11 November 2020 and its 55 points within 50 days of the peak have a median 0.007 mag brighter than the long-term median. The 30-day medians just after the peak visit are 0.02 mag brighter in g and 0.015 in r. Gaia DR4 G stayed between 13.38 and 13.41 from 2014.6 to 2020.0. AllWISE shows no excess in 2010. The comparison stars changed by at most 0.03 mag at 4.6 micron.

The colours (G = 13.37, BP−RP = 1.26, J−K = 0.36) and E(B−V) = 0.71 from Wilson et al. (2023) fit an A or F star of roughly ten solar luminosities; without that reddening it would be a K subgiant. Gaia DR4 gives a radial velocity of +137 km/s. SPHEREx finds 1.19 times the old level at 4.6 micron in mid-2025, falling to 1.10 by 2026, with 3.4 micron falling from 1.08 to 1.00; NEOWISE in May 2024 was at 1.06.

## Discussion
- **What it could be:** dust made or lit up quickly and seen from the side, intercepting about 3 % of the light of an A or F star, or more of a fainter one. A dust-forming outburst should dim the star if the dust crosses our line of sight; none is seen.
- **A second episode?** The SPHEREx decline suggests another, weaker event after mid-2024. A comparison between two instruments can be off by several percent, so this is tentative.
- **ZTF alerts:** ALeRCE lists 11 alerts at the position (ZTF18acitwwv) between 2018 and 2025: isolated images 0.1 to 0.2 mag off in either direction with low real-bogus scores, as bright stars often give. One, in g on 27 December 2020, seven weeks after the peak visit, is 0.07 mag brighter. A visible brightening of a few percent after the flash is possible; a dimming is not seen.
- **Unrelated source:** a transient within about 0.1 arcsec of the star would look the same. Differences of the NEOWISE images (peak visit minus quiet visits of the same season) show a point source like the star, 0.08 ± 0.02 arcsec east and 0.09 ± 0.03 arcsec south of it at 4.6 micron and 0.02 and 0.04 arcsec at 3.4 micron; the comparison stars' catalogue positions shift by 0.05 arcsec south at that visit. Gaia's nearest other sources are at 3.2 (G = 20.1), 4.8, 7.2 and 10.9 arcsec, and the brightest other CatWISE source within 20 arcsec is W2 = 12.5 at 19 arcsec; none could supply the added 19 mJy.
- **Decisive test:** a spectrum to settle the type of star, and continued 4.6 micron monitoring with SPHEREx.

## Corrections
- 2026-12-27: first posted; same day, the ZTF alerts at the position and the possible 2 % visible brightening added.
- 2026-12-28: image differencing and the list of neighbouring sources added. No measured number changed.
