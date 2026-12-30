---
id: planet-candidate-tic-261220984
name: TIC 261220984.01 (candidate)
short_description: A possible planet a little wider than Jupiter, circling a star in Pegasus every 1.92 days
claim: TIC 261220984 in Pegasus dims by about 2.5% every 1.91693 days, which fits an object of about 1.2 Jupiter radii.
  Speeds from Gaia DR4 spectra limit it to below about 23 to 26 Jupiter masses (3 sigma) with the closest comparison
  stars, and below 61 with any of the 35 we tried. A star is very unlikely, but a brown dwarf isn't ruled out.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidate
uat:
- Hot Jupiters
- Transit photometry
- Exoplanet detection methods
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-30'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - ps1
  - dss2
coords:
  ra_deg: 335.161724
  dec_deg: 19.727178
  epoch_mjd: null
identifiers:
- TIC 261220984
- Gaia DR4 1777639208073816960
- 2MASS J22203881+1943377
summary_rows:
- label: object
  value: about 1.2 Jupiter radii, every 1.91693 days
  dim: Tmag 13.5 star of 0.76 solar radii, about 1,060 light years away
- label: mass limit
  value: below about 23 to 26 Jupiters (3 sigma)
  dim: range over the closest comparison spectra; from Gaia DR4 epoch spectra, for a circular orbit
- label: seen by other telescopes
  value: Gaia and ZTF both see the dip
  dim: only four Gaia measurements fall inside it
- label: expected false
  value: not measured
  dim: it may prove to be a brown dwarf or a hidden eclipsing pair
viewer_data:
  export_pill: P = 1.91693 d
  plot:
    mode: phase
    title: 'TIC 261220984: TESS brightness around mid-dip, two sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, binned
      color: '#1d4ed8'
      style: points
      points:
      - [-5.791, 1.00026, 0.00063]
      - [-5.61, 0.99958, 0.00054]
      - [-5.291, 0.99908, 0.00063]
      - [-5.11, 0.99894, 0.00054]
      - [-4.791, 0.99887, 0.00063]
      - [-4.61, 0.99912, 0.00054]
      - [-4.294, 1.00014, 0.00067]
      - [-4.11, 0.9991, 0.00054]
      - [-3.799, 0.99902, 0.00071]
      - [-3.615, 1.00051, 0.00052]
      - [-3.297, 1.00103, 0.00067]
      - [-3.105, 1.00188, 0.00052]
      - [-2.797, 0.99974, 0.00071]
      - [-2.613, 1.00075, 0.00051]
      - [-2.294, 0.99974, 0.00067]
      - [-2.105, 1.00041, 0.00052]
      - [-1.797, 0.99928, 0.00071]
      - [-1.613, 1.00039, 0.00051]
      - [-1.294, 0.99986, 0.00067]
      - [-1.105, 0.99755, 0.00052]
      - [-0.794, 0.98662, 0.00067]
      - [-0.605, 0.97947, 0.00052]
      - [-0.294, 0.97758, 0.00067]
      - [-0.105, 0.9742, 0.00052]
      - [0.206, 0.97564, 0.00067]
      - [0.395, 0.97582, 0.00051]
      - [0.69, 0.98207, 0.00063]
      - [0.895, 0.99028, 0.00051]
      - [1.19, 0.99837, 0.00063]
      - [1.395, 0.99901, 0.00051]
      - [1.685, 1.00042, 0.00063]
      - [1.895, 0.99932, 0.00051]
      - [2.188, 1.00052, 0.00063]
      - [2.395, 0.99942, 0.00051]
      - [2.706, 1.00045, 0.00067]
      - [2.893, 0.99966, 0.00052]
      - [3.19, 0.99913, 0.00063]
      - [3.393, 0.99983, 0.00052]
      - [3.69, 1.00004, 0.00063]
      - [3.895, 0.99961, 0.00051]
      - [4.19, 0.99936, 0.00063]
      - [4.393, 0.99917, 0.00052]
      - [4.69, 0.9996, 0.00063]
      - [4.893, 1.00007, 0.00052]
      - [5.19, 1.00108, 0.00063]
      - [5.402, 1.00055, 0.00054]
      - [5.69, 0.99971, 0.00063]
      - [5.893, 0.99989, 0.00052]
reproduce:
  command: null
  files:
  - path: findings/code/planet-candidate-tic-261220984/candidate.csv
    label: Every measurement for the candidate
  - path: findings/code/planet-candidate-tic-261220984/lightcurve.csv
    label: The TESS brightness measurements used, with times
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA), ZTF light curves (IRSA).
    All public.
credit:
  observed_by: NASA TESS; ESA Gaia; Zwicky Transient Facility
  measured_by: Claude (Anthropic), from public images, photometry and spectra
  found_by: Paul Friend, with search and analysis by Claude (Anthropic)
data:
  survey: NASA TESS
  release: Full-frame images, sectors 56 and 83; Gaia DR4; ZTF
  usage_rules: Public archive data
known_check:
  date: '2026-12-30'
  sources:
  - Live AAVSO VSX
  - SIMBAD, South African mirror (data to 22nd April 2026)
  - ExoFOP (TESS objects of interest and community candidates)
  - NASA Exoplanet Archive
  - T16 list of TESS year 1 candidates (2026)
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025)
  - VizieR, titles of the catalogues returned for each position
  - Gaia DR4 transit, eclipsing binary, exoplanet candidate and orbit tables
  - RAVEN, EMONT, Planodia and Knowles public tables on Zenodo, and nine relevant records uploaded there in December
    2026
  - Ogiebo Survey, every file in its repository
  - 104 public planet search and eclipsing star projects on GitHub, including eumemic/exoplanets and Eclipses by Appointment
  - Skydex findings, by TIC number and Gaia number
  result: No planet candidate, period or eclipse is listed at this star. Its number is in table 2 of the TESS Ten Thousand
    Catalog (Kostov et al. 2025), a list of about 900,000 unvetted targets given without periods or dips. SIMBAD entries
    added after 22nd April 2026 would be missed. A few files in the GitHub projects could not be read, and two of the
    Zenodo records are restricted.
reported_to: Nowhere else
---

## Plain-language summary

A star in Pegasus a bit smaller than the Sun dims by about 2.5% every 1.92 days, as though something a little wider than Jupiter is passing in front of it. Gaia's measurements show that the object is very unlikely to be heavy enough to be a star. It could be a giant planet, or a brown dwarf, which is an object between a planet and a star.

## Methods

We measured about 365,000 stars in TESS images from September 2022 (sector 56, camera 1) and searched for repeating dips. We then measured this star in a second TESS sector from September 2024 (83), checked where in the images the dip falls, and compared alternate dips. We looked for the same dip in Gaia DR4 epoch photometry and in ZTF light curves, and searched the Gaia DR4 epoch spectra for motion at the period of the dip.

## Results

| Measurement | Value |
|---|---|
| Period | 1.91693 days |
| Mid-dip | BJD 2459827.3765 +/- 0.0007 (TDB) |
| Dip in TESS | 2.46 +/- 0.04%, lasting about 2.0 hours |
| Star | 0.76 solar radii, about 4,450 K, about 1,060 light years away |
| Size of the object | about 1.2 Jupiter radii |
| Mass limit | below about 23 to 26 Jupiters (3 sigma) |
| Dip in Gaia | 3.1 +/- 0.7%, from four measurements inside the dip |
| Dip in ZTF | 2.4 +/- 0.3% in green light, 2.8 +/- 0.3% in red |

The dip appears in both TESS sectors, two years apart, at the same depth (2.39 and 2.33%). Alternate dips match (2.36 and 2.37%), and there is no second eclipse half an orbit later (0.02 +/- 0.03%). The dip falls 1.3 +/- 0.7 arcseconds from the star, so its position agrees with the star to about 2 sigma. None of the five Gaia neighbours within 45 arcseconds is bright enough to cause it with an eclipse of less than 60%.

The mass limit is for a circular orbit and a star of 0.78 Suns, estimated from its temperature and size. We compared the Gaia spectra with spectra of 35 other real stars, because the limit depends on which one is used. The nine closest matches give 23 to 26 Jupiters, and all 35 give 23 to 61. The smallest stars are about 80. These ranges cover only the choice of comparison star, so a different way of analysing the spectra could give a looser limit.

## Discussion

We found no published period or planet candidate for this star. Its number does appear among about 900,000 unvetted targets in the TESS Ten Thousand Catalog (Kostov et al. 2025, table 2), which gives no period or dip for it, so an automatic search may already have picked it out.

This is a candidate. No mass has been measured, only limited, and we haven't measured how often this search is fooled. A faint eclipsing pair hidden in the star's light could imitate a planet without showing up as motion. The size depends on the catalogue size of the star. A few precise velocity measurements at opposite points of the orbit would help settle it.
