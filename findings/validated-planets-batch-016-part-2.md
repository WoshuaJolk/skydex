---
id: "validated-planets-batch-016-part-2"
name: "4 validated planets from public light (part 2 of 3)"
batch_count: 4
short_description: "4 statistically validated exoplanets from public TESS light curves (part 2 of 3)"
claim: "I statistically validate 4 listed transit signals around 4 stars as planets of 10.96 to 13.75 Earth radii on orbits of 2.14 to 5.78 days; each has a false-positive probability below 1.5 percent and a nearby false-positive probability below 0.1 percent."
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
  ra_deg: 343.883095432002
  dec_deg: 22.5639414065814
identifiers: ["TOI-6120.01", "TOI-3214.01", "TOI-3939.01", "TOI-6154.01", "TIC 435851868", "TIC 312508092", "TIC 366115856", "TIC 301986302", "TIC 435851868.01", "TIC 312508092.01", "TIC 366115856.01", "TIC 301986302.01", "2MASS J22553194+2233500", "APASS 45390494", "Gaia DR2 2835999517236878464", "Gaia DR3 2835999517236878464", "Gaia DR4 2835999517236878464", "TOI-6120", "UCAC4 563-138137", "WISE J225531.94+223350.2", "2MASS J14024286-5251475", "APASS 26669892", "Gaia DR2 6089099895749223680", "Gaia DR3 6089099895749223680", "Gaia DR4 6089099895749223680", "TOI-3214", "UCAC4 186-099481", "WISE J140242.85-525147.6", "2MASS J23464998+6651390", "APASS 59449121", "Gaia DR2 2209980649137614080", "Gaia DR3 2209980649137614080", "Gaia DR4 2209980649137614080", "TOI-3939", "UCAC4 785-042837", "WISE J234649.99+665138.9", "2MASS J23461102+1701151", "APASS 44866051", "Gaia DR2 2820063298783637888", "Gaia DR3 2820063298783637888", "Gaia DR4 2820063298783637888", "SDSS DR9 1237679455997395028", "TOI-6154", "UCAC4 536-151082", "WISE J234611.03+170114.5"]
summary_rows:
  - label: "planets"
    value: "4"
  - label: "shown here"
    value: "TOI-6120.01"
  - label: "its period"
    value: "2.13504 d"
  - label: "its radius"
    value: "11.27 Earth radii"
  - label: "its chance of another cause"
    value: "0.00042 %"
viewer_data:
  plot:
    made_from:
      file: "findings/code/validated-planets-batch-016-part-2/folded_light.csv"
      x: "hours"
      y: ["light_change_ppm"]
      line: ["fitted_transit_ppm"]
      err: "error_ppm"
    mode: "phase"
    x_label: "hours from the middle of the transit"
    y_label: "change of the light (ppm)"
    y_ref: 0
    series:
      - label: "TOI-6120.01: means of the folded light"
        style: "points"
        points: [[-6.447, 2999, 1278], [-6.336, -731, 738], [-6.17, -218, 738], [-6.003, -345, 738], [-5.836, 921, 738], [-5.67, -518, 738], [-5.503, -54, 738], [-5.336, 226, 738], [-5.17, 201, 738], [-5.003, -499, 738], [-4.836, 739, 738], [-4.67, -699, 738], [-4.503, -694, 738], [-4.336, 67, 738], [-4.17, 262, 738], [-4.003, -454, 738], [-3.836, -1092, 738], [-3.67, 1076, 738], [-3.503, -133, 738], [-3.336, 1014, 738], [-3.17, 248, 738], [-3.003, -264, 738], [-2.836, 900, 738], [-2.67, -287, 738], [-2.503, -631, 738], [-2.336, -1316, 738], [-2.17, 288, 738], [-2.003, -92, 738], [-1.836, 962, 738], [-1.67, -1769, 738], [-1.503, 891, 738], [-1.336, 141, 738], [-1.17, 781, 738], [-1.003, -2068, 738], [-0.836, -14554, 738], [-0.67, -19168, 738], [-0.503, -20023, 738], [-0.336, -20022, 738], [-0.17, -21571, 738], [-0.003, -22560, 738], [0.164, -20461, 738], [0.33, -20727, 738], [0.497, -19133, 738], [0.664, -18425, 738], [0.83, -15142, 738], [0.997, -3219, 738], [1.164, -354, 738], [1.33, 658, 738], [1.497, 397, 738], [1.664, 301, 738], [1.83, -526, 738], [1.997, 455, 738], [2.164, -835, 738], [2.33, -1244, 738], [2.497, -426, 738], [2.664, 29, 738], [2.83, -98, 738], [2.997, 463, 738], [3.164, 215, 738], [3.33, -105, 738], [3.497, -1303, 738], [3.664, -237, 738], [3.83, 955, 738], [3.997, 1184, 738], [4.164, -1431, 738], [4.33, -460, 738], [4.497, 523, 738], [4.664, -1901, 738], [4.83, 10, 738], [4.997, 612, 738], [5.164, -768, 738], [5.33, 955, 738], [5.497, 400, 738], [5.664, 162, 738], [5.83, 1182, 738], [5.997, 162, 738], [6.164, 46, 738], [6.33, -794, 738], [6.442, 1076, 1278]]
      - label: "fitted transit"
        style: "line"
        points: [[-6.447, 0], [-1.098, -7], [-1.066, -316], [-1.034, -1377], [-1.002, -3075], [-0.97, -5185], [-0.937, -7553], [-0.905, -10048], [-0.873, -12509], [-0.841, -14675], [-0.808, -16108], [-0.776, -16888], [-0.744, -17479], [-0.712, -17979], [-0.68, -18411], [-0.647, -18788], [-0.615, -19123], [-0.583, -19422], [-0.551, -19689], [-0.518, -19929], [-0.454, -20337], [-0.422, -20512], [-0.357, -20807], [-0.293, -21041], [-0.228, -21221], [-0.164, -21352], [-0.132, -21400], [-0.067, -21465], [-0.003, -21488], [0.062, -21469], [0.126, -21408], [0.19, -21304], [0.223, -21235], [0.287, -21059], [0.352, -20830], [0.416, -20541], [0.448, -20371], [0.513, -19969], [0.545, -19735], [0.577, -19473], [0.609, -19180], [0.642, -18852], [0.674, -18483], [0.706, -18062], [0.738, -17576], [0.77, -17005], [0.803, -16282], [0.835, -15001], [0.867, -12938], [0.899, -10506], [0.932, -7999], [0.964, -5600], [0.996, -3434], [1.028, -1649], [1.06, -448], [1.093, -23], [1.125, 0], [6.442, 0]]
reproduce:
  command: null
  files:
    - path: "findings/code/validated-planets-batch-016-part-2/folded_light.csv"
      label: "The numbers in the chart"
    - path: "findings/code/validated-planets-batch-016-part-2/catalog.csv"
      label: "All planets on this page"
    - path: "findings/code/validated-planets-batch-016-part-2/prior_sources.csv"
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
  sources: ["118 pairs of a star and a red dwarf with orbits from speeds (Triaud et al. 2017)", "DataCite", "Europe PMC", "Keck Observatory Archive", "a list of stars with radial velocities from a repository on GitHub (lfinnerty/RVfitting, rv_systems.txt)", "published catalogues at VizieR", "repositories of planet searches on GitHub", "surveys and catalogues of double and variable stars at VizieR (GALAH, APOGEE, RAVE, LAMOST, SB9, WDS, VSX, GCVS and six more)", "tables of ExoFOP", "tables of the NASA Exoplanet Archive", "the Canadian Astronomy Data Centre (spectra of CFHT, Gemini, HST and JWST)", "the ExoFOP page of the star", "the Extrasolar Planets Encyclopaedia", "the auto-fpp catalogue", "the code search of GitHub", "the deposits on Zenodo about TESS, Kepler and K2 planets, with the files attached to those since 2024 (up to 20 MB each)", "the full-text search of HAL", "the full-text search of the NASA Technical Reports Server", "the mission's own searches of TESS (every dip that they found, candidate or not)", "the observing notes of ExoFOP", "the public spectroscopy archive of DACE (University of Geneva)", "the repository of Skydex", "the search of Zenodo", "the search of arXiv in titles and abstracts", "the submissions to Skydex, open and merged", "the tables at VizieR of the papers about planets and about TESS, Kepler and K2 (up to 30,000 rows each, and 120,000 where they are about candidates), and the titles of all its catalogues", "the tables of the RAVEN validation of TESS candidates (Lafarga et al. 2026)", "the texts of the papers on arXiv that treat many candidates of TESS, Kepler and K2, and the summaries of all others about these missions", "titles and abstracts of the Research Notes of the AAS, from Crossref", "variable stars and pairs of stars around it whose light can reach it, compared by period (VSX, Gaia DR3, ZTF, Prsa, Kostov and Kirk)"]
  result: "I found no earlier validation or refutation of these signals in these sources"
reported_to: "Zenodo, https://doi.org/10.5281/zenodo.25887610"
---

## Summary
I statistically validate 4 exoplanets around 4 stars using public light curves from the Transiting Exoplanet Survey Satellite (TESS), together with Gaia data. Each has false-positive probability (FPP) below 1.5 percent and nearby false-positive probability (NFPP) below 0.1 percent. The plot shows TOI-6120.01, and `catalog.csv` lists all values.

|Planet|Period (days)|Radius (Earth radii)|FPP|NFPP|
|---|---|---|---|---|
|TOI-3214.01|5.77603|13.75|0.0024 %|below 0.0001 %|
|TOI-3939.01|2.34665|10.96|0.022 %|below 0.0001 %|
|TOI-6120.01|2.13504|11.27|0.00042 %|below 0.0001 %|
|TOI-6154.01|2.30193|11.24|0.72 %|below 0.0001 %|

|Gaia mass limits|
|---|
|TOI-3214.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 20.14 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 4.89e-08.|
|TOI-3939.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 29.09 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 1.2e-05.|
|TOI-6120.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 16.68 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 5.2e-13.|
|TOI-6154.01. Because giant planets, brown dwarfs, and small stars overlap in size above 8 Earth radii, transit odds alone cannot separate them. Using Gaia DR4 epoch radial velocities on a circular orbit (with host-star mass at +1σ), I place a 3σ upper mass limit below 30 Jupiter masses, within the NASA Exoplanet Archive planetary ceiling, though above the 13 Jupiter-mass IAU deuterium-burning boundary, and report the residual probability of a heavier or eccentric companion. The limit is 29.11 Jupiter masses. Including eccentric orbits, the probability of at least 30 Jupiter masses is 0.0005.|

## Method
Periods were settled blind by jointly modelling periodic dips, single dips, and stellar baselines, checked by a second likelihood-ratio search. In a blind test on 2,000 stars with planted planets, 1 of 1,643 recovered periods was wrong. In another blind test my rules stopped the false giants, but they stop many real ones too (see RULES.md in each star folder). I fitted quadratic limb-darkened transits, localized each dip on pixel images, and ran TRICERATOPS (a statistical validation program) with Gaia limits on unseen companions. A search of 30 public archives for every star and 3 more for some stars on 2026-12-30 found no prior validation (`prior_sources.csv`). I count each archive group once for the stars in this page. On each star page I count its searches separately.

## Not established
I did not measure planet masses. Statistical validation is not dynamical confirmation. This work is not journal-refereed. I used no high-resolution images or spectra from observers (Exoplanet Follow-up Observing Program, ExoFOP). An unseen companion star could change a planet's radius or refute a validation. Summing individual FPP values predicts 0.01 false positives here. With public TRICERATOPS alone, 3 of the 4 planets pass both limits. The other 1 also needs Gaia's limits on unseen companions. TOI-6154.01 passes below 1.5 percent only through an unpublished step that checks Gaia epoch positions for orbits of unseen companions.

## Credit
Public data come from the TESS mission and Gaia.
I found candidate listings from 1 earlier source; each is named in `catalog.csv`. The planet pages distinguish detections from candidate listings. Gaia data: European Space Agency Gaia Data Processing and Analysis Consortium. Licence: CC BY 4.0 (results); MIT (code).

## Reproducing it
All code, star folders, and input tables are archived at https://doi.org/10.5281/zenodo.25887610. The linked GitHub commit holds the code, star folders, and `catalog.csv`.

## Use of AI
Claude (Anthropic), Gemini (Google) and Codex (OpenAI) worked on the derivations, wrote and tested the programs, and drafted the text. Fixed programs with published rules decided every result; no AI model decides on a planet. The method was derived mathematically. Several AI agents then checked the derivation, the programs and the results independently of each other. I did not rerun the code or work through the steps in person. Equations and sources: [basis.json](https://github.com/dlab-anton/validated-exoplanets/blob/6a8fb9e58d4616a33c0b81232b4d9bbf9bca26b1/programs/4209a4bd0966/src/astronomy/basis.json).

Written in the format that Askully suggests (askully.org).

Version 1.0.0, updated 2027-01-02: batch 16: 4 validated planets added or updated. Each batch has its own Zenodo record; full history is in the repository log.
