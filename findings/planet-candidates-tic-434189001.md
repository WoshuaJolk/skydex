---
id: planet-candidates-tic-434189001
name: TIC 434189001.01 (candidate)
batch_count: 3
short_description: Three possible planets a little wider than Jupiter, found in TESS pictures of Pegasus
claim: 'Three stars in Pegasus show repeating dips that fit objects of about 1.1 to 1.3 Jupiter radii: TIC 434189001
  every 3.44860 days, TIC 28438952 every 1.54653 days and TIC 354201899 every 1.78953 days. Speeds from Gaia DR4 spectra
  limit the companions to below about 30 to 35, 40 to 58 and 45 to 53 Jupiter masses (3 sigma), depending on the comparison
  star used. Stars are unlikely, but brown dwarfs aren''t ruled out.'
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
  ra_deg: 341.08992
  dec_deg: 19.872323
  epoch_mjd: null
identifiers:
- TIC 434189001
- TIC 28438952
- TIC 354201899
- Gaia DR4 2833741257791964288
- Gaia DR4 2840895401997464960
- Gaia DR4 2762180024534534528
summary_rows:
- label: lead object
  value: TIC 434189001, about 1.1 Jupiter radii, 3.44860 days
  dim: Tmag 13.1 star a little smaller than the Sun, about 1,300 light years away
- label: sample
  value: 3 candidates, about 1.1 to 1.3 Jupiter radii
  dim: Tmag 13.1 to 13.8, orbits of 1.5 to 3.4 days
- label: mass limits
  value: below about 30 to 35, 40 to 58 and 45 to 53 Jupiters (3 sigma)
  dim: ranges over the closest comparison spectra; from Gaia DR4 epoch spectra, for circular orbits
- label: seen by other telescopes
  value: all three in Gaia, two clearly in ZTF
  dim: the third has only five ZTF points inside the dip
- label: expected false
  value: not measured
  dim: any of them may prove to be a brown dwarf or an eclipsing star
viewer_data:
  export_pill: P = 3.44860 d
  plot:
    mode: phase
    title: 'TIC 434189001: TESS brightness around mid-dip, two sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, binned
      color: '#1d4ed8'
      style: points
      points:
      - [-5.826, 1.00011, 0.00067]
      - [-5.573, 1.00073, 0.00078]
      - [-5.326, 0.999, 0.00067]
      - [-5.073, 0.99965, 0.00078]
      - [-4.826, 1.00005, 0.00067]
      - [-4.573, 1.00111, 0.00078]
      - [-4.326, 1.00072, 0.00067]
      - [-4.073, 1.00014, 0.00078]
      - [-3.826, 1.00042, 0.00067]
      - [-3.573, 0.99951, 0.00078]
      - [-3.326, 0.99968, 0.00067]
      - [-3.073, 1.0008, 0.00078]
      - [-2.826, 1.00011, 0.00067]
      - [-2.573, 1.00024, 0.00078]
      - [-2.326, 0.99997, 0.00067]
      - [-2.073, 0.99948, 0.00078]
      - [-1.826, 0.99902, 0.00067]
      - [-1.573, 0.99967, 0.00078]
      - [-1.33, 0.99949, 0.00071]
      - [-1.073, 0.99913, 0.00078]
      - [-0.83, 0.99332, 0.00071]
      - [-0.573, 0.98593, 0.00078]
      - [-0.33, 0.98216, 0.00071]
      - [-0.074, 0.98444, 0.00073]
      - [0.174, 0.98245, 0.00067]
      - [0.426, 0.98395, 0.00073]
      - [0.674, 0.9884, 0.00067]
      - [0.927, 0.99601, 0.00078]
      - [1.169, 0.99996, 0.00071]
      - [1.427, 0.99977, 0.00078]
      - [1.674, 0.99918, 0.00067]
      - [1.927, 0.99998, 0.00078]
      - [2.169, 1.00002, 0.00071]
      - [2.426, 1.00123, 0.00073]
      - [2.674, 1.00111, 0.00067]
      - [2.926, 0.99874, 0.00073]
      - [3.169, 0.99985, 0.00071]
      - [3.426, 0.99966, 0.00073]
      - [3.669, 0.99985, 0.00071]
      - [3.926, 1.00013, 0.00073]
      - [4.174, 0.99936, 0.00067]
      - [4.427, 0.99916, 0.00078]
      - [4.674, 0.99919, 0.00067]
      - [4.927, 0.99951, 0.00078]
      - [5.174, 0.9987, 0.00067]
      - [5.426, 1.00019, 0.00073]
      - [5.674, 1.0006, 0.00067]
      - [5.926, 1.00038, 0.00073]
reproduce:
  command: null
  files:
  - path: findings/code/planet-candidates-tic-434189001/candidates.csv
    label: Every measurement for the three candidates
  - path: findings/code/planet-candidates-tic-434189001/lightcurves.csv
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
  result: No planet candidate or eclipse is listed at any of the three stars. SIMBAD entries added after 22nd April 2026
    would be missed. A few files in the GitHub projects could not be read, and two of the Zenodo records are restricted.
reported_to: Nowhere else
---

## Plain-language summary

Three stars in Pegasus each dim by 2 to 3% at regular intervals, as though something a little wider than Jupiter is passing in front of them. Gaia's measurements show that the objects are unlikely to be heavy enough to be stars, most clearly for TIC 434189001. They could be giant planets, or brown dwarfs, which are objects between a planet and a star.

## Methods

We measured about 365,000 stars in TESS images from September 2022 (sector 56, camera 1) and searched for repeating dips. For the best ones we measured a second TESS sector from September 2024 (83), checked where in the images each dip falls, and compared alternate dips. We then looked for the same dips in Gaia DR4 epoch photometry and in ZTF light curves, and searched the Gaia DR4 epoch spectra for motion at the period of the dip.

## Results

| TIC | Days | Dip | Star (Suns) | Size (Jupiters) | Mass limit (Jupiters) | Gaia dip | ZTF dip |
|---|---|---|---|---|---|---|---|
| 434189001 | 3.44860 | 1.7% | 0.88 | about 1.1 | below 30 to 35 | 1.5 +/- 0.2% | 1.5 +/- 0.2% |
| 28438952 | 1.54653 | 2.0% | 0.91 | about 1.3 | below 40 to 58 | 2.0 +/- 0.2% | 2.2 +/- 0.1% |
| 354201899 | 1.78953 | 2.9% | 0.73 | about 1.2 | below 45 to 53 | 2.9 +/- 0.6% | 3.4 +/- 0.8% |

All three dips appear in both TESS sectors, two years apart. Alternate dips match (1.76 and 1.70%, 1.99 and 1.99%, 2.73 and 2.74%), and none of the stars shows a second eclipse half an orbit later. Each dip falls within 1.5 arcseconds of its star, which is about the accuracy of the measurement. The only neighbour bright enough to matter is a star of similar brightness 32 arcseconds from TIC 434189001, and the dip clearly isn't on it.

The mass limits are at 3 sigma, for circular orbits and star masses of 0.89, 0.92 and 0.75 Suns, estimated from temperature and size. We compared the Gaia spectra with spectra of 35 other real stars, because the limit depends on which one is used. The table gives the range over the closest matches (8, 29 and 6 of them). Over all 35, the limits for TIC 434189001 run from 29 to 58. For the other two the poorest match gives 97 and 108, which is heavy enough to be a small star. These ranges cover only the choice of comparison star, so a different way of analysing the spectra could give looser limits.

For TIC 28438952, ZTF's green-light dip (2.8 +/- 0.3%) is deeper than its red-light one (2.0 +/- 0.2%). A planet should give nearly the same depth in both. The difference is about 2.6 sigma, so it may be chance, but it's worth checking.

## Discussion

These are candidates. No mass has been measured, only limited, and we haven't measured how often this search is fooled. A faint eclipsing pair hidden in a star's light could imitate a planet without showing up as motion. The sizes depend on catalogue sizes for the stars. A few precise velocity measurements at opposite points of each orbit would help settle them. TIC 434189001 is the brightest and has the tightest limit, so it's the best place to start.
