---
id: vhs-j1045-t-dwarf-spherex
name: "VHS J104555.56-110915.1, a cold brown dwarf candidate in Sextans"
short_description: "A methane-rich brown dwarf candidate, roughly 50 to 160 light-years away, listed first by Edward Roske"
claim: "VHS J104555.56-110915.1 is a T dwarf candidate. 286 SPHEREx measurements match average spectra of known T5 to T8 dwarfs better than a smooth curve, a black body or any of our M and L standards, and the methane index at 3.3 microns is 0.09 +/- 0.04. Its brightness suggests a distance of roughly 15 to 50 pc. Edward Roske listed it first, on 2026-12-25, also from SPHEREx; we found it independently a week later. It has no spectrum from a large telescope, no parallax and no significant motion."
claim_type: recovery
status: candidate
kind: brown-dwarf
uat:
  - T dwarfs
  - Brown dwarfs
moving: false
discoverer: "Nathan Miller (@studio-n8), with an AI agent (Claude)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: legacy
coords:
  ra_deg: 161.48152
  dec_deg: -11.15420
  epoch_mjd: null
identifiers:
  - "VHS J104555.56-110915.1"
summary_rows:
  - label: "type"
    value: "T5 to T8"
    dim: "from SPHEREx photometry; T8 and T7 fit best; near-infrared colours suggest T4 to T6"
  - label: "methane index"
    value: "0.09 +/- 0.04"
    dim: "flux at 3.15-3.50 microns divided by flux at 3.83-4.20 microns"
  - label: "brightness"
    value: "J = 18.08 +/- 0.05, W2 = 15.81 +/- 0.06"
    dim: "VHS and CatWISE2020, Vega magnitudes; W1-W2 = 1.49 +/- 0.09; the WISE values may include other light"
  - label: "distance"
    value: "roughly 15 to 50 pc"
    dim: "from J and W2 for types T5 (farthest) to T8 (nearest); no parallax of its own"
  - label: "motion"
    value: "none significant"
    dim: "0.12 arcsec between VISTA in 2011 and DECam in 2019, not tied to neighbouring stars"
reproduce:
  command: "python3 findings/code/vhs-j1045-t-dwarf-spherex/fit.py"
  files:
    - path: findings/code/vhs-j1045-t-dwarf-spherex/spectrum.csv
      label: The numbers in the chart
    - path: findings/code/vhs-j1045-t-dwarf-spherex/measurements.csv
      label: "The 286 SPHEREx measurements"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/photometry.csv
      label: "Position and brightness in other surveys"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/check.py
      label: "Recomputes the methane index and the plotted points"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/fit.py
      label: "Recomputes every chi-squared value quoted (needs numpy)"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/measurements-second-source.csv
      label: "The same measurements with a free second source 4 or 3 arcsec south"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/centroid.py
      label: "Recomputes where the SPHEREx light sits (needs numpy)"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/offsets.csv
      label: "Brightness fitted at 49 trial places, used by centroid.py"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/wise_position.py
      label: "Recomputes where the WISE light sits (needs numpy and scipy)"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/unwise.csv
      label: "The unWISE pixels that wise_position.py uses"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/distances.csv
      label: "Absolute magnitudes of known dwarfs and the distances they give"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/templates.csv
      label: "The comparison spectra used in the fit"
    - path: findings/code/vhs-j1045-t-dwarf-spherex/controls.csv
      label: "56 known objects put through the same test, and 6 unidentified red dots that are not counted"
  data_inputs: "SPHEREx DR1 and QR3 images (IRSA public bucket); CatWISE2020; AllWISE; VISTA Hemisphere Survey; Legacy Surveys DR10; unWISE stack; UltracoolSheet 2.1.0; average T5 to Y1 spectra from Cepeda-Arroita & Rebolo 2026 (Zenodo 24527431, CC BY 4.0)"
credit:
  observed_by: "SPHEREx (NASA/JPL-Caltech); WISE/NEOWISE (NASA/JPL-Caltech); VISTA (ESO); DECam (NOIRLab)"
  measured_by: "AI agent (Claude)"
  found_by: "Edward Roske, listed 2026-12-25; found independently by Nathan Miller, with an AI agent (Claude)"
data:
  survey: "SPHEREx DR1 and QR3; CatWISE2020; VHS; Legacy Surveys DR10"
  release: "SPHEREx DR1/QR3; CatWISE2020"
  usage_rules: "Public archive data. Credit NASA/JPL-Caltech/SPHEREx and NASA/IPAC IRSA."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD (South African mirror)"
    - "UltracoolSheet 2.1.0"
    - "SIMPLE archive (May 2026 copy)"
    - "Cepeda-Arroita & Rebolo 2026, catalogue and known list"
    - "Gagne et al. 2026 (16,917 objects)"
    - "Backyard Worlds, Schneider et al. 2026"
    - "About 200 brown dwarf and high-motion tables in VizieR"
    - "Skydex, by position, including attached catalogues"
    - "web search by name"
    - "Roske, catalogue of candidate bodies from open data (Zenodo 25647053), read on 2027-01-01 after this page went live"
  result: "Listed earlier by Edward Roske as WISEA J104555.57-110917.3 (Zenodo 25647053, 2026-12-25). Our first check missed that list. No match in the others, nor in the public files of Honaker et al. 2026. Not checked: two closed lists, by M. C. Costa (Zenodo 25670802) and Inamdar (Zenodo 25864264)."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/vhs-j1045-t-dwarf-spherex/spectrum.csv", "x": "wavelength_um", "y": ["flux_uJy"], "line": ["T7_average_uJy"], "err": "error_uJy"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness (microjanskys)"
    series:
      - label: "This object, SPHEREx"
        style: points
        points:
          [[0.796, 2.1, 8.1], [0.901, -0.7, 8.3], [1.003, 48.5, 9.3], [1.103, 27.5, 12.6], [1.195, 58.5, 16.4], [1.304, 48.9, 16.5], [1.403, 9.3, 9.6], [1.486, 38.1, 9.1],
           [1.633, 42.7, 15], [1.692, 57.8, 12.4], [1.789, 0.2, 13.6], [1.902, 0, 12.5], [1.99, 8.1, 11], [2.092, 36.7, 7.2], [2.197, 42.9, 8.8], [2.294, 9.6, 11.7],
           [2.397, 12.5, 11.1], [2.546, 17.9, 9.2], [2.739, 3.1, 8.4], [2.944, 38.3, 11.6], [3.132, 20.3, 8.3], [3.337, 8.2, 7.5], [3.543, 25.5, 8.2], [3.723, 62.5, 14.4],
           [3.857, 131.3, 24.7], [4.002, 136, 28.6], [4.155, 151.2, 24.2], [4.275, 143, 21.2], [4.441, 124.7, 32], [4.569, 52.8, 35.8], [4.72, 77.7, 30.6], [4.841, 100.9, 29.3]]
      - label: "Average of known T7 dwarfs"
        style: line
        points:
          [[0.796, 6.1], [0.901, 10.7], [1.003, 37.9], [1.103, 42.7], [1.195, 60.9], [1.304, 84.3], [1.403, 12.3], [1.486, 33.7],
           [1.633, 50.7], [1.692, 28.3], [1.789, 18.2], [1.902, 16], [1.99, 28.7], [2.092, 43.9], [2.197, 22.8], [2.294, 10.4],
           [2.546, 12.5], [2.739, 13.3], [2.944, 29.9], [3.132, 20.5], [3.337, 12.9], [3.543, 23], [3.723, 62.7], [3.857, 100.7],
           [4.002, 146.5], [4.155, 156.8], [4.275, 105.4], [4.441, 98.9], [4.569, 67.9], [4.72, 79.1], [4.841, 81.5]]
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine like stars, and the cold ones have methane in their air, as Jupiter does. This faint dot in the constellation Sextans shows that methane pattern in images from NASA's SPHEREx telescope. Edward Roske put it on a public list first, on December 25, 2026. We found it on our own a week later and missed that list.

## Introduction
Most nearby brown dwarfs were found because they move across the sky, and this one shows no clear motion. A recent SPHEREx search by Cepeda-Arroita & Rebolo did not need motion but kept objects with W1-W2 of at least 1.5, and its authors say the ones still missing are faint (W2 of 15 to 16.5). This one is faint, and its W1-W2 of 1.49 +/- 0.09 sits on the edge of that cut.

## Methods
We looked in AllWISE for cold-coloured dots and matched them to Legacy Surveys images over about 1,300 square degrees. We measured this one in SPHEREx images by fitting the telescope's point-spread function. Of 342 exposures, 5 had no usable image, and 51 were dropped because bad pixels or the detector edge hid the centre or more than a fifth of the light. Each error includes 3 microjanskys and 6% of that measured flux, added for calibration, and no single point adds more than 16 to chi-squared. Leaving the two added errors out gives the same order of types.

## Results
The light peaks near 1.3, 1.6, 2.1 and 4.1 microns and almost vanishes between them, where methane and water absorb. The averages for T8, T7 and T5 dwarfs fit about equally well (chi-squared 239, 240 and 243 for 286 points). A smooth curve gives 316, a black body 335, and the best L dwarf 354. We put 56 known objects through the same test: 21 of 22 T dwarfs (T2.5 to T8) beat every other shape by at least 20 in chi-squared and the last, a T8, by 18, while none of 12 L dwarfs and 22 galaxies did by more than 14. Here the margin is 77. With 34 such objects, a false-alarm rate up to about 8% cannot be ruled out, if they are typical of what this search meets. We did not count 6 red objects of unknown type. One of them scores 161, above this dot, and may be a brown dwarf itself.

At 1 to 2 microns the SPHEREx light sits on the dot, within 0.1 +/- 0.5 arcseconds, and at 3.8 to 4.5 microns it is 0.5 +/- 0.6 away. Between 3.0 and 3.75 microns it sits about 4 arcseconds south (3.6 +/- 0.7 in a re-check with separate code, 4.1 +/- 2.1 with ours).

## Discussion
This is a candidate. SPHEREx gives many separate brightness readings, not a classical spectrum. A second, redder source probably sits 3 to 5 arcseconds south and adds light at the longer wavelengths. In stacked unWISE images the W2 light peaks 1.4 +/- 0.3 arcseconds south and 0.5 +/- 0.3 east of the dot, and the W1 light about 2.6 south, so the WISE magnitudes include some of that light. Roske also notes a second object 4.4 arcseconds south. As a test, we allowed a second source 4 arcseconds south in every SPHEREx exposure. T dwarfs still fit best, but the margin over a smooth curve falls from 77 to 29. At 3 arcseconds, too close for SPHEREx to separate well, it falls to 11. That is below our pass mark of 20 and no better than the highest-scoring L dwarfs and galaxies, so a hidden neighbour that close would leave the type unproven. In the re-check, giving the neighbour a smooth spectrum instead left the T dwarf fit ahead by about 57. A near-infrared spectrum would settle the type.

## Corrections
- 2027-01-01: Edward Roske listed this object first (Zenodo 25647053, 2026-12-25), so the page no longer calls it a new discovery. Added the second source to the south, which the first version called unexplained, and changed the farthest distance from 170 to 160 light-years.
