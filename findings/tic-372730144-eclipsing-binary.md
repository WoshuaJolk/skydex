---
id: tic-372730144-eclipsing-binary
name: TIC 372730144
short_description: Two near-identical Sun-like stars in Leo Minor that eclipse each other, with a true orbit of 6.4 days
claim: The star TIC 372730144 (Tmag 11.3) is an eclipsing pair of near-identical Sun-like stars with an orbit of 6.4060 days. It dims by about 19% every half orbit in TESS sectors 21 and 48, and Gaia DR4 spectra show the lines of both stars moving in opposite directions at about 70 km/s. The public catalogue Eclipses by Appointment had already confirmed the eclipses and given the same orbit ten days before this page. Our addition is the speeds and masses of the two stars.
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
coords: {ra_deg: 152.382787, dec_deg: 38.097846, epoch_mjd: null}
identifiers: [TIC 372730144, Gaia DR4 802127409305817344, Gaia DR3 802127409305817344]
summary_rows:
- {label: orbit, value: 6.40605 days (+/- 0.00001), dim: mid-eclipse BJD 2459250.4393 (+/- 0.001)}
- {label: eclipses, value: "about 19% each", dim: "one every 3.2030 days; TESS sectors 21 and 48"}
- {label: velocity swing, value: "K = 68 +/- 6 and 72 +/- 3 km/s", dim: 22 Gaia DR4 visits; circular orbit assumed}
- {label: masses, value: "about 0.9 solar masses each (roughly +/- 0.1)", dim: estimates from the velocities}
- {label: listed before, value: Eclipses by Appointment R2689, dim: "same orbit, 6.40605 days; public since 19th December 2026"}
- {label: already flagged, value: Kostov et al. 2025 table 2 and Gaia DR4, dim: both automated; no period given}
viewer_data:
  export_pill: P = 6.40605 d
  plot:
    mode: phase
    title: 'TIC 372730144: TESS brightness around each of the two eclipses'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: 'First eclipse of each orbit'
      color: '#1d4ed8'
      style: points
      points:
      - [-6.84, 0.9997, 0.0005]
      - [-6.37, 1.0002, 0.0005]
      - [-5.93, 0.9996, 0.0005]
      - [-5.62, 0.9998, 0.0005]
      - [-5.21, 0.9996, 0.0005]
      - [-4.84, 1.0005, 0.0005]
      - [-4.37, 1.0001, 0.0005]
      - [-3.93, 0.9999, 0.0006]
      - [-3.59, 1.0003, 0.0005]
      - [-3.21, 1.0008, 0.0005]
      - [-2.84, 1.0001, 0.0005]
      - [-2.37, 0.9996, 0.0005]
      - [-2.00, 0.9930, 0.0029]
      - [-1.60, 0.9717, 0.0096]
      - [-1.18, 0.9192, 0.0041]
      - [-0.81, 0.8579, 0.0044]
      - [-0.40, 0.8219, 0.0053]
      - [0.00, 0.8073, 0.0029]
      - [0.40, 0.8187, 0.0066]
      - [0.82, 0.8627, 0.0091]
      - [1.19, 0.9113, 0.0090]
      - [1.60, 0.9702, 0.0057]
      - [2.00, 0.9966, 0.0020]
      - [2.40, 0.9996, 0.0007]
      - [2.82, 0.9997, 0.0005]
      - [3.19, 0.9989, 0.0006]
      - [3.60, 1.0000, 0.0005]
      - [4.00, 0.9998, 0.0008]
      - [4.40, 1.0010, 0.0007]
      - [4.82, 1.0004, 0.0007]
      - [5.19, 1.0006, 0.0005]
      - [5.60, 1.0002, 0.0005]
      - [6.00, 1.0005, 0.0005]
      - [6.40, 1.0006, 0.0005]
      - [6.82, 0.9999, 0.0005]
    - label: 'Second eclipse, half an orbit later'
      color: '#ea580c'
      style: points
      points:
      - [-6.80, 1.0005, 0.0005]
      - [-6.44, 0.9998, 0.0005]
      - [-6.00, 0.9999, 0.0005]
      - [-5.56, 1.0008, 0.0005]
      - [-5.19, 0.9994, 0.0005]
      - [-4.80, 1.0001, 0.0005]
      - [-4.44, 1.0001, 0.0005]
      - [-4.00, 1.0000, 0.0005]
      - [-3.56, 1.0003, 0.0005]
      - [-3.18, 1.0001, 0.0005]
      - [-2.80, 1.0002, 0.0005]
      - [-2.44, 1.0005, 0.0006]
      - [-2.00, 0.9979, 0.0008]
      - [-1.56, 0.9600, 0.0044]
      - [-1.18, 0.9088, 0.0068]
      - [-0.80, 0.8645, 0.0090]
      - [-0.44, 0.8311, 0.0047]
      - [0.00, 0.8099, 0.0007]
      - [0.44, 0.8275, 0.0062]
      - [0.82, 0.8658, 0.0073]
      - [1.20, 0.9220, 0.0048]
      - [1.56, 0.9654, 0.0090]
      - [2.00, 0.9946, 0.0018]
      - [2.44, 0.9999, 0.0005]
      - [2.82, 0.9998, 0.0007]
      - [3.20, 1.0001, 0.0005]
      - [3.56, 0.9994, 0.0008]
      - [4.00, 1.0006, 0.0005]
      - [4.44, 1.0004, 0.0005]
      - [4.81, 1.0000, 0.0006]
      - [5.20, 1.0000, 0.0006]
      - [5.56, 0.9999, 0.0005]
      - [6.00, 1.0000, 0.0005]
      - [6.44, 1.0003, 0.0005]
      - [6.82, 1.0001, 0.0006]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-372730144-eclipsing-binary/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-372730144-eclipsing-binary/velocities.csv, label: 'The velocity of each star at the Gaia visits where both could be measured'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra and photometry (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic); eclipses and orbit published first in Eclipses by Appointment (Snowstar38 on GitHub), and flagged earlier by the automated search of Kostov et al. 2025 and by the Gaia DR4 variable star classifier'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 21 and 48; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-29'
  sources:
  - AAVSO VSX, live site, 1 arcminute around the star
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), tables 1 to 4
  - TESS eclipsing binary lists of IJspeert et al. (2021 and 2024) and Prsa et al. (2022)
  - ASAS-SN, ATLAS, ZTF, KELT and WISE variable star lists, and the Gavras et al. (2023) compilation
  - SIMBAD, South African mirror with data to April 2026, 2 arcminutes around the star
  - Gaia DR4 eclipsing binary and two-body orbit tables, and Gaia DR3 variability tables
  - Gaia DR4's automatic variable star classifier, in its main source table (added after first publication)
  - Other VizieR tables with an entry at this position
  - Eclipses by Appointment, a public catalogue on GitHub by Snowstar38, and about 165 other public GitHub projects (added after first publication)
  - RAVEN planet search of TESS images (Lafarga et al. 2026), its online tables (added after first publication)
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: Eclipses by Appointment has the star as R2689, a confirmed eclipsing system with a period of 6.40604511 days, added on 19th December 2026. RAVEN's list of possible signals (March 2026) has a repeating dip here every 3.2030 days, half the orbit, without saying what causes it. Kostov et al. 2025 list the star in table 2, their automated list of about 870,000 stars with possible eclipses.
    That table gives no period and the star was not vetted. Gaia DR4's automatic classifier also has it as an eclipsing star (class ECL), again with no period, and it isn't in Gaia DR4's separate table of eclipsing binaries. No other list we checked has it as an eclipsing star. SIMBAD has it
    as TYC 3000-435-1, an ordinary star with no papers.
reported_to: Nowhere else
---

## Plain-language summary

Two stars much like the Sun, and very like each other, circle one another every 6.4 days in Leo Minor. We see the orbit almost edge-on, so each star passes in front of the other once a lap and the light drops by about a fifth, for just under four hours. Because the two dips look the same, it is easy to take the orbit for half its true length.

We weren't the first to find this pair. Eclipses by Appointment, a public catalogue kept on GitHub by Snowstar38, confirmed the eclipses and gave the same orbit on 19th December 2026, ten days before this page. The RAVEN planet search recorded the dips in March 2026, and an automated search by Kostov and colleagues flagged the star in 2025, among about 870,000 others that nobody had checked individually. Gaia's own computer sorting of variable stars, released in December 2026, also marks it as eclipsing. What we add is a separate measurement that agrees, and the speeds and rough masses of both stars from Gaia's spectra.

## Methods

We searched TESS full-frame images for repeating dips, then measured this star in the two TESS sectors (21 and 48, from 2020 and 2022). We measured each eclipse on its own, and compared alternate ones. We also fitted two copies of a Sun-like star's spectrum to each of the star's 22 Gaia DR4 epoch spectra, to follow both stars around the orbit. The velocity file has 11 of the 22 visits, the ones where each star could be measured separately. The orbit fit uses all of them.

## Results

Both sectors show dips about 19% deep and just under four hours long, 3.203 days apart. Alternate dips match in depth, to within about 3%, and we found nothing else in the orbit deeper than 0.05%. That's hard to explain with one star and a dimmer companion, because a companion big enough to block 19% of the light would be bright enough to show a second, shallower dip. Two matching stars that take turns to block each other would look like this, on an orbit twice as long.

The spectra agree. A model with two moving stars on a 6.406-day orbit fits far better than the same model at 3.203 days, or at eight other periods picked at random. The two speeds are about 68 and 72 km/s, and the two stars give about equal shares of the light. Gaia's own brightness measurements include three points taken during eclipses, up to 18% fainter than normal, so the dimming belongs to this star and not a neighbour.

## Discussion

The masses assume a circular orbit and that we see it almost exactly edge-on, which the deep eclipses suggest. They come from a simple model with one star's spectrum as the pattern for both, so treat them as estimates. A dedicated set of spectra and a proper light curve model would give good masses and sizes. TESS has only seen the star in two sectors that we measured, so more eclipse timings would help too.

## Corrections

- 29th December 2026: the first version of this page said that Kostov et al. (2025) was the only list we checked that had this star as eclipsing. That was wrong. Gaia DR4's automatic classifier also marks it as eclipsing, without a period. Because of these two earlier flags, the type of claim was changed from "new discovery" to "confirmation". The measurements haven't changed.
- 29th December 2026: we've added that Eclipses by Appointment had already published this pair with the same orbit, on 19th December 2026, and that the RAVEN planet search had recorded the dips. We missed both when we first checked, so it was wrong to say that no list gave a period and that the orbit was our addition. The measurements haven't changed.
