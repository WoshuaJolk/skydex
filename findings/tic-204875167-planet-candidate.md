---
id: tic-204875167-planet-candidate
name: TIC 204875167
short_description: A possible giant planet on a three-day orbit around a Sun-like star in Scorpius
claim: A 1.1% dip every 3.05285 days on the Sun-like star TIC 204875167 (Tmag 13.8), seen in three TESS sectors from
  2019 to 2025 and in Gaia DR4 brightness measurements, fits a companion of about 1.2 to 1.3 Jupiter radii. Gaia DR4
  spectra limit its mass to below about 63 to 80 Jupiters (3 sigma), depending on the comparison star used, so it's very
  unlikely to be a star.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidate
uat: [Hot Jupiters, Transit photometry, Exoplanet detection methods]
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
coords: {ra_deg: 248.099184, dec_deg: -28.811360, epoch_mjd: null}
identifiers: [TIC 204875167, Gaia DR4 6044003465002028416, 2MASS 16322380-2848408]
summary_rows:
- {label: companion, value: about 1.2 to 1.3 Jupiter radii, dim: for a star of 1.12 solar radii (TESS Input Catalog)}
- {label: orbit, value: 3.05285 days, dim: mid-dip BJD 2460777.0396 (+/- 0.003)}
- {label: mass limit, value: below about 63 to 80 Jupiters (3 sigma), dim: range over the closest comparison spectra; K = -3.2 +/- 3.7 km/s from Gaia DR4 epoch spectra;
    a star of 80 Jupiters would give about 10 km/s}
- {label: on the right star, value: Gaia sees the dip on this star, dim: 1.2 +/- 0.1 times as deep as in TESS}
- {label: second eclipse, value: -0.03 +/- 0.04%, dim: none seen}
viewer_data:
  export_pill: P = 3.05285 d
  plot:
    mode: phase
    title: 'TIC 204875167: TESS brightness around mid-dip, three sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.869, 1.00136, 0.0012]
      - [-4.63, 0.99903, 0.00124]
      - [-4.369, 0.99993, 0.0012]
      - [-4.13, 0.99914, 0.00124]
      - [-3.869, 1.00024, 0.0012]
      - [-3.63, 1.00025, 0.00124]
      - [-3.369, 1.00068, 0.0012]
      - [-3.13, 0.99827, 0.00124]
      - [-2.869, 1.00138, 0.0012]
      - [-2.63, 1.00137, 0.00124]
      - [-2.369, 1.0004, 0.0012]
      - [-2.13, 1.00069, 0.00124]
      - [-1.869, 0.99974, 0.0012]
      - [-1.63, 0.99926, 0.00124]
      - [-1.369, 0.99934, 0.0012]
      - [-1.13, 0.99159, 0.00124]
      - [-0.869, 0.99066, 0.0012]
      - [-0.63, 0.98781, 0.00124]
      - [-0.369, 0.98887, 0.0012]
      - [-0.13, 0.98943, 0.00124]
      - [0.131, 0.9892, 0.0012]
      - [0.372, 0.988, 0.00132]
      - [0.631, 0.9889, 0.0012]
      - [0.872, 0.98988, 0.00132]
      - [1.131, 0.99369, 0.0012]
      - [1.372, 0.99786, 0.00132]
      - [1.631, 0.99841, 0.0012]
      - [1.872, 0.99778, 0.00132]
      - [2.131, 0.99995, 0.0012]
      - [2.37, 0.99822, 0.00124]
      - [2.635, 0.99966, 0.00124]
      - [2.872, 0.99984, 0.00132]
      - [3.135, 1.00118, 0.00124]
      - [3.372, 1.00048, 0.00132]
      - [3.635, 1.00118, 0.00124]
      - [3.872, 1.0003, 0.00132]
      - [4.131, 1.00211, 0.0012]
      - [4.378, 0.99961, 0.00137]
      - [4.631, 1.00146, 0.0012]
      - [4.87, 0.99775, 0.00124]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-204875167-planet-candidate/lightcurve.csv, label: 'The TESS brightness measurements used, with times'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA). All public.
credit: {observed_by: NASA TESS; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images, photometry and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 12, 39, 91; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-28'
  sources:
  - ExoFOP (TESS objects of interest and community candidates)
  - NASA Exoplanet Archive
  - T16 list of TESS year 1 candidates (2026)
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), tables 2 to 4
  - SIMBAD, Harvard mirror
  - AAVSO VSX as copied in VizieR (B/vsx/vsx, version 2026-10-18), 2.5 arcminutes around the star
  - Gaia DR4 transit, eclipsing binary, exoplanet candidate and orbit tables
  - About 30 further VizieR lists of eclipsing, variable and low-mass companion stars, at this position
  - RAVEN, FBLS, EMONT and Planodia public tables on Zenodo (Planodia has not published sectors 12, 39 or 91)
  - Ogiebo Survey, every file in its repository
  - Skydex findings, by TIC number and Gaia number
  - Planet Hunters TESS forum, by TIC number
  result: No match on any of these. The live VSX site was down, so entries added there after 18th October 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

A star much like the Sun, about 2,000 light years away in Scorpius, dims by about 1% for a little under three hours every three days. Something a bit wider than Jupiter seems to be passing in front of it. Gaia's measurements show it's very unlikely to be heavy enough to be a star. It may be a giant planet, or a brown dwarf, which is an object between a planet and a star.

## Methods

We measured about 2 million stars in TESS Sector 91 full-frame images and searched for repeating dips. For this star we then measured the two earlier TESS sectors that cover it, 12 and 39, and checked the position of the dip in the images. TESS can't fully separate this star from a slightly brighter one 9 arcseconds away, so we looked at Gaia DR4 epoch photometry, which can. We also searched the Gaia DR4 epoch spectra for motion at the dip's period.

## Results

The dip appears in all three TESS sectors, with 23 dips covered. Alternate dips match (1.17 and 1.05%, +/- 0.06). In the images the dip lies 1.0 +/- 1.0 arcseconds west and 0.5 +/- 1.3 north of the star, well away from the brighter neighbour. Gaia measured this star on its own 49 times, and it was dimmer on the visits that fell inside the predicted dip, at a combined 12 sigma. There's no second eclipse half an orbit later. An ordinary small star of 3,000 K would give one of about 0.08%.

We compared the Gaia spectra with spectra of 35 other real stars, because the limit depends on which star is used. The 20 closest matches give limits of 63 to 80 Jupiters. The poorer matches go up to 90, apart from one at 164. All assume a star of one solar mass. This range covers only the choice of comparison star. A different way of analysing the spectra could give a looser limit.

## Discussion

This is a candidate. Its mass hasn't been measured, only limited, and a brown dwarf is still possible. A very small star, of 80 Jupiters or a little more, is very unlikely but can't be ruled out completely. A few precise velocity measurements at opposite points of the orbit would settle it. The size depends on the catalogue's size for the star. It also depends on how much light the neighbouring star adds to the TESS data, and Gaia's slightly deeper dip suggests the upper end of our range.

## Corrections

- 30th December 2026: the first version gave a single mass limit of about 62 Jupiters and said the companion isn't a star. That was too firm, because the limit depends on the comparison star used. The page now gives a range and says how it was worked out. The period, depth and size haven't changed.
