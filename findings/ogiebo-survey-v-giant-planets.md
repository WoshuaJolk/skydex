---
id: ogiebo-survey-v-giant-planets
name: Ogiebo-90 (TIC 353778520)
batch_count: 33
short_description: 33 more possible giant planets, with years of two to eight days, around faint stars that TESS watched
claim: 33 transiting giant planet candidates with periods of 2.25 to 7.51 days around faint TESS stars (Tmag 13.5 to 15.0), from a search of 20,823,647 TGLC light curves in 42 camera fields for periods of 2.2 to 10 days. 27 are solid and 6 are weak. By our own cautious estimate about five of the 33 are not planets.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidates
uat:
- Hot Jupiters
- Transit photometry
- Exoplanet detection methods
- Surveys
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: 10" (about 13,500 AU at 1,349 pc)
coords:
  ra_deg: 276.440606
  dec_deg: 54.007162
  epoch_mjd: null
identifiers:
- TIC 353778520
- TIC 137906420
- TIC 155999126
- TIC 138874463
- TIC 341527387
- TIC 303456441
- TIC 357497707
- TIC 174098696
- TIC 333137862
- TIC 437763624
- TIC 159978636
- TIC 188894502
- TIC 194308862
- TIC 445029234
- TIC 440633924
- TIC 453368649
- TIC 441636652
- TIC 154452662
- TIC 270360270
- TIC 1100994390
- TIC 17859737
- TIC 85426205
- TIC 103581826
- TIC 198287643
- TIC 188775152
- TIC 159096082
- TIC 11736828
- TIC 194568575
- TIC 202621980
- TIC 57987662
- TIC 71214894
- TIC 457108515
- TIC 408598093
- Gaia DR4 2148991495055589504
summary_rows:
- label: lead object
  value: Ogiebo-90 · 1.20 ± 0.08 R♃ · P = 3.15102 d
  dim: 5,771 K star, 1,349 pc · dip 0.64% · 10.1σ on the star itself in Gaia and ZTF · below about 47 M♃ (3σ, from tides on the star and Gaia spectra)
- label: sample
  value: 33 candidates · 0.69 to 1.99 R♃ · 2.25 to 7.51 d
  dim: 27 solid, 6 weak · Tmag 13.5 to 15.0 · 346 to 1,975 pc
- label: expected false
  value: about five of 33 (cautious rates)
  dim: odds from Gaia, TESS and ZTF data with assumed rates; nobody outside the project has checked the method
- label: already reported
  value: 23 more signals left out of this batch
  dim: 5 in the Gaia DR4 lists, 4 by jonathanbreitg, 2 each by Benoit and Kim, 2 TESS Objects of Interest, 2 eclipsing stars of Kostov and others, 1 each by Aggarwal, Crockett, dhillonv10, Didh, Lastovka and others, and Salinas and others
- label: paper
  value: alphaXiv 2612.ogiebo-survey-v-33-giant-planet-candidates
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 33 candidates · 2.3 to 7.5 d
  plot:
    mode: phase
    title: 'Ogiebo-90: TESS brightness around mid-transit, 30 sectors folded'
    x_label: Hours from mid-transit
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 12-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-5.903, 0.99992, 0.00038]
      - [-5.698, 0.99967, 0.0004]
      - [-5.498, 1.00056, 0.00042]
      - [-5.298, 0.9994, 0.00039]
      - [-5.099, 1.00012, 0.00041]
      - [-4.903, 0.99937, 0.0004]
      - [-4.698, 1.00026, 0.0004]
      - [-4.498, 0.99972, 0.00038]
      - [-4.299, 1.00015, 0.00035]
      - [-4.099, 1.00045, 0.0004]
      - [-3.903, 1.00081, 0.00041]
      - [-3.698, 1.00041, 0.00041]
      - [-3.498, 0.99988, 0.0004]
      - [-3.298, 0.99929, 0.00041]
      - [-3.099, 1.00018, 0.00038]
      - [-2.904, 0.99979, 0.0004]
      - [-2.698, 0.99969, 0.00043]
      - [-2.498, 1.00011, 0.00038]
      - [-2.298, 1.00014, 0.00041]
      - [-2.099, 0.99917, 0.00044]
      - [-1.903, 0.99629, 0.0004]
      - [-1.697, 0.99483, 0.00039]
      - [-1.498, 0.99443, 0.00042]
      - [-1.299, 0.99414, 0.00043]
      - [-1.099, 0.99402, 0.00044]
      - [-0.903, 0.99425, 0.00038]
      - [-0.698, 0.9934, 0.0004]
      - [-0.498, 0.99338, 0.00043]
      - [-0.299, 0.9938, 0.00041]
      - [-0.098, 0.99408, 0.00041]
      - [0.097, 0.9942, 0.0004]
      - [0.303, 0.99359, 0.00042]
      - [0.501, 0.99348, 0.00039]
      - [0.701, 0.99375, 0.00039]
      - [0.902, 0.99365, 0.00042]
      - [1.097, 0.99459, 0.00042]
      - [1.303, 0.99394, 0.00042]
      - [1.502, 0.9945, 0.00041]
      - [1.701, 0.99503, 0.00039]
      - [1.901, 0.996, 0.00041]
      - [2.097, 0.99863, 0.00041]
      - [2.302, 1.00077, 0.00042]
      - [2.502, 0.9993, 0.00041]
      - [2.702, 0.99991, 0.00041]
      - [2.901, 0.99994, 0.00041]
      - [3.097, 1.00007, 0.0004]
      - [3.302, 0.99974, 0.00041]
      - [3.502, 1.00056, 0.00039]
      - [3.702, 1.00047, 0.00041]
      - [3.902, 1.0003, 0.00038]
      - [4.097, 1.00037, 0.00035]
      - [4.3, 1.0001, 0.00041]
      - [4.502, 0.99969, 0.0004]
      - [4.702, 1.00041, 0.0004]
      - [4.901, 1.00001, 0.00043]
      - [5.097, 1.00017, 0.00041]
      - [5.302, 1.00003, 0.00038]
      - [5.502, 0.9998, 0.00045]
      - [5.701, 1.00033, 0.0004]
      - [5.901, 0.99971, 0.0004]
reproduce:
  command: null
  files:
  - path: findings/code/ogiebo-survey-v-giant-planets/candidates.csv
    label: 'All 33 candidates: positions, periods, transit times, sizes, mass limits, odds and grade'
  - path: findings/code/ogiebo-survey-v-giant-planets/README.md
    label: What the columns mean
  repo: https://github.com/ogienet/ogiebo-survey
  data_inputs: 'Public archives: TGLC light curves and TESScut images (MAST), Gaia DR4 epoch photometry and RVS spectra (ESA), ZTF DR23 (IRSA). The paper lists every step.'
credit:
  observed_by: NASA TESS; TGLC light curves by Han and Brandt (2023); ESA Gaia; ZTF
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Ogiebo Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: NASA TESS
  release: TGLC light curves from full-frame images, sectors 1 to 55; TESScut images from later sectors; Gaia DR4; ZTF DR23
  usage_rules: Public archive data
known_check:
  date: '2026-12-26'
  sources:
  - NASA Exoplanet Archive (planets and TOI list) and ExoFOP community candidates
  - A merged list of 144,881 published TESS, K2 and Kepler signals from 1,081 sources
  - Skydex findings up to 2026-12-26 16:29 Pacific, by TIC and Gaia number
  - Planet Hunters TESS forum (Zooniverse Talk), by TIC number
  - 'Zenodo: files of 843 records up to December 23, and the star numbers and positions in the tables of 1,375 records from December 1 to 25. Newer records were not read'
  - Gaia DR4 transit candidates (Binnenfeld et al. 2026) and exoplanet candidates (Gaia Collaboration 2026)
  - The LessWrong post of jonathanbreitg (October 20, 2026)
  - AAVSO VSX and all VizieR tables within 5 arcseconds
  result: 'None of the 33 is on any of these lists as a planet, candidate or confirmed eclipsing star. Nine are among the 872,720 stars that a neural network of Kostov et al. (2025) flagged for dips, without periods or further checks. The AAVSO index lists Ogiebo-108 as a possible pulsating star and Ogiebo-109 as a rotating star, both from automatic Gaia classes. The ZTF alert ZTF18aarkekw lies on Ogiebo-90: six alerts on six nights between 2019 and 2023, three brighter and three fainter, at random points of the orbit. In 2,777 other ZTF measurements in green and red the star varies by about 1%, so we take them for faults of the image subtraction. Twenty-three other signals of this search were already reported and are not claimed here. The paper names all the finders.'
reported_to: alphaXiv, 2026-12-26 (paper, not peer reviewed)
---

## Plain-language summary
We went back to 20.8 million recordings of starlight and found 33 more stars that dim at regular times, the way they would if a giant planet passed in front. The planets would circle their stars in two to eight days. This is our third batch, after the [first](https://skydex.org/ogiebo-survey-giant-planets) and the [second](https://skydex.org/ogiebo-survey-iv-giant-planets).

## Introduction
Known hot Jupiters are most common at years of about three to five days. The first three parts of the Ogiebo Survey searched 43 camera fields but stopped at 2.2 days, so they passed over most of them. This part goes back to 42 of these fields and looks for years of 2.2 to 10 days.

## Methods
A box search of the TGLC light curves came first (sectors 14 to 26, 42 and 46). Every signal had to return in other TESS sectors, show up on the star itself in Gaia DR4 and ZTF brightness histories, and pass fixed tests on odd and even dips, second eclipses, color, shape, tides and Gaia spectra. Two more rounds of checks with separate code followed.

## Results
33 candidates remain, with radii of 0.69 to 1.99 Jupiters and periods of 2.25 to 7.51 days. The lead object, Ogiebo-90, is a 1.20 Jupiter-radius companion on a 3.15-day orbit, timed in 30 TESS sectors. Tides on its star and stacked Gaia spectra limit it to about 47 Jupiter masses (3σ). For 10 of the 33 these data exclude a star as the companion, if it circles the star we see. The full table is in [candidates.csv](findings/code/ogiebo-survey-v-giant-planets/candidates.csv).

## Discussion
These are candidates. No professional astronomer has reviewed them, none has a measured mass, and we expect that about five of the 33 are something else, perhaps more. For the six weak ones, a pair of eclipsing stars hidden in the light could also explain the dip. Two or three spectra per star, taken at opposite points of the orbit, would expose a star or a brown dwarf. In a test on 203 listed planets and candidates the search found 170, and 93 passed the cuts on the light curves, so the list is far from complete. The method, all tests and the signals we set aside are in the [paper](https://www.alphaxiv.org/abs/2612.ogiebo-survey-v-33-giant-planet-candidates).

## Corrections
- 2026-12-26: the planet odds are worked out again with the final companion masses, corrected for an offset of the Gaia spectra. Before, they had used rougher masses from an earlier step. Most of them are lower than before. No candidate was added or dropped, and no measurement has changed.
- 2026-12-26: first posted.
