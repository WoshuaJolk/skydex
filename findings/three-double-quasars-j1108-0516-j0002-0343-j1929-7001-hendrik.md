---
id: three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik
name: 'Three known quasars split into two points of light, 93 to 164 milliarcseconds apart (lead: J1108-0516)'
short_description: 'Raw Gaia DR4 scans show a second point next to three known quasars; lens or pair is open for all three'
claim: 'A fit of two points to raw Gaia DR4 scans shows that three known quasars are double: J1108-0516 (z = 3.34, 159 mas), J0002-0343 (z = 1.39, 93 mas) and J1929-7001 (z = 0.82, 164 mas). chi2 per degree of freedom falls from 2.4 to 3.0 with one point to 0.9 to 1.0 with two. Twelve random quasars need no second point. In J1108-0516 the points vary similarly (correlation 0.69), but that can be chance. Whether these are lenses or pairs is open. No earlier mention of the second points was found.'
claim_type: discovery
status: candidate
kind: 'gravitationally lensed or dual quasar candidates'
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
  cutout: findings/assets/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/context.jpg
  figure: findings/assets/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/j1108.webp
  cutout_label: 'J1108-0516, Legacy Surveys, north up, east left. The two points blend into one here'
  fov_arcsec: 60
  cutouts:
  - src: findings/assets/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/j0002_j1929.webp
    label: 'J0002-0343 and J1929-7001: average scan and light curves'
coords:
  ra_deg: 167.0716
  dec_deg: -5.26763
  epoch_mjd: 57936
identifiers:
- 'WISEA J110817.16-051603.3'
- 'Gaia DR4 3788189501857105664'
- 'SDSS J000252.60-034345.1'
- 'Gaia DR4 2447877169671787904'
- 'WISEA J192939.99-700112.9'
- 'Gaia DR4 6420510503004599040'
summary_rows:
- label: 'lead: J1108-0516'
  value: '159 mas, brightness ratio 0.28, correlation 0.69'
  dim: 'RA 167.07160, Dec -5.26763; z = 3.34 from H-alpha at 2.85 microns in SPHEREx data'
- label: 'J0002-0343'
  value: '93 mas, brightness ratio 0.53, no clear common change'
  dim: 'RA 0.71918, Dec -3.72919; z = 1.39 (SDSS); no star lines in the spectrum'
- label: 'J1929-7001'
  value: '164 mas, brightness ratio 0.25, not in step'
  dim: 'RA 292.41670, Dec -70.02027; z = 0.82 (Gaia); the second point varies on its own'
- label: 'control'
  value: '12 random quasars, none needs a second point'
  dim: 'largest gain 27 in chi2, against 8184 to 11911 for the three'
reproduce:
  command: uv run --with numpy python findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/reproduce.py
  files:
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/reproduce.py
    label: 'Fits one and two points to the raw scans and compares the light curves'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/scans_j1108.csv
    label: 'Raw Gaia DR4 samples of J1108-0516, one row per CCD strip'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/scans_j0002.csv
    label: 'The same for J0002-0343'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/scans_j1929.csv
    label: 'The same for J1929-7001'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/scans_random.csv
    label: 'The same for one of the random quasars'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/profile.csv
    label: 'Light profile of a single point, measured from eight ordinary quasars'
  - path: findings/code/three-double-quasars-j1108-0516-j0002-0343-j1929-7001-hendrik/spherex_j1108.csv
    label: 'SPHEREx photometry of J1108-0516'
  repo: null
  data_inputs: 'Gaia DR4 epoch images (window samples) and epoch photometry; SPHEREx quick release images'
credit:
  observed_by: 'ESA/Gaia/DPAC; NASA/SPHEREx; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for quasars whose Gaia position moves
data:
  survey: 'Gaia, SPHEREx, Legacy Surveys'
  release: Gaia DR4; SPHEREx quick release; Legacy Surveys DR10
  usage_rules: Public data; reduced extract and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED (only J0002-0343 is in SIMBAD, as a normal quasar)'
  - 'OpenAlex and Zenodo by name'
  - 'NuSTAR target lists: J1108-0516 is an approved Cycle 12 target and was observed, no paper found'
  result: 'Quasars known, second points not described as far as we found.'
reported_to: not yet
---

## Plain-language summary

Three quasars that looked like single dots turn out to be two dots each. The raw data of the Gaia satellite separate them. Either a galaxy in front bends the light of one quasar and makes it appear twice, or two quasars sit close together.

## Methods

The search looked for quasars in Gaia DR4 whose position moves or shifts with brightness. A changing pair of points can fake such a motion. For the noticeable ones the raw one-dimensional scans were taken apart, 272 quasars so far.

I checked these three with separately written code. The profile of a single point comes from eight ordinary quasars. Then I fitted one and two points to every strip, with free position, brightness and background each time. Only the separation and the ratio are common to all strips. Twelve randomly chosen quasars went through the same fit.

## Results

All three need a second point. For J1108-0516 a constant second point is ruled out (chi2 203 for 21 degrees of freedom). A fixed ratio of both points does not fit well either (chi2 79 for 21).

Gaia DR4 lists J1108-0516 at redshift 4.50 with a warning. H-alpha in SPHEREx data gives 3.34, and four lines in the Gaia spectrum agree. Its infrared luminosity is then about 1.7e47 erg/s at 3 microns rest frame, which a lens would partly explain.

## Discussion

- **J1108-0516.** A lens is possible. It would need about 1e9 to 4e9 solar masses for a lens redshift of 0.5 to 1.5. Two quasars 1.2 kpc apart are just as possible: unrelated quasars vary this similarly in up to 6 percent of simulations.
- **J0002-0343.** The light curves show no clear common change (correlation 0.32). Lens, pair or a hot star without strong lines can't be told apart.
- **J1929-7001.** The second point varies on its own, as a second quasar would. It may also move by about 1 mas per year (3.4 sigma), which would favor a variable star in front.

The sample was picked for odd behavior, so the share of doubles in it says nothing about quasars in general. There are no separate spectra and no sharp images. Both would settle the question.

## Corrections

- **2026-12-30:** The first version tied the light curves to Gaia's G magnitudes and gave correlations of 0.73 for J1108-0516 and 0.69 for J0002-0343. G misses part of the light of a close double, depending on the scan angle, which made both points look more alike. The curves now come from the raw counts. A loss of light in the Gaia telescopes before June 2015, measured with 28 ordinary quasars, is divided out. The correlations fall to 0.69 and 0.32, so the preference for a lens in J1108-0516 is withdrawn. The second points themselves are not affected.
