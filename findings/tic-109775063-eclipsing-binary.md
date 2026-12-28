---
id: tic-109775063-eclipsing-binary
name: TIC 109775063
short_description: A Sun-like star in Scorpius that is eclipsed by a small red star every 4.9 days
claim: The star TIC 109775063 (Tmag 12.4), listed only as a spotted variable, is an eclipsing pair with a period of
  4.92703 days. It dims by about 4% in four TESS sectors from 2021 to 2025, and Gaia DR4 spectra show it moving at
  27.2 +/- 1.3 km/s in step with the eclipses, so the companion is a small star of about 0.2 solar masses.
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat: [Eclipsing binary stars, Low mass stars, Radial velocity]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: [dss2]
coords: {ra_deg: 266.100305, dec_deg: -34.326555, epoch_mjd: null}
identifiers: [TIC 109775063, Gaia DR4 4041777462080968192, Gaia DR3 4041777462080968192, 2MASS 17442407-3419355]
summary_rows:
- {label: orbit, value: 4.927033 days (+/- 0.000005), dim: mid-eclipse BJD 2460778.9487 (+/- 0.0007)}
- {label: main eclipse, value: about 4% deep and 2 hours long, dim: 21 eclipses covered in TESS sectors 39 66 91 and 92}
- {label: second eclipse, value: 0.29 +/- 0.04%, dim: half an orbit later}
- {label: velocity swing, value: K = 27.2 +/- 1.3 km/s, dim: 30 Gaia DR4 visits; circular orbit assumed}
- {label: companion, value: about 0.2 solar masses, dim: 203 +/- 10 Jupiters if the main star has 0.84 solar masses}
viewer_data:
  export_pill: P = 4.92703 d
  plot:
    mode: phase
    title: 'TIC 109775063: TESS brightness around mid-eclipse, four sectors folded'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.9, 0.9996, 0.00114]
      - [-4.629, 0.99924, 0.00096]
      - [-4.405, 1.00041, 0.00101]
      - [-4.129, 0.99907, 0.00096]
      - [-3.903, 1.00089, 0.00105]
      - [-3.629, 0.99646, 0.00096]
      - [-3.403, 1.00139, 0.00105]
      - [-3.129, 0.99242, 0.00096]
      - [-2.9, 1.00156, 0.001]
      - [-2.629, 0.99205, 0.00096]
      - [-2.397, 1.00172, 0.001]
      - [-2.129, 0.99601, 0.00096]
      - [-1.913, 1.00221, 0.00105]
      - [-1.629, 0.9957, 0.00096]
      - [-1.402, 1.00221, 0.001]
      - [-1.136, 0.99528, 0.00101]
      - [-0.91, 0.99411, 0.00096]
      - [-0.636, 0.97371, 0.00101]
      - [-0.407, 0.96986, 0.00096]
      - [-0.136, 0.95745, 0.00101]
      - [0.092, 0.96196, 0.00096]
      - [0.364, 0.9654, 0.00101]
      - [0.594, 0.9754, 0.00096]
      - [0.864, 0.98935, 0.00101]
      - [1.093, 0.9944, 0.00096]
      - [1.371, 0.9981, 0.00096]
      - [1.601, 1.00122, 0.00101]
      - [1.871, 0.99839, 0.00096]
      - [2.1, 1.00081, 0.00101]
      - [2.364, 0.99914, 0.00101]
      - [2.594, 1.00075, 0.00096]
      - [2.864, 1.00017, 0.00101]
      - [3.103, 0.99914, 0.00101]
      - [3.371, 0.99958, 0.00096]
      - [3.601, 1.00004, 0.00101]
      - [3.864, 0.99959, 0.00101]
      - [4.101, 0.99958, 0.00101]
      - [4.364, 0.9999, 0.00101]
      - [4.601, 1.00001, 0.00101]
      - [4.864, 1.00221, 0.00101]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-109775063-eclipsing-binary/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-109775063-eclipsing-binary/velocities.csv, label: 'The velocity we measured at each of 30 Gaia visits'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 39, 66, 91, 92; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-28'
  sources:
  - AAVSO VSX as copied in VizieR (B/vsx/vsx, version 2026-10-18), 1 arcminute around the star
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), tables 2 to 4
  - SIMBAD, Harvard mirror
  - ExoFOP and NASA Exoplanet Archive
  - T16 list of TESS year 1 candidates (2026)
  - Gaia DR4 transit, eclipsing binary, exoplanet candidate and orbit tables
  - About 30 further VizieR lists of eclipsing, variable and low-mass companion stars, at this position
  - RAVEN, FBLS, EMONT and Planodia public tables on Zenodo
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: VSX lists the star as a rotating spotted variable (type RS), with no period and no eclipses. No list we checked
    has the eclipses. The live VSX site was down, so entries added there after 18th October 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

A star a little smaller than the Sun, about 1,000 light years away in Scorpius, dims by about 4% for two hours every 4.9 days. It's also being pulled to and fro at the same rhythm. Both come from a small red star, with about a fifth of the Sun's mass, circling it and passing in front. The main star was already known to vary, probably because of dark spots, but we found no record of the eclipses.

## Methods

We measured about 2 million stars in TESS Sector 91 full-frame images and searched for repeating dips. For this star we then measured three more sectors, 39, 66 and 92, and checked where in the images the dip comes from. We also measured the star's velocity from its 30 Gaia DR4 epoch spectra, by matching each one to a similar star's spectrum.

## Results

The eclipses appear in all four sectors, and alternate ones match (3.30 +/- 0.24% and 3.32 +/- 0.15%, averaged over the middle 1.5 hours). The dip lies 1.1 +/- 0.6 arcseconds west and 0.1 +/- 0.5 south of the star. A much shallower dip half an orbit later is what we'd expect when the small, cool star passes behind.

The velocities swing by 27.2 +/- 1.3 km/s either side of the average. When we let the timing of the swing vary freely, at the eclipse period, it came out in step with the eclipses. None of 25 other periods we tried at random between 3 and 8 days fitted nearly as well.

## Discussion

The eclipses and the velocities are independent evidence for the same orbit. The companion's mass rests on a circular orbit and on the main star having about 0.84 solar masses, which we assumed from its catalogued size. Its size is less certain. The field is crowded, and light from other stars makes the eclipses look shallower in TESS than they are. A dedicated light curve with a sharper telescope would settle that.
