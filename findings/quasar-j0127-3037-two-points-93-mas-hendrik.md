---
id: quasar-j0127-3037-two-points-93-mas-hendrik
name: 'Quasar J0127-3037 is two points of light 93 milliarcseconds apart that vary together'
short_description: 'Raw Gaia DR4 scans split the z = 1.80 quasar into two almost equal points with matching light curves'
claim: 'The known quasar J0127-3037 (redshift 1.80, G about 19.1) consists of two points of light 93 milliarcseconds apart. A fit of two points to the raw Gaia DR4 scans lowers chi2 per degree of freedom from 3.4 to 0.9; eight ordinary quasars show nothing comparable. The points are equally bright on average and their brightness changes agree over five years (correlation 0.86), so neither is a steady star. A gravitational lens of several 1e8 to 1e9 solar masses is the most likely reading, two quasars 0.8 kpc apart the alternative. No earlier mention of the second point was found.'
claim_type: discovery
status: candidate
kind: 'gravitationally lensed or dual quasar candidate'
uat:
- Quasars
- Strong gravitational lensing
- Double quasars
- Astrometry
- Light curves
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/quasar-j0127-3037-two-points-93-mas-hendrik/context.jpg
  figure: findings/assets/quasar-j0127-3037-two-points-93-mas-hendrik/figure.webp
  cutout_label: 'Legacy Surveys, north up, east left. The two points blend into one here'
  fov_arcsec: 60
coords:
  ra_deg: 21.95444
  dec_deg: -30.62945
  epoch_mjd: 57936
identifiers:
- '[VV2006] J012749.1-303747'
- 'Gaia DR4 5016964286439068160'
- 'WISEA J012749.07-303745.8'
summary_rows:
- label: 'separation'
  value: '93 mas'
  dim: 'the second point lies 87 mas east and 33 mas south of the first; the included script gives 94 mas'
- label: 'brightness ratio'
  value: '0.95 on average'
  dim: 'rises slowly from about 0.84 in 2014 to about 1.08 in 2019'
- label: 'fit'
  value: 'chi2 per degree of freedom 3.36 with one point, 0.91 with two'
  dim: '982 CCD strips; eight ordinary quasars: 0.89 to 1.05 with one point'
- label: 'variability'
  value: 'correlation 0.86 over 19 epochs'
  dim: '0.79 for the 16 epochs after June 2015; points scatter by 0.17 and 0.13 mag, their difference by 0.09 mag'
- label: 'steady star'
  value: 'ruled out'
  dim: 'chi2 426 and 1828 for 18 degrees of freedom if either point were constant'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/reproduce.py
    label: 'Fits one and two points to the raw scans and compares the light curves'
  - path: findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/scans.csv
    label: 'Raw Gaia DR4 samples of J0127-3037, one row per CCD strip'
  - path: findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/scans_comparison.csv
    label: 'The same for an ordinary quasar nearby'
  - path: findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/profile.csv
    label: 'Light profile of a single point, measured from eight ordinary quasars'
  - path: findings/code/quasar-j0127-3037-two-points-93-mas-hendrik/light_curves.csv
    label: 'Brightness of both points at 19 epochs'
  repo: null
  data_inputs: 'Gaia DR4 epoch images (window samples) and epoch photometry'
credit:
  observed_by: 'ESA/Gaia/DPAC; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for quasars whose Gaia position moves
data:
  survey: 'Gaia, Legacy Surveys'
  release: Gaia DR4; Legacy Surveys DR10
  usage_rules: Public Gaia data; reduced extract and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request branches (files over 200 kB not checked)'
  - 'SIMBAD through a mirror and NED (a normal quasar, redshift 1.80)'
  - 'OpenAlex, Zenodo, arXiv'
  - 'arXiv 2612.41471 (abstract only) applies a similar method to 240 ICRF quasars'
  - 'HST and JWST archives (no exposure of the target)'
  result: 'Quasar known, second point not described as far as we found. The Gaia DR4 lens catalog lists a second component about 0.16 arcsec away, based on three detections only.'
reported_to: not yet
---

## Plain-language summary

Every telescope so far showed this quasar as a single dot. The raw data of the Gaia satellite show two, almost equally bright and only 0.09 arcseconds apart. Over five years both brightened and faded together. Probably a small mass in front of the quasar bends its light and makes one object appear twice.

## Methods

The search looked for quasars in Gaia DR4 whose position moves or shifts with brightness. This one seemed to drift by 2 milliarcseconds per year. A quasar at this distance can't do that, but a pair with a changing brightness ratio can fake it.

Gaia sends one-dimensional profiles, taken along many directions. I built the profile of a single point from eight ordinary quasars nearby. Then I fitted one and two points to every strip of J0127-3037, with free position, brightness and background each time. Only the separation and the ratio are common to all strips. The search itself used separate code and got 94 mas.

For the light curves I used only scans along the line through both points, where they separate best. They come from the raw counts. A loss of light in the Gaia telescopes before June 2015, measured with 28 ordinary quasars, is divided out.

## Results

One point fits badly. Two points fit down to the noise. The profile is widest when Gaia scans along the line through both points, and normal at right angles to it.

Both points brighten and fade together from late 2014 to 2019. The ratio drifts slowly by about a quarter.

## Discussion

- **Lens.** One quasar seen twice explains the matching light curves without extra assumptions. The delay between the images would be hours, too short to notice here. Stars in the lens could cause the slow drift of the ratio. For an Einstein radius near 47 mas the lens needs several 1e8 to 1e9 solar masses.
- **Two quasars.** At redshift 1.80 the gap equals 0.8 kpc. Two independent quasars could vary alike by chance. That chance is small, but the search covered many objects, so it can't be dismissed.
- **Star in front.** A steady star is ruled out.

Reasons for caution: there is no spectrum of each point, no sharp image and no sign yet of a galaxy in front. The errors of the light curves are estimates. One of the eight comparison quasars improves slightly with a second point 35 mas away, a gain of 1 percent of the one seen here.

A single Hubble image would show both points. Spectra of each point would tell a lens from a pair.

## Corrections

- **2026-12-30:** The first version tied the light curves to Gaia's G magnitudes. G misses part of the light of a close double, depending on the scan angle. The curves now come from the raw counts, corrected for the loss of light in the Gaia telescopes before June 2015. One epoch in May 2015 is left out, because a single scan shows a sudden drop of 40 percent that was gone two weeks later. The correlation stays at 0.86. After June 2015 alone it is 0.79, which unrelated quasars reach in up to 3 percent of simulations. So a lens is still likely, but less certain than first stated.
- **2026-12-30:** The Gaia DR4 lens catalog (grav_lens_component, DR4Gaia012749.066-303746.03) already lists a second component about 0.16 arcsec to the east. It rests on three detections against 133 of the first; its authors call components with fewer than five mostly spurious. Its position agrees only roughly with the 93 mas found here.
