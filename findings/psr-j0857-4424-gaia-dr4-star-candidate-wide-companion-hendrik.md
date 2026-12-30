---
id: psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik
name: 'PSR J0857-4424: a faint Gaia DR4 star at the pulsar position, candidate for the suspected wide companion'
short_description: 'A G = 20.1 star, resolved only in Gaia DR4, lies 0.04 to 0.05 arcsec from a pulsar with an odd slowdown'
claim: 'Gaia DR4 5331775188692141696 (G = 20.12) lies 0.044 to 0.053 arcsec from the timing position of PSR J0857-4424, about twice the error. An unrelated star this close is expected in about 1 of 80,000 cases for this pulsar and in 1 percent for all 911 pulsars checked. The pulsar has a braking index of 2890, and a companion on an orbit of many decades was discussed in 2020. The slowdown has drifted in one direction from 1993 to 2021. The star is a candidate for that companion. It has no spectrum and no measured orbital motion.'
claim_type: discovery
status: candidate
kind: 'possible wide companion of a young pulsar'
uat:
- Pulsars
- Neutron stars
- Wide binary stars
- Binary pulsars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/context.jpg
  figure: findings/assets/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/image.webp
  cutouts:
  - src: findings/assets/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/position_and_spin.webp
    label: 'Position of star and pulsar, and the slowdown since 1993 with possible orbits'
  cutout_label: 'DECaPS, north up. The pair of stars is in the box'
  fov_arcsec: 60
coords:
  ra_deg: 134.482641
  dec_deg: -44.402955
  epoch_mjd: 57936
identifiers:
- 'PSR J0857-4424'
- 'Gaia DR4 5331775188692141696'
summary_rows:
- label: 'distance from the pulsar'
  value: '0.053 arcsec for epoch 2010, 0.044 for epoch 2012'
  dim: '2.6 and 2.1 times the error; the timing data run from 2007 to 2017 without a fitted proper motion'
- label: 'brightness'
  value: 'G = 20.12; r 20.7, i 19.3, z 18.2, Y 17.8'
  dim: 'Gaia DR4 and DECam (DECaPS), blended with a neighbor'
- label: 'chance of an unrelated star'
  value: '1.2e-5 for this position, 0.011 for 911 pulsars'
  dim: '22 stars brighter than G = 21 within 72 arcsec'
- label: 'slowdown'
  value: '-2.186, -1.961 and -1.849e-13 Hz/s'
  dim: '1993, 2010 and 2021; published timing'
- label: 'orbit, if it is one'
  value: '90 to 380 years, companion of 0.3 to 6 solar masses'
  dim: 'model fitted by the search'
- label: 'parallax'
  value: '0.77 +- 0.32 mas'
  dim: 'disturbed by the neighbor; the dispersion distance is 1.9 to 2.8 kpc'
- label: 'brighter neighbor'
  value: 'G = 18.41 at 0.41 arcsec, Gaia DR4 5331775188692141824'
  dim: 'the star named in earlier papers; its motion differs from the faint star by about 4 mas per year'
reproduce:
  command: uv run --with numpy python findings/code/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/reproduce.py
  files:
  - path: findings/code/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/reproduce.py
    label: 'Computes distance, chance and drift, and fits one or two stars to the image'
  - path: findings/code/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/gaia_dr4_field.csv
    label: 'Gaia DR4 stars brighter than G = 21 within 72 arcsec'
  - path: findings/code/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/pulsar.csv
    label: 'Published slowdown rates'
  - path: findings/code/psr-j0857-4424-gaia-dr4-star-candidate-wide-companion-hendrik/decam_z.csv
    label: 'DECam z image around the pulsar'
  repo: null
  data_inputs: 'Gaia DR4; DECam Plane Survey; published timing from Parkes and MeerKAT'
credit:
  observed_by: 'ESA/Gaia/DPAC; DECaPS (NOIRLab); Parthasarathy et al.; Keith et al.'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing precise pulsar positions with Gaia DR4'
data:
  survey: 'Gaia DR4'
  release: 'Gaia DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED (SIMBAD could not be reached)'
  - 'OpenAlex and arXiv, including the four papers that name the pulsar with Gaia'
  - 'Zenodo'
  result: 'The pulsar and the suspicion of a wide companion are known (Parthasarathy et al. 2020, arXiv 2003.13303, who call it unlikely). Igoshev and Popov 2020, Liu et al. 2023 and Song et al. 2025 name only the brighter neighbor. The faint star was not found in any of them.'
reported_to: not yet
---

## Plain-language summary

A pulsar is the spinning core of an exploded star and normally slows down very evenly. PSR J0857-4424 does not. One idea was that an unseen star pulls on it. The new Gaia catalog shows a faint star at almost exactly the right place, hidden until now in the light of a brighter neighbor.

## Methods

The search compared 911 pulsars with positions better than 0.1 arcsec with Gaia DR4. I queried Gaia again, repeated the distance and the chance rate, and fitted the DECam image with separate code.

## Results

- **The star is real.** Gaia lists it, and the DECam z image needs two stars. A free fit places them 0.44 arcsec apart, Gaia 0.41.
- **The match is unlikely by chance.** All other matches within 0.1 arcsec in the search were known pairs.
- **The drift goes on.** The slowdown weakened from 1993 to 2010 and from 2010 to 2021.

## Discussion

- **Distance too large for the orbit.** The modeled orbit allows only 0.008 to 0.038 arcsec between both. A better radio position is the most direct test.
- **Unrelated star.** A reddened star at 1 to 2 kpc would have the same colors. A nearby red dwarf is ruled out by the parallax.
- **Other causes of the drift.** Slow recovery from an old glitch or timing noise can change the slowdown as well.
- **The brighter neighbor** has a similar parallax, but its motion differs too much for a bound system, unless the blend spoils the measurement.

A spectrum with adaptive optics and a VLBI position of the pulsar would decide.
