---
id: young-stars-long-eruptions-harvard
name: "Long eruptions of four young stars on Harvard plates, 1913 to 1941"
batch_count: 4
short_description: "Four young stars flared for years between 1913 and 1941, and one of them has stayed bright ever since"
claim: "Harvard plates show long brightenings of four young stars, 0.7 to 0.9 kpc away. HBC 684 rose from about g 16.7 to 12.7 in 1938 to 1939 and faded over a decade. Gaia DR4 5326828382799152512 rose by more than 4 magnitudes in 1928 and faded over five years. CO Cas, listed as an irregular variable, was bright from 1913 or earlier to about 1936; the 1913 plates are from Heidelberg. IRAS 02224+7227, already a candidate FU Orionis star with an unknown start, brightened from g 16.6 in 1933 to 13.3 in 1941 and stayed bright. All four are candidate accretion outbursts; none has been confirmed as one."
claim_type: new candidates
kind: young-stellar-object-variable-event
uat:
  - FU Orionis stars
  - Eruptive variable stars
  - Young stellar objects
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/young-stars-long-eruptions-harvard/a-hbc684-1936-08-10.webp
      label: "HBC 684, 1936-08-10, before the eruption"
    - src: findings/assets/young-stars-long-eruptions-harvard/b-hbc684-1939-05-23.webp
      label: "HBC 684, 1939-05-23, g 12.8"
    - src: findings/assets/young-stars-long-eruptions-harvard/c-vela-1928-03-20.webp
      label: "Vela star, 1928-03-20, not seen, limit g 16.8"
    - src: findings/assets/young-stars-long-eruptions-harvard/d-vela-1929-03-29.webp
      label: "Vela star, 1929-03-29, g 12.8"
    - src: findings/assets/young-stars-long-eruptions-harvard/e-iras02224-1917-11-15.webp
      label: "IRAS 02224+7227, 1917-11-15, not seen, limit g 16.7"
    - src: findings/assets/young-stars-long-eruptions-harvard/f-iras02224-1941-12-08.webp
      label: "IRAS 02224+7227, 1941-12-08, g 13.2"
    - src: findings/assets/young-stars-long-eruptions-harvard/g-cocas-1926-09-15.webp
      label: "CO Cas, 1926-09-15, g 11.1"
    - src: findings/assets/young-stars-long-eruptions-harvard/h-cocas-1944-08-20.webp
      label: "CO Cas, 1944-08-20, g 16.0"
  fov_arcsec: 180
  survey: auto
coords:
  ra_deg: 286.79110
  dec_deg: 5.21967
  epoch_mjd: null
identifiers:
  - "HBC 684"
  - "IRAS 19046+0508"
  - "Gaia DR4 5326828382799152512"
  - "CO Cas"
  - "IRAS 02181+6817"
  - "IRAS 02224+7227"
  - "2MASS J02270555+7241167"
summary_rows:
  - label: "HBC 684"
    value: "g 14.5 on 24 June 1938, 12.8 in mid 1939, 14.5 in 1944 to 1946"
    dim: "RA 286.79110, Dec +5.21967; not catalogued on 27 deep plates of 1925 to 1937, g 16.8 on one; at about g 16.7 when plates are combined"
  - label: "Vela star, Gaia DR4 5326828382799152512"
    value: "g 14.1 on 13 December 1928, 12.8 on 29 March 1929, 17.5 in 1936"
    dim: "RA 137.72749, Dec -48.18081; not seen on single plates of February to May 1928, limits about g 16.8"
  - label: "CO Cas"
    value: "g 12.6 on 3 December 1913, 12.3 to 12.9 in November 1917, 11.1 on 15 September 1926, 15.5 in late 1936"
    dim: "RA 35.59489, Dec +68.51309; not seen in December 1902, limit about g 15.2; the start in between is not covered"
  - label: "IRAS 02224+7227"
    value: "g 16.6 on 11 December 1933, 14.2 in late 1938, 13.3 in late 1941"
    dim: "RA 36.77310, Dec +72.68799; not seen on 15 November 1917, limit about g 16.7"
  - label: "comparison stars"
    value: "56, median change at most 0.05 mag for each group of 14"
    dim: "bright years against quiet years; largest single change 0.15"
reproduce:
  command: "python3 findings/code/young-stars-long-eruptions-harvard/verify.py"
  files:
    - path: findings/code/young-stars-long-eruptions-harvard/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/young-stars-long-eruptions-harvard/plates.csv
      label: "Every measurement and deep limit of the four stars"
    - path: findings/code/young-stars-long-eruptions-harvard/chart.csv
      label: "The points in the chart"
    - path: findings/code/young-stars-long-eruptions-harvard/comparison_stars.csv
      label: "The 56 comparison stars in quiet and bright years"
    - path: findings/code/young-stars-long-eruptions-harvard/stars.csv
      label: "Positions and settings"
    - path: findings/code/young-stars-long-eruptions-harvard/combined_plates.csv
      label: "HBC 684 and the Vela star on the plates that were combined"
    - path: findings/code/young-stars-long-eruptions-harvard/heidelberg_plates.csv
      label: "CO Cas on two Heidelberg plates of 1913"
    - path: findings/code/young-stars-long-eruptions-harvard/limits.csv
      label: "Limits measured again, with each star's color taken into account"
    - path: findings/code/young-stars-long-eruptions-harvard/measure.py
      label: "Downloads the measurements and makes the tables"
  data_inputs: "DASCH Data Release 7 (Harvard plates), ATLAS-REFCAT2 calibration; Heidelberg Digitized Astronomical Plates (HDAP); Gaia DR3 and DR4"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; Landessternwarte Heidelberg-Königstuhl (two plates of 1913), digitised by HDAP"
  measured_by: "DASCH pipeline; images inspected by an AI agent (Claude) working with Matt"
  found_by: "Eruptions: Matt, with an AI agent (Claude). CO Cas as a variable star: Hoffmeister (1936). IRAS 02224+7227 as an FU Orionis candidate: Kun et al. (2014)"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR3 and DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. This work made use of the HDAP which was produced at Landessternwarte Heidelberg-Königstuhl under grant No. 00.071.2005 of the Klaus-Tschira-Foundation. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD: titles of the papers linked to each star"
    - "AAVSO index (VSX), by position"
    - "Rice et al. 2006, Prato et al. 2008 (HBC 684), Kun et al. 2014 (IRAS 02224+7227), Lopez et al. 2021 (CO Cas): arXiv versions, checked for any mention of an outburst"
    - "arXiv search, by the names and Gaia numbers of all four stars"
    - "Skydex, by name and position"
    - "web search"
  result: "No earlier report of these brightenings found. VSX lists CO Cas as type L, range 12.5 to 15.0, so its bright state was seen before, without dates that we could find. Kun et al. knew IRAS 02224+7227 was bright by 1954. Not opened: Hoffmeister 1936. Not reachable: OpenAlex, Zenodo search, NASA ADS."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/young-stars-long-eruptions-harvard/chart.csv", "x": "year", "y": ["g"], "err": "error", "by": "star"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (g mag)"
    invert_y: true
    series:
      - label: "HBC 684"
        style: points
        points:
          [[1936.47, 16.75, 0.12], [1938.47, 14.48, 0.42], [1938.64, 13.71, 0.13], [1938.66, 13.6, 0.15], [1938.71, 13.24, 0.13], [1938.72, 13.12, 0.14], [1938.86, 12.63, 0.29], [1939.37, 12.79, 0.12],
           [1939.39, 12.81, 0.15], [1939.4, 12.82, 0.1], [1939.53, 12.88, 0.14], [1939.54, 13.1, 0.27], [1939.55, 12.71, 0.12], [1939.55, 12.75, 0.17], [1939.55, 12.72, 0.12], [1939.56, 13.28, 0.12],
           [1939.67, 12.94, 0.25], [1939.72, 13.6, 0.16], [1939.77, 12.98, 0.13], [1940.36, 13.53, 0.15], [1940.36, 13.61, 0.1], [1940.43, 14.04, 0.16], [1940.45, 13.57, 0.11], [1940.5, 13.6, 0.2],
           [1940.52, 13.5, 0.26], [1940.53, 13.6, 0.13], [1940.56, 13.88, 0.2], [1940.58, 13.46, 0.12], [1940.68, 13.58, 0.16], [1940.74, 13.6, 0.19], [1940.81, 13.55, 0.11], [1941.48, 13.94, 0.11],
           [1941.55, 13.86, 0.19], [1941.69, 13.99, 0.2], [1942.37, 14.11, 0.22], [1944.54, 14.63, 0.6], [1945.37, 14.42, 0.56], [1945.67, 14.89, 0.35], [1950.43, 15.63, 0.1], [1952.68, 17.13, 0.5],
           [1953.43, 16.14, 0.19], [1953.43, 16.08, 0.24], [1953.44, 16.64, 0.29], [1961.63, 16.19, 0.38], [1978.74, 16.03, 0.17], [1978.75, 15.92, 0.19], [1978.75, 16.37, 0.18], [1978.8, 16.05, 0.48],
           [1978.83, 16.24, 0.24], [1978.88, 16.17, 0.39], [1979.39, 15.68, 0.32], [1979.42, 15.81, 0.21], [1979.47, 15.97, 0.21], [1979.48, 15.96, 0.23]]
      - label: "Vela star"
        style: points
        points:
          [[1928.95, 14.05, 0.1], [1928.97, 14.05, 0.19], [1929.02, 14.07, 0.16], [1929.09, 14.07, 0.37], [1929.18, 13.71, 0.24], [1929.19, 13.85, 0.14], [1929.2, 14.11, 0.27], [1929.2, 14.18, 0.31],
           [1929.2, 14.07, 0.17], [1929.2, 14.22, 0.16], [1929.2, 14.19, 0.17], [1929.2, 13.86, 0.12], [1929.24, 12.79, 0.1], [1929.25, 13.3, 0.18], [1929.26, 13.28, 0.11], [1929.26, 12.98, 0.14],
           [1929.28, 13.01, 0.17], [1929.32, 13.24, 0.11], [1929.33, 13.34, 0.15], [1929.44, 13.89, 0.21], [1929.97, 13.26, 0.1], [1930.01, 13.94, 0.1], [1930.01, 14.02, 0.23], [1930.08, 13.25, 0.13],
           [1930.15, 13.03, 0.1], [1930.22, 13.07, 0.1], [1930.27, 13.91, 0.1], [1930.37, 13.47, 0.13], [1930.45, 13.59, 0.13], [1930.48, 13.57, 0.14], [1931.19, 14.52, 0.22], [1931.3, 14.37, 0.17],
           [1932.16, 15.53, 0.2], [1932.16, 15.82, 0.21], [1932.16, 15.55, 0.22], [1932.16, 15.08, 0.24], [1932.17, 15.19, 0.2], [1932.17, 15.49, 0.39], [1932.19, 15.43, 0.27], [1932.24, 15.15, 0.21],
           [1932.34, 15.29, 0.24], [1933.24, 15.94, 0.1], [1933.28, 15.71, 0.15], [1936.12, 17.51, 0.21], [1938.14, 17.23, 0.15], [1939.43, 16.73, 0.25], [1948.25, 17.2, 0.15]]
      - label: "CO Cas"
        style: points
        points:
          [[1913.92, 12.63, 0.21], [1913.92, 12.61, 0.12], [1917.87, 12.29, 0.18], [1917.87, 12.58, 0.13], [1917.87, 12.94, 0.1], [1921.9, 14.67, 0.12], [1924.84, 12.23, 0.1], [1924.9, 13.02, 0.12],
           [1924.9, 13.05, 0.1], [1924.96, 12.59, 0.15], [1924.96, 12.34, 0.16], [1925.76, 12.27, 0.25], [1925.8, 12.42, 0.31], [1925.8, 12.7, 0.1], [1925.95, 11.77, 0.11], [1925.95, 11.7, 0.1],
           [1925.95, 11.72, 0.18], [1926.7, 11.14, 0.24], [1926.96, 13.08, 0.18], [1926.98, 13.15, 0.15], [1927.69, 13.41, 0.11], [1927.81, 13.21, 0.14], [1927.87, 12.84, 0.12], [1928.01, 12.7, 0.29],
           [1928.46, 13.3, 0.13], [1928.72, 13.74, 0.21], [1928.72, 13.6, 0.13], [1928.72, 13.63, 0.1], [1928.77, 13.83, 0.17], [1928.86, 13.46, 0.11], [1928.86, 13.42, 0.14], [1928.87, 13.75, 0.29],
           [1928.87, 13.19, 0.11], [1929.01, 13.72, 0.1], [1929.01, 13.68, 0.11], [1929.67, 12.64, 0.2], [1929.67, 12.5, 0.1], [1929.7, 12.18, 0.14], [1929.78, 12.63, 0.21], [1929.82, 12.75, 0.19],
           [1929.98, 12.91, 0.11], [1929.98, 13.07, 0.24], [1930.72, 14.29, 0.14], [1930.77, 13.75, 0.42], [1930.8, 14, 0.15], [1931.71, 14.5, 0.35], [1931.86, 14.21, 0.16], [1931.99, 14.85, 0.22],
           [1932.74, 14.29, 0.3], [1933.73, 14.58, 0.1], [1935.03, 14.53, 0.46], [1935.66, 14.26, 0.14], [1935.68, 14.46, 0.1], [1935.68, 14.22, 0.14], [1935.68, 14.15, 0.18], [1935.72, 14.32, 0.17],
           [1935.77, 13.46, 0.12], [1935.79, 13.77, 0.26], [1935.9, 14.67, 0.15], [1935.97, 14.71, 0.18], [1936.8, 15.45, 0.18], [1936.95, 15.49, 0.15], [1938.82, 14.71, 0.23], [1938.98, 14.32, 0.22],
           [1941.74, 15.15, 0.18], [1941.74, 14.82, 0.17], [1941.78, 15.48, 0.18], [1941.93, 15.37, 0.15], [1941.97, 15.03, 0.24], [1941.98, 15.26, 0.19], [1941.98, 14.83, 0.14], [1942.91, 15.41, 0.27],
           [1942.92, 15.21, 0.25], [1942.93, 15.43, 0.16], [1942.93, 15.47, 0.14], [1943.9, 15.09, 0.12], [1944.63, 16.03, 0.2], [1944.73, 15.68, 0.13], [1944.74, 15.83, 0.37]]
      - label: "IRAS 02224+7227"
        style: points
        points:
          [[1933.94, 16.61, 0.1], [1935.72, 14.98, 0.19], [1935.82, 15.39, 0.31], [1935.88, 15.13, 0.26], [1936.95, 14.92, 0.38], [1937.86, 14.76, 0.3], [1938.82, 14.31, 0.23], [1938.89, 14.24, 0.26],
           [1938.98, 14.2, 0.15], [1939.88, 13.75, 0.47], [1940.04, 13.71, 0.24], [1940.05, 13.95, 0.13], [1941.74, 13.16, 0.27], [1941.74, 13.14, 0.19], [1941.78, 13.29, 0.1], [1941.91, 13.51, 0.1],
           [1941.93, 13.38, 0.4], [1941.93, 13.24, 0.13], [1941.97, 13.23, 0.2], [1941.97, 13.32, 0.1], [1941.98, 13.4, 0.11], [1941.98, 13.27, 0.12], [1942.86, 13.22, 0.1], [1942.9, 13.41, 0.3],
           [1942.91, 13.12, 0.1], [1942.91, 13.34, 0.1], [1942.91, 13.21, 0.11], [1942.92, 13.11, 0.1], [1942.92, 13.05, 0.13], [1942.93, 13.33, 0.1], [1942.93, 13.27, 0.13], [1942.96, 13.55, 0.14],
           [1943.9, 13.15, 0.12], [1944.63, 13.15, 0.1], [1944.73, 13.14, 0.1], [1944.74, 13.43, 0.1], [1944.9, 12.69, 0.28], [1948.66, 12.97, 0.37], [1951.69, 13.51, 0.15], [1973.81, 13.14, 0.34],
           [1974.53, 12.89, 0.19], [1983.67, 13.45, 0.24], [1983.76, 13.42, 0.26], [1983.77, 13.25, 0.21], [1984.97, 13.5, 0.26], [1986.75, 12.95, 0.16], [1986.97, 12.95, 0.35], [1988.21, 13.35, 0.4],
           [1988.7, 13.24, 0.36], [1988.78, 13.4, 0.2], [1988.86, 13.48, 0.34], [1988.86, 13.37, 0.54], [1989.07, 12.78, 0.26], [1989.82, 12.83, 0.18]]
---

## Plain-language summary
Young stars sometimes swallow a burst of gas from the disk around them and shine many times brighter for months or decades. On Harvard's old sky photographs we found four young stars that did something like this between 1913 and 1941; one of them is still bright.

## Introduction
FU Orionis outbursts last decades and EX Lupi outbursts months to a few years. Few of either kind are known, and few were recorded from start to finish, so dated old ones help show how often they happen.

## Methods
We searched the DASCH light curves of 56,847 known and candidate young stars from SIMBAD, VSX and Gaia DR4 for stretches of at least 60 days when a star was far brighter than on other deep plates. The search finds known cases such as FU Ori, V1057 Cyg and EX Lup. We checked the strongest hits on the plate images, and 14 comparison stars around each find: they change by at most 0.05 mag in the median between quiet and bright years. For HBC 684 and the Vela star we also added plates together to look for the stars before they erupted, and we measured CO Cas on two plates from Heidelberg.

## Results
| Star | Before | Brightest | After |
|---|---|---|---|
| HBC 684 | about 16.7, 1914 to 1937 | about 12.7, 1939 | 14.5 in 1944 to 1946 |
| Gaia DR4 5326828382799152512 | not seen to about 16.8, spring 1928 | 12.8, 29 March 1929 | 14.4 in 1931, 15.4 in 1932, 17.5 in 1936 |
| CO Cas | not seen to about 15.2, 1902 | 11.1, 15 September 1926 | 15.5 in late 1936 |
| IRAS 02224+7227 | 16.6, 11 December 1933 | about 13, from the 1940s on | still bright in 1989 |

Combining plates shows two of the stars outside their eruptions. HBC 684 was at g 16.6 ± 0.25 on 21 plates of 1914 to 1929 and g 16.7 ± 0.15 on 10 plates of 1935 to August 1937, close to its modern g 16.5. So it was not yet rising ten months before it was first seen bright. The Vela star may be present on 29 plates of 1923 to early 1928, at g 17.5 to 17.8 depending on how the plates are averaged, but only at 3 to 4 sigma. It is clearly seen at g 17.5 ± 0.15 on 25 plates of 1938 to 1941, after the eruption.

CO Cas was already at g 12.6 ± 0.2 on 3 December 1913, on two Heidelberg plates exposed at the same time through two lenses. It was not seen in December 1902, to about g 15.2, so the brightening began between those dates.

HBC 684 has a peculiar spectrum (Rice et al. 2006, Prato et al. 2008), taken decades after the eruption. CO Cas also varied strongly while bright: it was at 14.7 in November 1921. At a Gaia distance of about 750 pc it is too faint for a pulsating giant.

## Discussion
Brightness alone does not prove an accretion outburst. Clearing dust could explain part of the changes, above all in CO Cas, and for the three stars that faded we know of no spectrum from the bright years. Spectra of the Vela star and CO Cas today would be the best next test.

Limits: g magnitudes are good to about 0.2. The limits listed in the archive do not allow for the color of a star, so they are too deep for red ones: by about 0.9 mag for HBC 684, 0.5 for the Vela star and 0.3 for IRAS 02224+7227. Harvard plates before 1917 are too shallow to date the start of the CO Cas eruption, and a star 21 arcseconds from it blends with it on coarse plates. On the plate of 24 June 1938 every star, HBC 684 included, has a double image. Weaker cases were left out, among them Haro 4-456 (1914) and IRAS 18440+0052 (1930, 1938).

## Corrections
- 2026-12-31: HBC 684 was visible before its eruption, at about g 16.7. The first version called it absent on 27 plates and "below g 17.5" on 10 August 1936, which was wrong: we had used the archive's plate limits, which do not allow for how red the star is. The limits for the other three stars were measured again and are now 0.1 to 0.5 mag brighter. Also added: CO Cas was already bright on 3 December 1913, four years earlier than we first reported, and the Vela star's brightness after its eruption.
