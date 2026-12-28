---
id: wiseu-j081601-194048-cold-brown-dwarf-candidate
name: "WISEU J081601.54-194048.8"
short_description: "Candidate Y dwarf, the coldest kind of brown dwarf, hidden in 14 years of WISE images"
claim: "Candidate very cold brown dwarf, probably of type Y. WISE images from 2010 to 2024 show a faint point source at 4.6 microns (W2 = 16.0) that moves 0.83 arcsec a year in a straight line, with nothing at 3.4 microns (W1 - W2 > 3.7). VISTA images from 2013 show nothing at 1.25 microns (J > 20.3), so it is at least 4.3 magnitudes brighter at 4.6 microns. SPHEREx finds it at the predicted place in 2025 and 2026, with light at 3.8 to 5 microns only. If it is as bright as known Y dwarfs, it is about 14 pc away (10 to 18). It has no parallax and no detailed spectrum yet."
claim_type: new discovery
status: candidate
kind: cold-brown-dwarf-candidate
uat:
  - Brown dwarfs
  - Y dwarfs
  - Proper motions
  - Solar neighborhood
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"

viewer: data-plot

coords:
  ra_deg: 124.006446
  dec_deg: -19.680243
  epoch_mjd: 58119.0

identifiers:
  - "WISEU J081601.54-194048.8 (new name, place in 2018)"
  - "CWISE J081601.54-194046.0 (listed as an ordinary source, place in 2015)"

images:
  cutouts:
    - src: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/2010.webp"
      label: "2010, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/2014.webp"
      label: "2014 to 2015, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/2017.webp"
      label: "2016 to 2018, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/2020.webp"
      label: "2018 to 2020, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/2023.webp"
      label: "2021 to 2024, WISE 4.6 microns, fixed stars removed"
  crosshair: false
  fov_arcsec: 50
  survey: auto
  blink_surveys: []
  scale_label: "50 arcsec wide; north up, east left; the ring follows the steady motion"
  figure: "findings/assets/wiseu-j081601-194048-cold-brown-dwarf-candidate/figure.webp"
  figure_caption: "Top: WISE at four dates. Middle: all images added up along the motion. Bottom: SPHEREx spectrum"

summary_rows:
  - label: motion
    value: "+0.12 ± 0.04 east, -0.82 ± 0.05 north, arcsec a year"
    dim: "WISE, 2010 to 2024; 0.83 arcsec a year in total"
  - label: brightness
    value: "W2 = 16.04 ± 0.08, W1 - W2 > 3.7"
    dim: "WISE, Vega system; the 3.4 micron light is a 2 sigma limit"
  - label: spectrum
    value: "72 ± 15 microjansky at 4.2 to 4.7 microns, 77 ± 32 at 4.7 to 5.0"
    dim: "SPHEREx; 33 ± 18 at 3.83 to 4.2 microns and no significant light at shorter wavelengths"
  - label: near infrared
    value: "J > 20.3, Ks > 18.6, so J - W2 > 4.3"
    dim: "VISTA images from 2013, at the place predicted for that date"
  - label: type
    value: "about Y0.5, between T9.5 and Y1.5"
    dim: "from J - W2 and W1 - W2 compared with known dwarfs; the SPHEREx spectrum is too noisy to choose the type"
  - label: distance
    value: "about 14 pc (10 to 18)"
    dim: "inferred from the brightness of known Y0 to Y1 dwarfs; no parallax"

viewer_data:
  export_pill: "Straight-line motion from 2010 to 2026"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Offset from the place in 2018 (arcsec; plus is east or north)"
    legend_pos: top-right
    series:
      - label: "Steady motion, east or west"
        style: line
        color: "#94a3b8"
        points:
          - [2010.40, -0.92]
          - [2026.40, 1.02]
      - label: "Steady motion, north or south"
        style: line
        color: "#94a3b8"
        points:
          - [2010.40, 6.24]
          - [2026.40, -6.90]
      - label: "WISE, east or west"
        style: points
        color: "#1d4ed8"
        points:
          - [2010.59, -1.51, 0.67]
          - [2015.14, -0.47, 0.56]
          - [2017.36, 0.34, 0.41]
          - [2019.52, -0.04, 0.61]
          - [2022.63, 0.55, 0.32]
      - label: "WISE, north or south"
        style: points
        color: "#0f766e"
        points:
          - [2010.59, 6.37, 0.67]
          - [2015.14, 2.12, 0.56]
          - [2017.36, 0.72, 0.41]
          - [2019.52, -1.91, 0.60]
          - [2022.63, -3.72, 0.32]
      - label: "SPHEREx, not used in the fit"
        style: points
        color: "#dc2626"
        points:
          - [2026.00, 0.77, 0.92]
          - [2026.00, -7.37, 0.89]

reproduce:
  command: "python3 findings/code/wiseu-j081601-194048-cold-brown-dwarf-candidate/measure_motion.py"
  files:
    - path: findings/code/wiseu-j081601-194048-cold-brown-dwarf-candidate/measure_motion.py
      label: "Downloads the public WISE images and measures the motion, the brightness and the 3.4 micron limit again"
    - path: findings/code/wiseu-j081601-194048-cold-brown-dwarf-candidate/positions.csv
      label: "Place and brightness in five periods from WISE, and the place from SPHEREx"
    - path: findings/code/wiseu-j081601-194048-cold-brown-dwarf-candidate/spherex_spectrum.csv
      label: "SPHEREx spectrum in 102 channels"
    - path: findings/code/wiseu-j081601-194048-cold-brown-dwarf-candidate/comparison_dwarfs.csv
      label: "The same SPHEREx measurements for 32 known T8 to Y4 dwarfs"
  repo: null
  data_inputs: "unWISE time-resolved coadds, neo11 release, tile 1232m197 (NERSC); SPHEREx spectral images, 2025 and 2026 (IRSA); VISTA images from 2013 and DECaPS2 images from the Dark Energy Camera; Gaia DR3; CatWISE2020; UltracoolSheet"

credit:
  observed_by: "NASA WISE and NEOWISE teams; NASA SPHEREx team; the ESO VISTA telescope; the DECam Plane Survey (DECaPS2); ESA Gaia (DPAC)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic), from the unWISE images (Lang 2014; Meisner et al.), the SPHEREx images and the VISTA images; comparison dwarfs from the UltracoolSheet (Best et al.)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "WISE and NEOWISE, SPHEREx, VISTA, DECaPS2, Gaia"
  release: "unWISE neo11 time-resolved coadds; SPHEREx quick release; public VISTA images from the ESO archive; DECaPS2; Gaia DR3; CatWISE2020"
  usage_rules: "All public data. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Based on data obtained from the ESO Science Archive Facility. This work has benefitted from The UltracoolSheet."

known_check:
  date: "2026-12-25"
  sources:
    - "Merged list of 153,647 known and proposed cold dwarfs, including the UltracoolSheet, a December 2026 copy of the SIMBAD list, Backyard Worlds 2026, SMDET and SPIFF: nothing at this place"
    - "CatWISE2020: listed as an ordinary source with W1 = 18.2, W2 = 16.7 and a motion of +0.26 ± 0.12 and -0.89 ± 0.16 arcsec a year. We found no paper that picked it out"
    - "VizieR, all catalogues at the places of 2010 and 2018: no list of brown dwarfs or moving objects contains it"
    - "Text of arXiv 2604.01323, 2604.22012, 2611.37777 and 2612.08216: not mentioned"
    - "OpenAlex full text, Skydex and the public notes of Star Hunter by name and position: no match"
    - "SIMBAD (Harvard mirror): only the K = 10.4 star UCAC4 352-046454, 29 arcsec away. Not checked: unpublished lists of the Backyard Worlds and SMDET teams"
  result: "Not found in these sources on this date. Someone may still know it from a list that is not public."

reported_to: "not yet"
---

## Plain-language summary
Y dwarfs are the coldest brown dwarfs, some no warmer than a living room. Only about 50 are known, although all of them are close to us. We found a new candidate in 14 years of images from NASA's WISE telescope: a faint infrared dot that moves steadily past the stars behind it.

## Introduction
Such cold objects shine mostly near 4.6 microns. A faint one is easily lost in catalogues, because it is seen only in that one colour and does not stay in place. We therefore search the images themselves for things that move, within 20 degrees of the plane of the Milky Way. This object lies 8.6 degrees from the plane.

## Methods
We described the half-yearly WISE images as a fixed sky plus one point source that moves in a straight line at constant brightness, with no colour assumed. We then measured SPHEREx images from 2025 and 2026 at the predicted place, and VISTA images from 2013 at the place predicted for that date. We measured 32 known T8 to Y4 dwarfs in SPHEREx in the same way.

As a control we put the dates of the WISE images in random order 200 times and ran the same fit each time. A false moving source would come out about as strong in the shuffled sets as in the real one. A star of magnitude K = 10.4 lies 29 arcsec away, so we also ran the fit at 10 other places at the same distance from that star.

## Results
**Measured.** The moving source improves the fit to the WISE images by 242 in chi-square. The 200 shuffled sets reach 82 at most, with a typical value of 26, and the 10 places around the star reach 34 at most. Its places in five periods follow a straight line, and its brightness did not change. Nothing moves along with it at 3.4 microns.

The CatWISE2020 catalogue, made by others from the images up to 2018, gives the same motion within the errors.

SPHEREx detects light at 4.2 to 4.7 microns at 4.8 sigma, 0.9 ± 0.9 arcsec from the predicted place. VISTA shows nothing down to J = 20.3, and a Dark Energy Camera image shows nothing at 1 micron down to 21.8 (AB).

**Inferred.** Known T9 dwarfs are mostly less red than the limit J - W2 > 4.3, so the object is most likely a Y dwarf. Known Y0 to Y1 dwarfs would have this brightness at 10 to 18 pc. At 14 pc the object would move sideways at about 57 km/s.

## Discussion
The motion, the missing 3.4 micron light and the light beyond 3.8 microns come from two telescopes and agree. An ordinary star, a galaxy or an asteroid cannot give all three.

The case has weak points. The object is faint, so single WISE visits barely show it. CatWISE2020 lists some light at 3.4 microns; we find none that moves, so we assign that light to faint stars behind the object. The SPHEREx spectrum fits known dwarfs from T8 to Y4 about equally well, so the type rests on the near-infrared limit. There is no distance measurement.

In early 2027 it should be at right ascension 124.0068 and declination -19.6823 degrees. The type and the distance need an image at 1.25 microns that reaches about J = 22, or observations with the Webb telescope. A source brighter than J = 20 at that place would show that our picture is wrong.
