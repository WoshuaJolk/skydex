---
id: tic-125287507-planet-candidate
name: TIC 125287507
short_description: A possible giant planet on a 1.76-day orbit around a star slightly bigger than the Sun in Puppis
claim: A 0.65% dip every 1.75721 days on TIC 125287507 (Tmag 13.9), seen in four TESS sectors from 2019 to 2026
  and in Gaia DR4 brightness measurements, fits a companion of about 1.1 Jupiter radii. Gaia DR4 spectra limit its
  mass to below about 100 Jupiters (3 sigma), so a very small star isn't quite ruled out.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidate
uat: [Hot Jupiters, Transit photometry, Exoplanet detection methods]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: [ps1, dss2]
coords: {ra_deg: 123.445619, dec_deg: -13.812977, epoch_mjd: null}
identifiers: [TIC 125287507, Gaia DR4 5726424232983666560, 2MASS 08134694-1348466]
summary_rows:
- {label: companion, value: about 1.1 Jupiter radii, dim: for a star of 1.44 solar radii (TESS Input Catalog)}
- {label: orbit, value: 1.75721 days, dim: mid-dip BJD 2459642.870 (+/- 0.002)}
- {label: mass limit, value: below about 100 Jupiters (3 sigma), dim: K = -1.2 +/- 4.4 km/s from Gaia DR4 epoch spectra;
    a star of 80 Jupiters would give about 11 km/s}
- {label: seen by Gaia, value: 0.42 to 0.69% dimmer on all five visits during a dip, dim: 1.1 +/- 0.2 times the
    TESS depth}
- {label: second eclipse, value: -0.01 +/- 0.02%, dim: none seen}
viewer_data:
  export_pill: P = 1.75721 d
  plot:
    mode: phase
    title: 'TIC 125287507: TESS brightness around mid-dip, four sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-5.871, 1.00069, 0.00063]
      - [-5.626, 0.99938, 0.00063]
      - [-5.377, 0.99936, 0.00062]
      - [-5.119, 0.99963, 0.00062]
      - [-4.871, 1.00031, 0.00063]
      - [-4.625, 0.99907, 0.00061]
      - [-4.377, 0.99961, 0.00062]
      - [-4.12, 0.99911, 0.00063]
      - [-3.871, 1.00028, 0.00063]
      - [-3.624, 1.00032, 0.00061]
      - [-3.381, 1.00024, 0.00061]
      - [-3.12, 1.00039, 0.00063]
      - [-2.876, 0.9992, 0.00062]
      - [-2.625, 0.99988, 0.00061]
      - [-2.382, 0.99965, 0.00061]
      - [-2.121, 0.99921, 0.00063]
      - [-1.876, 1.00088, 0.00062]
      - [-1.622, 0.99926, 0.0006]
      - [-1.382, 0.99878, 0.00061]
      - [-1.121, 0.99513, 0.00062]
      - [-0.876, 0.99376, 0.00062]
      - [-0.625, 0.99445, 0.00059]
      - [-0.382, 0.99297, 0.00061]
      - [-0.125, 0.99278, 0.00059]
      - [0.124, 0.99317, 0.00062]
      - [0.378, 0.99437, 0.00057]
      - [0.618, 0.9937, 0.00061]
      - [0.878, 0.99284, 0.00058]
      - [1.124, 0.99482, 0.00062]
      - [1.378, 0.99889, 0.00057]
      - [1.618, 0.99958, 0.00061]
      - [1.878, 0.99942, 0.00058]
      - [2.124, 0.99863, 0.00062]
      - [2.378, 1.00076, 0.00057]
      - [2.618, 0.99999, 0.00061]
      - [2.878, 1.00014, 0.00058]
      - [3.124, 1.00101, 0.00062]
      - [3.378, 1.00016, 0.00057]
      - [3.613, 1.00015, 0.00063]
      - [3.878, 0.99981, 0.00058]
      - [4.124, 1.00042, 0.00062]
      - [4.376, 1.00126, 0.00057]
      - [4.618, 1.00055, 0.00061]
      - [4.875, 1.00051, 0.0006]
      - [5.124, 0.99962, 0.00062]
      - [5.375, 1.00067, 0.00059]
      - [5.618, 1.00014, 0.00061]
      - [5.875, 1.00087, 0.0006]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-125287507-planet-candidate/lightcurve.csv, label: 'The TESS brightness measurements
      used, with times'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA), ZTF light curves
    (IRSA). All public.
credit: {observed_by: NASA TESS; ESA Gaia; Zwicky Transient Facility, measured_by: 'Claude (Anthropic), from public
    images, photometry and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 7, 34, 61 and 111; Gaia DR4; ZTF DR23', usage_rules: Public
    archive data}
known_check:
  date: '2026-12-29'
  sources: ['Live AAVSO VSX, 3 arcminutes around the star, 29th December 2026', 'SIMBAD, South African mirror (data
      to 22nd April 2026)', ExoFOP (TESS objects of interest and community candidates), NASA Exoplanet Archive,
    T16 list of TESS year 1 candidates (2026), 'TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025),
      tables 2 and 3', Kounkel et al. 2021 (double-lined stars), VizieR tables from published papers that cover
      this position, 'Gaia DR4 transit, eclipsing binary, exoplanet candidate and orbit tables', 'RAVEN, EMONT and
      Planodia public tables on Zenodo', 'Ogiebo Survey, every file in its repository, 29th December 2026', 'Skydex
      findings, by TIC number and Gaia number, 29th December 2026', 'ZTF alerts, through ALeRCE, 15 arcseconds around
      the star']
  result: No planet, candidate, eclipse or variable star is listed at this star in any of these. The star has no
    ZTF alerts. SIMBAD entries added after 22nd April 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

A star a little bigger than the Sun, about 3,900 light years away in Puppis, dims by about 0.65% for roughly two and a half hours every 1.76 days. Something about as wide as Jupiter seems to be passing in front of it. Gaia's measurements suggest it's probably too light to be an ordinary star. It may be a giant planet, or a brown dwarf, which is an object between a planet and a star. A very small star is unlikely but not ruled out.

## Methods

We measured 2.36 million stars in TESS images from November and December 2026 (sectors 110 and 111) and searched for repeating dips. For this star we then measured the three earlier TESS sectors that cover it (7, 34 and 61), and checked the position of the dip in the images. We looked for the same dips in Gaia DR4 epoch photometry and in ZTF pictures, which are sharper than those from TESS. We also searched the Gaia DR4 epoch spectra for motion at the dip's period.

## Results

The dip appears in all four TESS sectors, with 52 dips covered. Alternate dips match (0.63 and 0.65%, +/- 0.03). The depth varies between sectors by more than its formal error, from 0.55 to 0.77% (+/- 0.05), which we put down to how the light curves were cleaned. In the images the dip lies on this star, and the only other star Gaia lists within 25 arcseconds is far too faint to cause it. Gaia measured the star 71 times. Five of those visits fell inside a predicted dip, and it was dimmer on all five, by 0.42 to 0.69%. Shuffling the Gaia measurements gives a match that good about once in 4,000 tries. ZTF pictures show a dip of 1.0 +/- 0.3% at the same times, though its colours don't agree well with each other. There's no second eclipse half an orbit later. A planet-sized object fits the shape of the dip clearly better than two equal stars eclipsing at twice the period.

## Discussion

This is a candidate. Its mass hasn't been measured, only limited, and a brown dwarf is still possible. The limit is slightly above where ordinary stars begin, at about 80 Jupiters. We put the chance of the companion being that heavy at under 1%, from the spectra alone. An independent check by Avi Agola puts it at about 2%, with a limit of about 116 Jupiters. The limit depends on the mass assumed for the star. A faint eclipsing pair hidden in this star's light could also imitate a planet, and wouldn't show up as motion. A few precise velocity measurements at opposite points of the orbit would help settle it.

## Corrections

- 29th December 2026: the first version of this page gave a mass limit of about 71 Jupiters, just below the lightest ordinary stars. It was too tight, because we had underestimated the noise in the spectra and allowed speeds below zero, which can't be real. A second analysis gives about 100 Jupiters, so the page no longer says the companion is too light to be a star. The period, depth and size haven't changed.
