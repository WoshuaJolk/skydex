---
id: six-novae-1914-1952-harvard-plates
name: "Six forgotten novae of 1914 to 1952 on Harvard plates"
batch_count: 6
short_description: "Six stars that blew up between 1914 and 1952, apparently unnoticed until now (candidates)"
claim: "A search of 76,457 Harvard sky plates found six nova candidates with no earlier report that we could find: Sagittarius 1914 and 1923, Norma 1932, Carina 1933, Centaurus 1947 and Cygnus 1952, at g about 6.8 to 8.7 when brightest. The one in Carina lies 1.6 arcseconds from ASASSN-V J074032.81-593207.3, an eclipsing binary with a 2.15-day orbit, and may be a recurrent nova, though only one eruption is seen. None has a known spectrum."
claim_type: new candidate
kind: nova
uat:
  - Classical novae
  - Recurrent novae
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/six-novae-1914-1952-harvard-plates/a-carina-1932-11-29.webp
      label: "Carina, 1932-11-29, not there"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/b-carina-1933-03-27.webp
      label: "Carina, 1933-03-27, g about 7.8"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/c-sagittarius-1913-10-04.webp
      label: "Sagittarius, 1913-10-04, not there"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/d-sagittarius-1914-06-05.webp
      label: "Sagittarius, 1914-06-05, g about 8.9"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/e-sagittarius-1922-10-11.webp
      label: "Sagittarius, 1922-10-11, not there (the smudge is a faint neighbour)"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/f-sagittarius-1923-04-26.webp
      label: "Sagittarius, 1923-04-26, g about 8.8"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/g-norma-1932-04-16.webp
      label: "Norma, 1932-04-16, not there"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/h-norma-1932-06-12.webp
      label: "Norma, 1932-06-12, g about 7.9"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/i-centaurus-1946-08-07.webp
      label: "Centaurus, 1946-08-07, not there"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/j-centaurus-1947-03-19.webp
      label: "Centaurus, 1947-03-19, g about 9.1"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/k-cygnus-1952-07-14.webp
      label: "Cygnus, 1952-07-14, not there"
    - src: findings/assets/six-novae-1914-1952-harvard-plates/l-cygnus-1952-07-25.webp
      label: "Cygnus, 1952-07-25, g about 6.8"
  fov_arcsec: 600
  survey: auto
coords:
  ra_deg: 115.13669
  dec_deg: -59.53534
  epoch_mjd: null
identifiers:
  - "Carina 1933: RA 115.13669 Dec -59.53534, ASASSN-V J074032.81-593207.3, Gaia DR3 5292825023636711808"
  - "Sagittarius 1914: RA 274.52001 Dec -27.71461"
  - "Sagittarius 1923: RA 276.0018 Dec -18.703"
  - "Norma 1932: RA 241.93837 Dec -55.86169"
  - "Centaurus 1947: RA 193.33469 Dec -55.60744, Gaia DR3 6061631690110419200"
  - "Cygnus 1952: RA 321.36163 Dec +41.88064"
summary_rows:
  - label: "plates in eruption"
    value: "114 in all, 8 to 50 for each nova"
    dim: "each nova on at least two telescope series"
  - label: "other years"
    value: "nothing bright at the six places on 420 control plates"
    dim: "70 plates each, 1889 to 1989, brighter than g 12.5 would count"
  - label: "position errors"
    value: "about 1 arcsec; 2 to 4 for Sagittarius 1923"
    dim: "position given above is Carina 1933"
  - label: "Carina 1933 today"
    value: "eclipsing binary, orbit 2.15181 days"
    dim: "period from TESS, 2018 to 2025; about 4.5 kpc from Gaia DR3"
reproduce:
  command: "python3 findings/code/six-novae-1914-1952-harvard-plates/verify.py"
  files:
    - path: findings/code/six-novae-1914-1952-harvard-plates/verify.py
      label: "Recomputes the quoted plate numbers (standard library)"
    - path: findings/code/six-novae-1914-1952-harvard-plates/plates.csv
      label: "Every plate used: brightness with error, or the limit"
    - path: findings/code/six-novae-1914-1952-harvard-plates/control.csv
      label: "420 plates of other years at the same places"
    - path: findings/code/six-novae-1914-1952-harvard-plates/chart.csv
      label: "The first 250 days, as in the chart"
    - path: findings/code/six-novae-1914-1952-harvard-plates/stars.csv
      label: "Positions"
    - path: findings/code/six-novae-1914-1952-harvard-plates/plates_used.csv
      label: "Input list for measure.py"
    - path: findings/code/six-novae-1914-1952-harvard-plates/measure.py
      label: "Downloads the measurements and makes plates.csv"
  data_inputs: "DASCH Data Release 7 (Harvard plates), ATLAS g calibration; Gaia DR3; TESS full-frame images; ASAS-3; ASAS-SN"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; ESA Gaia; NASA TESS; ASAS; ASAS-SN"
  measured_by: "Matt, with an AI agent (Claude), from public plate scans"
  found_by: "The eruptions: Matt, with an AI agent (Claude). The eclipsing binary in Carina: ASAS-SN"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR3"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia, DPAC, NASA TESS, ASAS and ASAS-SN."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD (copy at simbad.idia.ac.za), by position"
    - "GCVS and its list of suspected variables, AAVSO index (VSX), Downes and Ritter & Kolb catalogues of cataclysmic variables, Schaefer 2022: all within 2 arcminutes, through VizieR"
    - "Bill Gray's list of galactic novae"
    - "Title index of IAU Circulars 1 to 1380 (1922 to 1952)"
    - "Skydex, by position"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "web search"
  result: "No nova is recorded at any of the six places, and no IAU Circular title names a nova of the right year and constellation. NOT checked: NASA ADS (not readable for us), and the Harvard Announcement Cards and Bulletins of the time, which are only partly online. The nova of 1914 is older than the IAU Circulars. OpenAlex and arXiv were not reachable for a direct query."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/six-novae-1914-1952-harvard-plates/chart.csv", "x": "days", "y": ["g"], "err": "error", "by": "nova"}
    mode: "scatter"
    x_label: "Days since first seen"
    y_label: "Brightness (g mag)"
    invert_y: true
    series:
      - label: "Carina 1933"
        style: points
        points:
          [[0, 8.6, 0.5], [6, 8.92, 0.5], [6.9, 8.78, 0.5], [7, 7.84, 0.5], [8, 8.57, 0.5], [10, 9.41, 0.5], [61.9, 11.09, 0.2], [62.9, 11.24, 0.2],
           [223.3, 14.97, 0.1]]
      - label: "Sagittarius 1914"
        style: points
        points:
          [[0, 8.6, 0.5], [4, 8.7, 0.5], [6, 8.9, 0.5], [10, 8.8, 0.5], [12, 8.86, 0.5], [30, 10.98, 0.29], [30.8, 11.21, 0.32], [36.9, 10.47, 0.16],
           [51.8, 10.85, 0.1], [51.9, 11.06, 0.22], [53.9, 10.96, 0.16], [61.9, 11.47, 0.26], [64.9, 11.47, 0.1], [107.8, 12.47, 0.5], [117.8, 12.27, 0.36]]
      - label: "Sagittarius 1923"
        style: points
        points:
          [[0, 9.1, 0.5], [0.1, 8.82, 0.5], [12, 8.7, 0.5], [23, 9.03, 0.5], [41, 8.8, 0.5], [73.9, 9.91, 0.47], [82.9, 10.14, 0.24], [103.8, 11.78, 0.27]]
      - label: "Norma 1932"
        style: points
        points:
          [[0, 6.8, 0.5], [2.9, 7.9, 0.5], [45.8, 7.04, 0.5], [56, 8.4, 0.5], [58.8, 7.49, 0.5], [74.8, 8.86, 0.5]]
      - label: "Centaurus 1947"
        style: points
        points:
          [[0, 7.7, 0.5], [34.7, 9.06, 0.5], [60.7, 8.49, 0.5], [63.6, 8.1, 0.5], [63.6, 8.3, 0.5], [68.8, 8.71, 0.5], [70.6, 9.2, 0.5], [85.5, 8.7, 0.5],
           [89.6, 8.78, 0.5], [94.6, 8.75, 0.5], [96.6, 9.61, 0.5], [98.7, 9.42, 0.5], [102.6, 9.96, 0.5], [113.5, 10.2, 0.5], [118.6, 10.1, 0.5], [122.6, 10.11, 0.5],
           [145.6, 10.49, 0.5], [153.5, 10.29, 0.5], [155.5, 10.23, 0.5], [160.5, 10.52, 0.5]]
      - label: "Cygnus 1952"
        style: points
        points:
          [[0, 6.83, 0.5], [1, 8.5, 0.5], [2, 8.52, 0.5], [3, 8.33, 0.5], [19.8, 10.37, 0.5], [19.9, 10.32, 0.5], [19.9, 10.45, 0.5], [20, 10.25, 0.5],
           [20.8, 10.39, 0.5], [20.8, 10.28, 0.5], [20.9, 10.32, 0.5], [21, 10.27, 0.5], [36.9, 12.13, 0.5], [45.9, 13.23, 0.42], [46.8, 12.37, 0.29], [46.9, 12.37, 0.23],
           [47.8, 12.79, 0.15], [48.9, 13.18, 0.21], [53.8, 13.86, 0.2], [54.8, 13.15, 0.25], [54.9, 13.34, 0.29]]
---

## Plain-language summary
A nova is an explosion on the surface of a white dwarf, the small core of a dead star, and for a few weeks it can outshine almost everything near it. Old Harvard sky photographs show six that seem to have gone unnoticed between 1914 and 1952, the brightest only just too faint for the naked eye.

## Introduction
How many bright novae were missed before modern surveys decides how often novae happen in our galaxy. Earlier plate searches mostly looked at stars already on a list, so we searched everything on the plates instead.

## Methods
We looked for objects far brighter than the catalogued stars at that spot, on two or more plates within 60 days and absent in other years, on 76,457 wide-field plates. We then checked 5,332 candidates seen on three or more plates at full resolution. The rules were set with known and artificial novae; one threshold, for dropping bad plates, was rescaled after we had seen the first half of the candidates. The same search found 36 known novae again without being told where they were. We viewed the survivors by eye and removed planets, asteroids, a comet, double exposures and marks. Brightness comes from DASCH, corrected with stars of like brightness on the same plate where at least five exist.

## Results
| Nova | Last plate without it | First seen | Brightest g | Later |
|---|---|---|---|---|
| Sagittarius 1914 | 4 Oct 1913 (12.4) | 24 May 1914 | 8.6 | 11.0 after 30 days, 12.3 after 118 |
| Sagittarius 1923 | 11 Oct 1922 (13.8) | 26 Apr 1923 | 8.7 | 9.9 after 74 days, 11.8 after 104, 15.0 after a year |
| Norma 1932 | 15 May 1932 (13.4) | 9 Jun 1932 | 6.8 | 8.9 after 75 days, 12.7 after 320 |
| Carina 1933 | 23 Jan 1933 (11.5) | 20 Mar 1933 | 7.8 | 9.4 after 10 days, 11.1 after 62, 15.0 after 223 |
| Centaurus 1947 | 7 Aug 1946 (12.5) | 13 Feb 1947 | 7.7 | 9.1 after 35 days, 12 after a year, 13.8 after 2.3 years |
| Cygnus 1952 | 14 Jul 1952 (14.7) | 25 Jul 1952 | 6.8 | 10.3 after 20 days, 13.3 after 55 |

Numbers in brackets are the faintest star each plate shows. Values brighter than about 10 are uncertain by some 0.5 magnitude, because few stars nearby are that bright.

The Carina star is the only Gaia star within 5 arcseconds. At about 4.5 kpc it reached absolute magnitude near -5.4 before any correction for dust, far too bright for a dwarf nova. Its orbit of 2.15 days, deep eclipses and rise of only 7 magnitudes resemble recurrent novae such as U Scorpii. No second eruption shows on 1,415 Harvard plates or in ASAS, ASAS-SN and TESS data, but 1954 to 1970 and 1990 to 2000 are not covered.

## Discussion
These are candidates: we know of no spectrum, old or new. The time without plates before discovery ranges from 11 to 232 days, so the true peaks may have been brighter. For Centaurus a blue Gaia star (G 18.3) lies about 1 arcsecond away. Possible stars for Sagittarius 1914 (G 17.6) and Cygnus (G 20.8) could be chance neighbours, and the other two are not identified. A spectrum of the Carina star is the best next test.
