---
id: giant-planet-candidates-tic-468905918
name: TIC 468905918.01 (candidate)
batch_count: 61
short_description: "61 possible giant planets, most of them the size of Jupiter, on orbits of 1.2 to 9 days around faint stars"
claim: "61 transiting giant planet candidates of 0.78 to 1.47 Jupiter radii with periods of 1.22 to 9.20 days around red dwarfs, orange dwarfs and Sun-like stars (Tmag 13.4 to 15.8), from a search of TGLC light curves. No mass is measured, so brown dwarfs and very small stars are not excluded."
claim_type: new discovery
kind: transiting planet candidates
uat:
  - Transit photometry
  - Hot Jupiters
  - Exoplanet detection methods
moving: false
discoverer: "Kirils (@prokter)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 95.632956
  dec_deg: 67.905256
  epoch_mjd: null
identifiers:
  - "TIC 468905918"
  - "TIC 83935941"
  - "TIC 337025445"
  - "TIC 284417155"
  - "TIC 130256188"
  - "TIC 229159907"
  - "TIC 435285859"
  - "TIC 318944754"
  - "TIC 289207559"
  - "TIC 344952213"
  - "TIC 232041784"
  - "TIC 333570570"
  - "TIC 143461027"
  - "TIC 78516072"
  - "TIC 32926580"
  - "TIC 291693969"
  - "TIC 146713859"
  - "TIC 393973108"
  - "TIC 1716754329"
  - "TIC 318208989"
  - "TIC 158022326"
  - "TIC 171525040"
  - "TIC 900647999"
  - "TIC 57585827"
  - "TIC 100896683"
  - "TIC 334517954"
  - "TIC 93029810"
  - "TIC 4505175"
  - "TIC 469182448"
  - "TIC 407260893"
  - "TIC 260619416"
  - "TIC 269149692"
  - "TIC 328999970"
  - "TIC 52125155"
  - "TIC 307656850"
  - "TIC 103916939"
  - "TIC 195207143"
  - "TIC 441315196"
  - "TIC 115552410"
  - "TIC 23165542"
  - "TIC 126478143"
  - "TIC 460176271"
  - "TIC 55859036"
  - "TIC 71998625"
  - "TIC 259908240"
  - "TIC 157204602"
  - "TIC 246701343"
  - "TIC 300215947"
  - "TIC 153166230"
  - "TIC 309434568"
  - "TIC 52750770"
  - "TIC 453322070"
  - "TIC 434507812"
  - "TIC 163088974"
  - "TIC 311566267"
  - "TIC 333599980"
  - "TIC 346791624"
  - "TIC 462103821"
  - "TIC 200278301"
  - "TIC 14899377"
  - "TIC 187531135"
  - "Gaia DR3 1105257508043118080"
summary_rows:
  - label: lead object
    value: "TIC 468905918.01, 1.33 +- 0.09 Rjup, P = 2.259259 d"
    dim: "5,600 K star, about 770 pc, dip 1.8%"
  - label: sample
    value: "61 candidates, 0.78 to 1.47 Rjup, 1.22 to 9.20 d"
    dim: "Tmag 13.4 to 15.8"
  - label: seen in
    value: "1 to 25 TESS sectors each"
    dim: "23 of the 61 also in ZTF, 51 in Gaia"
  - label: expected false
    value: "a few of 61"
    dim: "not measured; no star has radial velocities"
viewer_data:
  plot:
    mode: scatter
    title: "TIC 468905918: all transits folded"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppt)"
    series:
      - label: "TESS and ZTF, 12-minute bins"
        points:
          - [-3.503, -0.62, 0.71]
          - [-3.314, 0.04, 0.62]
          - [-3.096, -0.18, 0.63]
          - [-2.895, 0.11, 0.62]
          - [-2.689, -2.42, 0.62]
          - [-2.503, 0.20, 0.71]
          - [-2.314, 1.19, 0.62]
          - [-2.096, -1.06, 0.63]
          - [-1.895, -0.29, 0.62]
          - [-1.693, 0.60, 0.65]
          - [-1.503, -0.58, 0.71]
          - [-1.314, -2.50, 0.62]
          - [-1.096, -10.60, 0.66]
          - [-0.895, -15.88, 0.62]
          - [-0.692, -16.57, 0.65]
          - [-0.501, -16.63, 0.72]
          - [-0.319, -18.40, 0.65]
          - [-0.096, -16.53, 0.66]
          - [0.105, -18.28, 0.62]
          - [0.308, -17.40, 0.65]
          - [0.499, -17.56, 0.72]
          - [0.686, -16.58, 0.62]
          - [0.902, -14.49, 0.66]
          - [1.104, -10.77, 0.63]
          - [1.308, -3.42, 0.66]
          - [1.499, -0.06, 0.72]
          - [1.689, -0.04, 0.62]
          - [1.904, -0.79, 0.67]
          - [2.104, -0.17, 0.63]
          - [2.308, 0.72, 0.65]
          - [2.497, 0.34, 0.73]
          - [2.688, 0.12, 0.62]
          - [2.905, -0.80, 0.67]
          - [3.105, 0.61, 0.63]
          - [3.308, -0.06, 0.65]
          - [3.497, -0.23, 0.73]
reproduce:
  command: "python3 findings/code/giant-planet-candidates-tic-468905918/fit_fold.py findings/code/giant-planet-candidates-tic-468905918/fold.csv 2.259259 1.09 1.00"
  files:
    - path: findings/code/giant-planet-candidates-tic-468905918/candidates.csv
      label: "All 61 candidates with periods, sizes, stars and test results"
    - path: findings/code/giant-planet-candidates-tic-468905918/fit_fold.py
      label: "Transit fit, V-shape test and odd/even test on the folded light curve"
    - path: findings/code/giant-planet-candidates-tic-468905918/fold.csv
      label: "Folded photometry of the lead object"
  data_inputs: "TGLC light curves and TESSCut images from MAST, ZTF light curves from IRSA"
credit:
  observed_by: "TESS, ZTF, Gaia"
  measured_by: "Claude (AI model), run by Kirils (@prokter)"
  found_by: "Kirils (@prokter) with Claude (AI model)"
data:
  survey: "TESS, ZTF, Gaia"
  release: "TGLC, TESSCut and ZTF public archives"
  usage_rules: "Public data"
known_check:
  date: "2026-12-28"
  sources:
    - "ExoFOP TOI and community TOI lists, and each star's ExoFOP page"
    - "NASA Exoplanet Archive"
    - "Gaia DR4 tables of orbits, eclipsing binaries and planetary transits"
    - "T16 Planet Hunt tables (Roth et al. 2026)"
    - "Skydex, including Ogiebo Survey V"
    - "Zenodo, including the list of 318 candidates by P. Knowles (25672450)"
  result: "None of them was found. VSX was not checked. SIMBAD was checked for a few of them and lists no planet there. It did not answer for the others."
reported_to: "not yet"
---

## Plain-language summary
Sixty-one faint stars dim at regular times, the way they would if a giant planet passed in front of them. The planets would circle their stars in 1.2 to 9 days. The clearest case is TIC 468905918, a star much like the Sun about 2,500 light years away, which loses 1.8% of its light every 2.3 days.

## Introduction
Giant planets on short orbits are rarer around small stars than around stars like the Sun. New candidates help to test how such planets form.

## Methods
A box search for periods of 0.5 to 10 days was run on TGLC light curves of red dwarfs, orange dwarfs and Sun-like stars. Each signal had to return in at least two separate years or in ZTF. It then had to pass these tests: equal odd and even dips, no second dip, dimming that the pixels place on the star itself, a dip length that fits the star, and a planet fit that beats a pair of stars at twice the period by a chi-square of at least 15 on 10-minute TESS data.

## Results
| TIC | Period (d) | Radius (Jupiter, equatorial) | Tmag | Two stars worse by (chi-square) | Check from the ground |
|---|---|---|---|---|---|
| 468905918 | 2.259259 | 1.33 +- 0.09 | 13.8 | 145 | ZTF g r i S/N 8 |
| 318944754 | 3.549575 | 1.15 +- 0.08 | 14.33 | 57 | ZTF g r i S/N 9, separates the double star |
| 289207559 | 5.993088 | 1.30 +- 0.09 | 14.2 | 25 | ZTF g r S/N 12 |
| 344952213 | 9.204935 | 1.15 +- 0.08 | 13.6 | 145 | ZTF g r S/N 10 |
| 318208989 | 2.880509 | 1.16 +- 0.08 | 14.0 | 78 | ZTF g r S/N 17 |
| 171525040 | 3.015906 | 1.12 +- 0.08 | 14.2 | 32 | ZTF g r i S/N 8 |
| 57585827 | 3.147624 | 1.24 +- 0.09 | 14.2 | 21 | ZTF g r i S/N 8 |
| 334517954 | 2.164692 | 1.35 +- 0.09 | 14.1 | 21 | ZTF g r S/N 14 |
| 260619416 | 1.216262 | 1.20 +- 0.09 | 14.0 | 51 | ZTF g r i S/N 8.7 |
| 328999970 | 3.648560 | 1.32 +- 0.08 | 14.3 | 301 | ZTF g r i S/N 13.5 |
| 307656850 | 3.888264 | 1.44 +- 0.11 | 14.3 | 33 | ZTF g r S/N 10 |
| 195207143 | 1.240664 | 1.45 +- 0.11 | 14.5 | 54 | ZTF g r S/N 16 |

These 12 are the ones that ZTF sees most clearly from the ground (S/N of 8 or more). All 61, with the open points of each star, are in [candidates.csv](findings/code/giant-planet-candidates-tic-468905918/candidates.csv). For TIC 468905918, ZTF measures 2.3 +- 0.3% in green and 1.4 +- 0.3% in red light.

As an independent check made after the selection, the new Gaia DR4 epoch photometry was folded on the TESS periods. Gaia happened to observe 51 of the 61 stars during predicted dips, 157 times in all. On average each of the 51 stars was fainter then, by 0.4% or more.

## Discussion
These are candidates. No mass is measured, no professional astronomer has checked them, and a few are probably not planets. Weak points are listed per star: close neighbours for TIC 83935941 and TIC 291693969, a shallower green dip for TIC 337025445, and stars that are brighter than expected for TIC 435285859, TIC 289207559, TIC 333570570 and TIC 143461027, and slightly unequal dips in one light curve of TIC 78516072. Radial velocities would settle each case. The search also found stars that others had already published; those are not claimed here. The search, the checks and this text were done with Claude, an AI model.
