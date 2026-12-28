---
id: tic-399391543-eclipsing-triple-candidate
name: TIC 399391543
short_description: 'A probable triple star in Ophiuchus: brief dips every 2.9 days, in a system with a 750-day orbit'
claim: The star TIC 399391543 (Tmag 12.5) dims by about 1.4% every 2.8909 days in TESS sector 91. Gaia DR4 has it on
  a 750-day orbit with a companion of at least about 0.8 solar masses that is too faint to be one ordinary star, so the
  dips are probably a close pair of small stars eclipsing each other, making this a triple.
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
coords: {ra_deg: 253.728203, dec_deg: -17.669723, epoch_mjd: null}
identifiers: [TIC 399391543, Gaia DR4 4132519572597637504, Gaia DR3 4132519572597637504, 2MASS 16545476-1740108]
summary_rows:
- {label: eclipses, value: every 2.8909 days (+/- 0.0004), dim: mid-eclipse BJD 2460776.265 (+/- 0.002); could be twice this if alternate eclipses are of different stars}
- {label: depth, value: about 1.4%, dim: 8 eclipses in TESS sector 91; alternate ones match}
- {label: outer orbit, value: 750 days, dim: Gaia DR4 astrometric orbit; published by Gaia}
- {label: outer companion, value: at least about 0.8 solar masses, dim: if the main star has 1.0; much fainter than one star of that mass}
- {label: main star, value: not pulled at the eclipse period, dim: K below about 10 km/s (3 sigma); a star would give 11 or more}
viewer_data:
  export_pill: P = 2.8909 d
  plot:
    mode: phase
    title: 'TIC 399391543: TESS brightness around mid-eclipse, sector 91 folded'
    x_label: Hours from mid-eclipse
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.896, 0.99951, 0.00062]
      - [-4.595, 1.00092, 0.00069]
      - [-4.396, 0.99981, 0.00062]
      - [-4.102, 1.00045, 0.00069]
      - [-3.896, 0.99967, 0.00062]
      - [-3.601, 1.00033, 0.00069]
      - [-3.396, 1.00029, 0.00062]
      - [-3.101, 1.00053, 0.00069]
      - [-2.896, 1.00012, 0.00062]
      - [-2.601, 1.00104, 0.00069]
      - [-2.396, 1.00009, 0.00062]
      - [-2.101, 1.0013, 0.00069]
      - [-1.896, 1.00107, 0.00062]
      - [-1.601, 0.99933, 0.00069]
      - [-1.396, 1.00031, 0.00062]
      - [-1.101, 0.99922, 0.00069]
      - [-0.901, 0.99494, 0.00069]
      - [-0.601, 0.99332, 0.00069]
      - [-0.405, 0.98559, 0.00069]
      - [-0.101, 0.98806, 0.00069]
      - [0.095, 0.98384, 0.00069]
      - [0.399, 0.98957, 0.00069]
      - [0.595, 0.9891, 0.00069]
      - [0.899, 0.9957, 0.00069]
      - [1.088, 0.99843, 0.00069]
      - [1.399, 0.99954, 0.00069]
      - [1.593, 0.99973, 0.00069]
      - [1.899, 0.99993, 0.00069]
      - [2.095, 1.00015, 0.00069]
      - [2.399, 0.99937, 0.00069]
      - [2.609, 1.00003, 0.0008]
      - [2.899, 0.99902, 0.00069]
      - [3.103, 0.99769, 0.00069]
      - [3.399, 0.99967, 0.00069]
      - [3.614, 0.99954, 0.00069]
      - [3.899, 1.00104, 0.00069]
      - [4.095, 0.99947, 0.00069]
      - [4.399, 1.00101, 0.00069]
      - [4.599, 0.9982, 0.00069]
      - [4.899, 1.00039, 0.00069]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-399391543-eclipsing-triple-candidate/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  - {path: findings/code/tic-399391543-eclipsing-triple-candidate/velocities.csv, label: 'The velocity we measured at each usable Gaia visit'}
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
  result: No list we checked has the eclipses, and VSX has no entry for this star. The 750-day orbit is Gaia's, not ours. The live VSX site was down, so entries added there after
    18th October 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

This star, about 1,300 light years away in Ophiuchus, dims slightly for about two hours every 2.9 days. The Gaia mission had already found that it circles something unseen every 750 days. That something has at least about 0.8 times the Sun's mass, but gives too little light to be one ordinary star. The simplest explanation is two small stars close together, passing in front of each other. That would make three stars in all.

## Methods

We measured about 2 million stars in TESS Sector 91 full-frame images and searched for repeating dips. We checked where in the images this dip comes from, and took the outer orbit from Gaia DR4's table. We then measured the main star's velocity from its Gaia DR4 epoch spectra, by matching each one to a similar star's spectrum.

## Results

TESS covered eight dips in April and May 2025, and alternate ones match (1.19 +/- 0.10% and 1.17 +/- 0.17%, averaged over the middle of the dip). There's no second dip halfway between them. The dip lies 0.7 +/- 2.3 arcseconds west and 0.9 +/- 0.8 south of the star, so it's on target.

The 44 Gaia velocities follow Gaia's 750-day orbit, with a swing of 9.9 +/- 2.1 km/s against 11.5 predicted. They show no pull at the eclipse period. An ordinary star crossing the main star every 2.9 days would give about 11 km/s or more, and we can rule out more than about 10 at 3 sigma.

## Discussion

The triple is our inference. If the eclipsing pair are twins, the true period is twice ours, 5.7817 days. We can't rule out a planet or brown dwarf crossing the main star instead, though it would need to be about 1.8 times as wide as Jupiter. The companion's mass assumes a main star of 1.0 solar masses. A single star of that mass would add enough light to shrink the orbit Gaia sees, and a white dwarf would be faint enough but wouldn't explain the dips. Only one TESS sector has been measured, so the period can't yet be carried back to earlier years. Eclipse times over a few years should shift as the pair moves round its 750-day orbit, by several minutes, which would prove the triple.
