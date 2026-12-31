---
id: planet-candidates-tic-352804248
name: TIC 352804248.01 (candidate)
batch_count: 3
short_description: Two possible planets wider than Jupiter in Pegasus, and a third in Pisces whose star is probably double
claim: 'Three stars show repeating dips that fit objects wider than Jupiter: TIC 352804248 every 10.0573 days (about
  1.1 to 1.3 Jupiter radii), TIC 91027771 every 4.93635 days (about 1.6) and TIC 423270845 every 2.59679 days. Speeds
  from Gaia DR4 spectra limit the first two to below about 33 to 54 and 34 to 37 Jupiter masses (3 sigma), depending
  on the comparison star used. Avi Agola has shown that TIC 423270845 is very probably two stars close together, so its
  object would be about 1.2 to 2.0 Jupiter radii, and it could be a planet, a brown dwarf or a small star.'
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidate
uat:
- Hot Jupiters
- Transit photometry
- Exoplanet detection methods
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-31'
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
  ra_deg: 322.844991
  dec_deg: 3.106049
  epoch_mjd: null
identifiers:
- TIC 352804248
- TIC 423270845
- TIC 91027771
- Gaia DR4 2697940095608824832
- Gaia DR4 2665201037380345472
- Gaia DR4 2844956860511468672
summary_rows:
- label: lead object
  value: TIC 352804248, about 1.1 to 1.3 Jupiter radii, 10.0573 days
  dim: Tmag 12.0 star about 2.2 times as wide as the Sun, about 2,300 light years away
- label: sample
  value: 3 candidates, about 1.1 to 2.0 Jupiter radii
  dim: the widest value is for TIC 423270845, if the dip is on the fainter of its two stars
- label: mass limits
  value: 'TIC 352804248: below about 33 to 54 Jupiters; TIC 91027771: 34 to 37 (3 sigma)'
  dim: from Gaia DR4 epoch spectra, for circular orbits; no firm limit for TIC 423270845, which is probably a double
    star
- label: seen by other telescopes
  value: two of the three, in Gaia, ZTF and ASAS-SN
  dim: the lead object has only been seen by TESS so far
- label: expected false
  value: not measured
  dim: any of them may prove to be a brown dwarf or an eclipsing star
viewer_data:
  export_pill: P = 10.0573 d
  plot:
    mode: phase
    title: 'TIC 352804248: TESS brightness around mid-dip, two sectors folded'
    x_label: Hours from mid-dip
    y_label: Relative brightness
    y_ref: 1
    series:
    - label: TESS full-frame images, binned
      color: '#1d4ed8'
      style: points
      points:
      - [-5.868, 0.99997, 0.0007]
      - [-5.564, 1.00001, 0.0006]
      - [-5.368, 0.99901, 0.0007]
      - [-5.064, 0.99971, 0.0006]
      - [-4.868, 1.00034, 0.0007]
      - [-4.564, 0.99979, 0.0006]
      - [-4.368, 0.999, 0.0007]
      - [-4.064, 0.99911, 0.0006]
      - [-3.868, 1.00045, 0.0007]
      - [-3.564, 0.99977, 0.0006]
      - [-3.368, 0.9997, 0.0007]
      - [-3.064, 0.9999, 0.0006]
      - [-2.868, 0.99842, 0.0007]
      - [-2.564, 0.99634, 0.0006]
      - [-2.368, 0.99691, 0.0007]
      - [-2.064, 0.99662, 0.0006]
      - [-1.868, 0.99603, 0.0007]
      - [-1.564, 0.99552, 0.0006]
      - [-1.368, 0.99719, 0.0007]
      - [-1.064, 0.99673, 0.0006]
      - [-0.868, 0.99516, 0.0007]
      - [-0.564, 0.99586, 0.0006]
      - [-0.368, 0.99576, 0.0007]
      - [-0.064, 0.99626, 0.0006]
      - [0.132, 0.99594, 0.0007]
      - [0.436, 0.99567, 0.0006]
      - [0.632, 0.99608, 0.0007]
      - [0.936, 0.99708, 0.0006]
      - [1.132, 0.99619, 0.0007]
      - [1.436, 0.99655, 0.0006]
      - [1.632, 0.99632, 0.0007]
      - [1.936, 0.9958, 0.0006]
      - [2.132, 0.99597, 0.0007]
      - [2.436, 0.99661, 0.0006]
      - [2.632, 0.99679, 0.0007]
      - [2.936, 0.99888, 0.0006]
      - [3.132, 0.99937, 0.0007]
      - [3.436, 0.99896, 0.0006]
      - [3.632, 0.999, 0.0007]
      - [3.936, 0.99985, 0.0006]
      - [4.132, 0.99979, 0.0007]
      - [4.451, 0.99977, 0.00081]
      - [4.632, 1.00034, 0.0007]
      - [4.951, 0.99962, 0.00081]
      - [5.132, 0.9996, 0.0007]
      - [5.451, 1.0001, 0.00081]
      - [5.632, 0.99946, 0.0007]
      - [5.951, 0.99992, 0.00081]
reproduce:
  command: null
  files:
  - path: findings/code/planet-candidates-tic-352804248/candidates.csv
    label: Measurements for the three candidates
  - path: findings/code/planet-candidates-tic-352804248/lightcurves.csv
    label: The TESS brightness measurements used, with times
  data_inputs: TESS full-frame images (MAST), Gaia DR4 epoch photometry and epoch spectra (ESA), ZTF light curves (IRSA).
    All public.
credit:
  observed_by: NASA TESS; ESA Gaia; Zwicky Transient Facility
  measured_by: Claude (Anthropic), from public images, photometry and spectra
  found_by: Paul Friend, with search and analysis by Claude (Anthropic)
data:
  survey: NASA TESS
  release: Full-frame images, sectors 42, 55, 56, 70, 82, 83 and 92; Gaia DR4; ZTF
  usage_rules: Public archive data
known_check:
  date: '2026-12-31'
  sources:
  - Live AAVSO VSX
  - SIMBAD, South African mirror (data to 22nd April 2026)
  - ExoFOP (TESS objects of interest and community candidates)
  - TESS Ten Thousand Catalog of eclipsing binaries, with its unvetted list (Kostov et al. 2025), on the South African
    VizieR mirror
  - T16 list of TESS year 1 candidates (2026)
  - Gaia DR4 orbit and acceleration tables
  - RAVEN, EMONT, Planodia and Knowles public tables on Zenodo (copies saved by 30th December 2026)
  - Artemis planet candidates, a long-period transit catalogue and lost-transits, uploaded to Zenodo on 30th and 31st
    December 2026
  - Ogiebo Survey, every file in its repository
  - 113 public planet search and eclipsing star projects on GitHub, including eumemic/exoplanets and Eclipses by Appointment
  - Skydex findings, by TIC number and Gaia number
  result: No planet candidate or eclipse is listed at any of the three stars in these sources. A few other Zenodo uploads
    from those two days were not read. We did not run a search of every VizieR catalogue at the three positions. SIMBAD
    entries added after 22nd April 2026 would be missed.
reported_to: Nowhere else
---

## Plain-language summary

Two stars in Pegasus and one in Pisces each dim by between 0.3 and 1.3% at regular intervals, as though something wider than Jupiter is passing in front of them. For the two in Pegasus, Gaia's measurements show that the objects are unlikely to be heavy enough to be stars. They could be giant planets or brown dwarfs, which are objects between a planet and a star. The one in Pisces is less certain, because its star is very probably two stars close together, so the object could also be a small star.

## Methods

We searched TESS images from August and September 2024 (sectors 82 and 83, camera 1) for repeating dips. For the best ones we measured every other TESS sector that covers the star, checked where in the images each dip falls, and compared alternate dips. We then looked for the same dips in Gaia DR4 epoch photometry, in white, blue and red light, and in ZTF light curves. We also searched the Gaia DR4 epoch spectra for motion at the period of the dip.

## Results

| TIC | Days | Dip | Star (Suns) | Size (Jupiters) | Mass limit (Jupiters) | Gaia dip | TESS sectors |
|---|---|---|---|---|---|---|---|
| 352804248 | 10.0573 | 0.27 to 0.38% | 2.25 | about 1.1 to 1.3 | below 33 to 54 | no visit in a dip | 55, 82 |
| 423270845 | 2.59679 | 1.32% | probably two stars | about 1.2 to 2.0 | no firm limit | 1.5 +/- 0.1% | 42, 56, 70, 83, 92 |
| 91027771 | 4.93635 | 0.65% | 2.16 | about 1.6 | below 34 to 37 | 0.7 +/- 0.1% | 56, 83 |

Each dip appears in every sector listed, at least two years apart. Alternate dips agree to within 2 sigma, and none of the stars shows a second eclipse half an orbit later.

- TIC 352804248 dips for six hours with a flat bottom, as a planet crossing a larger star should. TESS saw five dips. No other telescope has caught one yet. We measured a depth of 0.35 to 0.38%, depending on the method. Avi Agola's own processing of the TESS images gave 0.27%, and neither of us knows why they differ. Gaia lists no neighbour near enough and bright enough to cause it.
- TIC 423270845 has no Gaia neighbour within 45 arcseconds. Gaia sees the dip four times, and it's about as deep in blue (1.8 +/- 0.2%) as in red (1.6 +/- 0.2%), as expected for a planet. ZTF sees it too, at 1.2 +/- 0.4% in green and 1.6 +/- 0.3% in red. ASAS-SN sees it as well, in Agola's analysis. Gaia's fit to the star's position is poorer than usual (RUWE 2.1), and Agola found that this is very probably two stars, about 0.04 to 0.11 arcseconds apart. We checked Gaia's summary data, and they support this: 64% of its images of the star don't look like a single star, and the image is stretched along one direction. We haven't repeated Agola's strongest test, which compares Gaia's two telescopes. If the dip is on the brighter star, the object is about 1.2 to 1.5 Jupiters wide. If it's on the fainter one, it's about 1.6 to 2.0.
- TIC 91027771 dips for about six hours. Gaia sees the dip four times, ZTF sees it at 0.4 +/- 0.1%, and Agola also found it in ASAS-SN. A second star 6 arcseconds away shares its motion and distance, so the two are probably a wide pair. TESS can't separate them, but Gaia can, and it sees the dip on the brighter one.

The mass limits are at 3 sigma, for circular orbits and star masses of 1.44, 1.01 and 1.41 Suns (in the order of the table), estimated from temperature and size. We compared the Gaia spectra with spectra of 35 other real stars, because the limit depends on which one is used. The smallest stars are about 80 Jupiters. For TIC 352804248 the range covers all 35, because only one was a close match. For TIC 91027771 it covers the seven closest matches, and over all 35 the limits run up to 81, so a very small star is just possible. For TIC 423270845 we first gave 34 to 46, but that assumed a single star. A second star's light weakens the limit if the dip is on the brighter star, and the limit doesn't apply if it's on the fainter one. These ranges cover only the choice of comparison star, so a different way of analysing the spectra could give looser limits.

## Discussion

These are candidates. No mass has been measured, only limited, and we haven't measured how often this search is fooled. A faint eclipsing pair hidden in a star's light could imitate a planet without showing up as motion. We dropped one other candidate for that reason, after Gaia showed its dips were more than twice as deep in red light as in blue. We found none of the three in the lists we checked, including the long unvetted list that comes with the TESS Ten Thousand Catalog. The sizes depend on catalogue sizes for the stars. A few precise velocity measurements at opposite points of each orbit would help settle the two in Pegasus. TIC 423270845 needs a very sharp image first, to separate the two stars. TIC 352804248 is the brightest, so it's the best place to start.

## Corrections

- 31st December 2026: the first version treated TIC 423270845 as a single star, and gave its object a size of about 1.1 Jupiters and a mass limit of 34 to 46. Avi Agola's follow-up showed that the star is very probably two, so the size is now about 1.2 to 2.0 Jupiters and there's no firm mass limit. Agola also confirmed the dips of TIC 423270845 and TIC 91027771 with another survey, found that TIC 91027771's dip lasts about six hours and not seven, and measured a shallower dip for TIC 352804248. We rechecked the six hours and agree. Thank you to Avi Agola for checking.
