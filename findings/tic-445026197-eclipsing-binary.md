---
id: tic-445026197-eclipsing-binary
name: TIC 445026197
short_description: An eclipsing pair of stars in Lynx with an orbit of 2.93 days
claim: The star TIC 445026197 (Tmag 12.4) is an eclipsing pair with an orbit of 2.92960 days. It dims by about 17%, with a second dip of about 3% half an orbit later, in four TESS sectors, and Gaia DR4 spectra show the brighter star moving in step with the eclipses. Automated lists had flagged the star before, but none we found calls it eclipsing with this orbit.
claim_type: confirmation
status: candidate
kind: eclipsing-binary
uat: [Eclipsing binary stars, Spectroscopic binary stars, Radial velocity]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: [dss2]
coords: {ra_deg: 119.86028, dec_deg: 59.208138, epoch_mjd: null}
identifiers: [TIC 445026197, Gaia DR4 1084249860923862912, Gaia DR3 1084249860923192960]
summary_rows:
- {label: orbit, value: 2.92960 days (+/- 0.00001), dim: mid-eclipse BJD 2459641.7251 (+/- 0.001)}
- {label: eclipses, value: "about 17%, then about 3%", dim: "half an orbit apart; TESS sectors 20, 47, 60 and 74"}
- {label: velocity swing, value: "K = about 40 km/s, as a lower limit", dim: brighter star; 26 of 49 Gaia DR4 visits}
- {label: already flagged, value: Kostov et al. 2025 table 2, dim: automated and unchecked; no period given}
viewer_data:
  export_pill: P = 2.92960 d
  plot:
    mode: phase
    title: 'TIC 445026197: TESS brightness around each of the two eclipses'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: 'Main eclipse'
      color: '#1d4ed8'
      style: points
      points:
      - [-5.78, 0.9975, 0.0022]
      - [-5.40, 0.9980, 0.0027]
      - [-5.02, 0.9983, 0.0021]
      - [-4.61, 0.9971, 0.0024]
      - [-4.19, 0.9965, 0.0024]
      - [-3.78, 0.9974, 0.0024]
      - [-3.39, 0.9964, 0.0024]
      - [-3.01, 0.9974, 0.0026]
      - [-2.61, 0.9963, 0.0016]
      - [-2.20, 0.9977, 0.0021]
      - [-1.78, 0.9978, 0.0015]
      - [-1.39, 0.9904, 0.0024]
      - [-1.01, 0.9454, 0.0056]
      - [-0.61, 0.8753, 0.0061]
      - [-0.20, 0.8326, 0.0050]
      - [0.22, 0.8335, 0.0032]
      - [0.61, 0.8782, 0.0065]
      - [0.99, 0.9341, 0.0057]
      - [1.40, 0.9890, 0.0021]
      - [1.80, 0.9983, 0.0015]
      - [2.22, 0.9963, 0.0018]
      - [2.60, 1.0001, 0.0014]
      - [2.99, 0.9986, 0.0015]
      - [3.40, 0.9983, 0.0014]
      - [3.80, 0.9998, 0.0014]
      - [4.21, 0.9980, 0.0013]
      - [4.61, 0.9991, 0.0015]
      - [5.00, 0.9987, 0.0014]
      - [5.40, 0.9991, 0.0008]
      - [5.80, 0.9983, 0.0012]
    - label: 'Second eclipse, half an orbit later'
      color: '#ea580c'
      style: points
      points:
      - [-5.81, 1.0023, 0.0013]
      - [-5.42, 1.0018, 0.0012]
      - [-5.00, 1.0034, 0.0009]
      - [-4.56, 1.0006, 0.0015]
      - [-4.19, 1.0032, 0.0014]
      - [-3.82, 1.0025, 0.0011]
      - [-3.43, 1.0014, 0.0011]
      - [-3.01, 1.0018, 0.0008]
      - [-2.57, 1.0013, 0.0016]
      - [-2.19, 1.0026, 0.0010]
      - [-1.82, 1.0022, 0.0009]
      - [-1.43, 1.0001, 0.0014]
      - [-1.01, 0.9895, 0.0014]
      - [-0.57, 0.9751, 0.0015]
      - [-0.19, 0.9685, 0.0011]
      - [0.18, 0.9685, 0.0008]
      - [0.57, 0.9740, 0.0010]
      - [0.99, 0.9911, 0.0015]
      - [1.43, 1.0008, 0.0010]
      - [1.82, 1.0010, 0.0008]
      - [2.18, 1.0018, 0.0008]
      - [2.56, 1.0008, 0.0006]
      - [2.99, 1.0003, 0.0006]
      - [3.43, 1.0003, 0.0012]
      - [3.82, 1.0010, 0.0007]
      - [4.18, 1.0016, 0.0008]
      - [4.56, 1.0012, 0.0006]
      - [4.99, 1.0013, 0.0008]
      - [5.43, 1.0004, 0.0010]
      - [5.82, 1.0017, 0.0007]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-445026197-eclipsing-binary/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-445026197-eclipsing-binary/velocities.csv, label: 'The velocity of the brighter star at each usable Gaia visit'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra and photometry (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic); first flagged by the automated search of Kostov et al. 2025'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 20, 47, 60 and 74; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-29'
  sources:
  - AAVSO VSX, live site, and the General Catalogue of Variable Stars
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), tables 1 to 4
  - TESS eclipsing binary lists of IJspeert et al. (2021 and 2024) and Prsa et al. (2022)
  - APOGEE double-lined binaries (Kounkel et al. 2021), which marks eclipsing pairs seen by TESS
  - ASAS-SN, ATLAS, ZTF, KELT and WISE variable star lists, and the Gavras et al. (2023) compilation
  - ALeRCE, which sorts ZTF alerts automatically, and the TEQUILA list of varying stars in TESS images (Ogunwale et al. 2025)
  - SIMBAD, South African mirror with data to April 2026
  - Gaia DR4 eclipsing binary and two-body orbit tables, and Gaia DR3 variability tables
  - Gaia DR4's automatic variable star classifier, in its main source table (added after first publication)
  - The rest of a set of 95 VizieR catalogues, searched by position. A search of the whole VizieR library kept breaking off for this star
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: "Kostov et al. 2025 list the star in table 2, their automated list of about 870,000 stars with possible eclipses.
    That table gives no period and the star was not vetted. Gaia DR4's automatic classifier has it as a variable star of the spotted, Sun-like kind (class SOLARLIKE), not as eclipsing. The ATLAS variable star list (Heinze et al. 2018) has it as an irregular variable, with a period of 2.985 days, and not as an eclipsing star. ALeRCE sorts its ZTF alerts by computer as a periodic star of some other type. The alerts are ZTF18aaappvn, ZTF20aaryelj, ZTF23absqhde and ZTF19aarzqch. TEQUILA notes a brightness change at this position, with no type or period. No list we checked has it as an eclipsing star with a period. SIMBAD has no entry for it."
reported_to: Nowhere else
---

## Plain-language summary

Two stars circle each other every 2.93 days in Lynx. We see the orbit almost edge-on, so each star passes in front of the other once a lap. When the brighter one is covered the light drops by about a sixth, for about two and a half hours. Half a lap later there's a much smaller dip of about 3%.

We weren't the first to notice something here. The ATLAS survey listed the star as an irregular variable in 2018, the ZTF survey has sent out hundreds of automatic alerts about it, and an automated search by Kostov and colleagues flagged it in 2025 among about 870,000 stars that nobody had checked individually. What we add is showing that it's an eclipsing pair, working out the orbit, and seeing the brighter star move in step with it.

## Methods

We searched TESS full-frame images for repeating dips, then measured this star in four TESS sectors (20, 47, 60 and 74, from 2020 to 2024). We measured the main and second dips separately, and compared the sectors. We also matched a Sun-like star's spectrum to each of the star's 49 Gaia DR4 epoch spectra to get the brighter star's speed. 26 of them were clear enough to use, and those are in the velocity file.

## Results

The main dips are about 17% deep in half-hour averages, last about two and a half hours and come every 2.9296 days. A second dip of about 3.4% sits halfway between them, to within a few minutes. Two unequal dips evenly spaced like that settle the length of the orbit, and suggest that it's close to circular. The measured depth of the main dip varies from about 15% to 19% between sectors. Part of that may be starspots, because the star's brightness also changes between eclipses, and part may be how light from nearby stars is taken away.

The Gaia spectra agree. The brighter star moves back and forth at about 40 km/s, passing through its middle speed at the eclipses, as it should. The 2.9296-day orbit fits better than twice that length, and better than any of 200 other lengths picked at random, though the closest of those came near. ZTF's sharper pictures from the ground also show this star about 0.15 to 0.2 magnitudes fainter at the predicted times, so the dimming belongs to it and not a neighbour.

## Discussion

We haven't given masses. The lines of the two stars are blended in most of Gaia's spectra, which makes the brighter star's speed look smaller than it is, and the fainter star's speed is too uncertain to use. Gaia also has unusual trouble pinning down this star's position (RUWE 14.1, where 1 is normal). That can mean a third star further out, though we haven't tested it. Better spectra would settle both questions.

## Corrections

- 29th December 2026: the type of claim was changed from "new discovery" to "confirmation", because an automated list (Kostov et al. 2025) had already flagged this star as possibly eclipsing. We also added that Gaia DR4's automatic classifier has it as a different kind of variable star. The measurements haven't changed.
