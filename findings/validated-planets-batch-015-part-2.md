---
id: "validated-planets-batch-015-part-2"
name: "8 validated planets from public light (part 2 of 2)"
batch_count: 8
short_description: "8 statistically validated exoplanets from public TESS light curves (part 2 of 2)"
claim: "I statistically validate 8 listed transit signals around 8 stars as planets of 2.04 to 6.55 Earth radii on orbits of 2.24 to 121.33 days; each has a false-positive probability below 1.5 percent and a nearby false-positive probability below 0.1 percent."
claim_type: "confirmation"
kind: "exoplanet"
uat: ["Exoplanets", "Transit photometry"]
moving: false
discoverer: "Anton Wilhelm Doos (@dlab-anton)"
discovered_date: "2027-01-01"
viewer: "data-plot"
images:
  cutout: null
  fov_arcsec: 120
  survey: "dss2"
  blink_surveys: ["dss2", "unwise"]
coords:
  ra_deg: 7.31813005718169
  dec_deg: -63.7905978284267
identifiers: ["TOI-215.01", "TIC 86894087.91", "TOI-2160.01", "TOI-2264.01", "TOI-5187.91", "TOI-5990.01", "TOI-6819.01", "TOI-7253.01", "TIC 231912935", "TIC 86894087", "TIC 284477310", "TIC 235943205", "TIC 441590110", "TIC 29385858", "TIC 327917279", "TIC 383358873", "TIC 231912935.01", "EPIC 209814323.91", "TIC 284477310.01", "TIC 235943205.01", "TIC 441590110.91", "TIC 29385858.01", "TIC 327917279.01", "TIC 383358873.01", "2MASS J00291632-6347262", "APASS 29732373", "Gaia DR2 4900600363827037184", "Gaia DR3 4900600363827037184", "Gaia DR4 4900600363827037184", "TOI-215", "TYC 8844-01476-1", "TYC 8844-1476-1", "UCAC4 132-000415", "WISE J002916.32-634726.1", "2MASS J06342365+2644425", "APASS 47524420", "EPIC 209814323", "Gaia DR1 3384375783333437568", "Gaia DR2 3384375787630786176", "Gaia DR3 3384375787630786176", "Gaia DR4 3384375787630786176", "HD 259581", "SDSS DR9 1237673756573696061", "TYC 1888-00539-1", "TYC 1888-539-1", "UCAC4 584-031081", "WISE J063423.65+264442.0", "2MASS J19243027+5652525", "APASS 57445825", "Gaia DR1 2141998356287728768", "Gaia DR2 2141998360586355712", "Gaia DR3 2141998360586355712", "Gaia DR4 2141998360586355712", "TOI-2160", "TYC 3929-01267-1", "TYC 3929-1267-1", "UCAC4 735-062930", "WISE J192430.24+565252.6", "2MASS J19434260+7843337", "APASS 60731656", "GSC 04588-00127", "Gaia DR1 2291700128585378304", "Gaia DR2 2291700132881177600", "Gaia DR3 2291700132879691392", "Gaia DR4 2291700132882231552", "SDSS DR9 1237663230682071285", "TOI-2264", "TYC 4588-00127-1", "TYC 4588-127-1", "UCAC4 844-015109", "WISE J194342.63+784333.4", "2MASS J07330551+7734399", "APASS 60866741", "Gaia DR2 1137101147191379840", "Gaia DR3 1137101147191379840", "Gaia DR4 1137101147191379840", "TOI-5187", "TYC 4531-01966-1", "TYC 4531-1966-1", "UCAC4 838-009604", "WISE J073305.50+773439.7", "2MASS J15553958+4008133", "APASS 51635167", "Gaia DR2 1382931404334144128", "Gaia DR3 1382931404334144128", "Gaia DR4 1382931404334144128", "TOI-5990", "TYC 3057-00861-1", "TYC 3057-861-1", "UCAC4 651-055501", "WISE J155539.63+400813.3", "2MASS J00075855-6813359", "APASS 31996608", "DENIS J000758.5-681336", "Gaia DR2 4706392486845612416", "Gaia DR3 4706392486845612416", "Gaia DR4 4706392486845612416", "PPMX J000758.5-681336", "RAVE J000758.6-681336", "TOI-6819", "UCAC2 2063186", "UCAC3 44-270", "UCAC4 109-000116", "USNO-B1.0 0217-00000753", "WISE J000758.49-681335.9", "WISE J000758.52-681335.9", "WISEA J000758.52-681335.9", "2MASS J20465196+0852230", "APASS 38596375", "Gaia DR2 1750147431650748288", "Gaia DR3 1750147431650748288", "Gaia DR4 1750147431650748288", "SDSS DR9 1237652986109559363", "TOI-7253", "UCAC4 495-135157", "WISE J204651.97+085222.8"]
summary_rows:
  - label: "planets"
    value: "8"
  - label: "shown here"
    value: "TOI-215.01"
  - label: "its period"
    value: "26.28519 d"
  - label: "its radius"
    value: "3.16 Earth radii"
  - label: "its chance of another cause"
    value: "0.37 %"
viewer_data:
  plot:
    made_from:
      file: "findings/code/validated-planets-batch-015-part-2/folded_light.csv"
      x: "hours"
      y: ["light_change_ppm"]
      line: ["fitted_transit_ppm"]
      err: "error_ppm"
    mode: "phase"
    x_label: "hours from the middle of the transit"
    y_label: "change of the light (ppm)"
    y_ref: 0
    series:
      - label: "TOI-215.01: means of the folded light"
        style: "points"
        points: [[-9.003, 21.6, 183], [-8.752, 158.5, 178.9], [-8.503, -195.4, 183], [-8.253, 33, 177.9], [-8.003, -170.6, 183], [-7.753, 172.9, 177.9], [-7.503, 112.7, 183], [-7.252, -46.1, 178.9], [-7.003, 264.1, 183], [-6.753, 140.4, 177.9], [-6.503, -83.1, 184.1], [-6.253, 76, 177.9], [-6.003, 24.2, 183], [-5.753, 191.5, 177.9], [-5.503, -121.6, 183], [-5.253, -281.1, 177.9], [-5.003, -67.2, 183], [-4.753, 60.2, 177.9], [-4.503, -112.2, 183], [-4.253, -205.4, 179.4], [-4.003, 22, 183], [-3.753, 115.6, 179.4], [-3.503, -273.8, 183], [-3.253, -351.1, 177.9], [-3.003, 27.5, 183], [-2.753, -86.1, 179.1], [-2.503, -66.5, 183], [-2.253, 75.3, 179.4], [-2.002, 153.7, 184.6], [-1.753, -118.1, 177.9], [-1.503, 100.2, 183], [-1.255, -792, 179.4], [-1.003, -793.8, 183], [-0.753, -1058.9, 177.9], [-0.503, -1062.2, 183], [-0.253, -752.7, 179.4], [-0.003, -1018.4, 183], [0.247, -761.5, 177.9], [0.497, -991.2, 184.3], [0.747, -723.3, 177.9], [0.997, -473, 183], [1.247, -669.5, 177.9], [1.498, -93.7, 184.3], [1.749, 137.2, 179.1], [1.997, -7.4, 183], [2.247, -28.7, 177.9], [2.497, -40.7, 184.1], [2.747, 66.1, 177.9], [2.997, 185.7, 183], [3.247, 168.7, 177.9], [3.497, -188, 183], [3.747, -180.3, 177.9], [3.997, 14.2, 184.6], [4.247, 48.6, 177.9], [4.497, 108, 183], [4.747, 126.1, 177.9], [4.997, 192.8, 183], [5.245, 110.3, 179.4], [5.497, 5.7, 183], [5.749, 162.7, 179.4], [5.997, 15.3, 183], [6.247, -30.9, 177.9], [6.497, -148.2, 183], [6.748, 86.4, 182.3], [6.998, -64.1, 184.3], [7.247, -153.1, 177.9], [7.496, 347, 184.6], [7.747, -306.7, 180.4], [7.996, -271, 184.6], [8.248, -56.7, 180.1], [8.497, -62.8, 183], [8.747, 9.1, 177.9], [8.997, 106.4, 183]]
      - label: "fitted transit"
        style: "line"
        points: [[-9.003, 0], [-1.578, 0], [-1.533, -1.7], [-1.488, -54.1], [-1.443, -162.1], [-1.398, -293], [-1.353, -429.2], [-1.308, -559.2], [-1.263, -662.6], [-1.218, -706.3], [-1.173, -730.5], [-1.128, -750.9], [-1.083, -768.3], [-1.038, -783.3], [-0.993, -796.8], [-0.948, -809], [-0.903, -819.7], [-0.813, -838.3], [-0.768, -846.4], [-0.678, -860.3], [-0.588, -871.7], [-0.498, -881.1], [-0.408, -888.6], [-0.318, -894.4], [-0.228, -898.6], [-0.138, -901.5], [-0.003, -903.1], [0.087, -902.4], [0.177, -900.4], [0.267, -897], [0.357, -892], [0.447, -885.5], [0.537, -877.2], [0.627, -866.9], [0.717, -854.5], [0.807, -839.3], [0.852, -830.6], [0.897, -820.9], [0.942, -810.1], [0.987, -798.4], [1.032, -785.1], [1.077, -770], [1.122, -753], [1.167, -733.4], [1.212, -709.4], [1.257, -670.2], [1.302, -573.8], [1.347, -446], [1.392, -307.6], [1.437, -176.2], [1.482, -65.9], [1.527, -3.5], [1.572, 0], [8.997, 0]]
reproduce:
  command: null
  files:
    - path: "findings/code/validated-planets-batch-015-part-2/folded_light.csv"
      label: "The numbers in the chart"
    - path: "findings/code/validated-planets-batch-015-part-2/catalog.csv"
      label: "All planets on this page"
    - path: "findings/code/validated-planets-batch-015-part-2/prior_sources.csv"
      label: "All prior-work archives searched"
  repo: "https://github.com/dlab-anton/validated-exoplanets/tree/d0a358cd5177c3378804f2f024ab4eb6727461b4"
  data_inputs: "Public light curves of TESS at MAST; each star folder lists file checksums"
credit:
  observed_by: "TESS mission; Gaia"
  measured_by: "Anton Wilhelm Doos"
  found_by: "ExoFOP user eisner, TESS project, TESS project, ExoFOP, eumemic/exoplanets on GitHub, eumemic/exoplanets, Berger et al. 2026, ExoFOP observing note 48961"
data:
  survey: "TESS (MAST); Gaia DR4"
  release: "public"
  usage_rules: "public data; nothing that observers uploaded to ExoFOP was used"
known_check:
  date: "2026-12-30"
  sources: ["118 pairs of a star and a red dwarf with orbits from speeds (Triaud et al. 2017)", "DataCite", "Europe PMC", "a list of stars with radial velocities from a repository on GitHub (lfinnerty/RVfitting, rv_systems.txt)", "published catalogues at VizieR", "repositories of planet searches on GitHub", "surveys and catalogues of double and variable stars at VizieR (GALAH, APOGEE, RAVE, LAMOST, SB9, WDS, VSX, GCVS and six more)", "tables of ExoFOP", "tables of the NASA Exoplanet Archive", "the Canadian Astronomy Data Centre (spectra of CFHT, Gemini, HST and JWST)", "the ExoFOP page of the star", "the Extrasolar Planets Encyclopaedia", "the auto-fpp catalogue", "the code search of GitHub", "the deposits on Zenodo about TESS, Kepler and K2 planets, with the files attached to those since 2024 (up to 20 MB each)", "the full-text search of HAL", "the full-text search of the NASA Technical Reports Server", "the mission's own searches of TESS (every dip that they found, candidate or not)", "the observing notes of ExoFOP", "the public spectroscopy archive of DACE (University of Geneva)", "the repository of Skydex", "the search of Zenodo", "the search of arXiv in titles and abstracts", "the submissions to Skydex, open and merged", "the tables at VizieR of the papers about planets and about TESS, Kepler and K2 (up to 30,000 rows each, and 120,000 where they are about candidates), and the titles of all its catalogues", "the tables of the RAVEN validation of TESS candidates (Lafarga et al. 2026)", "the texts of the papers on arXiv that treat many candidates of TESS, Kepler and K2, and the summaries of all others about these missions", "titles and abstracts of the Research Notes of the AAS, from Crossref", "variable stars and pairs of stars around it whose light can reach it, compared by period (VSX, Gaia DR3, ZTF, Prsa, Kostov and Kirk)"]
  result: "I found no earlier validation or refutation of these signals in these sources"
reported_to: "Zenodo, https://doi.org/10.5281/zenodo.25872728"
---

## Summary
I statistically validate 8 exoplanets around 8 stars using public light curves from the Transiting Exoplanet Survey Satellite (TESS), together with Gaia data. Each has false-positive probability (FPP) below 1.5 percent and nearby false-positive probability (NFPP) below 0.1 percent. The plot shows TOI-215.01, and `catalog.csv` lists all values.

|Planet|Period (days)|Radius (Earth radii)|FPP|NFPP|
|---|---|---|---|---|
|TIC 86894087.91|4.98196|2.04|1.3 %|below 0.0001 %|
|TOI-215.01|26.28519|3.16|0.37 %|below 0.0001 %|
|TOI-2160.01|2.23905|2.95|0.79 %|below 0.0001 %|
|TOI-2264.01|121.33455|4.59|0.92 %|below 0.0001 %|
|TOI-5187.91|6.46250|4.15|0.59 %|below 0.0001 %|
|TOI-5990.01|38.94489|2.35|0.4 %|below 0.0001 %|
|TOI-6819.01|8.54684|6.55|1.4 %|below 0.0001 %|
|TOI-7253.01|5.42410|5.12|0.62 %|below 0.0001 %|

## Method
Periods were settled blind by jointly modelling periodic dips, single dips, and stellar baselines, checked by a second likelihood-ratio search. Blind tests with planted planets cover 8 of 8 planets. TESS light: 0 of 941 wrong in 2,197 stars (5 planets). TESS 2-minute light: 1 of 812 wrong in 1,478 stars (3 planets). I fitted quadratic limb-darkened transits, localized each dip on pixel images, and ran TRICERATOPS (a statistical validation program) with Gaia limits on unseen companions. A search of 29 public archives for every star and 5 more for some stars on 2026-12-30 found no prior validation (`prior_sources.csv`). I count each archive group once for the stars in this page. On each star page I count its searches separately.

## Not established
I did not measure planet masses. Statistical validation is not dynamical confirmation. This work is not journal-refereed. I used no high-resolution images or spectra from observers (Exoplanet Follow-up Observing Program, ExoFOP). An unseen companion star could change a planet's radius or refute a validation. Summing individual FPP values predicts 0.06 false positives here. With public TRICERATOPS alone, 0 of the 8 planets pass both limits. The other 8 also need Gaia's limits on unseen companions. TIC 86894087.91, TOI-2160.01 and TOI-6819.01 pass below 1.5 percent only through an unpublished step that checks Gaia epoch positions for orbits of unseen companions.

## Credit
Public data come from the TESS mission and Gaia.
I found candidate listings from 7 sources; each is named in `catalog.csv`. The planet pages distinguish detections from candidate listings. Gaia data: European Space Agency Gaia Data Processing and Analysis Consortium. Licence: CC BY 4.0 (results); MIT (code).

## Reproducing it
All code, star folders, and input tables are archived at https://doi.org/10.5281/zenodo.25872728. The linked GitHub commit holds the code, star folders, and `catalog.csv`.

## Use of AI
Claude (Anthropic) and Gemini (Google) worked on the derivations, wrote and tested the programs, and drafted the text. Fixed programs with published rules decided every result; no AI model decides on a planet. The method was derived mathematically. Several AI agents then checked the derivation, the programs and the results independently of each other. I did not rerun the code or work through the steps in person. Equations and sources: [basis.json](https://github.com/dlab-anton/validated-exoplanets/blob/d0a358cd5177c3378804f2f024ab4eb6727461b4/programs/b70e365ddd63/src/astronomy/basis.json).

Written in the format that Askully suggests (askully.org).

Version 1.0.0, updated 2027-01-01: batch 15: 8 validated planets added or updated. Each batch has its own Zenodo record; full history is in the repository log.
