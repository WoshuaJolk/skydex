---
id: epic-212761920-planet-candidate
name: "EPIC 212761920"
short_description: "Possible planet 2.2 times as wide as Earth, circling a Sun-like star every 11.9 days."
claim: "K2 Campaign 17 shows a transit-like dip of about 290 ppm in EPIC 212761920 every 11.94 days (six events), which makes it a planet candidate of 2.19 (+0.18, -0.16) Earth radii. It is unconfirmed, no earlier published report was found, and no false-positive probability has been computed."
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
  ra_deg: 201.5369
  dec_deg: -6.6463
  epoch_mjd: null
identifiers:
  - "EPIC 212761920"
  - "TIC 179011901"
  - "Gaia DR3 3631497794840012928"
summary_rows:
  - label: Period
    value: "11.9393 ± 0.0021 d"
    dim: "K2 Campaign 17, MCMC fit"
  - label: Mid-transit
    value: "BJD 2458180.972 (+0.008, -0.006)"
    dim: "First observed event"
  - label: Depth
    value: "290 ± 25 ppm"
    dim: "EVEREST, 6 transits; 308 ± 29 ppm in K2SFF, 5 transits"
  - label: Duration
    value: "3.57 (+0.24, -0.28) h"
    dim: "MCMC fit"
  - label: Radius
    value: "2.19 (+0.18, -0.16) Earth radii"
    dim: "Rp/Rs = 0.0169 (+0.0011, -0.0010); 5% stellar radius error assumed"
  - label: Signal strength
    value: "S/N 12.7 (EVEREST), 11.0 (K2SFF)"
    dim: "Blind Box Least Squares; inverted curves reach 8.6 and 9.8"
  - label: Equilibrium temperature
    value: "780 (+100, -60) K"
    dim: "Albedo 0.3"
  - label: Host star
    value: "G = 13.16, 5764 K, 1.19 solar radii"
    dim: "Gaia DR3 and TICv8; RUWE 0.97, parallax 1.743 ± 0.015 mas"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "K2 Campaign 17 (EVEREST), half-hour averages"
        points: [[-9.75, -29.6, 59.5], [-9.25, -92.1, 59.5], [-8.75, -199.3, 66.6], [-8.25, -120.6, 54.3], [-7.75, 65.4, 59.5], [-7.25, -70.5, 59.5], [-6.75, 9.3, 59.5], [-6.25, -76.7, 59.5], [-5.75, -22.1, 59.5], [-5.25, -76.1, 66.6], [-4.75, -36.8, 66.6], [-4.25, -53.6, 54.3], [-3.75, -1.0, 50.3], [-3.25, 12.7, 54.3], [-2.75, -61.0, 54.3], [-2.25, 1.0, 54.3], [-1.75, -144.1, 59.5], [-1.25, -171.2, 59.5], [-0.75, -388.3, 66.6], [-0.25, -347.3, 54.3], [0.25, -318.8, 54.3], [0.75, -343.7, 54.3], [1.25, -324.9, 59.5], [1.75, -127.0, 54.3], [2.25, -38.7, 50.3], [2.75, 59.0, 59.5], [3.25, -101.7, 54.3], [3.75, -32.1, 59.5], [4.25, -39.8, 66.6], [4.75, -22.3, 59.5], [5.25, 19.9, 59.5], [5.75, 62.2, 54.3], [6.25, -45.4, 59.5], [6.75, -13.1, 59.5], [7.25, 29.3, 59.5], [7.75, 28.4, 59.5], [8.25, 41.4, 50.3], [8.75, 23.0, 66.6], [9.25, 104.6, 50.3], [9.75, 1.4, 54.3]]
reproduce:
  command: "python findings/code/epic-212761920-planet-candidate/check_signal.py"
  files:
    - path: findings/code/epic-212761920-planet-candidate/check_signal.py
      label: Recovers the signal, inverted-curve control and depths from the public light curves
    - path: findings/code/epic-212761920-planet-candidate/folded_light_curve.csv
      label: Folded light curve
    - path: findings/code/epic-212761920-planet-candidate/transit_depths.csv
      label: Depth of each transit in both light curves
  repo: null
  data_inputs: "EVEREST v2 and K2SFF light curves and target pixel file of Campaign 17 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "EVEREST (Luger et al. 2018) and K2SFF (Vanderburg & Johnson 2014) light curves; search, transit fit and checks run by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "K2"
  release: "EVEREST v2, K2SFF v1, Gaia DR3"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-28"
  sources: ["NASA Exoplanet Archive", "ExoFOP", "Crossfield et al. 2018 (Campaign 17 planet-candidate and eclipsing-binary tables)", "Planet Hunters Talk, Campaign 17 thread", "Marion Survey II", "web search", "Skydex"]
  result: "No earlier report of a transit signal for this star was found in these sources. ExoFOP lists no candidate or planet parameters, but it does hold WIYN/NESSI speckle images taken on 2019-06-21 (observer: Everett) with no secondary source detected. Such imaging is often taken for planet candidates, so the star may have been flagged before without publication. Table 5 (other variables) of Crossfield et al. was read only in part. SIMBAD and ADS full text were not searched."
reported_to: "not yet"
---

## Plain-language summary

A star much like the Sun, about 1,900 light-years away, dims by about 0.03% for three and a half hours every 11.9 days. A planet a little over twice as wide as Earth would do that, but other explanations are still open.

## Introduction

K2 observed this star only in Campaign 17 (2018). We searched the public light curves of all 34,398 targets of that campaign for repeated dips that had not been reported before. This star has no published candidate that we could find, but it was not unknown to other groups: ExoFOP holds high-resolution images of it from June 2019, a kind of observation often made for planet candidates.

## Methods

We ran a Box Least Squares search on the K2SFF light curves and checked the signal in the separately reduced EVEREST light curves and in the pixel data. As controls, we searched inverted copies of both curves, folded 259 other stars of the campaign at the same times, and ran the same free search on 281 random stars. Transit parameters come from an MCMC fit to the EVEREST curve. The attached script repeats the search, the inverted control and the depths; the pixel, comparison-star and MCMC steps are not included in it.

## Results

The 11.94-day period is the strongest in both light curves. Comparison stars folded at the same times reach at most 3.5 sigma, against 13.1 for this star in the same test.

| Test | EVEREST | K2SFF |
|---|---|---|
| Blind search S/N, real / inverted | 12.7 / 8.6 | 11.0 / 9.8 |
| Mean depth | 290 ± 25 ppm | 308 ± 29 ppm |
| Depth, alternate transits | 254 ± 34 / 331 ± 37 ppm | 372 ± 40 / 235 ± 42 ppm |
| Depth at phase 0.5 | 8 ± 23 ppm | 11 ± 24 ppm |

In the pixels, the light loss falls 0.1 pixel (0.4") from the star, and the depth stays the same in apertures of 5, 7 and 9 pixels (333, 333 and 342 ppm). The nearest Gaia neighbour is 9.7" away and 6.8 magnitudes fainter.

## Discussion

The margin over chance is modest: in K2SFF the inverted curve is almost as strong as the real one, and about 5% of the random stars gave an equally strong signal in a free search, though none passed all our checks. In EVEREST the dips deepen through the campaign (35 ± 15 ppm per transit), for an unknown reason, and K2SFF does not show this. The 2019 WIYN/NESSI speckle images on ExoFOP show no secondary source, which makes a blended companion less likely; one too close or too faint for them is not ruled out. A false-positive calculation that uses those images and a new transit observation would be the next tests.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
