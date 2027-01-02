---
id: "validated-planets-batch-016-part-3"
name: "3 validated planets from public light (part 3 of 3)"
batch_count: 3
short_description: "3 statistically validated exoplanets from public TESS light curves (part 3 of 3)"
claim: "I statistically validate 3 listed transit signals around 3 stars as planets of 2.70 to 14.22 Earth radii on orbits of 3.66 to 6.56 days; each has a false-positive probability below 1.5 percent and a nearby false-positive probability below 0.1 percent."
claim_type: "confirmation"
kind: "exoplanet"
uat: ["Exoplanets", "Transit photometry"]
moving: false
discoverer: "Anton Wilhelm Doos (@dlab-anton)"
discovered_date: "2027-01-02"
viewer: "data-plot"
images:
  cutout: null
  fov_arcsec: 120
  survey: "auto"
  blink_surveys: ["dss2", "ps1", "unwise"]
coords:
  ra_deg: 13.6387957360237
  dec_deg: 43.8483013838533
identifiers: ["TOI-6197.01", "TOI-6306.01", "TOI-6372.01", "TIC 196261799", "TIC 445370101", "TIC 115899725", "TIC 196261799.01", "TIC 445370101.01", "TIC 115899725.01", "2MASS J00543331+4350539", "APASS 52040850", "Gaia DR2 375748929038605184", "Gaia DR3 375748929038605184", "Gaia DR4 375748929038605184", "SDSS DR9 1237659931073773721", "TOI-6197", "UCAC4 670-004224", "WISE J005433.31+435053.9", "2MASS J00573399+5658415", "APASS 57110392", "Gaia DR2 424029412338534272", "Gaia DR3 424029412338534272", "Gaia DR4 424029412338534272", "TOI-6306", "UCAC4 735-009618", "WISE J005734.00+565841.4", "WISE J005734.00+565841.5", "2MASS J05375540+3517433", "APASS 49857598", "Gaia DR2 3449735771012538624", "Gaia DR3 3449735771012538624", "Gaia DR4 3449735771012538624", "TOI-6372", "UCAC4 627-026435", "WISE J053755.39+351741.6", "WISE J053755.39+351741.7"]
summary_rows:
  - label: "planets"
    value: "3"
  - label: "shown here"
    value: "TOI-6197.01"
  - label: "its period"
    value: "3.72950 d"
  - label: "its radius"
    value: "11.89 Earth radii"
  - label: "its chance of another cause"
    value: "0.12 %"
viewer_data:
  plot:
    made_from:
      file: "findings/code/validated-planets-batch-016-part-3/folded_light.csv"
      x: "hours"
      y: ["light_change_ppm"]
      line: ["fitted_transit_ppm"]
      err: "error_ppm"
    mode: "phase"
    x_label: "hours from the middle of the transit"
    y_label: "change of the light (ppm)"
    y_ref: 0
    series:
      - label: "TOI-6197.01: means of the folded light"
        style: "points"
        points: [[-10.94, -1000, 740], [-10.75, -128, 518], [-10.51, 298, 474], [-10.25, -485, 518], [-10.01, -24, 474], [-9.75, 97, 518], [-9.51, -595, 474], [-9.25, 327, 518], [-9.01, -164, 474], [-8.75, -118, 518], [-8.51, -102, 474], [-8.25, 497, 518], [-8.01, -625, 474], [-7.75, 200, 518], [-7.51, -48, 474], [-7.25, 13, 518], [-7.01, -108, 488], [-6.75, 428, 518], [-6.51, -95, 474], [-6.25, 263, 518], [-6.01, 746, 488], [-5.75, 717, 518], [-5.51, -540, 488], [-5.25, -649, 518], [-5.01, -312, 474], [-4.75, -374, 518], [-4.51, 361, 488], [-4.25, 359, 518], [-4.01, 409, 488], [-3.75, -397, 518], [-3.51, 658, 503], [-3.25, 379, 518], [-3.01, 342, 488], [-2.75, -137, 518], [-2.51, -265, 474], [-2.25, 42, 518], [-2.01, 579, 474], [-1.75, -1230, 518], [-1.51, -6531, 488], [-1.25, -7387, 518], [-1.01, -7841, 474], [-0.75, -6978, 518], [-0.51, -8358, 488], [-0.25, -8710, 518], [-0.01, -8594, 474], [0.25, -7491, 518], [0.49, -8387, 474], [0.75, -7530, 518], [0.99, -8198, 488], [1.25, -7634, 518], [1.49, -5807, 474], [1.75, -1719, 518], [1.99, -988, 474], [2.25, 444, 518], [2.49, -20, 474], [2.75, -142, 518], [2.99, -393, 488], [3.25, 710, 518], [3.49, 337, 474], [3.75, -957, 518], [3.99, -745, 488], [4.25, 251, 518], [4.49, -969, 474], [4.75, -244, 518], [4.99, 275, 488], [5.25, 60, 518], [5.49, 307, 488], [5.75, 714, 518], [5.99, -387, 488], [6.25, 560, 518], [6.5, 647, 503], [6.75, 923, 518], [6.99, 387, 488], [7.25, 167, 518], [7.49, -149, 488], [7.75, 541, 518], [7.99, -475, 488], [8.25, -295, 518], [8.49, -246, 488], [8.75, -156, 518], [8.99, -387, 488], [9.25, 166, 518], [9.49, 1010, 488], [9.75, -173, 518], [10, -232, 503], [10.25, -1165, 518], [10.49, -286, 488], [10.75, 203, 518], [10.94, -98, 694]]
      - label: "fitted transit"
        style: "line"
        points: [[-10.94, 0], [-1.86, -1], [-1.8, -272], [-1.75, -1214], [-1.69, -2514], [-1.64, -3963], [-1.59, -5356], [-1.53, -6328], [-1.48, -6686], [-1.42, -6924], [-1.37, -7116], [-1.31, -7277], [-1.26, -7413], [-1.2, -7530], [-1.15, -7632], [-1.09, -7722], [-1.04, -7802], [-0.93, -7934], [-0.82, -8038], [-0.71, -8121], [-0.6, -8186], [-0.49, -8236], [-0.38, -8274], [-0.27, -8302], [-0.16, -8319], [0, -8329], [0.16, -8319], [0.27, -8301], [0.38, -8274], [0.49, -8236], [0.6, -8185], [0.71, -8120], [0.82, -8037], [0.93, -7932], [1.04, -7800], [1.09, -7720], [1.15, -7630], [1.2, -7527], [1.26, -7409], [1.31, -7273], [1.37, -7111], [1.42, -6918], [1.48, -6678], [1.53, -6310], [1.59, -5325], [1.64, -3921], [1.7, -2474], [1.75, -1182], [1.81, -256], [1.86, 0], [10.94, 0]]
reproduce:
  command: null
  files:
    - path: "findings/code/validated-planets-batch-016-part-3/folded_light.csv"
      label: "The numbers in the chart"
    - path: "findings/code/validated-planets-batch-016-part-3/catalog.csv"
      label: "All planets on this page"
    - path: "findings/code/validated-planets-batch-016-part-3/prior_sources.csv"
      label: "All prior-work archives searched"
  repo: "https://github.com/dlab-anton/validated-exoplanets/tree/6a8fb9e58d4616a33c0b81232b4d9bbf9bca26b1"
  data_inputs: "Public light curves of TESS at MAST; each star folder lists file checksums"
credit:
  observed_by: "TESS mission; Gaia"
  measured_by: "Anton Wilhelm Doos"
  found_by: "TESS project"
data:
  survey: "TESS (MAST); Gaia DR4"
  release: "public"
  usage_rules: "public data; nothing that observers uploaded to ExoFOP was used"
known_check:
  date: "2026-12-30"
  sources: ["118 pairs of a star and a red dwarf with orbits from speeds (Triaud et al. 2017)", "DataCite", "Europe PMC", "Keck Observatory Archive", "NEID archive", "a list of stars with radial velocities from a repository on GitHub (lfinnerty/RVfitting, rv_systems.txt)", "published catalogues at VizieR", "repositories of planet searches on GitHub", "surveys and catalogues of double and variable stars at VizieR (GALAH, APOGEE, RAVE, LAMOST, SB9, WDS, VSX, GCVS and six more)", "tables of ExoFOP", "tables of the NASA Exoplanet Archive", "the Canadian Astronomy Data Centre (spectra of CFHT, Gemini, HST and JWST)", "the ExoFOP page of the star", "the Extrasolar Planets Encyclopaedia", "the archive of the Telescopio Nazionale Galileo (HARPS-N)", "the auto-fpp catalogue", "the code search of GitHub", "the deposits on Zenodo about TESS, Kepler and K2 planets, with the files attached to those since 2024 (up to 20 MB each)", "the full-text search of HAL", "the full-text search of the NASA Technical Reports Server", "the mission's own searches of TESS (every dip that they found, candidate or not)", "the observing notes of ExoFOP", "the repository of Skydex", "the search of Zenodo", "the search of arXiv in titles and abstracts", "the submissions to Skydex, open and merged", "the tables at VizieR of the papers about planets and about TESS, Kepler and K2 (up to 30,000 rows each, and 120,000 where they are about candidates), and the titles of all its catalogues", "the tables of the RAVEN validation of TESS candidates (Lafarga et al. 2026)", "the texts of the papers on arXiv that treat many candidates of TESS, Kepler and K2, and the summaries of all others about these missions", "titles and abstracts of the Research Notes of the AAS, from Crossref", "variable stars and pairs of stars around it whose light can reach it, compared by period (VSX, Gaia DR3, ZTF, Prsa, Kostov and Kirk)"]
  result: "I found no earlier validation or refutation of these signals in these sources"
reported_to: "Zenodo, https://doi.org/10.5281/zenodo.25887610"
---

## Summary
I statistically validate 3 exoplanets around 3 stars using public light curves from the Transiting Exoplanet Survey Satellite (TESS), together with Gaia data. Each has false-positive probability (FPP) below 1.5 percent and nearby false-positive probability (NFPP) below 0.1 percent. The plot shows TOI-6197.01.

|Planet|Period (days)|Radius (Earth radii)|FPP|NFPP|
|---|---|---|---|---|
|TOI-6197.01|3.72950|11.89|0.12 %|below 0.0001 %|
|TOI-6306.01|3.66222|14.22|0.43 %|below 0.0001 %|
|TOI-6372.01|6.55871|2.70|0.18 %|below 0.0001 %|

|Gaia mass limits|
|---|
|TOI-6197.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 26.63 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 8.74e-06.|
|TOI-6306.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 28.24 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 0.000141.|

## Method
Periods were settled blind by jointly modelling periodic dips, single dips, and stellar baselines, checked by a second likelihood-ratio search. Blind tests with planted planets cover 3 of 3 planets. Giant planets in TESS light: 1 of 1,643 wrong in 2,000 stars (2 planets). TESS light: 0 of 941 wrong in 2,197 stars (1 planet). In another blind test my rules stopped the false giants, but they stop many real ones too (see RULES.md in each star folder). I fitted quadratic limb-darkened transits, localized each dip on pixel images, and ran TRICERATOPS (a statistical validation program) with Gaia limits on unseen companions. A search of 31 public archives for every star and 3 more for some stars from 2026-12-28 to 2026-12-30 found no prior validation (`prior_sources.csv`). I count each archive group once for the stars in this page. On each star page I count its searches separately.

## Not established
I did not measure planet masses. Statistical validation is not dynamical confirmation. This work is not journal-refereed. I used no high-resolution images or spectra from observers (Exoplanet Follow-up Observing Program, ExoFOP). An unseen companion star could change a planet's radius or refute a validation. Summing individual FPP values predicts 0.01 false positives here. With public TRICERATOPS alone, 2 of the 3 planets pass both limits. The other 1 also needs Gaia's limits on unseen companions. TOI-6306.01 passes below 1.5 percent only through an unpublished step that checks Gaia epoch positions for orbits of unseen companions.

## Credit
Public data come from the TESS mission and Gaia.
I found candidate listings from 1 earlier source; each is named in `catalog.csv`. The planet pages distinguish detections from candidate listings. Gaia data: European Space Agency Gaia Data Processing and Analysis Consortium. Licence: CC BY 4.0 (results); MIT (code).

## Reproducing it
All code, star folders, and input tables are archived at https://doi.org/10.5281/zenodo.25887610.

## Use of AI
Claude (Anthropic), Gemini (Google) and Codex (OpenAI) worked on the derivations, wrote and tested the programs, and drafted the text. Fixed programs with published rules decided every result; no AI model decides on a planet. The method was derived mathematically. Several AI agents then checked the derivation, the programs and the results independently of each other. I did not rerun the code or work through the steps in person. Equations and sources: [basis.json](https://github.com/dlab-anton/validated-exoplanets/blob/6a8fb9e58d4616a33c0b81232b4d9bbf9bca26b1/programs/4209a4bd0966/src/astronomy/basis.json).

Written in the format that Askully suggests (askully.org).

Version 1.0.0, updated 2027-01-02: batch 16: 3 validated planets added or updated.
