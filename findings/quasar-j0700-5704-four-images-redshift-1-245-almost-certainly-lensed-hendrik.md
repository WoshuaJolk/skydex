---
id: quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik
name: 'J0700-5704: very bright quasar at redshift 1.245 with four images in Gaia, almost certainly a gravitational lens'
short_description: 'Three bright images on an arc and a faint one opposite, 1.4 arcsec apart; together G = 16; five infrared lines'
claim: 'What looks like one bluish star in Carina is almost certainly one quasar seen four times. Gaia DR4 lists four points without parallax or measurable motion: A, B and C (G = 17.1, 17.2, 17.4) on an arc 0.9 arcsec long and D (G = 19.4) 1.36 arcsec from A. Own fits to the raw Gaia scans confirm A, B and C within 3 mas. A simple isothermal lens (Einstein radius 0.71 arcsec, shear 0.04) matches all places and predicts the faintness of D. SPHEREx shows five hydrogen and helium features at redshift 1.245. The lens galaxy has not been seen, and there is no spectrum of the single images.'
claim_type: discovery
status: candidate
kind: 'quadruply lensed quasar (very probable)'
uat:
- Strong gravitational lensing
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/context.jpg
  figure: findings/assets/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/lens.webp
  cutout_label: 'The four images blend into the bluish point in the box, Legacy Surveys, north up'
  fov_arcsec: 30
coords:
  ra_deg: 105.01166
  dec_deg: -57.07495
  epoch_mjd: 57936
identifiers:
- '2MASX J07000277-5704304'
- 'Gaia DR4 5484128914314059520'
- '1eRASS J070003.2-570431'
summary_rows:
- label: 'relative places (east, north)'
  value: 'A 0, 0; B 392, -228; C -483, -36; D -335, -1316 mas'
  dim: 'Gaia DR4 catalog; own scan fits agree within 3 mas for A, B and C'
- label: 'magnitudes'
  value: 'A 17.10, B 17.25, C 17.40, D 19.42'
  dim: 'Gaia DR4, G band'
- label: 'parallax and motion'
  value: 'zero within the errors or below 0.6 mas per year'
  dim: 'Gaia DR4, all four points'
- label: 'improvement of the fit'
  value: '42740, 43518, then 257'
  dim: 'chi squared for the 2nd, 3rd and 4th point; D lies outside most scan windows'
- label: 'lens model'
  value: 'Einstein radius 0.71 arcsec, shear 0.04'
  dim: 'chi squared of the places 1.2 with 10 mas error; predicted brightness 1, 0.46, 0.80, 0.10'
- label: 'redshift'
  value: '1.245 +- 0.01'
  dim: 'H-beta, H-alpha, He I + Pa-gamma, Pa-beta, Pa-alpha in SPHEREx'
- label: 'infrared color and X-rays'
  value: 'W1 - W2 = 1.27; eROSITA source'
  dim: 'found by the search'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/reproduce.py
    label: 'Splits the scans into points of light and measures the improvement for each added point'
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/profile.csv
    label: 'Profile of a single point, from 11 ordinary stars nearby'
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/scans_j0700.csv
    label: 'Raw Gaia scans of Gaia DR4 5484128914314059520, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/scans_single_star.csv
    label: 'Raw Gaia scans of Gaia DR4 5484131525654161920, 12 pixels of 58.93 mas each, from DR4 epoch images'
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/redshift.py
    label: 'Fits the lines and finds the redshift'
  - path: findings/code/quasar-j0700-5704-four-images-redshift-1-245-almost-certainly-lensed-hendrik/spherex.csv
    label: 'Our photometry of the four images together from 320 SPHEREx images'
  repo: null
  data_inputs: 'Gaia DR4 epoch images and catalog; SPHEREx DR1; Legacy Surveys'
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
  - 'OpenAlex, arXiv and Zenodo'
  - 'VizieR mirror'
  result: 'Not found as a lens, lens candidate or quasar with a measured redshift (31 Dec 2026). Two earlier automatic listings exist: Edelson and Malkan (2012, ApJ 751, 52) list 2MASX J07000277-5704304 as a candidate active galaxy without redshift, and Delchambre et al. (2019, A&A 622, A165) list three of the points as one of about two million groups of three Gaia sources, with a lens probability of 0.30, below the limits used in that paper. No entry was found in the Gaia FPR and DR4 lens tables, GraL lists, Lemon et al. 2023, Milliquas, Quaia, CatNorth, CatSouth, NED, SIMBAD (mirror), OpenAlex, arXiv or Skydex. Not reachable: the Cambridge lensed quasar database, SLED, MAST and the NOIRLab archive. The full eROSITA lens sample announced by Tubin-Arenas et al. (2023) is unpublished and could contain it.'
reported_to: not yet
---

## Plain-language summary

A galaxy almost exactly in front of a quasar can bend its light onto four paths. We then see the quasar four times. Such systems are used to measure how fast the universe expands, because each image shows the flicker of the quasar at a different time. This one is unusually bright and can be followed with small telescopes.

## Results

- **Four points that stand still.** Three stars of this brightness without any motion within one arcsecond are not expected by chance.
- **Classic arrangement.** Three bright images on one side and a faint one opposite appear when the quasar lies close to a cusp of the lens.
- **Redshift.** Five features fit 1.245 and no other value. The automatic Gaia estimates (0.53 in DR4, 2.98 in DR3) are wrong.

## Discussion

- **Lens galaxy.** It is not seen. The Legacy Surveys do not resolve the group.
- **Brightness.** B is brighter than the simple model says. Stars in the lens galaxy or the flicker of the quasar can cause that.
- **Next step.** A sharp image from space or with adaptive optics would show the lens galaxy and settle the case.
