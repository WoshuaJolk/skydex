---
id: seventeen-cold-brown-dwarfs-near-the-milky-way
name: "Seventeen more cold brown dwarf candidates near the plane of the Milky Way"
batch_count: 17
short_description: "Seventeen cold brown dwarf candidates about 50 to 120 light years away, one of them perhaps a Y dwarf"
claim: "Candidate list: 17 brown dwarfs of about type T5 to Y0, at estimated distances of 15 to 36 pc, within 20 degrees of the plane of the Milky Way. Each one moves in WISE 4.6 micron images from 2010 to 2024. Fourteen also show the rise beyond 3.8 microns of a cold brown dwarf in SPHEREx, and fourteen are seen in sharper images near the predicted place. We found none of them in the published lists that we could check. Nearly all distances are estimates from brightness, and none has a detailed spectrum yet."
claim_type: new discovery
status: candidate
kind: cold-brown-dwarf-candidates
uat:
  - Brown dwarfs
  - T dwarfs
  - Y dwarfs
  - Proper motions
  - Solar neighborhood
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"

viewer: data-plot

# Nearest and coldest object of the list (first row of catalog.csv), place in 2018
coords:
  ra_deg: 132.97633
  dec_deg: -64.666569
  epoch_mjd: 58119.0

identifiers:
  - "WISEU J085154.31-643959.6"
  - "WISEU J164333.36-364938.3"
  - "WISEU J183230.54-343430.8"
  - "WISEU J033553.35+365520.2"
  - "WISEU J180802.58-352909.2"
  - "WISEU J180552.05-314546.7"
  - "WISEU J051953.34+115652.0"
  - "WISEU J115456.97-744444.6"
  - "WISEU J222111.39+341748.5"
  - "WISEU J162226.01-635330.6"
  - "WISEU J130713.04-445859.6"
  - "WISEU J074635.16-313936.7"
  - "WISEU J122515.88-553420.0"
  - "WISEU J063110.00-224245.7"
  - "WISEU J113732.70-800636.1"
  - "WISEU J082055.40-450526.9"
  - "WISEU J153216.69-490027.6"

images:
  cutouts:
    - src: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/2010.webp"
      label: "2010, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/2014.webp"
      label: "2014 to 2015, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/2017.webp"
      label: "2016 to 2018, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/2020.webp"
      label: "2018 to 2020, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/2023.webp"
      label: "2021 to 2024, WISE 4.6 microns, fixed stars removed"
  crosshair: false
  fov_arcsec: 223
  survey: auto
  blink_surveys: []
  scale_label: "each small panel 44 arcsec wide; north up, east left; the rings follow the steady motion"
  figure: "findings/assets/seventeen-cold-brown-dwarfs-near-the-milky-way/figure.webp"
  figure_caption: "WISE at two dates, and SPHEREx spectra (orange) with a known brown dwarf of similar type (blue)"

summary_rows:
  - label: objects
    value: "17 candidates, about T5 to Y0"
    dim: "types from colours, brightness in J and SPHEREx spectra; uncertain by about one subtype"
  - label: nearest and coldest
    value: "J0851-6439, about Y0, about 15 pc (11 to 20 pc)"
    dim: "W2 = 15.80, W1 - W2 > 3.1; not seen by VISTA in J (fainter than 20.4)"
  - label: best measured
    value: "J1805-3145, about T5.5, 36 pc (29 to 49) from a rough parallax, 23 pc from its brightness"
    dim: "an unlabelled source of the VIRAC2 catalogue: parallax 27 ± 7 mas, motion known to 1%"
  - label: distances
    value: "15 to 36 pc"
    dim: "inferred from the brightness of known dwarfs of the same type"
  - label: motions
    value: "0.21 to 0.89 arcsec a year"
    dim: "WISE from 2010 to 2024, with sharper images for thirteen of them"
  - label: area searched
    value: "about 13,800 square degrees within 20 degrees of the plane"
    dim: "97% of the band between 10 and 20 degrees, and 7,100 square degrees nearer to the plane"
  - label: test on known dwarfs
    value: "55 of 67 found again at first, 57 after the recheck"
    dim: "known and proposed T5 to Y dwarfs 10 to 20 degrees from the plane, W2 between 12 and 15.7, faster than 0.2 arcsec a year"

viewer_data:
  export_pill: "Cold brown dwarfs near the Milky Way"
  plot:
    mode: timeseries
    x_label: "Galactic longitude (degrees; 0 is the centre of the Milky Way)"
    y_label: "Galactic latitude (degrees)"
    legend_pos: top-right
    series:
      - label: "New in this entry (17)"
        style: points
        color: "#ea580c"
        points:
          - [-168.7, -14.1]
          - [-128.6, -14.4]
          - [-113.0, -3.4]
          - [-98.0, -4.8]
          - [-79.4, -12.8]
          - [-60.8, -12.3]
          - [-60.8, 7.1]
          - [-60.3, -17.7]
          - [-54.1, 17.8]
          - [-36.2, -9.9]
          - [-31.9, 5.8]
          - [-14.0, 6.0]
          - [-3.3, -7.4]
          - [-0.2, -5.2]
          - [-0.2, -11.4]
          - [90.7, -19.0]
          - [155.9, -15.2]
      - label: "Our other finds (14)"
        style: points
        color: "#0f766e"
        points:
          - [-176.4, 9.2]
          - [-119.7, 8.6]
          - [-94.9, 2.5]
          - [-91.3, 1.4]
          - [-90.8, 12.5]
          - [-79.5, 7.0]
          - [-21.4, -5.6]
          - [65.0, 3.6]
          - [84.6, 8.9]
          - [87.3, 7.2]
          - [89.0, -7.5]
          - [94.8, 3.2]
          - [103.5, 4.5]
          - [134.0, -3.4]
      - label: "Known or proposed before, T5 to Y, 10 to 20 degrees (231)"
        style: points
        color: "#2563eb"
        points:
          - [-179.1, -18.6]
          - [-178.2, -12.9]
          - [-175.7, 11.1]
          - [-172.6, 15.0]
          - [-172.1, -17.2]
          - [-169.5, -18.7]
          - [-167.2, -14.6]
          - [-165.7, -19.1]
          - [-164.5, -18.6]
          - [-164.4, 11.9]
          - [-163.9, -12.0]
          - [-162.3, -14.6]
          - [-159.9, -18.6]
          - [-158.7, 15.5]
          - [-158.4, 11.4]
          - [-155.4, -14.6]
          - [-155.4, -13.9]
          - [-152.3, -17.5]
          - [-148.3, -13.4]
          - [-148.1, 18.1]
          - [-145.4, -19.0]
          - [-144.7, -16.4]
          - [-141.7, -12.4]
          - [-139.0, 11.8]
          - [-137.9, 15.1]
          - [-133.4, -12.1]
          - [-133.1, -13.4]
          - [-131.9, -13.9]
          - [-131.3, 16.7]
          - [-129.6, -14.8]
          - [-122.7, -19.3]
          - [-122.3, 18.1]
          - [-120.5, 10.1]
          - [-119.4, -15.7]
          - [-118.9, -17.2]
          - [-118.8, -10.7]
          - [-117.5, 13.0]
          - [-116.7, -14.2]
          - [-114.5, -20.0]
          - [-113.4, -12.0]
          - [-112.2, 13.9]
          - [-109.5, 19.4]
          - [-109.1, 13.5]
          - [-108.8, 17.0]
          - [-108.7, -19.8]
          - [-107.9, 15.5]
          - [-101.3, -18.6]
          - [-99.2, 16.7]
          - [-97.2, -13.7]
          - [-96.9, 14.1]
          - [-95.6, 18.7]
          - [-95.0, 15.3]
          - [-92.9, -16.0]
          - [-90.9, -19.6]
          - [-86.9, -15.7]
          - [-86.0, 13.4]
          - [-84.8, 19.9]
          - [-83.4, 16.9]
          - [-83.1, -18.3]
          - [-82.9, 17.6]
          - [-81.9, -13.9]
          - [-79.3, -20.0]
          - [-77.5, 12.1]
          - [-77.4, 19.4]
          - [-75.9, -13.6]
          - [-70.1, -19.9]
          - [-69.7, 15.1]
          - [-69.4, -16.7]
          - [-68.9, -11.3]
          - [-68.3, 14.5]
          - [-67.6, 15.1]
          - [-65.5, -18.1]
          - [-60.4, 13.9]
          - [-57.4, -19.1]
          - [-55.8, 18.6]
          - [-55.7, 16.3]
          - [-52.8, 18.6]
          - [-49.0, -14.0]
          - [-45.1, 18.4]
          - [-44.4, 11.7]
          - [-44.3, 17.3]
          - [-43.6, 12.6]
          - [-38.8, -14.5]
          - [-38.8, -14.5]
          - [-38.8, -14.5]
          - [-36.9, -19.4]
          - [-31.7, 16.3]
          - [-25.9, -16.1]
          - [-25.8, -17.8]
          - [-25.4, -18.2]
          - [-23.1, -14.9]
          - [-22.4, -16.4]
          - [-22.4, 18.7]
          - [-21.0, 10.6]
          - [-20.0, 16.6]
          - [-19.4, -16.5]
          - [-19.0, -19.0]
          - [-18.3, 11.5]
          - [-16.6, 12.3]
          - [-14.7, -11.6]
          - [-14.0, -16.6]
          - [-12.9, -14.3]
          - [-10.1, 19.7]
          - [-8.8, 15.7]
          - [-8.4, -14.2]
          - [-5.5, 11.4]
          - [-0.3, 11.5]
          - [3.9, 19.3]
          - [4.6, 13.4]
          - [6.5, 16.9]
          - [11.5, 19.2]
          - [12.7, 15.6]
          - [15.5, 17.5]
          - [18.0, -17.8]
          - [18.5, 19.9]
          - [22.1, 12.6]
          - [23.4, -16.7]
          - [26.6, -11.1]
          - [27.0, 19.3]
          - [28.3, 19.6]
          - [28.8, 12.5]
          - [30.3, 16.7]
          - [33.4, 19.1]
          - [33.7, 19.2]
          - [36.5, 10.6]
          - [37.2, 16.5]
          - [41.2, 19.6]
          - [42.2, 19.9]
          - [46.7, -16.1]
          - [46.8, -11.3]
          - [47.1, 17.3]
          - [48.1, -11.9]
          - [54.7, 16.4]
          - [55.1, 16.6]
          - [58.7, 15.1]
          - [59.3, -18.9]
          - [61.7, 15.4]
          - [62.0, -19.1]
          - [62.1, 15.0]
          - [63.4, -12.7]
          - [65.5, 15.2]
          - [65.9, -12.6]
          - [68.3, 13.7]
          - [69.2, 17.1]
          - [69.3, 10.7]
          - [69.4, 10.4]
          - [70.1, 19.3]
          - [74.1, -17.9]
          - [75.7, 16.4]
          - [75.8, 14.1]
          - [77.5, 18.0]
          - [82.9, -11.2]
          - [84.9, -18.1]
          - [86.4, 14.7]
          - [86.9, 15.0]
          - [87.7, 17.0]
          - [88.6, 11.9]
          - [97.1, -12.9]
          - [97.5, -19.5]
          - [98.4, 19.1]
          - [99.1, -17.9]
          - [99.7, -19.2]
          - [100.3, 17.0]
          - [101.0, -19.4]
          - [101.6, -11.7]
          - [102.1, -18.7]
          - [102.6, 13.3]
          - [106.7, 12.7]
          - [108.3, -18.3]
          - [109.6, -11.2]
          - [111.3, 14.6]
          - [112.0, -11.1]
          - [113.1, 12.2]
          - [115.8, 18.6]
          - [116.2, -10.2]
          - [116.3, -13.5]
          - [116.6, -14.5]
          - [119.6, -17.2]
          - [119.8, 13.5]
          - [121.0, -17.7]
          - [121.2, 17.1]
          - [122.2, -14.6]
          - [122.3, -13.8]
          - [129.2, 14.0]
          - [129.3, -16.0]
          - [130.1, 17.3]
          - [130.3, 11.8]
          - [131.8, -10.9]
          - [133.7, -19.1]
          - [134.1, 12.7]
          - [135.4, 10.4]
          - [135.6, 11.7]
          - [136.4, 16.7]
          - [136.9, 18.3]
          - [137.0, 17.9]
          - [139.2, -17.7]
          - [141.7, 12.1]
          - [144.7, 17.3]
          - [145.8, 13.4]
          - [146.1, -15.1]
          - [146.4, -11.6]
          - [147.1, -20.0]
          - [148.6, 18.5]
          - [148.8, 13.1]
          - [149.1, -16.1]
          - [149.1, -12.3]
          - [151.1, -18.7]
          - [151.2, -12.1]
          - [152.4, 11.8]
          - [155.3, 14.2]
          - [156.1, 12.6]
          - [157.2, -13.3]
          - [158.1, 19.1]
          - [158.9, 15.3]
          - [161.2, -16.5]
          - [164.2, 19.0]
          - [164.3, -17.0]
          - [164.5, 18.2]
          - [165.7, 14.0]
          - [167.5, 11.3]
          - [168.4, -18.8]
          - [168.6, -13.4]
          - [168.7, -19.8]
          - [171.8, -18.5]
          - [171.8, -18.5]
          - [172.5, -15.2]
          - [173.1, -10.3]
          - [174.5, -15.4]
          - [174.7, 13.2]
          - [176.9, -19.7]
          - [178.8, -18.3]

reproduce:
  command: "python3 findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/measure_motions.py"
  files:
    - path: findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/measure_motions.py
      label: "Downloads the public WISE images and measures the motion of every object again"
    - path: findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/catalog.csv
      label: "The 17 objects: places, motions, brightness, types and distances with errors"
    - path: findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/spherex_spectra.csv
      label: "SPHEREx spectra in 102 channels, after the two corrections described in the text (J1622, J1643 and J1805 are spoiled by neighbours)"
    - path: findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/known_dwarfs_test.csv
      label: "Known and proposed T5 to Y dwarfs in the searched area, and which ones the search found"
    - path: findings/code/seventeen-cold-brown-dwarfs-near-the-milky-way/artificial_objects.csv
      label: "1,178 artificial objects added to the images of 60 fields, and which ones the search found"
  repo: null
  data_inputs: "unWISE time-resolved coadds, neo11 release (NERSC); SPHEREx spectral images (IRSA); VISTA images (ESO archive); VIRAC2; DECaPS2; Pan-STARRS images; 2MASS; Gaia DR3; CatWISE2020"

credit:
  observed_by: "NASA WISE and NEOWISE teams; NASA SPHEREx team; VISTA Hemisphere Survey and VVV teams (ESO); the DECam Plane Survey; Pan-STARRS; 2MASS; ESA Gaia (DPAC)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic), from the unWISE images (Lang 2014; Meisner et al.), the SPHEREx images and the VISTA images; comparison dwarfs from the UltracoolSheet (Best et al.)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "WISE and NEOWISE, SPHEREx, VISTA, DECaPS2, Pan-STARRS, 2MASS, Gaia"
  release: "unWISE neo11 time-resolved coadds; SPHEREx quick release; public images from the ESO archive"
  usage_rules: "All public data. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Based on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory under the VISTA Hemisphere Survey programme 179.A-2010. This work has benefitted from The UltracoolSheet."

known_check:
  date: "2026-12-25"
  sources:
    - "Merged list of 153,647 known and proposed cold dwarfs, including the UltracoolSheet, a December 2026 copy of the SIMBAD list, Backyard Worlds 2026, SMDET and SPIFF: none of the 17 within 60 arcsec"
    - "The T and Y dwarfs with SPHEREx spectra of arXiv 2611.37777 (Zenodo 24527431), and the text of arXiv 2604.01323, 2604.22012 and 2612.08216: none"
    - "VizieR, all catalogues within 4 arcsec of the places in 2010 and 2018: only general survey catalogues"
    - "CatWISE2020 and AllWISE have entries for most of them, some blended with a neighbour. CatWISE2020 lists sources for J0335+3655 (W1 - W2 = 2.92, motion +687, +144 mas a year) and J0519+1156 that look like cold dwarfs by themselves; we found no paper or list that names them"
    - "OpenAlex full text by name, Skydex, and the public notes of Star Hunter: none of the 17"
    - "Left out because already public: J0447+1836, which our search also found and whose SPHEREx spectrum looks like type T6 (Naman Ajmera, Zenodo 25184737, 14 December 2026)"
    - "SIMBAD (Harvard mirror), 40 arcsec around each place: no brown dwarf, only three unrelated stars"
    - "J1805-3145 is source 13796368008597 of VIRAC2, but is not among the 61 cold objects picked from VIRAC2 in arXiv 2501.06295"
    - "Not checked: unpublished lists of the Backyard Worlds and SMDET teams"
  result: "Not found in these sources on this date. Someone may still know some of them from a list that is not public."

reported_to: "not yet"
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine like stars. The coldest ones glow only in infrared light and are hard to notice, even when they are our neighbours. By looking for things that move in 14 years of infrared images, we found seventeen candidates about 50 to 120 light years away. One of them may belong to the coldest class, the Y dwarfs, of which only about 50 are known.

## Introduction
Most searches for cold brown dwarfs start from a catalogue. A dwarf that is faint, or blended with a star, gets a wrong colour there or no entry at all. We search the WISE images themselves. The first part covered 10 degrees on each side of the plane of the Milky Way and gave [eleven candidates](/findings/cold-brown-dwarfs-milky-way-plane-wise-images). This part goes on to 20 degrees, which gave nine of the objects here. The other eight come from the first area: we had lost them there.

## Methods
For every place we took the WISE 4.6 micron images from up to 25 half-yearly visits, removed what stays fixed, and looked for a point source that moves in a straight line. The search did not use colour. Each candidate was measured at 3.4 microns, compared with sharper images from VISTA, the Dark Energy Camera or Pan-STARRS, and measured in SPHEREx images.

A test on known dwarfs showed that one of our filters was too strict for slow objects. We therefore fitted all 3,132 rejected signals above a chi-square gain of 60 again. That brought back 14 known dwarfs and eight of the 17 new ones.

As a control we put the dates of the WISE images in random order, 40 to 60 times for each object, and ran the same fit each time. A false moving source should then come out about as strong as the real one. Types come from the colours, the J brightness and the spectrum, and distances from known dwarfs of the same type.

## Results
| Object | Type (range) | Distance, pc (range) | W2 | W1 - W2 | J | Motion east, north (mas/yr) | Gain | Best shuffled gain |
|---|---|---|---|---|---|---|---|---|
| J0851-6439 | Y0 (T9.5 to Y1) | 15 (11 to 20) | 15.80 | > 3.1 | > 20.4 | -308 ± 48, +198 ± 35 | 282 | 123 |
| J1643-3649 | T8.5 (T8 to T9) | 21 (17 to 25) | 15.36 | 2.53 | 19.48 | -352 ± 37, +228 ± 34 | 125 | 81 |
| J1832-3434 | T6.5 (T6 to T7) | 22 (19 to 26) | 14.74 | 2.55 | 17.10 | +106 ± 14, -226 ± 14 | 150 | 61 |
| J0335+3655 | T9 (T8.5 to Y0) | 22 (17 to 28) | 15.87 | 3.09 | not measured | +614 ± 58, +139 ± 41 | 203 | 61 |
| J1808-3529 | T6.5 (T6 to T7) | 23 (20 to 27) | 14.89 | 2.62 | 17.07 | -36 ± 9, -209 ± 10 | 183 | 79 |
| J1805-3145 | T5.5 (T5 to T6) | 23 (20 to 27) | 14.65 | 1.83 | 16.49 | -180 ± 3, -349 ± 4 | 184 | 70 |
| J0519+1156 | T9.5 (T8.5 to Y0.5) | 25 (17 to 32) | 16.26 | > 2.7 | not measured | +867 ± 72, -190 ± 63 | 130 | 47 |
| J1154-7444 | T8.5 (T8 to T9.5) | 27 (20 to 34) | 16.03 | > 2.4 | not measured | -319 ± 87, -36 ± 31 | 111 | 45 |
| J2221+3417 | T5 (T4.5 to T5.5) | 29 (25 to 33) | 15.02 | 1.60 | 16.71 | +120 ± 29, -251 ± 38 | 298 | 117 |
| J1622-6353 | T7.5 (T7 to T8) | 29 (24 to 34) | 15.61 | > 2.3 | 18.29 | -264 ± 30, -211 ± 29 | 122 | 51 |
| J1307-4458 | T7.5 (T7 to T8) | 30 (26 to 35) | 15.82 | 2.59 | 19.05 | -377 ± 37, -91 ± 27 | 130 | 85 |
| J0746-3139 | T7 (T6.5 to T7.5) | 30 (26 to 35) | 15.53 | 2.38 | 17.98 | -304 ± 39, +362 ± 41 | 322 | 112 |
| J1225-5534 | T6 (T5.5 to T7) | 30 (26 to 34) | 15.33 | 1.86 | 17.90 | -80 ± 34, -323 ± 55 | 160 | 92 |
| J0631-2242 | T7.5 (T7 to T8) | 34 (29 to 41) | 16.10 | > 3.2 | 18.52 | +196 ± 45, -473 ± 45 | 129 | 42 |
| J1137-8006 | T6 (T5.5 to T6.5) | 35 (30 to 40) | 15.61 | 1.90 | 17.95 | -252 ± 37, +41 ± 33 | 193 | 81 |
| J0820-4505 | T6.5 (T6 to T7) | 35 (30 to 40) | 15.77 | 2.18 | not measured | -282 ± 62, +220 ± 52 | 171 | 53 |
| J1532-4900 | T6 (T5.5 to T6.5) | 36 (31 to 42) | 15.67 | 2.26 | 17.43 | -187 ± 29, -394 ± 32 | 179 | 58 |

"Gain" is how much the moving source improves the fit, in chi-square. J is a Vega magnitude, and "> " marks a 2 sigma limit.

**Sharper images.** VISTA shows eleven of the objects in J within about 1 arcsec of the predicted places. J1832-3434, J1808-3529 and J1532-4900 also move in the VISTA images alone. J0820-4505 is in the DECaPS2 images. J2221+3417 is in Pan-STARRS, and a 2MASS source from 1998 lies 1.1 arcsec from its predicted place. J1805-3145 has the same motion in the VIRAC2 catalogue.

**J0851-6439** is probably the coldest. VISTA saw nothing at its place in 2016, so J - W2 is above 4.6, as in Y dwarfs. A star of magnitude 8.6 lies 30 arcsec away. We ran the same fit at 11 other places at that distance from the star: one gave 91, for a source that hardly moves, and the rest reached 41 at most, against 282 for the object.

**Tests of the search, 10 to 20 degrees from the plane.** It found 55 of the 67 known and proposed dwarfs that are bright and fast enough, and 57 after the recheck. Of 1,178 artificial objects in 60 fields, it found 94% at W2 = 13.5 to 14, 88% at 14.5 to 15, 69% at 15 to 15.5, 40% at 15.5 to 16 and 12% beyond. This test used the strict filter.

## Discussion
These are candidates, and each case has its own weak points:

- J0851-6439: the glow of the bright star adds about 37 microjansky to the SPHEREx spectrum. We subtracted it as a constant, so the type rests on the colours.
- J1154-7444 has the weakest motion. A faint fixed source on its track hides its colour at 3.4 microns.
- J1307-4458: a red neighbour adds about 55 microjansky to the spectrum, which we also subtracted.
- J1622-6353, J1643-3649 and J1805-3145 lie in crowded places where SPHEREx cannot separate them. They rest on motion and near-infrared colours.
- J2221+3417: two faint stars 3 to 5 arcsec away blend with it in WISE and SPHEREx.
- J0519+1156 and J0335+3655 have no J image that we could reach, because the UKIRT archive was out of service.

A J image that reaches magnitude 21 would test the coldest ones, and an infrared spectrum would settle the types. J1805-3145, J1808-3529 and J1832-3434, at J = 16.5 to 17.1, are within reach of a 4 metre telescope. If one of them did not show methane, or did not share the motion given here, our picture of it would be wrong.
