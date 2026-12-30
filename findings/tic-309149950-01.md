---
id: tic-309149950-01
name: "TIC 309149950.01"
short_description: "Independent recovery of a 13.35-day transit around a K dwarf, with a test of the anomalous Sector 95 event"
claim: "Strong Planet Candidate — NOT statistically validated. TRICERATOPS FPP = 0.0397, NFPP = 0.0254. Both exceed the validation thresholds (FPP < 0.015, NFPP < 0.001). Independent recovery of TIC 309149950.01, reported by Marc Faschian on ExoFOP on 11 December 2026. In sectors unseen by this hunt, QLP gives 1,330 ± 93 ppm. Custom TESSCut photometry includes an anomalous S95 event at BTJD 3901.308 (4,579 ± 476 ppm). With all events the unseen pixel depth is 1,317 ± 80 ppm (16.4σ), the difference-image centroid (east, north) is (+1.1″, +4.7″) = 3.2σ and joint Rp is 3.34 ± 0.21 R⊕. Excluding that event gives 1,210 ± 81 ppm (14.9σ), (-1.4″, +0.5″) = 1.7σ and Rp = 3.31 ± 0.21 R⊕. High-resolution transit imaging is required to distinguish the target from 5 capable Gaia neighbors within 30″. 42 quiet Gaia DR4 RV epochs give K = 0.50 ± 0.41 km/s, DR4 RUWE = 0.99."
claim_type: "independent recovery and characterization"
status: candidate
kind: exoplanet-candidate
uat: ["Exoplanets", "Transit photometry", "K dwarf stars"]
moving: false
discoverer: "Saurabh Prakash (@lightninGod100) — independent recovery of the candidate Marc Faschian reported on ExoFOP on 2026-12-11"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: findings/assets/tic-309149950-01/transit.webp
  figure_caption: "All sectors folded in six-minute bins. Orange shows the cadence-integrated fit. Residuals are below."
coords:
  ra_deg: 123.76116880
  dec_deg: -60.70008485
  epoch_mjd: 57936.375
identifiers: ["TIC 309149950", "Gaia DR4 5290173443970242048", "2MASS J08150283-6042000"]
summary_rows:
  - label: Status
    value: "Strong Planet Candidate — NOT statistically validated"
    dim: "FPP 0.0397, NFPP 0.0254"
  - label: Period
    value: "13.3503605 ± 0.0000215 d"
    dim: "Midpoint BTJD 2753.17639 ± 0.00122"
  - label: Duration
    value: "3.71 h"
    dim: "Impact parameter 0.32 ± 0.05"
viewer_data:
  export_pill: "TIC 309149950.01 · 13.3504 d · planet candidate"
  plot:
    mode: phase
    title: "TIC 309149950.01 · 17 sectors with transits"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppm)"
    x_min: -4.5
    x_max: 4.5
    y_min: -2600
    y_max: 1200
    y_ref: 0
    legend_pos: bottom-left
    series:
      - label: "TESS in 6 min bins"
        color: "#017b84"
        style: points
        points:
          - [-4.45, 672.97, 339.4]
          - [-4.35, -575.23, 282.3]
          - [-4.25, 225.26, 309.64]
          - [-4.15, 88.06, 283.88]
          - [-4.05, 455.31, 293.72]
          - [-3.95, -92.0, 343.68]
          - [-3.85, 138.5, 282.3]
          - [-3.75, -35.58, 309.64]
          - [-3.65, 11.77, 283.88]
          - [-3.55, 323.27, 293.72]
          - [-3.45, -135.64, 342.63]
          - [-3.35, -26.39, 282.3]
          - [-3.25, -485.09, 309.64]
          - [-3.15, 581.7, 283.88]
          - [-3.05, -62.63, 293.72]
          - [-2.95, -39.34, 339.4]
          - [-2.85, 182.54, 282.3]
          - [-2.75, 120.08, 309.64]
          - [-2.65, -234.74, 283.88]
          - [-2.55, -231.62, 293.72]
          - [-2.45, 204.6, 339.4]
          - [-2.35, -287.36, 282.3]
          - [-2.25, -138.74, 309.64]
          - [-2.15, 189.95, 283.88]
          - [-2.05, 3.53, 293.72]
          - [-1.95, -157.86, 342.63]
          - [-1.85, -341.62, 282.3]
          - [-1.75, -378.7, 309.64]
          - [-1.65, -1228.14, 285.76]
          - [-1.55, -921.8, 293.72]
          - [-1.45, -840.16, 342.63]
          - [-1.35, -969.04, 284.15]
          - [-1.25, -1524.11, 309.64]
          - [-1.15, -2145.89, 283.88]
          - [-1.05, -1336.7, 293.72]
          - [-0.95, -1694.22, 339.4]
          - [-0.85, -1865.87, 282.3]
          - [-0.75, -1578.64, 312.08]
          - [-0.65, -1587.83, 283.88]
          - [-0.55, -1554.54, 293.72]
          - [-0.45, -865.75, 339.4]
          - [-0.35, -1840.68, 284.15]
          - [-0.25, -1575.89, 309.64]
          - [-0.15, -1237.91, 283.88]
          - [-0.05, -1667.75, 293.72]
          - [0.05, -1849.87, 339.4]
          - [0.15, -1723.43, 282.3]
          - [0.25, -1168.23, 307.05]
          - [0.35, -1629.94, 279.93]
          - [0.45, -1853.88, 289.35]
          - [0.55, -1452.17, 332.7]
          - [0.65, -1344.24, 278.41]
          - [0.75, -1196.35, 310.21]
          - [0.85, -1593.18, 279.93]
          - [0.95, -1493.39, 289.35]
          - [1.05, -1828.76, 332.7]
          - [1.15, -1659.9, 278.41]
          - [1.25, -1053.23, 307.05]
          - [1.35, -909.08, 279.93]
          - [1.45, -1034.07, 289.35]
          - [1.55, -1189.8, 332.7]
          - [1.65, -666.34, 278.41]
          - [1.75, -486.3, 307.05]
          - [1.85, -138.62, 281.44]
          - [1.95, -459.06, 289.35]
          - [2.05, 33.74, 332.7]
          - [2.15, 132.99, 278.41]
          - [2.25, -84.8, 307.05]
          - [2.35, 32.82, 279.93]
          - [2.45, -162.49, 289.35]
          - [2.55, -56.85, 332.7]
          - [2.65, 1.62, 278.41]
          - [2.75, 147.63, 307.05]
          - [2.85, 209.21, 279.93]
          - [2.95, 249.49, 289.35]
          - [3.05, -259.63, 332.7]
          - [3.15, -587.92, 278.41]
          - [3.25, -225.54, 307.05]
          - [3.35, 18.91, 279.93]
          - [3.45, 372.84, 289.35]
          - [3.55, -202.15, 332.7]
          - [3.65, -25.48, 280.19]
          - [3.75, 238.84, 307.05]
          - [3.85, -461.63, 279.93]
          - [3.95, 152.68, 293.38]
          - [4.05, 189.94, 332.7]
          - [4.15, 264.35, 278.41]
          - [4.25, -69.29, 307.05]
          - [4.35, -147.1, 279.93]
          - [4.45, -326.14, 289.35]
      - label: "Integrated model"
        color: "#bb4920"
        style: line
        points:
          - [-4.45, 0.0]
          - [-4.35, 0.0]
          - [-4.25, 0.0]
          - [-4.15, 0.0]
          - [-4.05, 0.0]
          - [-3.95, 0.0]
          - [-3.85, 0.0]
          - [-3.75, 0.0]
          - [-3.65, 0.0]
          - [-3.55, 0.0]
          - [-3.45, 0.0]
          - [-3.35, 0.0]
          - [-3.25, 0.0]
          - [-3.15, 0.0]
          - [-3.05, 0.0]
          - [-2.95, 0.0]
          - [-2.85, 0.0]
          - [-2.75, 0.0]
          - [-2.65, 0.0]
          - [-2.55, 0.0]
          - [-2.45, 0.0]
          - [-2.35, 0.0]
          - [-2.25, 0.0]
          - [-2.15, 0.0]
          - [-2.05, -5.16]
          - [-1.95, -18.1]
          - [-1.85, -173.22]
          - [-1.75, -667.4]
          - [-1.65, -991.84]
          - [-1.55, -1146.46]
          - [-1.45, -1237.2]
          - [-1.35, -1301.44]
          - [-1.25, -1356.69]
          - [-1.15, -1397.87]
          - [-1.05, -1431.85]
          - [-0.95, -1458.09]
          - [-0.85, -1482.02]
          - [-0.75, -1503.75]
          - [-0.65, -1520.36]
          - [-0.55, -1533.91]
          - [-0.45, -1544.13]
          - [-0.35, -1552.62]
          - [-0.25, -1559.55]
          - [-0.15, -1563.54]
          - [-0.05, -1565.49]
          - [0.05, -1565.86]
          - [0.15, -1563.66]
          - [0.25, -1559.51]
          - [0.35, -1552.98]
          - [0.45, -1544.31]
          - [0.55, -1534.93]
          - [0.65, -1520.9]
          - [0.75, -1503.51]
          - [0.85, -1483.04]
          - [0.95, -1458.85]
          - [1.05, -1434.25]
          - [1.15, -1399.21]
          - [1.25, -1356.29]
          - [1.35, -1304.12]
          - [1.45, -1239.08]
          - [1.55, -1166.5]
          - [1.65, -1002.64]
          - [1.75, -666.29]
          - [1.85, -185.94]
          - [1.95, -50.1]
          - [2.05, -5.42]
          - [2.15, 0.0]
          - [2.25, 0.0]
          - [2.35, 0.0]
          - [2.45, 0.0]
          - [2.55, 0.0]
          - [2.65, 0.0]
          - [2.75, 0.0]
          - [2.85, 0.0]
          - [2.95, 0.0]
          - [3.05, 0.0]
          - [3.15, 0.0]
          - [3.25, 0.0]
          - [3.35, 0.0]
          - [3.45, 0.0]
          - [3.55, 0.0]
          - [3.65, 0.0]
          - [3.75, 0.0]
          - [3.85, 0.0]
          - [3.95, 0.0]
          - [4.05, 0.0]
          - [4.15, 0.0]
          - [4.25, 0.0]
          - [4.35, 0.0]
          - [4.45, 0.0]
reproduce:
  command: "python3 findings/code/tic-309149950-01/verify_309149950.py"
  files:
    - path: findings/code/tic-309149950-01/verify_309149950.py
      label: Offline verification
    - path: findings/code/tic-309149950-01/notes.md
      label: Methods and prior searches
    - path: findings/code/tic-309149950-01/forecast.csv
      label: All 2027 transit midpoints in BJD TDB
credit:
  observed_by: "NASA TESS Mission / ESA Gaia"
  measured_by: "Saurabh Prakash (@lightninGod100)"
  found_by: "Prior report by Marc Faschian. Independent recovery by Saurabh Prakash (@lightninGod100)"
data:
  survey: "TESS and Gaia"
  release: "TESS S4, 8–10, 31, 34–37, 61–64, 68, 88–90, 95 and Gaia DR3/DR4"
  usage_rules: "Public MAST, ExoFOP and Gaia Archive products"
known_check:
  date: "2026-12-30"
  sources: ["ExoFOP-TESS", "NASA Exoplanet Archive", "Skydex local snapshot", "Zenodo", "DataCite"]
  result: "Marc Faschian reported this signal at 13.350312 days in TIC309149950_vetting.pdf on ExoFOP on 2026-12-11. No TOI or CTOI in the snapshot."
reported_to: "not yet"
---

## Plain-language summary

Strong Planet Candidate — NOT statistically validated. TRICERATOPS FPP = 0.0397, NFPP = 0.0254. Both exceed the validation thresholds (FPP < 0.015, NFPP < 0.001). Independent recovery of TIC 309149950.01, reported by Marc Faschian on ExoFOP on 11 December 2026. In sectors unseen by this hunt, QLP gives 1,330 ± 93 ppm. Custom TESSCut photometry includes an anomalous S95 event at BTJD 3901.308 (4,579 ± 476 ppm). With all events the unseen pixel depth is 1,317 ± 80 ppm (16.4σ), the difference-image centroid (east, north) is (+1.1″, +4.7″) = 3.2σ and joint Rp is 3.34 ± 0.21 R⊕. Excluding that event gives 1,210 ± 81 ppm (14.9σ), (-1.4″, +0.5″) = 1.7σ and Rp = 3.31 ± 0.21 R⊕. High-resolution transit imaging is required to distinguish the target from 5 capable Gaia neighbors within 30″. 42 quiet Gaia DR4 RV epochs give K = 0.50 ± 0.41 km/s, DR4 RUWE = 0.99.

Every 13.3504 days the light from this patch of sky dips for about 3.7 hours. A planet crossing the K dwarf could explain it. A nearby eclipsing star could also explain it.

## Introduction

[Marc Faschian’s ExoFOP report](https://exofop.ipac.caltech.edu/tess/target.php?id=309149950) lists a period of 13.350312 days and epoch BJD 2459472.81858. The same signal appears in our nine-sector search. The later observations were held out of this search and overlap the prior analysis.

## Methods

We fixed the hunt ephemeris (13.35037481 d, BTJD 1418.138443) before testing QLP SAP and a separate two-pixel-radius aperture. These reductions share exposures. We used only the cached hunt and later pixel curves for the joint circular fit, integrating over each cadence. Of 18 sectors, S68 supplied no usable transit. Radii assume the TIC v8.2 host and ignore residual dilution.

## Results

![Folded transit and residuals](assets/tic-309149950-01/transit.webp)

The joint period is **13.3503605 ± 0.0000215 d** at BTJD 2753.17639 ± 0.00122. Hunt odd and even events give 1,558 ± 99 and 1,397 ± 99 ppm. At exact phase 0.5 the secondary window measures -113 ± 86 ppm. The largest off-phase dip in the binned search is 265 ppm at phase 0.424 (2.5σ before trials).

![Sector depths and secondary search](assets/tic-309149950-01/checks.webp)

The 17 sector depths scatter more than expected for a constant depth (χ² = 42.62 for 16 degrees of freedom). Removing just the anomalous S95 event reduces χ² to 25.72. The other S95 event remains. Neither treatment establishes the source.

![Gaia neighbors and both centroid solutions](assets/tic-309149950-01/field.webp)

## Discussion

The centroid moves several arcseconds when one event is removed. Observe the target and especially the stars 9.4″ and 16.6″ away through ingress and egress, with baseline on both sides. A repeatable eclipse confined to a neighbor would overturn the target interpretation. Gaia velocities lack the precision to measure a planetary mass here.

### Selected 2027 midpoints

| TDB date | Cycle | BJD TDB | Formal 1σ (min) |
|---|---:|---:|---:|
| 2027-01-03 | 124 | 2461408.621086 | 4.2 |
| 2027-03-10 | 129 | 2461475.372888 | 4.3 |
| 2027-05-16 | 134 | 2461542.124691 | 4.5 |
| 2027-07-22 | 139 | 2461608.876493 | 4.6 |
| 2027-09-27 | 144 | 2461675.628295 | 4.8 |
| 2027-12-02 | 149 | 2461742.380098 | 4.9 |

Allow a ±20 min timing buffer in addition to the full transit and baseline. Convert to observatory UTC and check visibility before scheduling. The accompanying table includes all 28 predictions.

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100
