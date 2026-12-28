---
id: maxwell-survey-small-planets
name: 'Maxwell Survey: 8 small planet candidates'
batch_count: 8
short_description: 8 possible small planets around orange dwarfs that Kepler watched. Five are smaller than Earth, and all are hot
claim: 8 transiting planet candidates around 8 orange dwarfs in four years of Kepler light, with radii of 0.63 to 1.22 Earth radii and periods of 1.15 to 17.7 days. As far as we know nobody had reported them as planets or candidates before. Three circle stars where NASA already lists a planet or a candidate. We call the evidence fair for these three and thin for the other five.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidates
uat:
- Exoplanets
- Transit photometry
- K dwarf stars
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
  scale_label: 10" (about 8,800 AU at 876 pc)
coords:
  ra_deg: 282.19563
  dec_deg: 47.10564
  epoch_mjd: null
identifiers:
- KIC 10120548
- KOI-4451
- KIC 10468885
- Kepler-1284
- KIC 8883231
- KIC 8821780
- KIC 9894073
- KIC 10904004
- KOI-2957
- KIC 8111356
- KIC 8522745
summary_rows:
- label: lead object
  value: Maxwell-135 b · 1.22 (+0.11, −0.12) R⊕ · P = 11.9516 d
  dim: orange dwarf KOI-4451, 4,960 K, 876 pc · 36 times the light that Earth gets · 100 transits, 7.7σ in the star's own noise
- label: sample
  value: 8 candidates · 0.63 to 1.22 R⊕ · 1.15 to 17.7 d
  dim: 3 fair, 5 thin · all from the first field of Kepler, 2009 to 2013
- label: test against noise
  value: 'limit 7σ · strongest of 75 signals in light turned upside down: 6.7σ'
  dim: with none of 75 above the limit, up to three false alarms among the 11 of the paper would still fit (95% confidence)
- label: their stars
  value: 3 of the 8 already have a planet or candidate on NASA's list
  dim: only 3.1% of the 29,188 stars that we searched have one
- label: already reported
  value: 3 more candidates of the paper are left out of this batch
  dim: Nicholas Hernandez had the signals of Maxwell-134 d, 140 c and 142 b first, in his public project Kepler, searched again (December 15 and 16, 2026)
- label: paper
  value: 'alphaXiv: The Maxwell Survey I, version 2'
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 8 candidates · 1.15 to 17.7 d
  plot:
    mode: phase
    title: 'Maxwell-135 b: Kepler brightness around mid-transit, 100 transits folded'
    x_label: Hours from mid-transit
    y_label: Change in brightness (parts per million)
    y_ref: 0
    series:
    - label: Kepler, our own light curve, binned
      color: '#1d4ed8'
      style: points
      points:
      - - -5.666
        - -36.2
        - 77.8
      - - -5.087
        - -76.7
        - 79.9
      - - -4.525
        - -6.2
        - 78.1
      - - -3.963
        - 136.2
        - 78.3
      - - -3.406
        - -64.1
        - 79.1
      - - -2.856
        - -41.2
        - 77.6
      - - -2.275
        - -87.6
        - 76.5
      - - -1.693
        - -172.4
        - 74.1
      - - -1.116
        - -408.2
        - 78.3
      - - -0.551
        - -311.5
        - 80.3
      - - -0.011
        - -120.0
        - 80.1
      - - 0.554
        - -242.1
        - 78.0
      - - 1.121
        - -235.5
        - 79.7
      - - 1.689
        - -8.7
        - 78.4
      - - 2.269
        - -68.9
        - 77.4
      - - 2.831
        - -90.7
        - 80.5
      - - 3.411
        - 34.0
        - 79.4
      - - 3.956
        - -137.8
        - 81.4
      - - 4.518
        - 42.5
        - 78.6
      - - 5.095
        - -38.7
        - 80.9
      - - 5.673
        - -21.6
        - 79.2
credit:
  observed_by: NASA Kepler; NASA Roman (pictures of the neighbors); ESA Gaia
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Maxwell Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: NASA Kepler
  release: Kepler light curves and target pixel files of quarters 1 to 17
  usage_rules: Public archive data
known_check:
  date: '2026-12-26'
  sources:
  - NASA's lists of signals from four runs of the Kepler pipeline, its list of candidates and the NASA Exoplanet Archive
  - ExoFOP, exoplanet.eu and the forums of Planet Hunters
  - Skydex findings by star number and position (2,592 entries on December 26, UTC)
  - Gaia Data Release 4 and the newer catalogs of VizieR
  - Full text of 16 papers on searches of the Kepler field, up to 2026
  - 'Public projects on GitHub: Kepler, searched again (Nicholas Hernandez), PlanetFinder (desenyon) and wonder (Krishiv Thakuria)'
  - Titles and summaries of the works on Zenodo, through the index of DataCite
  result: None of the 8 was found on these lists as a planet or candidate. The table of all stars in Caceres et al. (2019) has the period of Maxwell-139 b as the strongest of its star, and PlanetFinder had Maxwell-141 b as a raw signal at half its period. On Zenodo we could search only titles and summaries, and the files of 407 works from before December 25, and the newest searches do not always publish all of their signals.
reported_to: alphaXiv, 2026-12-26 (not peer reviewed)
reproduce:
  command: null
  files:
  - path: findings/code/maxwell-survey-small-planets/candidates.csv
    label: 'All 8 candidates: positions, periods, transit times, sizes, light, strengths, odds and grade'
  - path: findings/code/maxwell-survey-small-planets/README.md
    label: What the columns mean
  repo: null
  data_inputs: 'Public archives: Kepler light curves and pixels and Roman pictures of program 1087 (MAST), Gaia DR3 and DR4 (ESA), 2MASS, NASA Exoplanet Archive. Light curves, tables and programs: https://github.com/ogienet/maxwell-survey'
---

## Plain-language summary
Kepler watched the same patch of sky for four years, and many teams have searched its light. Close to the noise, we found eight more regular dips that look like small planets passing in front of their stars and that nobody had reported, as far as we know. Five of these planets would be smaller than Earth. All of them would be far too hot for liquid water.

## Introduction
This entry continues the [Marion Survey](https://skydex.org/marion-survey-small-planets) under a new name, and the numbers go on from Maxwell-134. It turns to orange dwarfs, stars a little smaller and cooler than the Sun, in the first field of Kepler.

## Methods
We searched the light of 29,188 stars for periods of up to 500 days, and then searched the same light upside down, where no signal can be a planet. All signals of both searches were measured again in the raw pixels. A second program, written by a separate instance of the AI model, compared the dips with 10,000 false clocks in the light of the same star. A signal had to reach 7σ in each of three ways to add up the light. Pictures of the Roman Space Telescope and Gaia's Data Release 4 show the neighbors of the stars, and TRICERATOPS gave the odds of an unseen companion.

## Results
Eleven signals pass. None of the 75 signals from the light turned upside down does, and the strongest of them stops at 6.7σ. Nicholas Hernandez had three of the 11 before us, Maxwell-134 d, 140 c and 142 b, in his public project [Kepler, searched again](https://github.com/nichher/kepler-searched-again). This batch holds the other eight. Five of the 11 circle stars where NASA already lists a planet or a candidate, although only 3.1% of the searched stars have one. The strongest of the eight is Maxwell-135 b. It has a period of 12 days, and its star, KOI-4451, has another candidate on NASA's list. The full table is in [candidates.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/maxwell-survey-small-planets/candidates.csv).

## Discussion
These are candidates close to the noise. No other telescope has seen them and no professional astronomer has reviewed them. Up to three of the 11 could still be noise. About two may circle an unseen companion of their star and be larger than listed. We set the limit of 7σ after we had seen the first results. Fifteen more signals stop just below it. By our count most of those are probably real as well, but we cannot tell which, so they have no number here. They are listed with the light curves and programs on [GitHub](https://github.com/ogienet/maxwell-survey), and all tests are in the [paper](https://www.alphaxiv.org/abs/2612.maxwell-survey-i-small-planets-kepler-orange-dwarfs).

## Corrections
- 2026-12-26: first posted.
- 2026-12-26, later: we learned that Nicholas Hernandez had three of the 11 signals before us, since December 15 and 16. The rows of Maxwell-134 d, 140 c and 142 b are gone, so the batch holds 8 instead of 11, and the plot now shows Maxwell-135 b. The credit is in version 2 of the paper, posted the same day, and in the table on GitHub. No measured number in the rows that are left has changed.
