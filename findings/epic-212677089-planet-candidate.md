---
id: epic-212677089-planet-candidate
name: "EPIC 212677089"
short_description: "Possible planet 2.3 times as wide as Earth, seen crossing a Sun-like star in 2015 and again in 2018."
claim: "K2 Campaigns 6 and 17 each show four transit-like dips of about 350 ppm in EPIC 212677089, on one 19.457-day ephemeris, which makes it a planet candidate of 2.34 (+0.19, -0.14) Earth radii. It is unconfirmed: the false-positive probability is 0.8% with Gaia DR4 stellar parameters and 1.7% with those of the TESS Input Catalog, and no earlier published report was found."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Transit photometry
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 203.336777
  dec_deg: -8.811795
  epoch_mjd: null
identifiers:
  - "EPIC 212677089"
  - "TIC 619354"
  - "Gaia DR3 3630045305620047872"
summary_rows:
  - label: Period
    value: "19.45718 (+0.00012, -0.00013) d"
    dim: "Joint MCMC fit of K2 Campaigns 6 and 17"
  - label: Mid-transit
    value: "BJD 2458187.2214 (+0.0040, -0.0043)"
    dim: "First event of Campaign 17"
  - label: Depth
    value: "349 ± 21 ppm"
    dim: "EVEREST, 8 transits; 346 ± 24 ppm in K2SFF"
  - label: Duration
    value: "5.17 (+0.23, -0.19) h"
    dim: "MCMC fit"
  - label: Radius
    value: "2.34 (+0.19, -0.14) Earth radii"
    dim: "Rp/Rs = 0.0184 (+0.0014, -0.0010); stellar radius 1.168 (+0.035, -0.029) from Gaia DR4; 2.28 with the TICv8 radius"
  - label: Signal strength
    value: "S/N 11.8 (2015), 12.7 (2018)"
    dim: "Blind Box Least Squares, each campaign alone, EVEREST; inverted curves reach 6.7 and 5.5"
  - label: Equilibrium temperature
    value: "752 (+12, -13) K"
    dim: "Albedo 0.3, from the Gaia DR4 luminosity and mass"
  - label: False-positive probability
    value: "0.84 ± 0.15%"
    dim: "TRICERATOPS, 2016 speckle limits, Gaia DR4 star; 1.70 ± 0.23% with TICv8; validation needs less than 1.5%"
  - label: Host star
    value: "G = 13.77, 5868 K, 1.17 solar radii"
    dim: "Gaia DR4; 0.96 solar masses, RUWE 0.95, distance 757 ± 7 pc"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 6, 2015 (EVEREST), half-hour averages"
        points: [[-9.75, 97.6, 91.0], [-9.25, -95.4, 78.8], [-8.75, 104.4, 78.8], [-8.25, -109.4, 78.8], [-7.75, 136.7, 91.0], [-7.25, 63.3, 91.0], [-6.75, 28.7, 111.5], [-6.25, -100.1, 91.0], [-5.75, -46.9, 78.8], [-5.25, -48.8, 78.8], [-4.75, -115.0, 78.8], [-4.25, -30.0, 78.8], [-3.75, -265.2, 91.0], [-3.25, 47.9, 70.5], [-2.75, 0.9, 78.8], [-2.25, -267.9, 78.8], [-1.75, -273.8, 78.8], [-1.25, -245.0, 78.8], [-0.75, -254.9, 78.8], [-0.25, -439.8, 78.8], [0.25, -324.7, 91.0], [0.75, -387.6, 78.8], [1.25, -406.4, 78.8], [1.75, -422.3, 91.0], [2.25, -237.9, 78.8], [2.75, 14.2, 78.8], [3.25, 120.5, 78.8], [3.75, 37.1, 78.8], [4.25, 143.5, 78.8], [4.75, 92.6, 70.5], [5.25, -14.5, 78.8], [5.75, -54.3, 91.0], [6.25, -23.0, 78.8], [6.75, 245.6, 78.8], [7.25, 35.6, 91.0], [7.75, 62.4, 78.8], [8.25, 28.6, 78.8], [8.75, 45.3, 78.8], [9.25, -19.9, 91.0], [9.75, 85.0, 111.5]]
      - label: "K2 Campaign 17, 2018 (EVEREST), half-hour averages"
        points: [[-9.75, -149.3, 92.7], [-9.25, 138.7, 80.3], [-8.75, 44.2, 113.6], [-8.25, 79.8, 80.3], [-7.75, -44.3, 92.7], [-7.25, -74.7, 80.3], [-6.75, 152.8, 80.3], [-6.25, -117.0, 80.3], [-5.75, -29.3, 92.7], [-5.25, -6.1, 80.3], [-4.75, 94.3, 80.3], [-4.25, -59.1, 80.3], [-3.75, 44.8, 113.6], [-3.25, 265.8, 92.7], [-2.75, -29.6, 80.3], [-2.25, -336.1, 80.3], [-1.75, -269.5, 80.3], [-1.25, -446.3, 80.3], [-0.75, -373.4, 80.3], [-0.25, -371.4, 80.3], [0.25, -442.9, 92.7], [0.75, -391.7, 80.3], [1.25, -258.0, 80.3], [1.75, -322.7, 80.3], [2.25, -337.7, 92.7], [2.75, 18.9, 92.7], [3.25, 80.2, 80.3], [3.75, -114.5, 80.3], [4.25, -59.3, 80.3], [4.75, -112.1, 80.3], [5.25, -33.8, 80.3], [5.75, -69.0, 80.3], [6.25, -120.2, 92.7], [6.75, -97.9, 80.3], [7.25, 122.1, 92.7], [7.75, -66.0, 92.7], [8.75, 106.9, 80.3], [9.25, -13.5, 71.8], [9.75, 195.8, 92.7]]
reproduce:
  command: "python findings/code/epic-212677089-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-212677089-planet-candidate/check_signal.py
      label: Recovers the signal in each campaign, inverted-curve controls and depths from the public light curves
    - path: findings/code/epic-212677089-planet-candidate/folded_light_curve.csv
      label: Folded light curve of each campaign
    - path: findings/code/epic-212677089-planet-candidate/transit_depths.csv
      label: Depth of each transit in both light curves
  repo: null
  data_inputs: "EVEREST v2 and K2SFF light curves and target pixel files of Campaigns 6 and 17 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "EVEREST (Luger et al. 2018) and K2SFF (Vanderburg & Johnson 2014) light curves; search, transit fit and checks run by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "K2"
  release: "EVEREST v2, K2SFF v1, Gaia DR3, Gaia DR4"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-28"
  sources: ["NASA Exoplanet Archive (K2 planets and candidates, K2 names)", "ExoFOP", "International Variable Star Index", "Pope et al. 2016", "Barros et al. 2016", "Petigura et al. 2018", "Mayo et al. 2018", "Crossfield et al. 2018", "Kruse et al. 2019", "de Leon et al. 2021", "Christiansen et al. 2022", "occulta candidate catalogue (Aggarwal 2026, Zenodo 24440416)", "web search", "Skydex"]
  result: "No earlier report of a transit signal for this star was found in these sources. ExoFOP lists no candidate for it, but it holds WIYN/DSSI speckle images taken on 2016-04-22 (observer: Everett) with no companion detected, and Campaign 6 light-curve files uploaded by another team. Such imaging is usually taken for planet candidates, so another group probably flagged the star in 2016 without publishing. The full list of signals examined by Dattilo et al. 2019, SIMBAD and ADS full text were not searched."
reported_to: null
---

## Plain-language summary

A star much like the Sun, about 2,500 light-years away, dims by about 0.035% for five hours every 19.5 days. It did so four times in 2015 and four times in 2018, on the same schedule. A planet a little over twice as wide as Earth would do that, but other explanations are not fully excluded.

## Introduction

K2 observed this star twice, in Campaign 6 (2015) and Campaign 17 (2018). We found the signal in a search of all the public Campaign 17 light curves for repeated dips that had not been reported before, and then checked it in Campaign 6. We found no published candidate for this star, but it was not unknown to other groups: ExoFOP holds high-resolution images of it from April 2016, a kind of observation usually made for planet candidates.

## Methods

We ran a Box Least Squares search on each campaign by itself, in the EVEREST and K2SFF light curves, and on inverted copies as a control. We repeated the search on this star's own EVEREST data shuffled in one-day blocks with the transits removed (500 times per campaign), folded other stars at the same times, and tested in the pixels where the light is lost. Transit parameters come from an MCMC fit to both EVEREST curves together. We computed the false-positive probability with TRICERATOPS, using the 880 nm limits of the 2016 speckle images and real Gaia DR3 stars as the background population. The attached script repeats the searches, the inverted controls and the depths; the shuffled-data, pixel, comparison-star, MCMC and false-positive steps are not included in it.

## Results

Each campaign alone gives the same period as its strongest signal, in both light curves.

| Test | C6 EVEREST | C6 K2SFF | C17 EVEREST | C17 K2SFF |
|---|---|---|---|---|
| Blind-search period (d) | 19.458 | 19.461 | 19.457 | 19.454 |
| S/N, real / inverted | 11.8 / 6.7 | 9.1 / 6.8 | 12.7 / 5.5 | 9.1 / 7.7 |
| Mean depth (ppm) | 347 ± 29 | 361 ± 35 | 350 ± 29 | 333 ± 32 |
| Depth at phase 0.5 (ppm) | -11 ± 25 | -41 ± 31 | -18 ± 30 | -17 ± 33 |

The shuffled data reach at most S/N 7.5 in Campaign 6 and 6.6 in Campaign 17. Alternate transits have the same depth within the errors (321 ± 29 and 375 ± 29 ppm in EVEREST). In both campaigns the light is lost in the pixels of the star, and no Gaia DR3 source lies within 51". Folded at the same times, 330 other stars of Campaign 17 reach at most 3.5 sigma, against 9.6 for this star; 110 of them observed in Campaign 6 reach at most 6.3, against 9.9.

The false-positive probability is 0.84 ± 0.15% with the stellar parameters of Gaia DR4, nearly all of it for a planet that transits an unseen companion of the star. The result depends mostly on the stellar mass: with the DR4 radius and the higher TICv8 mass it is 1.58 ± 0.19%, and with all the TICv8 values 1.70 ± 0.23%. It becomes 2.6 ± 0.7% with the EPIC catalogue, whose star is smaller. Gaia DR4 shows no sign of a second star: its astrometric error indicator (RUWE) is 0.95 and the source is not in the tables of non-single stars or eclipsing binaries.

## Discussion

The repetition in two campaigns more than two years apart, with the star on different pixels, makes an instrumental origin unlikely. With Gaia DR4 the false-positive probability is below the 1.5% usually asked for validation, but it crosses that limit when an older catalogue is used for the star, so this remains a candidate. The dips deepen through Campaign 6 (63 ± 26 ppm per transit in EVEREST, 104 ± 31 in K2SFF) for an unknown reason; Campaign 17 does not show this. The errors of the Gaia DR4 stellar parameters are the formal ones of the catalogue; those of the TICv8 radius, mass and luminosity are our assumption. New transits can be predicted to within about 40 minutes in 2027; one falls at BJD 2461533.857 ± 0.025 (2027 May 11, about 08:30 UT).

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.

## Corrections

- 2026-12-28: stellar parameters changed from TICv8 to Gaia DR4. The radius goes from 2.28 to 2.34 Earth radii, the equilibrium temperature from 731 to 752 K, the distance from 764 to 757 pc, and the false-positive probability from 1.70% to 0.84%. The period, epoch, depth and duration did not change. The occulta catalogue was added to the literature check; the star is not in it.
