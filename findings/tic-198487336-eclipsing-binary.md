---
id: tic-198487336-eclipsing-binary
name: TIC 198487336
short_description: An eclipsing pair of stars in Draco with an orbit of 2.50 days
claim: The star TIC 198487336 (Tmag 12.2) is an eclipsing pair with an orbit of 2.49692 days. It dims by about 11%, with a second dip of about 2% half an orbit later, in eight TESS sectors, and Gaia DR4 spectra show the brighter star moving in step with the eclipses. It was already known as an eclipsing system. Eclipses by Appointment confirmed it in November 2026, with either this orbit or twice this, and EMONT (Montes 2026) lists it at twice. The second dip and the spectra settle it.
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
coords: {ra_deg: 195.160512, dec_deg: 74.579748, epoch_mjd: null}
identifiers: [TIC 198487336, Gaia DR4 1691722957162638464, Gaia DR3 1691722957162638464]
summary_rows:
- {label: orbit, value: 2.49692 days (+/- 0.00001), dim: mid-eclipse BJD 2459559.1518 (+/- 0.001)}
- {label: eclipses, value: "about 11%, then about 2%", dim: "half an orbit apart; TESS sectors 15, 20, 40, 41, 47, 48, 74 and 75"}
- {label: velocity swing, value: "K = 66 +/- 3 km/s", dim: brighter star; 35 of 44 Gaia DR4 visits}
- {label: listed before, value: Eclipses by Appointment R1256, dim: "2.496916 days or twice that, not decided; public since 23rd November 2026"}
- {label: also listed, value: "EMONT V97939 (Montes 2026)", dim: "with an orbit of 4.9958 days, twice ours"}
- {label: already flagged, value: Kostov et al. 2025 table 2, dim: automated and unchecked; no period given}
viewer_data:
  export_pill: P = 2.49692 d
  plot:
    mode: phase
    title: 'TIC 198487336: TESS brightness around each of the two eclipses'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: 'Main eclipse'
      color: '#1d4ed8'
      style: points
      points:
      - [-5.83, 0.9987, 0.0008]
      - [-5.41, 1.0005, 0.0009]
      - [-4.98, 0.9991, 0.0008]
      - [-4.58, 0.9986, 0.0008]
      - [-4.21, 0.9999, 0.0010]
      - [-3.83, 0.9994, 0.0011]
      - [-3.42, 1.0011, 0.0012]
      - [-2.98, 1.0003, 0.0011]
      - [-2.58, 1.0002, 0.0012]
      - [-2.21, 1.0004, 0.0012]
      - [-1.83, 1.0016, 0.0015]
      - [-1.42, 0.9915, 0.0013]
      - [-0.98, 0.9558, 0.0020]
      - [-0.58, 0.9141, 0.0016]
      - [-0.21, 0.8933, 0.0015]
      - [0.17, 0.8884, 0.0019]
      - [0.59, 0.9147, 0.0018]
      - [1.02, 0.9599, 0.0022]
      - [1.42, 0.9933, 0.0017]
      - [1.79, 1.0012, 0.0012]
      - [2.18, 1.0006, 0.0015]
      - [2.58, 1.0012, 0.0014]
      - [3.02, 1.0011, 0.0013]
      - [3.41, 1.0002, 0.0017]
      - [3.79, 1.0005, 0.0015]
      - [4.18, 1.0004, 0.0016]
      - [4.59, 1.0009, 0.0013]
      - [5.02, 1.0004, 0.0010]
      - [5.41, 1.0009, 0.0017]
      - [5.80, 1.0013, 0.0011]
    - label: 'Second eclipse, half an orbit later'
      color: '#ea580c'
      style: points
      points:
      - [-5.82, 1.0013, 0.0008]
      - [-5.40, 1.0007, 0.0008]
      - [-4.97, 1.0017, 0.0009]
      - [-4.58, 1.0019, 0.0010]
      - [-4.21, 1.0015, 0.0011]
      - [-3.82, 1.0002, 0.0011]
      - [-3.40, 1.0002, 0.0012]
      - [-2.97, 1.0007, 0.0011]
      - [-2.58, 1.0010, 0.0011]
      - [-2.21, 1.0021, 0.0011]
      - [-1.82, 1.0000, 0.0013]
      - [-1.40, 0.9986, 0.0012]
      - [-0.97, 0.9943, 0.0011]
      - [-0.58, 0.9877, 0.0013]
      - [-0.21, 0.9859, 0.0012]
      - [0.18, 0.9841, 0.0012]
      - [0.60, 0.9875, 0.0012]
      - [1.03, 0.9950, 0.0010]
      - [1.42, 1.0000, 0.0011]
      - [1.80, 1.0019, 0.0011]
      - [2.18, 1.0005, 0.0013]
      - [2.60, 1.0000, 0.0011]
      - [3.03, 0.9999, 0.0011]
      - [3.42, 1.0005, 0.0012]
      - [3.80, 1.0004, 0.0011]
      - [4.18, 0.9995, 0.0012]
      - [4.59, 1.0005, 0.0010]
      - [5.02, 1.0012, 0.0009]
      - [5.42, 1.0004, 0.0010]
      - [5.80, 1.0002, 0.0009]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-198487336-eclipsing-binary/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-198487336-eclipsing-binary/velocities.csv, label: 'The velocity of the brighter star at each usable Gaia visit'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra and photometry (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic); confirmed as eclipsing first in Eclipses by Appointment (Snowstar38 on GitHub), listed in the EMONT catalogue by Jose Montes, and first flagged by the automated search of Kostov et al. 2025'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 15, 20, 40, 41, 47, 48, 74 and 75; Gaia DR4', usage_rules: Public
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
  - EMONT catalogue of 100,000 eclipsing binaries (Montes 2026, Zenodo 24886983) (added after first publication)
  - Eclipses by Appointment, a public catalogue on GitHub by Snowstar38, and about 165 other public GitHub projects (added after first publication)
  - The whole VizieR library (Harvard copy), searched by position
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: "Eclipses by Appointment has the star as R1256, a confirmed eclipsing system added on 23rd November 2026. It gives a period of 2.496916 days, and says that twice that, 4.993832 days, was also possible because no second dip had been found. The EMONT catalogue, published on Zenodo in early December 2026, lists the star as EMONT V97939, an eclipsing binary with a period of 4.995799 days from TESS data. That's twice the orbit given here. Kostov et al. 2025 list the star in table 2, their automated list of about 870,000 stars with possible eclipses.
    That table gives no period and the star was not vetted. Gaia DR4's automatic classifier has it as a variable star of the spotted, Sun-like kind (class SOLARLIKE), not as eclipsing. ALeRCE sorts its ZTF alerts by computer as a periodic star, without a settled type. The alerts are ZTF18acdwast, ZTF19adakfak and ZTF19aanbnan. TEQUILA notes a brightness change at this position, with no type or period. No other list we checked has it as an eclipsing star with a period. SIMBAD has no entry for it."
reported_to: Nowhere else
---

## Plain-language summary

A star a little like the Sun and a fainter companion circle each other every two and a half days in Draco. We see the orbit almost edge-on, so each passes in front of the other once a lap. When the brighter star is partly covered the light drops by about a ninth, for just under three hours. Half a lap later there's a much smaller dip of about 2%.

We weren't the first to find this pair. Eclipses by Appointment, a public catalogue kept on GitHub by Snowstar38, confirmed the eclipses on 23rd November 2026. It gave our orbit, but couldn't rule out one twice as long. Jose Montes also listed the pair in the EMONT catalogue, published in early December 2026, at twice our orbit. Before both, an automated search by Kostov and colleagues flagged the star in 2025, among about 870,000 others that nobody had checked individually, and the ZTF survey has sent out automatic alerts about it. What we add is the shallow second dip, which settles the length of the orbit, and seeing the brighter star move in step with it.

## Methods

We searched TESS full-frame images for repeating dips, then measured this star in eight TESS sectors (15, 20, 40, 41, 47, 48, 74 and 75, from 2019 to 2024). We measured the main and second dips separately, and compared the sectors. We also matched a Sun-like star's spectrum to each of the star's 44 Gaia DR4 epoch spectra to get the brighter star's speed. 35 of them were clear enough to use, and those are in the velocity file.

## Results

The main dips are about 11% deep in half-hour averages, last just under three hours and come every 2.4969 days. A second dip of about 1.7% sits halfway between them, to within a few minutes. Two unequal dips evenly spaced like that settle the length of the orbit, and suggest that it's close to circular. The measured depth of the main dip stays between about 11% and 12% across the data.

The Gaia spectra agree. The brighter star moves back and forth at 66 km/s, give or take 3, passing through its middle speed at the eclipses, as it should. The 2.4969-day orbit fits far better than twice that length, and better than any of 200 other lengths picked at random, though the closest of those came near. Gaia's own brightness measurements include one point taken during an eclipse, about 12% fainter than normal. Together these show that the dimming belongs to this star and not a neighbour.

## Discussion

We haven't given masses, because the fainter star's lines are too weak in Gaia's spectra to follow with any confidence. The brighter star's speed comes from a simple model with one line pattern, so the true uncertainty may be a little larger than the figure given. Better spectra that show both stars, and a proper light curve model, would give good masses and sizes.

## Corrections

- 29th December 2026: the type of claim was changed from "new discovery" to "confirmation", because an automated list (Kostov et al. 2025) had already flagged this star as possibly eclipsing. We also added that Gaia DR4's automatic classifier has it as a different kind of variable star. The measurements haven't changed.
- 29th December 2026: we've added that the EMONT catalogue (Montes 2026) already listed this star as an eclipsing pair, with a period of 4.9958 days. We missed it when we first checked, so our statement that no list gave a period was wrong. Our orbit is still 2.4969 days, for the reasons given under Results.
- 29th December 2026: we've added that Eclipses by Appointment had already confirmed this pair on 23rd November 2026, with either our orbit or one twice as long. We missed it when we first checked. The measurements haven't changed.
