---
id: quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik
name: 'J2127-6227: quasar at redshift 1.705 seen three times beside its lens galaxy, found in raw Gaia scans'
short_description: 'Three images within 1 arcsec, all 1.3 arcsec from an orange galaxy; H-alpha in SPHEREx at ten sigma'
claim: 'Beside an orange galaxy in Pavo shines a bluish point that raw Gaia scans split into three: A, B and C (G = 19.9, 20.7 and 21.5) within 1.0 arcsec. The galaxy is equally far from all three (1.32, 1.33 and 1.32 arcsec in the r band). An isothermal lens (Einstein radius 1.20 arcsec) matches all places. C has the same color as A and B in g, r, i and z, and the galaxy does not. SPHEREx shows H-alpha at 1.775 micrometers, so the redshift is 1.705. The expected fourth image, about 2 percent as bright as A, has not been seen. There is no spectrum of the single images.'
claim_type: discovery
status: candidate
kind: 'lensed quasar (very probable)'
uat:
- Strong gravitational lensing
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/context.jpg
  figure: findings/assets/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/lens.webp
  cutout_label: 'Quasar and galaxy in the box, Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 321.7942
  dec_deg: -62.4562
  epoch_mjd: 57936
identifiers:
- 'WISEA J212710.52-622721.5'
- 'Gaia DR4 6403515798447236608'
summary_rows:
- label: 'relative places (east, north)'
  value: 'A 0, 0; B -244, -165; C 426, 568 mas'
  dim: 'own scan fits; both telescopes and both halves of the mission agree within about 12 mas'
- label: 'magnitudes'
  value: 'A 19.9, B 20.7, C 21.5'
  dim: 'G band, B and C from the flux ratios 0.50 and 0.23'
- label: 'galaxy'
  value: '-0.85, 1.07 arcsec from A'
  dim: 'fit to Legacy Surveys images in r, i and z'
- label: 'distances from the galaxy'
  value: 'A 1.32, B 1.33, C 1.32 arcsec (r); 1.43, 1.43, 1.43 (i); 1.32, 1.34, 1.32 (z)'
  dim: 'too faint in g for a good place'
- label: 'lens model'
  value: 'Einstein radius 1.20 arcsec, axis ratio 0.8'
  dim: 'chi squared 0.7; at least 25 for 40 random arrangements'
- label: 'redshift'
  value: '1.705 +- 0.01'
  dim: 'H-alpha at ten sigma; weak He I + Pa-gamma and Pa-beta'
- label: 'infrared color'
  value: 'W1 - W2 = 1.05 (quasar), 0.17 (galaxy), Vega'
  dim: 'from Legacy Surveys fluxes'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/reproduce.py
    label: 'Splits the scans into points of light and measures the improvement for each added point'
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/profile.csv
    label: 'Profile of a single point, from 11 ordinary stars nearby'
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/scans_j2127.csv
    label: 'Raw Gaia scans of Gaia DR4 6403515798447236608, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/scans_single_star.csv
    label: 'Raw Gaia scans of Gaia DR4 6403543217520112896, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/redshift.py
    label: 'Fits the lines and finds the redshift'
  - path: findings/code/quasar-j2127-6227-three-images-beside-lens-galaxy-redshift-1-705-hendrik/spherex.csv
    label: 'Our photometry of quasar and galaxy together from SPHEREx images'
  repo: null
  data_inputs: 'Gaia DR4 epoch images; SPHEREx DR1; Legacy Surveys DR10'
credit:
  observed_by: 'Gaia, SPHEREx'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), raw one-dimensional scans split into points of light'
data:
  survey: 'Gaia'
  release: 'DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'lists of known and candidate lenses'
  - 'OpenAlex and Zenodo'
  - 'VizieR mirror'
  result: 'Not found as a lens, lens candidate or quasar with a measured redshift (31 Dec 2026). It is known as a quasar candidate: Gaia DR3 (automatic redshift 2.44 with warning flags), the Gaia reference frame list and two WISE lists of active galaxies. No entry was found in the Gaia FPR and DR4 lens tables, the GraL clusters, Lemon et al. 2023, Milliquas, NED (listed as a WISE source), SIMBAD (mirror), OpenAlex, Zenodo or Skydex. Not reachable: the Cambridge lensed quasar database and the Hubble archive.'
reported_to: not yet
---

## Plain-language summary

A galaxy almost exactly in front of a quasar can bend its light onto several paths. We then see the quasar several times. Here three images shine beside the galaxy that makes them. Such systems weigh the galaxy, including its dark matter, and help to measure how fast the universe expands.

## Results

- **Three points.** Two points fit the scans far better than one, and the third improves the fit in both telescopes and in both halves of the mission. Gaia DR4 lists a source at the place of C as well. In single stars a second point also improves the fit a little, but less than half as much and only at the edge of the scan windows.
- **Same distance from the galaxy.** This was measured in ground images, independently of Gaia.
- **Same color.** C contributes the same share of the light in g, r, i and z within the errors.
- **Redshift.** If the strong line at 1.775 micrometers were Pa-beta or He I, a much stronger H-alpha line would have to appear at shorter wavelengths. It does not.

## Discussion

- **Fourth image.** The model expects it on the other side of the galaxy, 2.2 arcsec from A.
- **Brightness.** The model expects B at about 0.75 of A, measured are 0.50. Stars in the galaxy or the flicker of the quasar can cause that.
- **Next step.** A spectrum and a sharp image would settle the case and show the fourth image.
