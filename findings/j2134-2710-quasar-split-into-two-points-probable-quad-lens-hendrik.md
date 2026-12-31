---
id: j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik
name: 'J2134-2710: quasar at redshift 1.635 split into two equal points 0.12 arcsec apart, probably a quadruple lens'
short_description: 'Listed by Gaia as a star; two equal points at a right angle to a red galaxy 1.2 arcsec away'
claim: 'The quasar J2134-2710, classified as a star in Gaia DR4, consists of two equally bright points 0.124 arcsec apart in the raw Gaia scans. Both telescope fields and both halves of the time span agree within 1 mas. SPHEREx emission lines give a redshift of 1.635. A red galaxy lies 1.2 arcsec away, almost at a right angle to the pair, and two faint points remain around it in ground images. This is the pattern of a quadruple gravitational lens with two merging images. The faint images are not confirmed by spectra.'
claim_type: discovery
status: candidate
kind: 'probable quadruply lensed quasar'
uat:
- Strong gravitational lensing
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/context.jpg
  figure: findings/assets/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/images.webp
  cutout_label: 'The quasar in the box, Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 323.62309
  dec_deg: -27.17267
  epoch_mjd: 57936
identifiers:
- 'WISEA J213429.53-271021.2'
- '4XMM J213429.5-271021'
- 'Gaia DR4 6810946253095730176'
summary_rows:
- label: 'distance of the two points'
  value: '124 mas, position angle 57 degrees'
  dim: '656 scans'
- label: 'brightness ratio'
  value: '0.94 to 1.05'
  dim: 'in four separate parts of the data'
- label: 'redshift'
  value: '1.635'
  dim: 'H-alpha at 17 sigma, own SPHEREx photometry'
- label: 'red galaxy'
  value: '1.2 arcsec away, 85 degrees from the direction of the pair'
  dim: 'measured by the search'
- label: 'two faint points'
  value: '10 and 5 percent of the light of the pair'
  dim: 'measured by the search in Legacy Surveys images'
- label: 'nine ordinary stars nearby'
  value: 'none with two equal points'
  dim: 'check of the method'
reproduce:
  command: uv run --with numpy python findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/reproduce.py
  files:
  - path: findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/reproduce.py
    label: 'Splits the scans into two points and fits the redshift'
  - path: findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/scans_j2134.csv
    label: 'Raw Gaia scans of the quasar, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/scans_single_star.csv
    label: 'The same for an ordinary star nearby, Gaia DR4 6810938556513634176'
  - path: findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/profile.csv
    label: 'Profile of a single point, from ten stars nearby'
  - path: findings/code/j2134-2710-quasar-split-into-two-points-probable-quad-lens-hendrik/spherex_j2134.csv
    label: 'SPHEREx brightness at 0.75 to 5 micron, own photometry'
  repo: null
  data_inputs: 'Gaia DR4 epoch images; SPHEREx; Legacy Surveys; WISE'
credit:
  observed_by: 'Gaia; SPHEREx; Legacy Surveys'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), quasars that catalogs list as stars, raw scans split into points of light'
data:
  survey: 'Gaia'
  release: 'DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'Milliquas and other quasar lists'
  - 'Gaia lens tables (FPR and DR4) and published lens lists'
  - 'about 70 papers, OpenAlex and Zenodo'
  result: 'Known as an X-ray source and as a probable quasar with estimated redshifts of 2.1 and 2.5 in Milliquas-type lists. Gaia FPR lists a second component 1.1 arcsec away without calling it a lens candidate, and a flagged Gaia DR4 redshift of 3.76 disagrees with the SPHEREx lines. No report as a lens or close pair was found (31 Dec 2026). NED did not answer in the final check, and archives of planned observations could not be reached.'
reported_to: not yet
---

## Plain-language summary

From the ground this looks like one star. Gaia's scans show two equal points very close together, next to a red galaxy. A gravitational lens does exactly this when a quasar lies almost behind a galaxy: two of the four images nearly merge and shine equally bright.

## Results

- **Two points, not one.** The improvement over a single point is more than twenty times larger than for any of nine stars nearby.
- **They vary together.** According to the search, both points change in the same proportion, by a factor of 1.5 in total.

## Discussion

- **Faint images.** They have no spectrum and are two to five times brighter than a simple lens model expects.
- **Two quasars instead.** If the faint images are not real, the pair could be two quasars about 1 kpc apart. That would be just as rare.

A sharp image from space or with adaptive optics would settle the case.
