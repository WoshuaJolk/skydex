---
id: southern-t-dwarf-candidates-spherex
name: "Nine T dwarf candidates from SPHEREx, eight of them in the southern sky"
batch_count: 9
short_description: "Nine possible cold brown dwarfs whose light fits a methane pattern, roughly 125 to 255 light-years away"
claim: "Nine T dwarf candidates (SPHEREx types T3 to T6) at roughly 39 to 78 pc, found as red AllWISE sources with a VISTA or Pan-STARRS match. In each, known T dwarfs fit the SPHEREx photometry better than our M8, L3, L5, L6 and L8 comparison dwarfs, a smooth curve or a black body, by 175 to 1164 in a capped chi-squared, and better than our L9 comparison dwarfs by at least 169. None has a parallax, and we found no spectrum of any of them from another telescope."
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
  ra_deg: 63.44787
  dec_deg: -78.83360
  epoch_mjd: null
identifiers:
  - "WISEA J041347.48-785000.9"
  - "WISEA J031150.83-673419.5"
  - "WISEA J115334.85-822740.8"
  - "WISEA J074141.86-442925.1"
  - "WISEA J154746.51-840136.7"
  - "WISEA J230333.03-365033.9"
  - "WISEA J052059.07-331954.0"
  - "WISEA J022525.06-443839.0"
  - "WISEA J070431.85+081846.5"
summary_rows:
  - label: "strongest object"
    value: "WISEA J041347.48-785000.9, T4"
    dim: "W2 = 15.90, W1-W2 = 1.40; roughly 47 pc; margin 1164 over the best other shape"
  - label: "types"
    value: "T3 to T6"
    dim: "usually good to 1 subtype and at worst 2: of 49 known T dwarfs that pass the same test, 46 are within 1 of their published type and all are within 2"
  - label: "distances"
    value: "roughly 39 to 78 pc"
    dim: "from CatWISE W2 brightness and type only; about 25% uncertain from the spread among known dwarfs, and one subtype can add up to about 40%; a bigger type error, or a close pair seen as one, would add more"
  - label: "control test"
    value: "49 of 50 known T dwarfs pass; 2 of 32 L dwarfs; 0 of 22 galaxies"
    dim: "the two L dwarfs are types L9 and L9.5 and came out as T0; the one T dwarf that fails is a T0, and a Y0 fails too; 6 of the 22 galaxies gave almost no signal"
  - label: "planted test"
    value: "68 of 90 fake T dwarfs pass; 0 of 90 fake M8 and L5 dwarfs"
    dim: "planted in images of 30 empty spots in the Milky Way, one of which gave no data; none passed when left empty; 60 of the 90 fake T dwarfs were brighter than any of the nine"
reproduce:
  command: "python3 findings/code/southern-t-dwarf-candidates-spherex/fit.py"
  files:
    - path: findings/code/southern-t-dwarf-candidates-spherex/catalog.csv
      label: "The nine candidates: position, type, distance, brightness, motion and test results"
    - path: findings/code/southern-t-dwarf-candidates-spherex/left_out.csv
      label: "Five that passed the fit and were left out, and why"
    - path: findings/code/southern-t-dwarf-candidates-spherex/measurements.csv
      label: "The SPHEREx measurements of all nine"
    - path: findings/code/southern-t-dwarf-candidates-spherex/fit.py
      label: "Refits all nine and counts the saved control results (needs numpy)"
    - path: findings/code/southern-t-dwarf-candidates-spherex/fits.csv
      label: "What fit.py writes"
    - path: findings/code/southern-t-dwarf-candidates-spherex/controls.csv
      label: "105 known objects put through the same test, and 6 unidentified red dots that are not counted"
    - path: findings/code/southern-t-dwarf-candidates-spherex/planted_test.csv
      label: "Fake sources planted in images of 30 empty Milky Way spots, and the empty spots themselves"
    - path: findings/code/southern-t-dwarf-candidates-spherex/motion_test.csv
      label: "The fit repeated where the motion puts each of six objects in 2025, and on the opposite side; the shift runs from the AllWISE position (about 2010)"
    - path: findings/code/southern-t-dwarf-candidates-spherex/templates.csv
      label: "The comparison spectra used in the fit"
    - path: findings/code/southern-t-dwarf-candidates-spherex/absolute_magnitudes.csv
      label: "W2 absolute magnitudes of known dwarfs, used for the distances"
    - path: findings/code/southern-t-dwarf-candidates-spherex/spectrum.py
      label: "Makes the numbers in the chart (needs numpy)"
    - path: findings/code/southern-t-dwarf-candidates-spherex/spectrum.csv
      label: "The numbers in the chart"
  data_inputs: "SPHEREx DR1 and QR3 images (IRSA public bucket); AllWISE; CatWISE2020; VISTA Hemisphere Survey; VIRAC2; Pan-STARRS1 DR2; Legacy Surveys DR10; Gaia DR3; UltracoolSheet 2.1.0 (positions, types and motions of known dwarfs, and the parallaxes behind the brightness table); M8 to T5 comparison spectra measured by us from SPHEREx images of 23 known dwarfs; average T5 to Y1 spectra, and some motions, from Cepeda-Arroita & Rebolo 2026 (Zenodo 24527431, CC BY 4.0)"
credit:
  observed_by: "SPHEREx (NASA/JPL-Caltech); WISE (NASA/JPL-Caltech); VISTA (ESO); Pan-STARRS1; Legacy Surveys"
  measured_by: "AI agent (Claude)"
  found_by: "Nathan Miller, with an AI agent (Claude)"
data:
  survey: "SPHEREx DR1 and QR3; AllWISE; CatWISE2020; VHS; Pan-STARRS1 DR2"
  release: "SPHEREx DR1/QR3; AllWISE; CatWISE2020"
  usage_rules: "Public archive data. Credit NASA/JPL-Caltech/SPHEREx and NASA/IPAC IRSA."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD (South African mirror)"
    - "UltracoolSheet 2.1.0"
    - "Cepeda-Arroita & Rebolo 2026, catalogue and known list"
    - "Gagne et al. 2026 (16,917 objects)"
    - "Backyard Worlds, Schneider et al. 2026"
    - "Honaker et al. 2026 (arXiv 2612.08216), public files at github.com/easton-honaker/HONA26_BYW"
    - "Roske, catalogue of candidate bodies from open data, GitHub version of 2027-01-01"
    - "Dark Energy Survey L and T dwarf lists: dal Ponte et al. 2023 (19,583 objects) and Carnero Rosell et al. 2019 (11,745)"
    - "16 small public records on Zenodo"
    - "Skydex, by position, including attached catalogues"
    - "Observing logs by position: ESO; Keck; Gemini, Hubble, Subaru and CFHT (Canadian archive)"
  result: "No earlier report found for these nine. A tenth, J0453-4354, was left out because dal Ponte et al. 2023 already list it. J0520-3319 and J0225-4438 lie in the area that list covers and are not on it. Not checked: two closed lists, by M. C. Costa (Zenodo 25670802) and Inamdar (Zenodo 25864264), and the logs of IRTF, Magellan, Palomar and LBT. VizieR was down, so its smaller tables were not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/southern-t-dwarf-candidates-spherex/spectrum.csv", "x": "wavelength_um", "y": ["flux_uJy"], "line": ["T4_standard_uJy"], "err": "error_uJy"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness (microjanskys)"
    series:
      - label: "J0413-7850, SPHEREx"
        style: points
        points:
          [[0.796, -7.9, 5.5], [0.897, 5.3, 5.6], [0.991, 39.9, 6.6], [1.109, 65, 5.8], [1.19, 100.5, 9.7], [1.306, 148, 14], [1.397, 15.1, 5.3], [1.497, 57.5, 6.6],
           [1.602, 135, 7.6], [1.696, 80.5, 5.9], [1.802, 31.3, 7.5], [1.897, 29.7, 6.5], [1.995, 44.2, 9.6], [2.1, 94.2, 8.6], [2.202, 48, 8.4], [2.301, 26.2, 7.1],
           [2.384, 9.8, 7.8], [2.545, 27, 6.6], [2.756, 18.8, 6.4], [2.949, 37.9, 7.4], [3.164, 25.4, 8.3], [3.347, 13.8, 7], [3.551, 25.8, 7.9], [3.686, 79.8, 9.7],
           [3.795, 125, 9.6], [3.896, 145.6, 13.3], [3.996, 162.5, 12.6], [4.104, 214.9, 11.9], [4.203, 125.8, 17.2], [4.297, 75.2, 14], [4.394, 61.1, 17.6], [4.5, 79.1, 19.7],
           [4.599, 44.2, 25.5], [4.687, 55.8, 27.6], [4.8, 85.6, 28.2], [4.893, 5.1, 30.3], [4.979, 18.2, 33.1]]
      - label: "A known T4 dwarf"
        style: line
        points:
          [[0.796, -5.6], [0.897, 5.8], [0.991, 42.3], [1.109, 70.2], [1.19, 99.3], [1.306, 132.8], [1.397, 9.4], [1.497, 66.7],
           [1.602, 135.5], [1.696, 80.5], [1.802, 28.5], [1.897, 29.8], [1.995, 50], [2.1, 90.8], [2.202, 42.4], [2.301, 15],
           [2.384, 15.7], [2.545, 19.3], [2.756, 20.9], [2.949, 43.5], [3.164, 19.6], [3.347, 13.8], [3.551, 36.1], [3.686, 76.6],
           [3.795, 125.7], [3.896, 156.6], [3.996, 179.2], [4.104, 192.3], [4.203, 131.8], [4.297, 103.8], [4.394, 90.3], [4.5, 57.2],
           [4.599, 54.5], [4.687, 61.1], [4.8, 64.5], [4.893, 63.2], [4.979, 66.6]]
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine like stars, and the cold ones have methane in their air, as Jupiter does. In images from NASA's SPHEREx telescope, the light of these nine faint red dots matches known methane brown dwarfs better than anything else we compared. Eight are in the southern sky. They are candidates: no other telescope has confirmed them, and no astronomer has checked them yet.

## Introduction
This continues our first list of 36 candidates, which covered the sky north of declination -30 and away from the Milky Way. This time we searched the sky south of declination -29 and a band along the Milky Way. Of our first 37 possible finds (that list and one separate object), 11 turned out to be public already, and we have corrected those pages. Some of these nine may also have been reported somewhere we did not look.

## Methods
We matched red AllWISE sources to dots with T dwarf colours in VISTA's southern survey, and to dots that Pan-STARRS sees only in its reddest filters within 8 degrees of the Milky Way's plane. We added 79 red sources near the plane from VIRAC2, a VISTA motion catalogue. We measured each in SPHEREx images, fitting neighbouring sources too. A source passes if known T dwarfs fit its light better than our M8, L3, L5, L6 and L8 comparison dwarfs, a smooth curve and a black body, by more than 20 in chi-squared, with a signal above 5. No single reading can add more than 16 to chi-squared. Unlike in our first list, we kept readings that SPHEREx flags only as outliers, because that flag also removes the sharp peaks of real T dwarfs. Where CatWISE shows motion at 2 sigma or more, we measured the light where that motion puts the object in 2025. That shift is the step from the AllWISE position to the CatWISE position, plus the CatWISE motion from 2015 to 2025. We put 105 known objects through the same test, and measured the known dwarfs where their published motions put them, except four for which we had no motion.

## Results
We tested 712 sources and 32 passed, most of them already known or on earlier lists. We also left out four that passed by less than 100, because the fit was weak, the type unclear or the image doubtful. With a cut of 100, 44 of 50 known T dwarfs and 46 of 90 planted ones would pass. These nine have margins from 175 to 1164, with a median of 363. Six have motion at 2 sigma or more. For all six the fit improves at the predicted place, by 21 to 375, and falls by more than 40% on the opposite side. That agrees with motion but does not measure it. The Milky Way band gave only one of the nine, J0704+0818.

## Discussion
These are candidates. We matched them by position against the lists named on this page and found no earlier report. We could not check two closed lists, VizieR's smaller tables, or the observing logs of IRTF, Magellan, Palomar and LBT. SPHEREx gives many separate brightness readings, not a classical spectrum. Near-infrared spectra would settle the types.

The main risk is a late L dwarf passing as a T dwarf. Two of 20 known L8 to L9.5 dwarfs passed here, both as T0. Neither beats our L9 comparison dwarfs by more than 67, and all nine do by at least 169. In an earlier re-check of our first list, 9 of 21 L9 to L9.5 dwarfs passed a similar test, nearly all as T0. The nine here are typed T3 or later, so that mistake is less likely but not ruled out. One of six unidentified red dots also passed, as a T1. We do not know what it is. Ten of the 50 published T types were themselves worked out from SPHEREx light, so they are not independent checks.

J0520-3319 is the faintest and least certain, with types T5 to T7 fitting almost equally well. J0225-4438 has a bright star about 15 arcseconds away. J1153-8227 is bluer than expected for a T6 (W1-W2 of 1.25), so its type may be wrong or its light may be mixed with a neighbour's. For four of the nine, CatWISE and AllWISE disagree on the W2 brightness by 0.14 to 0.48 magnitudes. We use CatWISE for the distances because it goes deeper, and it agrees better with SPHEREx for three of those four.

More may remain. The test misses about a quarter of fake T dwarfs in crowded fields. The search also measured each source first where AllWISE lists it, so it can miss fast movers: measured that way, 44 of the 50 known T dwarfs pass, not 49.
