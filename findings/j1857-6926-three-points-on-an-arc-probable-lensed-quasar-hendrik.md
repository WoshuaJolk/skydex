---
id: j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik
name: 'J1857+6926: quasar at redshift 1.86 seen as three points on an arc in raw Gaia scans, probably lensed'
short_description: 'Three points 0.51 to 0.95 arcsec apart, redshift 1.86 from SPHEREx, red light where the lens galaxy is expected'
claim: 'The infrared source WISEA J185754.44+692640.4 splits into three points of light in the raw Gaia DR4 scans. They lie on an arc, 0.51, 0.51 and 0.95 arcsec apart, with relative brightnesses of 1, 0.47 and 0.31. Both telescope fields agree within 4 mas. Ground images in three colors show the same arrangement and reddish light where a lens model with an Einstein radius of about 0.72 arcsec expects the galaxy. Emission lines in SPHEREx data show a quasar at redshift 1.86. The three points have no separate spectra, and a fourth image is only hinted at.'
claim_type: discovery
status: candidate
kind: 'probable lensed quasar'
uat:
- Strong gravitational lensing
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/context.jpg
  figure: findings/assets/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/three_points.webp
  cutout_label: 'The object in the box, Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 284.476673
  dec_deg: 69.44452
  epoch_mjd: 57936
identifiers:
- 'WISEA J185754.44+692640.4'
- 'Gaia DR4 2262319979596520064'
summary_rows:
- label: 'relative places (east, north)'
  value: 'A 0, 0; B -201, 469; C 457, -221 mas'
  dim: 'own fit to 474 scans'
- label: 'relative brightness'
  value: '1, 0.47, 0.31'
  dim: 'a simple lens model expects 0.66 and 0.57'
- label: 'improvement of the fit'
  value: '7410, 5595, then 93'
  dim: 'chi squared for the 2nd, 3rd and 4th point; at most 381 for ordinary quasars'
- label: 'Einstein radius'
  value: 'about 0.72 arcsec'
  dim: 'model of the search'
- label: 'redshift'
  value: '1.86'
  dim: 'SPHEREx, H-alpha at 18 sigma, He I at 7 sigma; own photometry of the whole source'
- label: 'infrared color'
  value: 'W1 - W2 = 1.07'
  dim: 'typical of a quasar'
reproduce:
  command: uv run --with numpy python findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/reproduce.py
  files:
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/reproduce.py
    label: 'Splits the scans into points of light and measures the improvement for each added point'
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/profile.csv
    label: 'Profile of a single point, from 11 ordinary quasars'
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/scans_j1857.csv
    label: 'Raw Gaia scans of Gaia DR4 2262319979596520064, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/scans_single_quasar.csv
    label: 'Raw Gaia scans of Gaia DR4 2925713962347848704, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/redshift.py
    label: 'Fits the redshift from the emission lines'
  - path: findings/code/j1857-6926-three-points-on-an-arc-probable-lensed-quasar-hendrik/spherex_j1857.csv
    label: 'SPHEREx brightness at 0.75 to 5 micron, own photometry'
  repo: null
  data_inputs: 'Gaia DR4 epoch images; Legacy Surveys; WISE; SPHEREx'
credit:
  observed_by: 'Gaia; Legacy Surveys'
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
  result: 'Gaia DR4 lists the three points as separate sources (G = 19.8, 20.5 and 20.8), but the object is not in the Gaia lens tables. No report as a lens or lens candidate was found. Zenodo and the Cambridge lens database could not be reached for a final check.'
reported_to: not yet
---

## Plain-language summary

Images from the ground show one smudge. Gaia's scans show three points on a curve, with a faint red object near the center of that curve. This is how a quasar looks when a galaxy in front bends its light.

## Results

- **Three points.** Own code and the separately written code of the search agree within a few milliarcseconds.
- **Red light in the middle.** According to the search, only 2 of 60 random arrangements put the model galaxy on such light.

## Discussion

- **One spectrum for all.** SPHEREx sees the three points as one source, so it is not shown that each point has the same redshift.
- **Brightness.** The outer points are clearly fainter than the simple model says. Dust or stars in the lens galaxy could cause this.
- **Fourth image.** It is not safely measured. A chance group of stars is unlikely but not excluded.

A sharp image and separate spectra would settle the case.

## Update of 31 December 2026

The first version had no spectrum. SPHEREx data now show five emission lines at redshift 1.86, so the source is a quasar. According to the search, the three points also vary together in the Gaia data.
