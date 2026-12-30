---
id: three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik
name: 'Three unusually bright galaxy candidates at redshift 8.4 to 9 in Roman images'
short_description: 'Three sources vanish shortward of 1.15 to 1.25 micrometers; one would be among the brightest galaxies of its time'
claim: 'Roman images of 23 to 27 December 2026 show three bright sources with a sharp break between 1.1 and 1.3 micrometers. Their colors fit galaxies at redshift 8.5 (J022155.68-054348.2), about 9 (J022151.96-030740.7, possibly a quasar) and 8.4 (J022802.39-041223.5), with absolute magnitudes of about -23.0, -22.3 and -22.4. All three are candidates from colors only; no spectrum exists as far as we know.'
claim_type: discovery
status: candidate
kind: 'high-redshift galaxy candidates'
uat:
- High-redshift galaxies
- Lyman-break galaxies
- Galaxy photometry
- Early universe
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/context.jpg
  figure: findings/assets/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/filters.webp
  cutout_label: 'J022155.68-054348.2 in Roman images, north up, east left'
  fov_arcsec: 60
  cutouts:
  - src: findings/assets/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/context_j0221_0307.jpg
    label: 'J022151.96-030740.7, 60 arcseconds wide'
  - src: findings/assets/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/context_j0228_0412.jpg
    label: 'J022802.39-041223.5, 60 arcseconds wide'
coords:
  ra_deg: 35.48198
  dec_deg: -5.73006
  epoch_mjd: 61399
identifiers:
- 'Roman J022155.68-054348.2'
- 'Roman J022151.96-030740.7'
- 'Roman J022802.39-041223.5'
summary_rows:
- label: 'J022155.68-054348.2'
  value: 'redshift 8.5 (8.2 to 8.6), F129 24.3 mag'
  dim: 'RA 35.48198, Dec -5.73006; stretched, about 0.9 by 0.4 kpc; low redshift worse by chi2 of about 70'
- label: 'J022151.96-030740.7'
  value: 'redshift 9.0 (8.8 to 9.4), F129 25.4 mag'
  dim: 'RA 35.46650, Dec -3.12798; almost a point; low redshift worse by chi2 of about 90; the simple fit in the script allows up to 9.7'
- label: 'J022802.39-041223.5'
  value: 'redshift 8.4 (8.0 to 8.6), F129 24.8 mag'
  dim: 'RA 37.00994, Dec -4.20654; barely resolved; low redshift worse by chi2 of 51 to 95'
- label: 'cool dwarf stars'
  value: 'fit worse by chi2 of 44 or more'
  dim: '2,030 dwarf spectra tried for the first two'
- label: 'not confirmed'
  value: 'no spectrum'
  dim: 'redshifts from five filters'
reproduce:
  command: uv run --with numpy python findings/code/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/reproduce.py
  files:
  - path: findings/code/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/reproduce.py
    label: 'Simple break fit: redshift and luminosity of all three'
  - path: findings/code/three-bright-galaxy-candidates-redshift-8-to-9-roman-hendrik/fluxes.csv
    label: 'Fluxes in five Roman filters, two methods for each source, in nJy'
  repo: null
  data_inputs: 'Roman programme 1400 calibrated exposures (MAST)'
credit:
  observed_by: 'NASA Roman Space Telescope, High Latitude Wide Area Survey (programme 1400)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a color search of about 10 square degrees
data:
  survey: 'Roman Space Telescope, programme 1400'
  release: public exposures of 23 to 27 December 2026 in MAST
  usage_rules: Derived values and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED (no matching object within 3 arcsec for the first two)'
  - 'VizieR: J022802.39-041223.5 is a faint source in Hatfield et al. 2022 (J/MNRAS/513/3719) with scattered redshift estimates of 2.6, 3.2 and 7.7'
  - 'Bowler et al. 2020 and Varadaraj et al. 2023 (not listed)'
  - 'OpenAlex and arXiv'
  - 'Transient Name Server, public daily copy (nothing)'
  result: 'Not described as distant galaxies as far as we found. Other teams search the same new images and may have found them too.'
reported_to: not yet
---

## Plain-language summary

These three points of light are missing in the shorter-wavelength images and suddenly appear at longer ones. Hydrogen between the galaxies swallows the short-wave light of very distant objects, and the place of the edge shows the distance. The light was probably on its way for about 13.2 billion years. For that early time, all three are unusually bright.

## Methods

The search looked for sources in about 10 square degrees that are missing in F087 and bright in F129. Each candidate was measured again in the single exposures with two methods. The redshifts in the table come from galaxy templates and the official filter curves. The attached script repeats the test with a much simpler model and reaches similar values.

## Results

- **J022155.68-054348.2** is the brightest. If its redshift is right, it would be brighter than the brightest galaxies with a confirmed redshift of 8 to 9 that we found, at about -22.1 to -22.3. Candidates from ground-based surveys and Euclid reach similar or higher values, also without spectra.
- **J022151.96-030740.7** is missing in all three F106 exposures and present in every F129, F146 and F213 exposure. It is so compact that it could also be a quasar.
- **J022802.39-041223.5** also appears in older ground-based data at the same place, with nothing in g to y and light in J, H and Ks.

All three stay at the same place and at about the same brightness over several days, so they are no moving objects or detector faults.

## Discussion

Reasons for caution:

- **No spectrum.** An unusual nearby galaxy with old stars and dust could imitate the break, although it fits much worse.
- **Magnification.** A nearer galaxy 0.48 arcseconds from the first source probably makes it look 10 to 30 percent brighter. The third has neighbors at 1.8 and 2.2 arcseconds.
- **Data quality.** For the second source there is only one F087 exposure, and scattered light lies over one of its three F129 exposures. Leaving that one out does not change the result.
- **Rarity.** A few galaxies this bright are expected in a field of this size. They are rare, but not impossible.

A short infrared spectrum of each source would settle the distance.
