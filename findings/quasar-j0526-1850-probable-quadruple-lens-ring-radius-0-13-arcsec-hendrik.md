---
id: quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik
name: 'J0526-1850: bright quasar at z = 2.97 splits into four points within 0.3 arcsec in raw Gaia scans, probably a lens'
short_description: 'Four points in both Gaia fields and both halves of the mission; simple lens model with Einstein radius 0.13 arcsec'
claim: 'The bright quasar J0526-1850 (z = 2.974, G = 16.9) is very probably seen four times through a gravitational lens with an Einstein radius of only 0.13 arcsec. The raw Gaia DR4 scans need four points of light with separations of 43 to 280 mas; a fifth adds nothing. Both telescope fields and both halves of the mission give the same places within 8 mas. A singular isothermal lens with shear matches all four places and gives a total magnification of about 60 to 90. Gaia lists the faintest point as an environment source of its own. No sharp image and no lens galaxy have been seen yet.'
claim_type: discovery
status: candidate
kind: 'probable quadruply lensed quasar'
uat:
- Strong gravitational lensing
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/context.jpg
  figure: findings/assets/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/four_points.webp
  cutouts:
  - src: findings/assets/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/fit.webp
    label: 'Places in independent subsets and improvement for each added point'
  cutout_label: 'The quasar in the box, Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 81.73484
  dec_deg: -18.83692
  epoch_mjd: 57936
identifiers:
- 'WISEA J052656.36-185012.8'
- 'Gaia DR4 2969618904756043776'
summary_rows:
- label: 'relative places (east, north)'
  value: 'A1 -6, 1; A2 33, -17; B -39, 125; C 217, 169 mas'
  dim: 'own fit to 971 scans; A2 depends most on the point profile, by up to 9 mas'
- label: 'relative brightness'
  value: '1, 0.49, 0.28, 0.10'
  dim: 'A2 to A1 between 0.33 and 0.53 in other fits'
- label: 'improvement of the fit'
  value: '30154, 8967, 3509, then 100'
  dim: 'chi squared for the 2nd, 3rd, 4th and 5th point; at most 381 for eight ordinary quasars'
- label: 'Einstein radius'
  value: '0.13 arcsec'
  dim: 'isothermal lens with shear 0.05; a second model gives 0.136'
- label: 'model brightness'
  value: '1, 0.35, 0.38, 0.14'
  dim: 'chi squared of the places 0.6'
- label: 'Gaia environment source'
  value: '2969618904756043779, G = 20.27, 0.25 arcsec away'
  dim: 'matches point C'
- label: 'redshift'
  value: '2.974'
  dim: 'Cristiani et al. 2023'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/reproduce.py
    label: 'Splits the scans into points of light and measures the improvement for each added point'
  - path: findings/code/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/profile.csv
    label: 'Profile of a single point, from 11 ordinary quasars'
  - path: findings/code/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/scans_j0526.csv
    label: 'Raw Gaia scans of Gaia DR4 2969618904756043776, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/quasar-j0526-1850-probable-quadruple-lens-ring-radius-0-13-arcsec-hendrik/scans_single_quasar.csv
    label: 'Raw Gaia scans of Gaia DR4 2925713962347848704, 12 pixels of 58.93 mas each, from DR4 epoch images'
  repo: null
  data_inputs: 'Gaia DR4 epoch images; Legacy Surveys'
credit:
  observed_by: 'Gaia; redshift from Cristiani et al. 2023'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), raw one-dimensional scans split into points of light'
data:
  survey: 'Gaia'
  release: 'DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'Gaia DR4 lens and environment tables'
  - 'OpenAlex, arXiv and Zenodo'
  - 'lists of known and candidate lenses'
  result: 'The quasar is cataloged with a spectrum. The Gaia lens search (FPR and DR4) lists it with only one component. No report as a lens or multiple source was found. Smallest confirmed cases found: J1453+0529 with four images and 0.21 arcsec (arXiv 2610.27086), B1555+375 with four images up to 0.43 arcsec apart, and B0218+357 with two images 0.33 arcsec apart. Zenodo and the Cambridge lens database could not be reached for a final check.'
reported_to: not yet
---

## Plain-language summary

From the ground this quasar is one dot. Gaia's scans show that it is four dots packed into a third of an arcsecond. The most likely reason is a small galaxy in front of it whose gravity bends the light onto four paths.

## Results

- **Four points.** Own code and the separately written code of the search find the same places. In simulated lenses of this size, 92 percent show at least three points.
- **A lens fits.** A simple model matches the places. The brightnesses agree in order of size but not exactly, as is common for close pairs.
- **Brightness.** The magnification explains why the quasar is unusually bright for its distance.

## Discussion

- **No sharp image.** The scans are one-dimensional. The pair A1 and A2 is below the resolution of a single scan and separated only by the model.
- **Foreground stars.** The spectrum belongs to all points together. A single point could be a star, but three of them within 0.3 arcsec are not expected by chance.
- **Flicker is no evidence here.** All points dim together by 20 percent in Gaia, but ZTF does not show it, so the effect is probably instrumental.

Imaging with Hubble or adaptive optics would settle the case.
