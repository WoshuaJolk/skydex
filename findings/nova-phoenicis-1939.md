---
id: nova-phoenicis-1939
name: "Gaia19dzg, a nova of November 1939"
short_description: "A nova of 1939 far outside the disc of our galaxy, unnoticed until now (candidate)"
claim: "Harvard plates show that the star Gaia19dzg (AT 2019pur), known only as a dwarf nova, had what appears to be a nova eruption in early November 1939 (candidate, no spectrum known). It was fainter than about B 16.5 on 17 October, 9.6 on 6 November and between 9.0 and 9.8 on 9 November, then faded to 14 in eight months and to 16 by 1941. Its Gaia DR4 parallax puts it beyond about 5 kpc and more than 4.5 kpc from the plane of our galaxy."
claim_type: new candidate
kind: nova
uat:
  - Classical novae
  - Dwarf novae
  - Galaxy stellar halos
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/nova-phoenicis-1939/a-1939-10-17.webp
      label: "1939-10-17, not there (plate reaches B 16.5)"
    - src: findings/assets/nova-phoenicis-1939/b-1939-11-06.webp
      label: "1939-11-06, B about 9.6"
    - src: findings/assets/nova-phoenicis-1939/c-1940-07-12.webp
      label: "1940-07-12, B 14.0"
    - src: findings/assets/nova-phoenicis-1939/d-1942-08-12.webp
      label: "1942-08-12, B 16.3"
  fov_arcsec: 200
  survey: auto
coords:
  ra_deg: 15.796236
  dec_deg: -56.536780
  epoch_mjd: null
identifiers:
  - "Gaia19dzg"
  - "AT 2019pur"
  - "Gaia DR4 4907708843940036608"
  - "Gaia DR3 4907708843940036608"
summary_rows:
  - label: "eruption"
    value: "between 17 October and 6 November 1939"
    dim: "25 plates of six telescope series show it by November 1940"
  - label: "brightest measured"
    value: "B 9.0 to 9.8"
    dim: "two plates of 9 November 1939; the true peak may be missed"
  - label: "fade"
    value: "B 12.3 after two months, 14.0 after eight, 16.1 by 1941 to 1944"
    dim: "about 17 before 1939 and after 1945"
  - label: "place"
    value: "0.2 arcsec from the Gaia star on the sharpest plate"
    dim: "0.8 on the mean of seven plates of 1940; errors about 0.3 to 1.3 per plate and axis"
  - label: "distance"
    value: "more than 5 kpc"
    dim: "Gaia DR4 parallax -0.017 +/- 0.057 mas; galactic latitude -60.5 degrees"
viewer_data:
  # drawn from findings/code/nova-phoenicis-1939/peak.csv and plates.csv
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue brightness (mag)"
    invert_y: true
    series:
      - label: "Seen, near the peak"
        color: "#b45309"
        style: points
        points: [[1939.849, 9.6, 0.3], [1939.856, 9.03, 0.3], [1939.857, 9.8, 0.1], [1939.859, 9.87, 0.21], [1939.875, 10.21, 0.1], [1939.876, 10.04, 0.19], [1939.884, 10.39, 0.15], [1939.895, 11.23, 0.11], [1939.914, 10.91, 0.16], [1939.922, 11.16, 0.1], [1939.933, 12.63, 0.1], [1939.933, 11.47, 0.21], [1939.933, 12.69, 0.1], [1940.021, 12.21, 0.13], [1940.027, 12.43, 0.16]]
      - label: "Seen, other plates"
        color: "#1d4ed8"
        style: points
        points: [[1926.671, 16.78, 0.14], [1926.682, 16.94, 0.16], [1926.684, 16.87, 0.24], [1927.878, 16.81, 0.2], [1928.537, 16.61, 0.51], [1929.616, 16.44, 0.11], [1929.652, 15.63, 0.54], [1935.583, 17.0, 0.14], [1938.662, 16.93, 0.19], [1938.737, 16.94, 0.31], [1940.485, 13.65, 0.14], [1940.523, 13.91, 0.05], [1940.529, 14.04, 0.4], [1940.531, 14.08, 0.17], [1940.654, 14.2, 0.24], [1940.66, 14.0, 0.5], [1940.662, 13.84, 0.16], [1940.75, 14.07, 0.25], [1940.772, 14.04, 0.24], [1940.81, 13.7, 0.16], [1941.493, 16.11, 0.22], [1941.553, 16.44, 0.28], [1941.709, 15.87, 0.37], [1942.518, 15.54, 0.71], [1942.613, 16.25, 0.13], [1942.788, 16.24, 0.22], [1944.485, 15.87, 0.41], [1944.542, 15.98, 0.11], [1944.545, 16.37, 0.26], [1944.561, 16.13, 0.24], [1944.641, 16.3, 0.11], [1945.548, 17.26, 0.08], [1946.643, 17.11, 0.21], [1947.539, 17.11, 0.21], [1947.564, 16.74, 0.17], [1947.712, 17.15, 0.21], [1947.791, 17.08, 0.19], [1948.98, 16.84, 0.24], [1949.477, 16.68, 0.41], [1949.507, 16.86, 0.22], [1949.507, 17.48, 0.15], [1949.641, 17.08, 0.3], [1950.755, 17.3, 0.19], [1950.846, 17.24, 0.09]]
      - label: "Not seen: faintest star the plate shows"
        color: "#9ca3af"
        style: points
        points: [[1900.718, 16.25], [1926.624, 16.5], [1926.663, 16.25], [1926.668, 16.25], [1926.673, 16.25], [1926.676, 16.25], [1926.687, 16.25], [1926.69, 16.25], [1926.701, 16.5], [1926.739, 16.75], [1926.742, 16.5], [1926.753, 16.5], [1926.815, 16.5], [1926.821, 16.5], [1927.865, 16.5], [1927.881, 16.25], [1927.892, 16.5], [1927.9, 16.75], [1927.9, 16.25], [1927.949, 16.25], [1928.545, 16.25], [1928.562, 16.25], [1929.684, 16.25], [1929.736, 16.25], [1929.753, 16.25], [1929.815, 16.25], [1929.824, 16.25], [1929.829, 16.25], [1929.846, 16.25], [1929.928, 16.25], [1931.559, 16.25], [1931.63, 16.25], [1932.493, 16.25], [1932.772, 16.25], [1934.777, 16.25], [1935.649, 17.0], [1935.673, 16.75], [1935.714, 16.25], [1935.739, 16.25], [1936.469, 16.25], [1936.575, 16.25], [1936.632, 16.25], [1936.764, 16.5], [1936.952, 16.25], [1938.562, 16.25], [1938.797, 16.25], [1938.878, 16.5], [1939.051, 16.5], [1939.63, 16.25], [1939.696, 16.25], [1939.698, 16.75], [1939.717, 13.75], [1939.72, 13.75], [1939.772, 16.25], [1939.793, 16.5], [1939.794, 15.0], [1941.578, 16.25], [1943.597, 16.25], [1943.673, 16.25], [1945.024, 16.25], [1945.447, 16.25], [1945.512, 16.25], [1945.671, 16.5], [1945.698, 16.25], [1945.739, 16.25], [1946.488, 17.0], [1946.501, 16.25], [1946.575, 16.25], [1946.583, 16.5], [1946.663, 16.25], [1946.725, 16.5], [1946.728, 16.25], [1946.782, 17.0], [1947.455, 17.0], [1947.696, 16.25], [1947.859, 17.0], [1947.862, 16.25], [1948.438, 16.25], [1948.452, 16.25], [1948.463, 16.5], [1948.496, 16.5], [1948.534, 16.5], [1948.578, 16.5], [1948.581, 16.25], [1948.616, 16.75], [1948.673, 16.5], [1948.676, 16.25], [1948.687, 16.5], [1949.498, 16.25], [1949.889, 16.5], [1950.03, 16.25], [1950.695, 16.75], [1950.712, 16.25], [1950.769, 16.25], [1950.87, 16.5]]
reproduce:
  command: "python3 findings/code/nova-phoenicis-1939/verify.py"
  files:
    - path: findings/code/nova-phoenicis-1939/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/nova-phoenicis-1939/peak.csv
      label: "Brightness on 15 plates near the peak"
    - path: findings/code/nova-phoenicis-1939/peak_comparison_stars.csv
      label: "Comparison stars used for those plates"
    - path: findings/code/nova-phoenicis-1939/plates.csv
      label: "806 plates examined, with limits and control values (near the peak use peak.csv)"
    - path: findings/code/nova-phoenicis-1939/gaia.csv
      label: "Parallax and motion from Gaia DR4, range today"
    - path: findings/code/nova-phoenicis-1939/peak.py
      label: "Makes the two peak tables"
    - path: findings/code/nova-phoenicis-1939/measure.py
      label: "Downloads the plate cutouts and makes plates.csv"
  data_inputs: "DASCH Data Release 7 (Harvard plates); Gaia DR3 (comparison stars) and DR4 (parallax and motion); Gaia Science Alerts light curve of Gaia19dzg"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; ESA Gaia and Gaia Science Alerts"
  measured_by: "Matt, with an AI agent (Claude), from public plate scans"
  found_by: "Eruption of 1939: Matt, with an AI agent (Claude). The variable star itself: Gaia Science Alerts (2019)"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR3 and DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team."
known_check:
  date: "2026-12-28"
  sources:
    - "AAVSO Variable Star Index"
    - "General Catalogue of Variable Stars, with its list of suspected variables"
    - "Schaefer 2022, 402 galactic novae (MNRAS 517, 6150)"
    - "Ritter & Kolb and Downes catalogues of cataclysmic variables"
    - "Gaia Science Alerts page"
    - "Skydex, by name and position"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "web search"
  result: "No earlier report of the 1939 eruption found. The AAVSO index lists the star as a dwarf nova (type UG); the nova and cataclysmic variable catalogues do not have it. SIMBAD (read 2026-12-30) has it as JL 223 with one paper, a 1974 list of faint violet stars. Not readable: NASA ADS, Transient Name Server. Harvard announcement cards of 1939 and 1940 were not found online."
reported_to: "not yet"
---

## Plain-language summary
Old photographs at Harvard show that a faint star in the southern constellation Phoenix flared up about a thousandfold in November 1939, and nobody seems to have noticed. It was most likely a nova, an explosion on the surface of a small dead star, and it happened far outside the disc of our galaxy, where few are known.

## Introduction
Gaia19dzg was known only for brightening by 2 to 3 magnitudes every few months, as dwarf novae do. Few old novae are known to do this: Kato & Kojiguchi (arXiv:2203.06320) list ten.

## Methods
We searched the DASCH light curves of about 20,000 known cataclysmic variables, novae and symbiotic stars. For this star we then measured 806 plate cutouts from 1889 to 1989, fitting each to Gaia stars; 536 had enough stars. A detection must stand 5 times above the plate noise, above every empty place tested on the plate, and within 6 arcseconds. Near the peak the star outshone all stars in the cutouts, so we took the DASCH magnitudes there and corrected each with 8 stars of like brightness on the same plate.

## Results
| Date | B |
|---|---|
| 1926 to 1938 | about 17 |
| 17 October 1939 | not there, fainter than about 16.5 |
| 6 November | 9.6 ± 0.3 |
| 9 November | 9.0 ± 0.3 and 9.8 ± 0.1 |
| 19 November | 10.4 ± 0.2 |
| 3 December | 11.2 ± 0.1 |
| 8 and 10 January 1940 | 12.2, 12.4 |
| June to October 1940 | 13.7 to 14.2 |
| 1941 to 1944 | about 16.1 |
| 1945 to 1950 | about 17.1 |

The Gaia DR4 parallax (−0.017 ± 0.057 mas) puts the star beyond about 5 kpc (3 standard errors). At that distance B 9.8 means absolute magnitude −3.8 or brighter, far too bright for a dwarf nova. The rise, the fade by 3 magnitudes in two months and the tail of several years fit a nova. The star then lies more than 4.5 kpc from the plane of our galaxy, farther than any of the 402 novae with distances in Schaefer (2022).

As a control, of 519 plates of other years that reach B 13.5, two have a bright detection (7 October 1942 and 24 August 1944). Both are uncertain by about a magnitude, and deeper plates within eight days show the star near B 16.3.

## Discussion
No spectrum of the star, old or new, is known to us, so this stays a candidate. Different plates of one night disagree by up to 0.8 magnitudes near the peak, and on 7 December 1939 by 1.2; one of those plates has a scratch touching the star. The 1939 record rests on Harvard plates alone, though from several telescopes. A spectrum today, or a plate of November 1939 from another observatory, would be the best test.

## Corrections
- 2027-01-01: Checked SIMBAD (South African copy, read 2026-12-30), which was not readable before. It has the star as JL 223 with one paper, a 1974 list of faint violet stars. The result does not change.
