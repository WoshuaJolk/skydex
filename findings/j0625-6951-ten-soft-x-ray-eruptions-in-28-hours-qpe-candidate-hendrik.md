---
id: j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik
name: 'J0625-6951: ten soft X-ray eruptions in 28 hours on a galaxy, a candidate for quasi-periodic eruptions'
short_description: 'XMM saw ten eruptions 2.5 to 3.2 h apart in March 2023 and nothing in March 2020; galaxy 1.5 arcsec away'
claim: 'The X-ray source J0625-6951 brightened ten times within 28 hours in the XMM-Newton observation 0904600101 of 16 March 2023. The eruptions are soft (about 170 eV, nothing above 2 keV), last about 35 minutes and are 2.5 to 3.2 hours apart, 10,457 s on average. All three cameras show them. The position is 1.3 to 1.6 arcsec from the center of the galaxy 2MASS J06251481-6951373. In March 2020 nothing was there. This fits quasi-periodic eruptions from the center of the galaxy. There is only one observation with eruptions and no spectroscopic redshift, so a magnetic white dwarf in front of the galaxy is not strictly excluded.'
claim_type: discovery
status: candidate
kind: 'candidate for quasi-periodic X-ray eruptions'
uat:
- X-ray transient sources
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik/context.jpg
  figure: findings/assets/j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik/eruptions.webp
  cutout_label: 'The galaxy in the box, Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 96.3106
  dec_deg: -69.8606
  epoch_mjd: 60019
identifiers:
- '5XMM J062514.4-695138'
- '2MASS J06251481-6951373'
- 'Gaia DR3 5278710764675562880'
summary_rows:
- label: 'eruptions'
  value: '10 in 28 hours'
  dim: 'XMM-Newton, 16 March 2023'
- label: 'spacing'
  value: '10,457 s on average'
  dim: 'single gaps between 2.5 and 3.2 hours'
- label: 'strength of the signal'
  value: 'reduced chi squared 18.9'
  dim: 'best of 60 comparison places in the same images: 5.6'
- label: 'temperature'
  value: 'about 168 eV in eruption, about 50 eV between'
  dim: 'black body fit of the search'
- label: 'hard X-rays'
  value: 'none seen above 2 keV'
  dim: 'own count: 136 photons, 173 expected from background'
- label: 'March 2020'
  value: 'not detected'
  dim: 'observation 0854591001, 2 +- 6 photons'
- label: 'host'
  value: 'galaxy 1.3 to 1.6 arcsec away, r = 18.7'
  dim: 'next star at least 3.4 arcsec; smaller value after matching field sources to quasars'
reproduce:
  command: uv run --with numpy python findings/code/j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik/reproduce.py
  files:
  - path: findings/code/j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik/reproduce.py
    label: 'Folds the photons and lists the single eruptions'
  - path: findings/code/j0625-6951-ten-soft-x-ray-eruptions-in-28-hours-qpe-candidate-hendrik/photons.csv
    label: 'Photons within 15 arcsec of the source and in a background ring of 45 to 110 arcsec, all three cameras'
  repo: null
  data_inputs: 'XMM-Newton event lists of observation 0904600101; Legacy Surveys'
credit:
  observed_by: 'XMM-Newton (observation 0904600101 was made for the odd radio circle J0624-6948)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), comparison of weak candidates from separate searches of the XMM-Newton archive'
data:
  survey: 'XMM-Newton'
  release: 'Observation 0904600101'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'STATiX catalog (Zenodo 23879451)'
  - 'OpenAlex, arXiv and Zenodo'
  - 'TNS daily copy'
  result: 'The source is cataloged as 5XMM J062514.4-695138 without a variability flag. STATiX (November 2026) processed the same observation and lists five other variable sources, not this one. Sasaki et al. 2025 (A&A 693, L15), the study of this observation, does not mention it. No report as a variable or eruption source was found. The review arXiv 2607.15359 counts 13 known sources of this class.'
reported_to: not yet
---

## Plain-language summary

In a few galaxies the center flares up in soft X-rays every few hours. Nobody knows for sure why. A favored idea is a star or small black hole that orbits the giant black hole and punches through its disk of gas. This source behaves the same way: ten eruptions in a row, about three hours apart.

## Results

- **Ten eruptions.** Two separately written programs find them. Random samples of background photons and 60 other places in the field never come close.
- **Not a strict clock.** The gaps differ by up to 40 minutes. The orbit of a binary star would keep time.
- **Color.** The eruptions are hotter than the light between them. At higher energies they are shorter and peak earlier, as in known sources of this class.

## Discussion

- **One observation.** The observation of March 2020 shows nothing, and no later one covers the place.
- **No spectroscopic redshift.** Gaia DR3 gives a rough 0.22 (0.16 to 0.24). The eruptions would then reach about 1e43 erg/s, the upper end of the class, and this would be the most distant source of its kind.
- **White dwarf in front.** A magnetic white dwarf with an orbit of 2.9 hours could look similar. The uneven gaps, the missing hard X-rays and the position on a galaxy speak against it.

A spectrum of the galaxy and a second long X-ray observation would settle the case.
