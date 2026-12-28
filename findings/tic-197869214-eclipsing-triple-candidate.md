---
id: tic-197869214-eclipsing-triple-candidate
name: TIC 197869214
short_description: 'A probable triple star in Ophiuchus: brief dips every 3.6 days, in a system with a 135-day orbit'
claim: The star TIC 197869214 (Tmag 12.5), listed only as a rotating variable, dims by about 1.5% every 3.5705 days in
  TESS sector 91. Gaia DR4 has it on a 135-day orbit with a companion of at least about 0.9 solar masses that is too faint
  to be one ordinary star, so the dips are probably a close pair of small stars eclipsing each other, making this a triple.
claim_type: new discovery
status: candidate
kind: eclipsing-binary-candidate
uat: [Eclipsing binary stars, Low mass stars, Multiple stars]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: [ps1, dss2]
coords: {ra_deg: 250.001864, dec_deg: -23.348988, epoch_mjd: null}
identifiers: [TIC 197869214, Gaia DR4 6048102302606462592, Gaia DR3 6048102302606462592, 2MASS 16400045-2320564]
summary_rows:
- {label: eclipses, value: every 3.5705 days (+/- 0.0005), dim: mid-eclipse BJD 2460775.706 (+/- 0.002); could be twice this if alternate eclipses are of different stars}
- {label: depth, value: about 1.5%, dim: 6 eclipses in TESS sector 91; alternate ones match}
- {label: outer orbit, value: 135 days, dim: Gaia DR4 astrometric orbit; published by Gaia}
- {label: outer companion, value: at least about 0.9 solar masses, dim: if the main star has 1.0; much fainter than one star of that mass}
- {label: main star, value: not pulled at the eclipse period, dim: K below about 9 km/s (3 sigma); a star would give 10 or more}
viewer_data:
  export_pill: P = 3.5705 d
  plot:
    mode: phase
    title: 'TIC 197869214: TESS brightness around mid-eclipse, sector 91 folded'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.838, 0.99998, 0.00063]
      - [-4.578, 0.99757, 0.00078]
      - [-4.336, 0.99745, 0.00055]
      - [-4.078, 0.9997, 0.00078]
      - [-3.836, 0.99904, 0.00055]
      - [-3.578, 1.00106, 0.00078]
      - [-3.338, 0.99995, 0.00063]
      - [-3.078, 0.99937, 0.00078]
      - [-2.838, 0.99984, 0.00063]
      - [-2.578, 1.00016, 0.00078]
      - [-2.338, 1.00145, 0.00063]
      - [-2.077, 1.00072, 0.00078]
      - [-1.838, 1.00102, 0.00063]
      - [-1.577, 1.00022, 0.00078]
      - [-1.337, 0.99838, 0.00063]
      - [-1.077, 0.99656, 0.00078]
      - [-0.837, 0.99175, 0.00063]
      - [-0.577, 0.98902, 0.00078]
      - [-0.337, 0.98437, 0.00063]
      - [-0.077, 0.98445, 0.00078]
      - [0.164, 0.98749, 0.00055]
      - [0.423, 0.98336, 0.00078]
      - [0.664, 0.99151, 0.00055]
      - [0.923, 0.99028, 0.00078]
      - [1.164, 0.99724, 0.00055]
      - [1.423, 0.99767, 0.00078]
      - [1.664, 1.00026, 0.00055]
      - [1.923, 1.00061, 0.00078]
      - [2.164, 1.00067, 0.00055]
      - [2.423, 1.00088, 0.00078]
      - [2.664, 1.00038, 0.00055]
      - [2.923, 0.99882, 0.00078]
      - [3.165, 1.00025, 0.00055]
      - [3.423, 0.99955, 0.00078]
      - [3.665, 1.00001, 0.00055]
      - [3.923, 0.99849, 0.00078]
      - [4.165, 0.9996, 0.00055]
      - [4.423, 0.99967, 0.00078]
      - [4.665, 1.00057, 0.00055]
      - [4.923, 0.99979, 0.00078]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-197869214-eclipsing-triple-candidate/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-197869214-eclipsing-triple-candidate/velocities.csv, label: 'The velocity we measured at each usable Gaia visit'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch spectra and orbit table (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra; outer orbit by the Gaia collaboration', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sector 91; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-28'
  sources:
  - AAVSO VSX as copied in VizieR (B/vsx/vsx, version 2026-10-18), 30 arcseconds around the star
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), tables 2 to 4
  - SIMBAD, Harvard mirror
  - ExoFOP and NASA Exoplanet Archive
  - T16 list of TESS year 1 candidates (2026)
  - Gaia DR4 transit, eclipsing binary, exoplanet candidate and orbit tables
  - About 30 further VizieR lists of eclipsing, variable and low-mass companion stars, at this position
  - RAVEN, FBLS, EMONT and Planodia public tables on Zenodo
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  result: VSX lists the star as a rotating variable (type ROT), with no period and no eclipses. No list we checked has the eclipses. The 135-day orbit is Gaia's, not ours. The live VSX site was down, so entries added there after
    18th October 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

This star, about 1,100 light years away in Ophiuchus, dims slightly for about three hours every 3.6 days. It was already listed as a variable star, but only for its slow changes as it turns, and the dips are new. The Gaia mission had already found that it circles something unseen every 135 days. That something has at least about 0.9 times the Sun's mass, but gives too little light to be one ordinary star. The simplest explanation is two small stars close together, passing in front of each other. That would make three stars in all.

## Methods

We measured about 2 million stars in TESS Sector 91 full-frame images and searched for repeating dips. We checked where in the images this dip comes from, and took the outer orbit from Gaia DR4's table. We then measured the main star's velocity from its Gaia DR4 epoch spectra, by matching each one to a similar star's spectrum.

## Results

TESS covered six dips in April and May 2025, and alternate ones match (1.25 +/- 0.25% and 1.15 +/- 0.10%, averaged over the middle of the dip). There's no second dip halfway between them.

The Gaia velocities (25 usable visits) follow Gaia's 135-day orbit, with a swing of 30.0 +/- 2.8 km/s against 26.2 predicted. They show no pull at the eclipse period. An ordinary star crossing the main star every 3.6 days would give about 10 km/s or more, and we can rule out more than about 9 at 3 sigma.

The dip's position is the weak point. In the images it lies 1.9 +/- 1.4 arcseconds east and 3.5 +/- 1.1 south of the star, about 3 sigma from where it should be. Gaia shows no other star brighter than magnitude 18.8 within 20 arcseconds, and one that faint couldn't cause a dip this deep.

## Discussion

The triple is our inference. If the eclipsing pair are twins, the true period is twice ours, 7.1409 days. We can't rule out a planet or brown dwarf crossing the main star instead, though the 135-day companion would leave it little room. The companion's mass assumes a main star of 1.0 solar masses. A single star of that mass would add enough light to shrink the orbit Gaia sees, and a white dwarf would be faint enough but wouldn't explain the dips. Only one TESS sector has been measured, so the period can't yet be carried back to earlier years. Eclipse times should shift by a few minutes over each 135-day orbit, which would prove the triple.
