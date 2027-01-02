---
id: t-dwarf-candidates-panstarrs-wise-spherex
name: "36 T dwarf candidates from SPHEREx, 10 of them listed earlier by others"
batch_count: 36
short_description: "36 possible cold brown dwarfs with methane in their light, most 85 to 285 light-years away, 10 listed earlier by others"
claim: "36 T dwarf candidates (SPHEREx types T2 to T6) at roughly 26 to 87 pc, with one that may be farther, found as red Pan-STARRS or VISTA and AllWISE sources. Ten were listed earlier: four by Backyard Worlds and six by Edward Roske. In each of the 36, known T dwarfs fit the SPHEREx photometry better than any M or L standard up to L8, smooth curve or black body, by 70 to 1210 in chi-squared. In a re-check, none of 72 quasars and galaxies passed the same test, but 9 of 21 L9 to L9.5 dwarfs did, so some of the T2s may be L9 to T1. None has a parallax. J0828-0748 has a published T4 spectrum; we found none for the others."
claim_type: candidate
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
  ra_deg: 127.10683
  dec_deg: -7.80797
  epoch_mjd: null
identifiers:
  - "WISEA J082825.65-074828.8"
  - "WISEA J193954.81+514517.2"
  - "WISEA J111314.70+442519.7"
  - "WISEA J070958.80+582945.9"
  - "WISEA J070603.12+660537.2"
  - "WISEA J225140.30+344211.2"
  - "WISEA J064627.16+291359.6"
  - "WISEA J121923.84-192128.6"
  - "WISEA J033035.90+142020.7"
  - "WISEA J033425.69+215857.2"
  - "WISEA J173123.79+263415.2"
  - "WISEA J203704.81+091608.6"
  - "WISEA J171924.80+444626.7"
  - "WISEA J201904.38-483745.5"
  - "WISEA J153053.92+040608.3"
  - "WISEA J195813.38+581351.1"
  - "WISEA J050252.34+195916.5"
  - "WISEA J204807.81+000103.8"
  - "WISEA J071606.25+722949.5"
  - "WISEA J061947.76+440443.2"
  - "WISEA J051851.64+012321.2"
  - "WISEA J134311.32-040058.6"
  - "WISEA J080017.59+011510.5"
  - "WISEA J154638.19+650621.2"
  - "WISEA J013818.48+192523.6"
  - "WISEA J154011.87-042837.4"
  - "WISEA J025730.09+743834.2"
  - "WISEA J140639.23+265430.4"
  - "WISEA J192225.11+392826.7"
  - "WISEA J071513.85+132043.8"
  - "WISEA J220519.12+222306.8"
  - "WISEA J142216.53+324607.6"
  - "WISEA J161418.74+205555.1"
  - "WISEA J171159.51+274806.2"
  - "WISEA J030926.22+152853.0"
  - "WISEA J125942.11+094636.0"
summary_rows:
  - label: "listed earlier"
    value: "10 of the 36"
    dim: "Backyard Worlds: J0828-0748, J1113+4425, J0709+5829, J0334+2158. Edward Roske: J0646+2913, J2037+0916, J2251+3442, J0330+1420, J0138+1925, J1219-1921"
  - label: "brightest object"
    value: "WISEA J082825.65-074828.8, T4"
    dim: "found by Backyard Worlds; T4 from a NASA IRTF spectrum of 2022 January 18 (Honaker et al. 2026); roughly 26 pc; margin 1210 here"
  - label: "types"
    value: "T2 to T6"
    dim: "good to about 2 subtypes, judged from 22 known T dwarfs measured the same way"
  - label: "distances"
    value: "roughly 26 to 87 pc"
    dim: "from W2 brightness and type only; about 25% uncertain from the spread among known dwarfs, and one subtype can add up to about 40%; J2205+2223 may be as far as 132 pc"
  - label: "control test"
    value: "21 of 22 known T dwarfs pass; 0 of 34 others"
    dim: "the others are 12 L dwarfs and 22 galaxies, but only two of the L dwarfs are L9; six sources of unknown type are not counted, and one of them passed"
  - label: "re-check"
    value: "0 of 72 quasars and galaxies pass; 9 of 21 L9 to L9.5 dwarfs do"
    dim: "nearly all nine fit as T0; the test cannot tell a T2 from an L9 to T1; how many of the 36 are wrong is not known"
reproduce:
  command: "python3 findings/code/t-dwarf-candidates-panstarrs-wise-spherex/fit.py"
  files:
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/catalog.csv
      label: "The 36 candidates: position, type, distance, brightness, motion, every test result and who listed it earlier"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/left_out.csv
      label: "Five that passed the fit and were left out, and why"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/measurements.csv
      label: "The SPHEREx measurements of all 36"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/measurements_neighbours.csv
      label: "The same for the 11 with a close neighbour, with its light taken away or left free"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/fit.py
      label: "Recomputes every fit and the control results (needs numpy)"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/fits.csv
      label: "What fit.py writes"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/controls.csv
      label: "56 known objects put through the same test, and 6 unidentified red dots that are not counted"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/templates.csv
      label: "The comparison spectra used in the fit"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/motion_test.csv
      label: "The fit repeated where the motion puts each of 10 objects in 2025, and on the opposite side"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/absolute_magnitudes.csv
      label: "W2 absolute magnitudes of known dwarfs, used for the distances"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/spectrum.py
      label: "Makes the numbers in the chart (needs numpy)"
    - path: findings/code/t-dwarf-candidates-panstarrs-wise-spherex/spectrum.csv
      label: "The numbers in the chart"
  data_inputs: "SPHEREx DR1 and QR3 images (IRSA public bucket); AllWISE; Pan-STARRS1 DR2; VISTA Hemisphere Survey; Legacy Surveys DR10; Gaia DR3; UltracoolSheet 2.1.0; average T5 to Y1 spectra from Cepeda-Arroita & Rebolo 2026 (Zenodo 24527431, CC BY 4.0)"
credit:
  observed_by: "SPHEREx (NASA/JPL-Caltech); WISE (NASA/JPL-Caltech); Pan-STARRS1; VISTA (ESO); Legacy Surveys"
  measured_by: "AI agent (Claude)"
  found_by: "Nathan Miller, with an AI agent (Claude); 10 found earlier by Backyard Worlds (4) and Edward Roske (6), marked in the catalog"
data:
  survey: "SPHEREx DR1 and QR3; AllWISE; Pan-STARRS1 DR2; VHS; Legacy Surveys DR10"
  release: "SPHEREx DR1/QR3; AllWISE; Pan-STARRS1 DR2"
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
    - "Observing logs by position: Keck; Gemini, Hubble, Subaru and CFHT (Canadian archive); ESO (objects south of +32 only)"
    - "Honaker et al. 2026 (arXiv 2612.08216), public files at github.com/easton-honaker/HONA26_BYW, read on 2027-01-01 after this page went live"
    - "Roske, catalogue of candidate bodies from open data (Zenodo 25647053), read on 2027-01-01 after this page went live"
  result: "Ten were listed earlier, and our first check missed both lists. Backyard Worlds has J0828-0748 (T4, with a spectrum), J1113+4425, J0709+5829 and J0334+2158. Roske has J0646+2913, J2037+0916, J2251+3442, J0330+1420, J0138+1925 and J1219-1921 (2026-12-25). No earlier report found for the other 26. Not checked: two closed lists, by M. C. Costa (Zenodo 25670802) and Inamdar (Zenodo 25864264), the full Dark Energy Survey list of dal Ponte et al. 2023, and the logs of IRTF, Magellan, Palomar and LBT."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/t-dwarf-candidates-panstarrs-wise-spherex/spectrum.csv", "x": "wavelength_um", "y": ["flux_uJy"], "line": ["T4_standard_uJy"], "err": "error_uJy"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness (microjanskys)"
    series:
      - label: "J0828-0748, SPHEREx"
        style: points
        points:
          [[0.801, 0.6, 7.4], [0.898, 21.8, 10.2], [1.131, 182.9, 17], [1.195, 321, 37.9], [1.309, 454.3, 78.3], [1.394, 40.3, 11.3], [1.488, 169.4, 48.4], [1.612, 395.2, 23.7],
           [1.705, 263.2, 18.6], [1.801, 102.2, 21.7], [1.895, 120.3, 15.4], [1.993, 172.8, 27.2], [2.106, 318.3, 16.8], [2.205, 143.7, 33], [2.304, 47.9, 12.3], [2.399, 73.7, 14.5],
           [2.55, 60.9, 9], [2.723, 52.6, 10.4], [2.947, 115.7, 15.2], [3.169, 51.5, 20.4], [3.362, 52.4, 13.1], [3.544, 91.4, 27.3], [3.678, 240, 20.1], [3.786, 368, 21.2],
           [3.895, 432.2, 25.1], [3.997, 566.9, 32.7], [4.098, 534.5, 37.4], [4.209, 336.9, 37.6], [4.301, 216.3, 34.1], [4.398, 218.5, 26.7], [4.501, 73.2, 36.6], [4.594, 145, 48.6],
           [4.702, 196.3, 41.2], [4.808, 127.9, 47.9], [4.896, 146.6, 57.5], [4.974, 270, 61.1]]
      - label: "A known T4 dwarf"
        style: line
        points:
          [[0.801, -13.6], [0.898, 21.3], [1.131, 185.8], [1.195, 296], [1.309, 378.6], [1.394, 37], [1.488, 171.1], [1.612, 392.1],
           [1.705, 271.3], [1.801, 105.9], [1.895, 101.1], [1.993, 167.6], [2.106, 309.2], [2.205, 147.1], [2.304, 55.4], [2.399, 55.9],
           [2.55, 64.4], [2.723, 71.6], [2.947, 134.8], [3.169, 68], [3.362, 46.9], [3.544, 112.5], [3.678, 239], [3.786, 382],
           [3.895, 496.6], [3.997, 555.3], [4.098, 609.3], [4.209, 375], [4.301, 234.3], [4.398, 225.6], [4.501, 143.2], [4.594, 128.3],
           [4.702, 143.3], [4.808, 163.4], [4.896, 176], [4.974, 214.7]]
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine like stars, and the cold ones have methane in their air, as Jupiter does. These 36 faint red dots show that methane pattern in images from NASA's SPHEREx telescope. Ten of them were already on public lists that we missed at first. We have found no earlier report of the other 26.

## Introduction
Most searches find brown dwarfs by their motion or by very red WISE colours. A recent SPHEREx search by Cepeda-Arroita & Rebolo kept objects with W1-W2 of at least 1.5 and types T5 or later. Of these 36, 29 are bluer than that, and most of the rest are earlier than T5.

## Methods
We matched AllWISE sources (W1-W2 above 0.8) to dots that Pan-STARRS sees only in its reddest filters, north of declination -30 and more than 8 degrees from the Milky Way's plane, plus a southern strip with VISTA. We removed known objects and galaxies and measured the rest in SPHEREx images, fitting neighbouring sources too. A source passes if known T dwarfs fit its light better than every M or L standard up to L8, a smooth curve and a black body, by 20 in chi-squared. In the control test, 21 of 22 known T dwarfs pass and none of 12 L dwarfs and 22 galaxies do. We also tested six red sources of unknown type and did not count them as controls, because a pass could be a real T dwarf or a mistake: one, WISEA J085249.85-065442.1, passed with a margin of 161.

## Results
We tested 183 sources and 123 passed, 19 of them already known or published. This list keeps the strongest: margin above 60, light centred on the dot, and no spectrum or targeted image in the observing logs we could read. We had not checked NASA's IRTF telescope, which took a spectrum of J0828-0748 in 2022. Margins run from 70 to 1210, with a median of 231. For J0709+5829 and J1113+4425 the fit improves by 151 and 136 at the place their catalogued motion predicts for 2025, and falls by more than half on the opposite side. That agrees with motion but does not measure it, and a blend is not ruled out.

## Discussion
These are candidates. SPHEREx gives many separate brightness readings, not a classical spectrum. Our first controls had only two L9 dwarfs. In a re-check with more objects, none of 72 quasars and galaxies passed and none of 22 M to L8.5 dwarfs did, but 9 of 21 L9 to L9.5 dwarfs passed, nearly all as T0. So some of the ten typed T2 may be L9 to T1. WISE blends some of these with a neighbour. Where the Legacy Surveys' own WISE brightness differs by more than 0.12 magnitudes, the distance now uses it, which moves ten objects farther, most of all J1406+2654 (35 to 47 pc), J0716+7229 (38 to 52) and J2205+2223 (78 to 132, doubtful). Eleven have a catalogued source within 5 arcseconds. Taking away its estimated light keeps all 11 above the pass mark but moves the best type of three by one subtype. Four (J0138+1925, J0518+0123, J1343-0400 and J1546+6506) have almost no measurements between 1.45 and 2.2 microns, because a SPHEREx data flag removes sharp peaks there. We left out five sources that passed. Three have SPHEREx light near 4.6 microns at half or less of WISE's. We added that check after the fits: it would drop none of the 22 known T dwarfs, but it has not been tested on blends. J1444+0338 fails if a close neighbour's light is left free, and the motion of J0119+0555 disagrees with its position. Near-infrared spectra would settle the types. J0828-0748 already has one, and its T4 agrees with ours.

## Corrections
- 2027-01-01: ten of the 36 were on earlier lists that we had missed, four by Backyard Worlds and six by Edward Roske, so the page no longer calls them new. Added the published spectrum of J0828-0748, a harder control test, and corrected distances for ten objects.
