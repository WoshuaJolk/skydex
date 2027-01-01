---
id: dwarf-nova-hydra-1938-1945
name: "A dwarf nova in Hydra with outbursts in 1938, 1941 and 1945"
short_description: "A faint star flared three times on old Harvard plates, once by 50-fold or more"
claim: "Harvard plates show three outbursts of the star Gaia DR4 5471933711157502592 in Hydra, in February 1938, April 1941 and February 1945. It rose from g 16.7 or fainter to between 12.4 and 13.2 and faded within weeks. This is the behaviour of a dwarf nova, and it supports Gaia DR4's automatic classification of the star as a cataclysmic variable. The star is not in the AAVSO index."
claim_type: new candidate
kind: variable-star
uat:
  - Dwarf novae
  - Cataclysmic variable stars
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/dwarf-nova-hydra-1938-1945/a-1938-02-12.webp
      label: "1938-02-12, g 13.2"
    - src: findings/assets/dwarf-nova-hydra-1938-1945/b-1941-04-21.webp
      label: "1941-04-21, barely visible"
    - src: findings/assets/dwarf-nova-hydra-1938-1945/c-1941-04-24.webp
      label: "1941-04-24, g 12.7"
    - src: findings/assets/dwarf-nova-hydra-1938-1945/d-1941-05-15.webp
      label: "1941-05-15, faint again"
    - src: findings/assets/dwarf-nova-hydra-1938-1945/e-1945-02-11.webp
      label: "1945-02-11, g 12.4"
  fov_arcsec: 400
  survey: auto
coords:
  ra_deg: 154.928384
  dec_deg: -26.525478
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5471933711157502592"
  - "2MASS J10194283-2631318"
  - "GALEX J101942.8-263133"
summary_rows:
  - label: "outburst of 1938"
    value: "g 13.2 on 12 February"
    dim: "2 plates; not seen on 2 March, limit 15.4"
  - label: "outburst of 1941"
    value: "g 12.7 on 24 to 26 April"
    dim: "7 plates from 22 April to 1 May; not seen on 20 April (limit 17.4) or 18 May (limit 16.7)"
  - label: "outburst of 1945"
    value: "g 12.4 on 11 February"
    dim: "4 plates from 6 to 20 February, when it was at 14.9"
  - label: "comparison stars"
    value: "38 within about 20 arcmin, median change +0.02 mag"
    dim: "April 1941 outburst against all years; largest single change 0.22"
  - label: "distance"
    value: "about 1,400 pc (1,300 to 1,550)"
    dim: "Gaia DR4 parallax 0.700 +/- 0.055 mas, no zero-point correction"
reproduce:
  command: "python3 findings/code/dwarf-nova-hydra-1938-1945/verify.py"
  files:
    - path: findings/code/dwarf-nova-hydra-1938-1945/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/dwarf-nova-hydra-1938-1945/plates.csv
      label: "Brightness on 63 plates, and limits of 234 plates that do not show it"
    - path: findings/code/dwarf-nova-hydra-1938-1945/comparison_stars.csv
      label: "The 38 comparison stars in all years and in April 1941"
    - path: findings/code/dwarf-nova-hydra-1938-1945/measure.py
      label: "Downloads the light curves and makes both tables"
  data_inputs: "DASCH Data Release 7 (Harvard plates), ATLAS-REFCAT2 calibration; Gaia DR4 (parallax and classification); Pan-STARRS1 DR1 (modern brightness)"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH"
  measured_by: "DASCH pipeline; corrected with nearby stars by Matt, with an AI agent (Claude)"
  found_by: "Outbursts of 1938, 1941 and 1945: Matt, with an AI agent (Claude). Classification as cataclysmic: Gaia DR4 (ESA, DPAC)"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-29"
  sources:
    - "AAVSO Variable Star Index (October 2026)"
    - "ASAS-SN variable star list"
    - "General Catalogue of Variable Stars; Ritter and Kolb; Downes et al. (VizieR)"
    - "Gaia DR4 classification table and science alerts"
    - "Skydex, by name and position"
    - "web search"
  result: "Gaia DR4 classifies the star as a cataclysmic variable (probability 0.9999). It is in none of the variable star catalogues searched, and we found no report of an outburst. SIMBAD (read 2026-12-30) has no entry for the star; an X-ray source, 1RXS J101941.7-263207, lies 39 arcseconds away. Not readable: NASA ADS."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/dwarf-nova-hydra-1938-1945/plates.csv", "x": "year", "y": ["g"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (g mag)"
    invert_y: true
    series:
      - label: "Blue brightness (g mag)"
        style: points
        points:
          [[1930.14, 17.22, 0.06], [1935.18, 16.75, 0.14], [1936.05, 16.94, 0.11], [1936.29, 16.55, 0.05], [1938.11, 13.99, 0.05], [1938.11, 13.23, 0.05], [1938.32, 16.88, 0.1], [1938.32, 16.58, 0.15],
           [1938.39, 16.84, 0.17], [1939.2, 16.76, 0.22], [1939.21, 16.99, 0.08], [1939.21, 17.01, 0.12], [1939.22, 16.71, 0.09], [1939.3, 17.04, 0.11], [1939.37, 16.94, 0.21], [1939.38, 16.91, 0.13],
           [1939.43, 16.84, 0.13], [1939.45, 16.72, 0.21], [1940.27, 17.11, 0.13], [1940.28, 17, 0.08], [1940.33, 16.77, 0.13], [1940.4, 17.03, 0.1], [1940.48, 16.73, 0.09], [1941.16, 16.8, 0.29],
           [1941.23, 16.32, 0.1], [1941.23, 16.58, 0.07], [1941.31, 13.36, 0.16], [1941.31, 12.68, 0.05], [1941.32, 12.7, 0.07], [1941.32, 12.91, 0.07], [1941.32, 13.04, 0.06], [1941.32, 13.12, 0.08],
           [1941.33, 13.88, 0.06], [1941.39, 16.73, 0.13], [1941.4, 16.56, 0.19], [1941.44, 16.55, 0.32], [1941.46, 16.85, 0.2], [1941.48, 16.62, 0.24], [1942.04, 16.68, 0.21], [1942.23, 16.67, 0.21],
           [1942.37, 16.44, 0.05], [1942.42, 16.35, 0.07], [1943.26, 16.51, 0.15], [1944.22, 16.9, 0.05], [1945.1, 13.24, 0.06], [1945.11, 12.42, 0.1], [1945.13, 13.57, 0.07], [1945.14, 14.87, 0.09],
           [1946.18, 16.74, 0.19], [1946.26, 16.49, 0.15], [1946.26, 16.67, 0.16], [1946.31, 16.93, 0.17], [1946.31, 16.48, 0.1], [1946.31, 16.77, 0.12], [1946.31, 16.35, 0.2], [1946.31, 16.85, 0.14],
           [1946.32, 16.83, 0.12], [1946.32, 16.77, 0.11], [1946.34, 16.44, 0.17], [1946.46, 16.29, 0.06], [1948.18, 16.65, 0.09], [1950.14, 16.28, 0.18], [1950.43, 16.45, 0.25]]
---

## Plain-language summary
A star in Hydra, normally far too faint for a small telescope, flared in 1938, 1941 and 1945, reaching at least 50 times its usual brightness at best, and faded again within weeks. Such stars, called dwarf novae, are pairs in which a small, dead star pulls gas from its neighbour, and the gas flares up from time to time.

## Introduction
Gaia's December 2026 release classifies this star as a cataclysmic variable, a class that includes the dwarf novae. That was an automatic decision. We looked for outbursts on a century of photographs.

## Methods
We searched the DASCH light curves of stars that Gaia DR4 classifies as cataclysmic. For this star we used the five sharpest plate series, because a brighter star lies 50 arcseconds away. We corrected each plate with the 8 of 38 comparison stars nearest in brightness, and looked at the plate images. The plates record blue light, and magnitudes are on the g scale of ATLAS-REFCAT2.

## Results
| Outburst | Plates | Measured g |
|---|---|---|
| 1938 | 2 | 14.0 on 11 February, 13.2 on 12 February |
| 1941 | 7 | 13.4 on 22 April, 12.7 on 24 and 26 April, 12.9 on 27 April, 13.0 and 13.1 on 28 April, 13.9 on 1 May |
| 1945 | 4 | 13.2 on 6 February, 12.4 on 11 February, 13.6 on 17 February, 14.9 on 20 February |

On the other 50 plates that show it, the star is at g 16.3 to 17.2 (median 16.7), close to the plate limits. Its true resting level is probably fainter: the Pan-STARRS catalogue gives a mean g of 17.96 for 2010 to 2014. In 1941 it rose by at least 4 magnitudes between 20 and 22 April.

## Discussion
At about 1,400 pc, g 12.4 means an absolute magnitude of about 1.6 before correcting for dust. That is bright for a dwarf nova, and suggests a long orbital period, but we have not measured the period.

Limits: the plates are too sparse to say how often it erupts, and we measured all three outbursts on one telescope series. Pan-STARRS images from 13 nights in 2010 to 2014 show it faint. We did not check whether other modern surveys have recorded outbursts. A spectrum with hydrogen emission lines, or a new outburst, would confirm the type.

## Corrections
- 2027-01-01: Checked SIMBAD (South African copy, read 2026-12-30), which was not readable before. It has no entry for this star. The result does not change.
