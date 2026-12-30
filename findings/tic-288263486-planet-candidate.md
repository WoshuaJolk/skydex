---
id: tic-288263486-planet-candidate
name: TIC 288263486
short_description: A possible giant planet on a two-day orbit around a Sun-like star in Canis Major
claim: A 1.9% dip every 1.99065 days on TIC 288263486 (Tmag 13.9), seen in four TESS sectors from 2018 to 2026 and
  in Gaia DR4 brightness measurements, fits a companion of about 1.4 Jupiter radii. Our analysis of Gaia
  DR4 spectra limits its mass to below about 107 Jupiters (3 sigma), but an independent one by Avi Agola allows up to
  about 286, so a small red dwarf isn't ruled out.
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
coords: {ra_deg: 98.551121, dec_deg: -13.147528, epoch_mjd: null}
identifiers: [TIC 288263486, Gaia DR4 2951971159017818880, 2MASS 06341226-1308510]
summary_rows:
- {label: companion, value: about 1.4 Jupiter radii, dim: for a star of 1.07 solar radii (TESS Input Catalog)}
- {label: orbit, value: 1.99065 days, dim: mid-dip BJD 2460150.311 (+/- 0.002)}
- {label: mass limit, value: 'below about 107 Jupiters in our analysis, 286 in an independent one (3 sigma)', dim: K = 3.6 +/- 3.8 km/s
    in ours and 6 +/- 10.4 in Avi Agola's; a star of 80 Jupiters would give about 12 km/s}
- {label: seen by Gaia, value: Gaia sees the dip on this star at 11 sigma, dim: 0.9 +/- 0.1 times the TESS depth}
- {label: second eclipse, value: 0.01 +/- 0.04%, dim: none seen}
viewer_data:
  export_pill: P = 1.99065 d
  plot:
    mode: phase
    title: 'TIC 288263486: TESS brightness around mid-dip, four sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, 15-minute bins
      color: '#1d4ed8'
      style: points
      points:
      - [-5.874, 1.00158, 0.00112]
      - [-5.617, 1.00118, 0.00127]
      - [-5.367, 1.00135, 0.00117]
      - [-5.138, 1.00207, 0.00131]
      - [-4.873, 1.00019, 0.00114]
      - [-4.625, 1.00299, 0.00121]
      - [-4.369, 1.00057, 0.00117]
      - [-4.135, 1.00186, 0.00127]
      - [-3.874, 1.00024, 0.00112]
      - [-3.625, 1.00125, 0.00121]
      - [-3.366, 1.00088, 0.00117]
      - [-3.138, 1.00029, 0.00131]
      - [-2.872, 1.0021, 0.00112]
      - [-2.623, 1.00139, 0.00124]
      - [-2.37, 1.001, 0.00115]
      - [-2.138, 1.00335, 0.00131]
      - [-1.871, 1.00058, 0.00112]
      - [-1.627, 1.00112, 0.00122]
      - [-1.368, 0.99755, 0.00117]
      - [-1.139, 0.98811, 0.00131]
      - [-0.873, 0.98543, 0.00112]
      - [-0.624, 0.98045, 0.00125]
      - [-0.37, 0.98176, 0.00117]
      - [-0.139, 0.97881, 0.00131]
      - [0.127, 0.97919, 0.00114]
      - [0.376, 0.98088, 0.00125]
      - [0.632, 0.98024, 0.00119]
      - [0.861, 0.98126, 0.00131]
      - [1.127, 0.99083, 0.00114]
      - [1.376, 0.99774, 0.00125]
      - [1.632, 1.00055, 0.00119]
      - [1.861, 0.99893, 0.00131]
      - [2.127, 0.99803, 0.00114]
      - [2.376, 0.99608, 0.00125]
      - [2.632, 0.99936, 0.00119]
      - [2.861, 0.99855, 0.00131]
      - [3.127, 0.99948, 0.00114]
      - [3.375, 0.9976, 0.00125]
      - [3.632, 0.99954, 0.00119]
      - [3.872, 0.99584, 0.00125]
      - [4.127, 0.99895, 0.00114]
      - [4.391, 0.99776, 0.00122]
      - [4.632, 1.00146, 0.00119]
      - [4.872, 0.99474, 0.00125]
      - [5.127, 0.99954, 0.00114]
      - [5.391, 0.99475, 0.00122]
      - [5.633, 0.99698, 0.00119]
      - [5.872, 0.99434, 0.00125]
reproduce:
  command: null
  files:
  - {path: findings/code/tic-288263486-planet-candidate/lightcurve.csv, label: 'The TESS brightness measurements
      used, with times'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA), ZTF light curves
    (IRSA). All public.
credit: {observed_by: NASA TESS; ESA Gaia; Zwicky Transient Facility, measured_by: 'Claude (Anthropic), from public
    images, photometry and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sectors 6, 33, 87 and 111; Gaia DR4; ZTF DR23', usage_rules: Public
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
  result: No planet, candidate, eclipse or variable star is listed at this star in any of these. ZTF sent one alert
    at this position, ZTF20adablrb, a single faint detection on 9th October 2021. It came about 11 hours from the
    nearest dip, and ZTF's own software scored it as almost certainly not real. SIMBAD entries added after 22nd
    April 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

A star much like the Sun, about 3,100 light years away in Canis Major, dims by about 2% for a little under three hours every two days. Something wider than Jupiter seems to be passing in front of it. It may be a giant planet or a brown dwarf, which is an object between a planet and a star. A small red dwarf star is also still possible.

## Methods

We measured 2.36 million stars in TESS images from November and December 2026 (sectors 110 and 111) and searched for repeating dips. For this star we then measured the three earlier TESS sectors that cover it (6, 33 and 87), and checked the position of the dip in the images. We looked for the same dips in Gaia DR4 epoch photometry and in ZTF pictures, which are sharper than those from TESS. We also searched the Gaia DR4 epoch spectra for motion at the dip's period.

## Results

The dip appears in all four TESS sectors, with 43 dips covered. Alternate dips match (1.99 and 1.85%, +/- 0.06). A few bad stretches of data leave the brightness slightly uneven just after the dip. In the images the dip lies within about an arcsecond of this star, and the nearest other star Gaia lists is 20 arcseconds away. Gaia measured the star 87 times, and it was dimmer on seven of the eight visits near a predicted dip. The other came just outside the dip's edge. ZTF pictures show a dip of 1.4 +/- 0.3% at the same times. There's no second eclipse half an orbit later. A planet-sized object fits the shape of the dip clearly better than two equal stars eclipsing at twice the period.

The mass limit depends on how the Gaia spectra are analysed. Ours compares them with spectra of similar real stars. Most of the 35 we tried give limits of 81 to 107 Jupiters, but the poorer matches go up to about 180. Avi Agola's follow-up uses a simpler comparison, with only the three strong calcium lines, and tests it on 300 wrong orbits. It finds a larger error and a limit of about 286 Jupiters.

## Discussion

This is a candidate. Its mass hasn't been measured, only limited, and a brown dwarf or a small star is still possible. A red dwarf of about 0.13 solar masses would be about the right size, as Agola points out. A faint eclipsing pair hidden in this star's light could also imitate a planet. A few precise velocity measurements at opposite points of the orbit would help settle it.

## Corrections

- 30th December 2026: the first version gave only our own mass limit of about 107 Jupiters. Avi Agola's follow-up confirmed the dips and found a much looser limit of about 286. The page now gives both, and says that a small red dwarf is still possible. The period, depth and size haven't changed. Thank you to Avi Agola for checking.
