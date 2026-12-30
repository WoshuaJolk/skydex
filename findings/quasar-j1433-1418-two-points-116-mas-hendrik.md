---
id: quasar-j1433-1418-two-points-116-mas-hendrik
name: 'Quasar J1433+1418 is two points of light 0.12 arcseconds apart that fade and recover together'
short_description: 'Raw Gaia DR4 scans show two points at z = 2.70, with gas of a galaxy in front at z = 0.93'
claim: 'The known quasar SDSS J143313.09+141821.5 (redshift 2.70) consists of two points of light 117 milliarcseconds apart. A fit of two points to the raw Gaia DR4 scans lowers chi2 per degree of freedom from 3.5 to 0.9; the brightness ratio is 0.43. Both points grow fainter until late 2017 and recover until 2020, with a correlation of 0.78. The SDSS spectrum shows magnesium absorption at redshift 0.93. A gravitational lens is the likely reading, two separate quasars the alternative. No earlier mention of the second point was found.'
claim_type: discovery
status: candidate
kind: 'gravitationally lensed quasar candidate'
uat:
- Quasars
- Strong gravitational lensing
- Double quasars
- Quasar absorption line spectroscopy
- Light curves
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/quasar-j1433-1418-two-points-116-mas-hendrik/context.jpg
  figure: findings/assets/quasar-j1433-1418-two-points-116-mas-hendrik/figure.webp
  cutout_label: 'Legacy Surveys, north up. The two points blend into one here'
  fov_arcsec: 60
coords:
  ra_deg: 218.30456
  dec_deg: 14.30599
  epoch_mjd: 57936
identifiers:
- 'SDSS J143313.09+141821.5'
- 'Gaia DR4 1228007084948346368'
summary_rows:
- label: 'separation'
  value: '117 mas'
  dim: 'the second point lies 64 mas east and 98 mas north of the first; brightness ratio 0.43'
- label: 'fit'
  value: 'chi2 per degree of freedom 3.46 with one point, 0.88 with two'
  dim: '455 CCD strips; a random quasar needs no second point'
- label: 'variability'
  value: 'correlation 0.78 over 23 epochs'
  dim: 'two unrelated quasars reach that in at most 3 percent of simulations'
- label: 'steady second point'
  value: 'ruled out, chi2 271 for 22 degrees of freedom'
  dim: 'a fixed ratio of both points gives 64, so the ratio is not perfectly constant either'
- label: 'gas in front'
  value: 'Mg II at z 0.931, 1.04 and 0.81 Angstrom'
  dim: 'rest equivalent widths, errors 0.09, SDSS spectrum'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/reproduce.py
    label: 'Fits one and two points to the raw scans, compares the light curves, measures the lines'
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/scans_j1433.csv
    label: 'Raw Gaia DR4 samples of J1433+1418, one row per CCD strip'
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/scans_random.csv
    label: 'The same for a random quasar'
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/profile.csv
    label: 'Light profile of a single point, measured from eight ordinary quasars'
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/light_curves_j1433.csv
    label: 'Brightness of both points at 23 epochs'
  - path: findings/code/quasar-j1433-1418-two-points-116-mas-hendrik/sdss_spectrum.csv
    label: 'SDSS spectrum, 4000 to 7600 Angstrom'
  repo: null
  data_inputs: 'Gaia DR4 epoch images (window samples); SDSS DR17 spectrum'
credit:
  observed_by: 'ESA/Gaia/DPAC; SDSS; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for quasars whose image changes shape with the scan direction'
data:
  survey: 'Gaia, SDSS'
  release: 'Gaia DR4; SDSS DR17'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Known quasar, second point not described as far as we found. DESI DR1 wrongly classifies it as a white dwarf.'
reported_to: not yet
---

## Plain-language summary

A large mass between us and a quasar can bend its light onto two paths. We then see the same quasar twice, and both images flicker alike. That is what these two points do. Gas of a galaxy lies about halfway along the path, and that galaxy could be the lens.

## Methods

The search looked for quasars whose Gaia image depends on the scan direction. I checked this one with separately written code: one and two points fitted to every raw scan, with free position, brightness and background each time. Only separation and ratio are common to all scans. The profile of a single point comes from eight ordinary quasars.

The light curves come from the raw counts. A loss of light in the Gaia telescopes before June 2015, measured with 28 ordinary quasars, is divided out.

## Results

One point fails, two points fit down to the noise. The spectrum shows broad quasar lines at redshift 2.70 and no lines of a star. Mg II and Fe II 2600 absorb at redshift 0.931. A feature at the place of Fe II 2382 is far too strong for this gas and probably blended with something else.

## Discussion

- **Lens.** One quasar seen twice explains the similar changes. The ratio of both points varies a little, as expected if stars of the lens galaxy disturb the light.
- **Two quasars.** They would be about 1 kpc apart and flicker alike by chance. The search looked at hundreds of objects, which makes such a coincidence more likely than the 3 percent suggest.
- **The gas proves nothing.** Magnesium absorption of this strength is common in front of quasars.

There is no spectrum of each point and no sharp image yet. One Hubble image would show the lens galaxy or its absence.

## Corrections

- **2026-12-30:** DESI DR1 classifies this object automatically as a white dwarf (target 39628129395805454). That is wrong. In a check of the spectrum, Lyman alpha, Si IV, C IV and C III] stand at redshift 2.70.
