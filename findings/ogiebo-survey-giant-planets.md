---
id: ogiebo-survey-giant-planets
name: Ogiebo-2 (TIC 393946979)
batch_count: 48
short_description: 48 possible giant planets, most with a year of one to two days, around faint stars that TESS watched
claim: 48 transiting giant planet candidates with periods of 0.80 to 2.20 days around faint TESS stars (Tmag 13.5 to 15.4), from a search of 20,950,821 TGLC light curves in 43 camera fields. 37 are solid and 11 are weak. By our own estimate about 9 to 16 of the 48 are false.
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
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: 10" (about 8,000 AU at 801 pc)
coords:
  ra_deg: 211.795078
  dec_deg: 43.871131
  epoch_mjd: null
identifiers:
- TIC 393946979
- TIC 165157353
- TIC 440825607
- TIC 5672515
- TIC 388135363
- TIC 201041230
- TIC 116246863
- TIC 157365014
- TIC 155011790
- TIC 280787413
- TIC 103297660
- TIC 27909455
- TIC 314034330
- TIC 288128184
- TIC 154823289
- TIC 240795337
- TIC 162178540
- TIC 429693001
- TIC 190477090
- TIC 123449126
- TIC 444624846
- TIC 24790287
- TIC 88776521
- TIC 149395591
- TIC 155656686
- TIC 384880905
- TIC 289920797
- TIC 156784318
- TIC 400409254
- TIC 103654754
- TIC 257063503
- TIC 252953399
- TIC 10059391
- TIC 459766716
- TIC 252905402
- TIC 278858685
- TIC 14826370
- TIC 186384634
- TIC 115967979
- TIC 29289821
- TIC 73487492
- TIC 113955503
- TIC 145752521
- TIC 236960962
- TIC 171426934
- TIC 85461306
- TIC 76039948
- TIC 338166921
- Gaia DR4 1505354945981466496
summary_rows:
- label: lead object
  value: Ogiebo-2 · 1.26 ± 0.07 R♃ · P = 1.12015 d
  dim: G5 star, 801 pc · dip 2.55% · 27.5σ on the star itself in Gaia and ZTF · below 37 M♃ (3σ)
- label: sample
  value: 48 candidates · 0.86 to 1.63 R♃ · 0.80 to 2.20 d
  dim: 37 solid, 11 weak · Tmag 13.5 to 15.4 · 332 to 1,438 pc
- label: expected false
  value: about 9 of 48 (16 on cautious rates)
  dim: odds from Gaia, TESS and ZTF data with assumed rates; nobody outside the project has checked the method
- label: already reported
  value: 7 more finds left out of this batch
  dim: 5 by dhillonv10 on Skydex, 2 by jonathanbreitg on LessWrong
- label: paper
  value: alphaXiv 2612.ogiebo-survey-55-giant-planet-candidates
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 48 candidates · 0.8 to 2.2 d
  plot:
    mode: phase
    title: 'Ogiebo-2: TESS brightness around mid-transit, six sectors folded'
    x_label: Hours from mid-transit
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 12-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.898, 1.0007, 0.00133]
      - [-4.696, 1.00004, 0.00131]
      - [-4.503, 1.00049, 0.00123]
      - [-4.302, 0.99864, 0.00129]
      - [-4.101, 1.00047, 0.00132]
      - [-3.898, 1.00093, 0.00112]
      - [-3.696, 0.99997, 0.00126]
      - [-3.501, 1.00027, 0.0011]
      - [-3.302, 1.00067, 0.0011]
      - [-3.101, 1.00119, 0.00132]
      - [-2.898, 0.99987, 0.00115]
      - [-2.697, 1.0005, 0.00123]
      - [-2.503, 0.99988, 0.00111]
      - [-2.302, 1.00077, 0.00133]
      - [-2.101, 0.99942, 0.00111]
      - [-1.895, 0.99908, 0.00141]
      - [-1.696, 0.99767, 0.00132]
      - [-1.501, 0.99895, 0.00121]
      - [-1.301, 1.00116, 0.0013]
      - [-1.101, 0.99932, 0.00141]
      - [-0.899, 0.99302, 0.0014]
      - [-0.697, 0.98288, 0.00155]
      - [-0.502, 0.97738, 0.00138]
      - [-0.301, 0.97698, 0.00135]
      - [-0.101, 0.97517, 0.00134]
      - [0.102, 0.97724, 0.00164]
      - [0.303, 0.97614, 0.00149]
      - [0.497, 0.97907, 0.00139]
      - [0.697, 0.98403, 0.0016]
      - [0.899, 0.99401, 0.00158]
      - [1.102, 0.99916, 0.00133]
      - [1.304, 1.00174, 0.00129]
      - [1.497, 0.99967, 0.00134]
      - [1.697, 1.00153, 0.0012]
      - [1.899, 0.9993, 0.00134]
      - [2.101, 1.00096, 0.00125]
      - [2.303, 0.99953, 0.00144]
      - [2.496, 0.99864, 0.00112]
      - [2.697, 0.99827, 0.00131]
      - [2.899, 1.00256, 0.00139]
      - [3.101, 1.00134, 0.00135]
      - [3.303, 0.999, 0.00135]
      - [3.496, 0.99807, 0.00129]
      - [3.698, 0.99983, 0.0013]
      - [3.899, 1.00061, 0.00119]
      - [4.101, 1.00179, 0.00143]
      - [4.303, 0.99954, 0.00137]
      - [4.497, 1.00045, 0.00122]
      - [4.698, 0.99963, 0.00123]
      - [4.899, 1.00064, 0.00133]
reproduce:
  command: null
  files:
  - path: findings/code/ogiebo-survey-giant-planets/candidates.csv
    label: 'All 48 candidates: positions, periods, transit times, sizes, mass limits, odds and grade'
  - path: findings/code/ogiebo-survey-giant-planets/README.md
    label: What the columns mean
  repo: https://github.com/ogienet/ogiebo-survey/tree/f25b8c7b14c58903fefb029e26efd2a631e96074
  data_inputs: 'Public archives: TGLC light curves and TESScut images (MAST), Gaia DR4 epoch photometry and RVS spectra (ESA), ZTF DR23 (IRSA), LAMOST (VizieR). The paper lists every step.'
credit:
  observed_by: NASA TESS; TGLC light curves by Han and Brandt (2023); ESA Gaia; ZTF; LAMOST
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Ogiebo Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: NASA TESS
  release: TGLC light curves from full-frame images, sectors 1 to 55; TESScut images from later sectors; Gaia DR4; ZTF DR23
  usage_rules: Public archive data
known_check:
  date: '2026-12-24'
  sources:
  - NASA Exoplanet Archive (planets and TOI list) and ExoFOP community candidates
  - A merged list of 144,881 published TESS, K2 and Kepler signals from 1,081 sources
  - Skydex findings up to 2026-12-24 23:59 UTC, by TIC number and position
  - 'Zenodo: the text of all records that mention TESS planets, and 2,035 of their 2,055 data files (the other 20 could not be opened)'
  - arXiv and alphaXiv papers by TIC number
  - AAVSO VSX, and VizieR tables by star number and position
  - Planet Hunters TESS forum (Zooniverse Talk), by TIC number, on 2026-12-25
  result: 'None of the 48 is on any of these lists as a planet, candidate or eclipsing star. Seven other finds of the survey were already reported and are not claimed here: TIC 137479581, 308025598, 129864050, 405610537 and 154488592 (dhillonv10, Skydex) and TIC 233500698 and 233954563 (jonathanbreitg, LessWrong).'
reported_to: alphaXiv, 2026-12-24 (paper, not peer reviewed)
---

## Plain-language summary
We searched 21 million recordings of starlight and found 48 stars that dim at regular times, the way they would if a giant planet passed in front. Most of these planets would circle their star in one to two days, so close that some should be pulled out of round.

## Introduction
Giant planets with years this short are rare, and the known ones mostly circle bright stars. TESS has watched millions of fainter stars that few have searched, so they are a good place to look for more, and for planets that tides have stretched.

## Methods
A box search of TGLC light curves from 43 camera fields (sectors 14 to 26, 42 and 46) flagged 16,701 stars. Every signal had to repeat in at least two sectors, come from the star itself in Gaia DR4 and ZTF brightness histories (in TESS pictures for Ogiebo-22, 28 and 37, where Gaia and ZTF have too few points in the dip), and pass fixed tests on odd and even dips, second eclipses, color, shape, tides and Gaia spectra. Two more rounds of checks with separate code followed, plus a test on made-up planets and look-alikes.

## Results
48 unreported candidates remain, with radii of 0.86 to 1.63 Jupiters and periods of 0.80 to 2.20 days. The best is Ogiebo-2: a 1.26 Jupiter-radius companion on a 1.12-day orbit, seen as a 27.5σ dip on the star itself, with published LAMOST velocities that rule out a star as the companion. Ogiebo-41 has the shortest year, 19.1 hours. The full table is in [candidates.csv](findings/code/ogiebo-survey-giant-planets/candidates.csv).

## Discussion
These are candidates. No professional astronomer has reviewed them, none has a measured mass, and we expect about 9 to 16 of the 48 to be false. For the 11 weak ones, a pair of eclipsing stars hidden in the light could also explain the dip. Two or three spectra per star, taken at opposite points of the orbit, would expose a star or a brown dwarf. The search also missed 9 of 17 candidates that others had found in the same fields, so the list is far from complete. The method, all tests and the signals we set aside are in the [paper](https://www.alphaxiv.org/abs/2612.ogiebo-survey-55-giant-planet-candidates).

## Corrections
- 2026-12-26: the planet odds are worked out again with the final companion masses, corrected for an offset of the Gaia spectra. Before, they had used rougher masses from an earlier step. Most of them are lower than before. The number that we expect to be false rises from about 7 to 14 to about 9 to 16. No candidate was added or dropped, and no measurement has changed.
- 2026-12-25: wording only. For Ogiebo-22, 28 and 37 the test that the dip comes from the star itself used TESS pictures, not Gaia and ZTF. SIMBAD is no longer among the lists checked, because it was down on December 24. The Planet Hunters TESS forum was searched as well, and none of the 48 is there. "No astronomer" now says "no professional astronomer". No number has changed.
- 2026-12-24: first posted.
