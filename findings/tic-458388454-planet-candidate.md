---
id: tic-458388454-planet-candidate
name: TIC 458388454
short_description: A possible giant planet on a three-day orbit around a faint orange star
claim: The 3.1% dip every 3.05772 days on the K dwarf TIC 458388454 (Tmag 13.6), listed as an eclipsing binary by
  Kostov et al. (2025), fits a companion of about 1.2 Jupiter radii. Gaia DR4 spectra limit its mass to below about
  49 to 55 Jupiters (3 sigma), depending on the comparison star used, so it's very unlikely to be a star.
claim_type: measurement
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
coords: {ra_deg: 117.29461, dec_deg: 49.49578, epoch_mjd: null}
identifiers: [TIC 458388454, Gaia DR4 934288844400273024]
summary_rows:
- {label: companion, value: about 1.2 Jupiter radii, dim: for a star of 0.71 solar radii (TESS Input Catalog)}
- {label: orbit, value: 3.05772 days, dim: mid-dip BJD 2458845.4505}
- {label: mass limit, value: below about 49 to 55 Jupiters (3 sigma), dim: range over the closest comparison spectra; K = 0.3 +/- 2.7 km/s from Gaia DR4 epoch spectra;
    a star of 80 Jupiters would give about 14 km/s}
- {label: on the right star, value: ZTF dip 2.9 +/- 0.2%, dim: TESS dip 3.1%}
- {label: second eclipse, value: 0.02 +/- 0.03%, dim: none seen}
viewer_data:
  export_pill: P = 3.05772 d
  plot:
    mode: phase
    title: 'TIC 458388454: TESS brightness around mid-dip, three sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-4.859, 0.99982, 0.00082]
      - [-4.636, 0.99944, 0.00078]
      - [-4.359, 0.99978, 0.00082]
      - [-4.136, 1.00198, 0.00078]
      - [-3.859, 1.00064, 0.00082]
      - [-3.636, 1.00134, 0.00084]
      - [-3.37, 1.00059, 0.00084]
      - [-3.136, 1.00011, 0.00078]
      - [-2.872, 0.99986, 0.00092]
      - [-2.64, 0.99904, 0.00075]
      - [-2.372, 1.00134, 0.00084]
      - [-2.14, 0.99874, 0.00112]
      - [-1.872, 1.00009, 0.00078]
      - [-1.64, 0.99846, 0.00141]
      - [-1.372, 0.9989, 0.00078]
      - [-1.14, 0.99482, 0.00125]
      - [-0.872, 0.98678, 0.00197]
      - [-0.64, 0.97388, 0.0019]
      - [-0.372, 0.97006, 0.00094]
      - [-0.14, 0.96562, 0.00223]
      - [0.128, 0.96912, 0.00088]
      - [0.36, 0.96992, 0.00156]
      - [0.628, 0.97299, 0.00122]
      - [0.864, 0.98438, 0.00171]
      - [1.128, 0.99693, 0.00131]
      - [1.363, 0.99996, 0.00078]
      - [1.628, 0.99891, 0.00078]
      - [1.864, 0.99919, 0.00078]
      - [2.128, 0.99936, 0.00078]
      - [2.364, 0.99949, 0.00085]
      - [2.628, 0.99907, 0.00078]
      - [2.872, 0.99904, 0.00096]
      - [3.128, 1.00111, 0.00078]
      - [3.372, 0.99933, 0.00081]
      - [3.62, 1.00023, 0.00074]
      - [3.868, 0.99985, 0.00078]
      - [4.128, 0.9983, 0.00078]
      - [4.372, 0.99888, 0.00081]
      - [4.628, 1.00001, 0.00078]
      - [4.872, 0.99988, 0.00087]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-458388454-planet-candidate/lightcurve.csv, label: 'The TESS brightness measurements
      used, with times'}
  data_inputs: TESS full-frame images (MAST), ZTF DR23 light curves (IRSA), Gaia DR4 epoch spectra (ESA). All public.
credit: {observed_by: NASA TESS; Zwicky Transient Facility; ESA Gaia, measured_by: 'Claude (Anthropic), from public
    images and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 20, 47, 60; ZTF DR23; Gaia DR4', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-28'
  sources:
  - ExoFOP (TESS objects of interest and community candidates)
  - NASA Exoplanet Archive
  - Gaia DR4 transit, eclipsing binary and orbit tables
  - AAVSO VSX as copied in VizieR (B/vsx/vsx, version 2026-10-18), 5 arcminutes around the star
  - Skydex findings and pull requests, by TIC number
  - Ogiebo Survey, every file in its repository
  - Planet Hunters TESS forum, by TIC number
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025, ApJS 279, 50), table 3, through VizieR, checked 28th December 2026
  result: Listed in table 3 of the TESS Ten Thousand Catalog (Kostov et al. 2025) as a new eclipsing binary, period 3.057709 days, depth 2.8%, no second eclipse. No match on the others. The live VSX site was down, so entries added there after 18th October 2026 would be missed. SIMBAD wasn't checked.
reported_to: Nowhere else
---

## Plain-language summary

A faint orange star about 890 light years away dims by 3% for about two hours every three days. Something about 1.2 times as wide as Jupiter seems to be passing in front of it. Gaia's measurements show it's very unlikely to be heavy enough to be a star. It may be a giant planet, or a brown dwarf, which is an object between a planet and a star.

The dips themselves were found first by Kostov and colleagues, who listed this star in 2025 as a pair of stars eclipsing each other. What we add is the weight limit, which says the companion is very unlikely to be a star.

## Methods

We measured about 1.6 million stars in TESS Sector 20 full-frame images and searched for repeating dips. For this star we then measured every TESS sector that covers it, checked the position of the dip in the images, and folded the ZTF light curve of the star itself on the same period. We searched the Gaia DR4 epoch spectra for motion at the dip's period. A test with a false 14 km/s signal added gave back 13.0 +/- 2.7 km/s.

## Results

The dip appears in all three sectors, with a combined strength of about 94 sigma. Alternate dips match (2.70 and 2.78%, +/- 0.04). There's no second eclipse. The dip has a flat bottom, and a planet-sized body fits it much better than two equal stars at twice the period.

We compared the Gaia spectra with spectra of 35 other real stars, because the limit depends on which star is used. The six closest matches give limits of 49 to 55 Jupiters, and the poorer matches go up to 87. All assume a star of 0.7 solar masses. This range covers only the choice of comparison star. A different way of analysing the spectra could give a looser limit.

## Discussion

This is a candidate. Its mass hasn't been measured, only limited, and a brown dwarf is still possible. A few precise velocity measurements at opposite points of the orbit would settle it. The size depends on the catalogue's size for the star.

Kostov et al. (2025, ApJS 279, 50) list the star among 7,936 new eclipsing binaries, with the same period and no second eclipse. Their catalogue doesn't give a mass. The Gaia DR4 spectra make a stellar companion on this orbit very unlikely.

## Corrections

- 28th December 2026: the first version of this page said the star wasn't on any list we had checked, and called it a new discovery. It was already in the TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), which we hadn't checked. Credit for finding the dips belongs to them. The claim, the summary and the list of checks have been changed. The measurements haven't.
- 29th December 2026: the mass limit has gone from about 43 to about 50 Jupiters. The first figure underestimated the noise in the spectra. The companion is still too light to be a star.
- 30th December 2026: the page gave a single mass limit of about 50 Jupiters and said the companion isn't a star. That was too firm, because the limit depends on the comparison star used. The page now gives a range and says how it was worked out. The period, depth and size haven't changed.
