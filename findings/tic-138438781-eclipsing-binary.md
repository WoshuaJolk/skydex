---
id: tic-138438781-eclipsing-binary
name: TIC 138438781
short_description: Two similar stars in Camelopardalis that eclipse each other, with a true orbit of 6.35 days
claim: The star TIC 138438781 (Tmag 12.7) is an eclipsing pair of similar stars with an orbit of 6.35261 days. It dims by about 29% and 27% in turn, half an orbit apart, in eight TESS sectors, and Gaia DR4 spectra are best fitted by two stars moving in opposite directions. The EMONT catalogue (Montes 2026) had already listed it as eclipsing, with half this orbit, and Kostov et al. (2025) and Gaia DR4 had flagged it without a period.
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
coords: {ra_deg: 93.585623, dec_deg: 82.429556, epoch_mjd: null}
identifiers: [TIC 138438781, Gaia DR4 1143704921403796992, Gaia DR3 1143704921403796992]
summary_rows:
- {label: orbit, value: 6.35261 days (+/- 0.00001), dim: mid-eclipse BJD 2459889.4572 (+/- 0.001)}
- {label: eclipses, value: "about 29% and 27%, taking turns", dim: "one every 3.1763 days; TESS sectors 19, 20, 47, 52, 59, 60, 73 and 86"}
- {label: velocity swing, value: "K = 58 +/- 10 and 71 +/- 4 km/s", dim: 46 Gaia DR4 visits; circular orbit assumed}
- {label: masses, value: "about 0.6 to 0.8 solar masses each (roughly +/- 0.2)", dim: estimates from the velocities}
- {label: listed before, value: "EMONT V55284 (Montes 2026)", dim: "with an orbit of 3.1763 days, half of ours"}
- {label: already flagged, value: Kostov et al. 2025 table 2 and Gaia DR4, dim: both automated; no period given}
viewer_data:
  export_pill: P = 6.35261 d
  plot:
    mode: phase
    title: 'TIC 138438781: TESS brightness around each of the two eclipses'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: 'First eclipse of each orbit'
      color: '#1d4ed8'
      style: points
      points:
      - [-6.79, 1.0005, 0.0005]
      - [-6.37, 1.0003, 0.0005]
      - [-6.00, 1.0003, 0.0005]
      - [-5.62, 0.9998, 0.0005]
      - [-5.21, 1.0001, 0.0005]
      - [-4.79, 1.0007, 0.0005]
      - [-4.37, 1.0004, 0.0005]
      - [-4.00, 0.9997, 0.0005]
      - [-3.62, 1.0004, 0.0005]
      - [-3.21, 1.0006, 0.0005]
      - [-2.79, 0.9994, 0.0005]
      - [-2.37, 0.9823, 0.0024]
      - [-2.00, 0.9565, 0.0035]
      - [-1.61, 0.9064, 0.0036]
      - [-1.21, 0.8465, 0.0033]
      - [-0.79, 0.7797, 0.0039]
      - [-0.37, 0.7230, 0.0034]
      - [-0.00, 0.7069, 0.0029]
      - [0.39, 0.7275, 0.0042]
      - [0.79, 0.7839, 0.0038]
      - [1.21, 0.8506, 0.0035]
      - [1.63, 0.9084, 0.0046]
      - [2.00, 0.9534, 0.0046]
      - [2.38, 0.9833, 0.0016]
      - [2.79, 0.9992, 0.0005]
      - [3.21, 1.0003, 0.0005]
      - [3.63, 1.0007, 0.0005]
      - [4.00, 1.0005, 0.0005]
      - [4.39, 1.0006, 0.0005]
      - [4.79, 0.9996, 0.0005]
      - [5.20, 1.0001, 0.0005]
      - [5.63, 1.0000, 0.0005]
      - [6.00, 1.0006, 0.0005]
      - [6.39, 0.9996, 0.0005]
      - [6.79, 1.0000, 0.0005]
    - label: 'Second eclipse, half an orbit later'
      color: '#ea580c'
      style: points
      points:
      - [-6.80, 0.9999, 0.0005]
      - [-6.45, 0.9996, 0.0005]
      - [-6.03, 1.0000, 0.0005]
      - [-5.58, 0.9999, 0.0005]
      - [-5.15, 1.0008, 0.0005]
      - [-4.78, 1.0012, 0.0005]
      - [-4.45, 1.0009, 0.0005]
      - [-4.04, 1.0000, 0.0005]
      - [-3.58, 1.0005, 0.0005]
      - [-3.15, 0.9998, 0.0005]
      - [-2.78, 0.9984, 0.0009]
      - [-2.45, 0.9894, 0.0009]
      - [-2.04, 0.9580, 0.0026]
      - [-1.58, 0.9034, 0.0032]
      - [-1.15, 0.8456, 0.0042]
      - [-0.77, 0.7962, 0.0057]
      - [-0.44, 0.7557, 0.0028]
      - [-0.04, 0.7234, 0.0018]
      - [0.40, 0.7463, 0.0028]
      - [0.83, 0.8040, 0.0033]
      - [1.22, 0.8618, 0.0041]
      - [1.56, 0.8954, 0.0036]
      - [1.97, 0.9465, 0.0024]
      - [2.42, 0.9855, 0.0014]
      - [2.85, 0.9987, 0.0006]
      - [3.20, 0.9993, 0.0005]
      - [3.54, 0.9998, 0.0005]
      - [3.96, 0.9993, 0.0005]
      - [4.42, 1.0000, 0.0005]
      - [4.86, 1.0001, 0.0005]
      - [5.21, 1.0000, 0.0005]
      - [5.54, 1.0003, 0.0005]
      - [5.96, 1.0002, 0.0005]
      - [6.42, 0.9996, 0.0005]
      - [6.84, 0.9995, 0.0005]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-138438781-eclipsing-binary/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-138438781-eclipsing-binary/velocities.csv, label: 'The velocity of each star at the Gaia visits where both could be measured'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra and photometry (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic); listed earlier in the EMONT catalogue by Jose Montes, and flagged by the automated search of Kostov et al. 2025 and by the Gaia DR4 variable star classifier'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 19, 20, 47, 52, 59, 60, 73 and 86; Gaia DR4', usage_rules: Public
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
  - ALeRCE, which sorts ZTF alerts automatically, at this position (added after first publication)
  - EMONT catalogue of 100,000 eclipsing binaries (Montes 2026, Zenodo 24886983) (added after first publication)
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: The EMONT catalogue, published on Zenodo in early December 2026, lists the star as EMONT V55284, an eclipsing binary with a period of 3.1763413 days from ZTF data. That's half the orbit given here. Kostov et al. 2025 list the star in table 2, their automated list of about 870,000 stars with possible eclipses.
    That table gives no period and the star was not vetted. Gaia DR4's automatic classifier also has it as an eclipsing star (class ECL), again with no period, and it isn't in Gaia DR4's separate table of eclipsing binaries. No other list we checked has it as an eclipsing star. SIMBAD has
    no entry for it. The nearest star there is TYC 4537-1013-1, 21 arcseconds away.
    ZTF alerts exist for the star as ZTF19acrxhuo. ALeRCE's automatic sorting calls it periodic, without a settled type.
reported_to: Nowhere else
---

## Plain-language summary

Two similar stars circle each other every 6.35 days in Camelopardalis, near the north celestial pole. We see the orbit almost edge-on, so each star passes in front of the other once a lap, and the light drops by more than a quarter for nearly five hours. The two dips are nearly the same depth, so it is easy to take the orbit for half its true length.

We weren't the first to notice something here. Jose Montes listed the star as an eclipsing pair in the EMONT catalogue, published in early December 2026, with an orbit half as long as the one we find. Before that, an automated search by Kostov and colleagues flagged the star in 2025, among about 870,000 others that nobody had checked individually. Gaia's own computer sorting of variable stars, released in December 2026, also marks it as eclipsing. The star has also set off automatic alerts from the ZTF survey (ZTF19acrxhuo), which the ALeRCE service sorts by computer as a periodic star of uncertain type. What we add is confirming the eclipses, showing that the orbit is twice as long as listed, and seeing both stars move.

## Methods

We searched TESS full-frame images for repeating dips, then measured this star in eight TESS sectors (19, 20, 47, 52, 59, 60, 73 and 86, from 2019 to 2024). We measured each eclipse on its own, and compared alternate ones. We also fitted two copies of a Sun-like star's spectrum to each of the star's 46 Gaia DR4 epoch spectra, to follow both stars around the orbit. The velocity file has 7 of the 46 visits, the ones where each star could be measured separately. The orbit fit uses all of them.

## Results

The dips come every 3.176 days and last nearly five hours, but they alternate: one is about 29% deep and the next about 27%, as measured in half-hour averages. The same set is deeper in all six separate stretches of data. The two sets are also about a minute and a half off being exactly evenly spaced, which hints at a slightly stretched orbit. So these are two different eclipses, and the orbit is twice as long, 6.3526 days. We found nothing else in the orbit deeper than 0.05%.

The Gaia spectra are faint, but together they agree. A model with two moving stars on a 6.35-day orbit fits clearly better than the same model at 3.176 days, or at eight other periods picked at random. Gaia's own brightness measurements include four points taken during eclipses, 27 to 32% fainter than normal, so the dimming belongs to this star and not a neighbour.

## Discussion

The masses are rough, because the spectra are faint and we assumed a circular orbit seen edge-on. The exact depths depend a little on how the light of nearby stars is taken away, but that would affect both sets of eclipses much alike. Gaia also has unusual trouble pinning down this star's position (RUWE 23.5, where 1 is normal). That can mean a third star further out, though we haven't tested it. Better spectra would settle the masses, and would show whether there's a third star.

## Corrections

- 29th December 2026: the first version of this page said that Kostov et al. (2025) was the only list we checked that had this star as eclipsing. That was wrong. Gaia DR4's automatic classifier also marks it as eclipsing, without a period. Because of these two earlier flags, the type of claim was changed from "new discovery" to "confirmation". The measurements haven't changed.
- 29th December 2026: we've added that the EMONT catalogue (Montes 2026) already listed this star as an eclipsing pair, with a period of 3.1763 days. We missed it when we first checked, so our statement that no list gave a period was wrong. Our orbit is still 6.3526 days, for the reasons given under Results.
