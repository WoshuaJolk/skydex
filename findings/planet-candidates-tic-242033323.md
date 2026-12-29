---
id: planet-candidates-tic-242033323
name: TIC 242033323.01 (candidate)
batch_count: 2
short_description: Two possible planets a little wider than Jupiter, found in TESS pictures of Capricornus
claim: 'Two stars show repeating dips that fit planets of about 1.1 to 1.5 Jupiter radii: TIC 242033323 every 7.249
  days and TIC 165026063 every 1.28819 days. Speeds from Gaia DR4 spectra limit the companions to below about 21
  and 116 Jupiter masses (3 sigma). That rules out an ordinary star for the first, though not a brown dwarf, and
  leaves a very small star just possible for the second.'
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
coords: {ra_deg: 323.293066, dec_deg: -13.120589, epoch_mjd: null}
identifiers: [TIC 242033323, TIC 165026063, Gaia DR4 6843084466873735168, Gaia DR4 6842635350734411008]
summary_rows:
- {label: lead object, value: 'TIC 242033323, about 1.1 to 1.2 Jupiter radii, 7.249 days', dim: Tmag 10.9 star about
    twice the width of the Sun; below about 21 Jupiters}
- {label: sample, value: '2 candidates, about 1.1 to 1.5 Jupiter radii', dim: 'Tmag 10.9 and 14.1, orbits of 7.25
    and 1.29 days'}
- {label: mass limits, value: below about 21 and 116 Jupiters (3 sigma), dim: 'from Gaia DR4 epoch spectra, for
    circular orbits'}
- {label: seen by Gaia, value: a clear dip on both, dim: 0.43 +/- 0.07% and 3.1 +/- 0.4%}
- {label: expected false, value: not measured, dim: either may prove to be a brown dwarf or an eclipsing star}
viewer_data:
  export_pill: P = 7.249 d
  plot:
    mode: phase
    title: 'TIC 242033323: TESS brightness around mid-dip, four dips folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, binned
      color: '#1d4ed8'
      style: points
      points:
      - [-15.527, 1.00022, 0.00033]
      - [-14.777, 1.00042, 0.00023]
      - [-13.879, 0.99963, 0.00027]
      - [-13.176, 0.99968, 0.00027]
      - [-12.327, 0.99992, 0.00025]
      - [-11.607, 1.00011, 0.00029]
      - [-10.777, 1.00023, 0.00023]
      - [-9.878, 1.00003, 0.00027]
      - [-9.175, 0.99991, 0.00027]
      - [-8.327, 0.99941, 0.00025]
      - [-7.606, 1.00006, 0.00029]
      - [-6.776, 0.99986, 0.00023]
      - [-5.941, 0.99931, 0.00029]
      - [-5.23, 0.9996, 0.00025]
      - [-4.326, 0.99978, 0.00025]
      - [-3.606, 0.99903, 0.00029]
      - [-2.776, 0.99666, 0.00023]
      - [-1.941, 0.99574, 0.00029]
      - [-1.23, 0.99545, 0.00025]
      - [-0.326, 0.99584, 0.00025]
      - [0.395, 0.99608, 0.00029]
      - [1.224, 0.99666, 0.00023]
      - [1.974, 0.99704, 0.00033]
      - [2.724, 0.99699, 0.00023]
      - [3.623, 0.99898, 0.00027]
      - [4.326, 1.00031, 0.00027]
      - [5.174, 1.00064, 0.00025]
      - [5.895, 1.00023, 0.00029]
      - [6.725, 1.00029, 0.00023]
      - [7.624, 1.00063, 0.00027]
      - [8.326, 1.0002, 0.00027]
      - [9.175, 1.00044, 0.00025]
      - [9.895, 1.00013, 0.00029]
      - [10.725, 1.00042, 0.00023]
      - [11.56, 1.00023, 0.00029]
      - [12.272, 1.00008, 0.00025]
      - [13.175, 0.99982, 0.00025]
      - [13.896, 1.00001, 0.00029]
      - [14.726, 0.99985, 0.00023]
      - [15.561, 1.00006, 0.00029]
reproduce:
  command: null
  files:
  - {path: findings/code/planet-candidates-tic-242033323/candidates.csv, label: Every measurement for the two candidates}
  - {path: findings/code/planet-candidates-tic-242033323/lightcurves.csv, label: 'The TESS brightness measurements
      used, with times'}
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA), ZTF light curves
    (IRSA). All public.
credit: {observed_by: NASA TESS; ESA Gaia; Zwicky Transient Facility, measured_by: 'Claude (Anthropic), from public
    images, photometry and spectra', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic)'}
data: {survey: NASA TESS, release: 'Full-frame images, sector 92; Gaia DR4; ZTF DR23', usage_rules: Public archive
    data}
known_check:
  date: '2026-12-29'
  sources: [Live AAVSO VSX, 'SIMBAD, South African mirror (data to 22nd April 2026)', ExoFOP (TESS objects of interest
      and community candidates), NASA Exoplanet Archive, T16 list of TESS year 1 candidates (2026), 'TESS Ten Thousand
      Catalog of eclipsing binaries (Kostov et al. 2025), tables 2 and 3', VizieR tables from published papers that
      cover these positions, 'Gaia DR4 variability, transit, eclipsing binary, exoplanet candidate and orbit tables',
    'RAVEN, EMONT, Planodia and Knowles public tables on Zenodo', 'Ogiebo Survey, every file in its repository',
    'ZTF alerts, through ALeRCE', 'About 60 public planet search projects on GitHub, including eumemic/exoplanets',
    'Skydex findings, by TIC number and Gaia number']
  result: No planet candidate or eclipse is listed at either star. ZTF has four isolated alerts at TIC 165026063,
    which ALeRCE's quick image classifier labels as a variable star, with no mention of eclipses. SIMBAD entries
    added after 22nd April 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

Two stars in Capricornus each dim slightly at regular intervals, as though something a little wider than Jupiter is passing in front of them. Gaia's measurements show that the object circling the brighter star, TIC 242033323, is too light to be an ordinary star. It could be a giant planet or a brown dwarf, which is an object between a planet and a star. The one circling TIC 165026063 is probably too light as well, but a very small star isn't ruled out.

## Methods

We measured just under two million stars in TESS images from May 2025 (sector 92) and searched for repeating dips. For the best ones we checked where in the images each dip falls and compared alternate dips. We then looked for the same dips in Gaia DR4 epoch photometry and in ZTF light curves, and searched the Gaia DR4 epoch spectra for motion at the period of the dip.

## Results

| TIC | Days | Dip | Star (Suns) | Size (Jupiters) | Mass limit (Jupiters) | TESS sectors |
|---|---|---|---|---|---|---|
| 242033323 | 7.2490 | 0.39% | 1.97 | about 1.1 to 1.2 | below 21 | 92 |
| 165026063 | 1.28819 | 4.00% | 0.79 | about 1.4 to 1.5 | below 116 | 92 |

Two separate analyses of the same data, using different code, agree on the periods. For the mass we give the looser of their two limits, at 3 sigma, for circular orbits and star masses estimated from temperature and size. Where their sizes differ we give both. Alternate dips match in both, and neither shows a second eclipse half an orbit later. Each star has only one TESS sector, so the periods also rest on older pictures.

- TIC 242033323 is bright. TESS saw four dips. Gaia was looking during four earlier ones and measured 0.43 +/- 0.07%, which settles the period. It's too bright for ZTF. Gaia lists no other star close enough to cause the dip.
- TIC 165026063 shows 19 deep dips in TESS. Gaia and ZTF both see them, at 3.1 +/- 0.4% and 4.0 +/- 0.4%. The nearest other star Gaia lists is 19 arcseconds away and far too faint to matter.

## Discussion

These are candidates. No mass has been measured, only limited, and we haven't measured how often this search is fooled. A faint eclipsing pair hidden in a star's light could imitate a planet without showing up as motion. A few precise velocity measurements at opposite points of each orbit would help settle them. TIC 242033323 is bright enough to be the better place to start.
