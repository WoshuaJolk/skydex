---
id: sdss-j1228-no-calcium-star-candidate
name: SDSS J1228+0002
batch_count: 22
short_description: "A star with no visible calcium in two surveys: a candidate for one of the least enriched stars known"
claim: "SDSS J122804.74+000227.8 (Gaia DR3 3696751920163492352, G = 16.6) shows no calcium K line in public Sloan DR20 and LAMOST DR12 spectra, although a star of its colour should show a strong one: [Ca/H] < -4.0 (95%) and < -3.7 (3 sigma) from both together. A carbon-hydrogen band is seen in each spectrum, with [C/H] about -1.8 +/- 0.3. It is the weakest calcium line for its colour among 19,407 Sloan and 1,844 LAMOST stars, below the published SDSS J1029+1729. If calcium is enhanced as in most old stars, iron is below about 1/12,000 of the Sun (3 sigma). Candidate: iron itself needs a sharper spectrum. 21 weaker candidates are listed with it."
claim_type: new candidate
kind: ultra-metal-poor-star
uat:
- Population II stars
- Metallicity
- Milky Way stellar halo
- Chemically peculiar stars
moving: false
hunt: atypical-chemical-abundances
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-25'
viewer: figure
images:
  figure: findings/assets/sdss-j1228-no-calcium-star-candidate/calcium-river.webp
  figure_caption: "Top: strength of the calcium K line for 15,782 Sloan stars. Cooler stars should show more calcium, and SDSS J1228+0002 (red) shows none. Rings are published stars. The sparse cloud at lower right is mostly hot stars behind more dust than the map says. Bottom: real spectra drawn as light. In an ordinary star of the same colour, calcium takes a black bite out of the violet. In J1228+0002 it is missing in both surveys, while the carbon band is faintly there. Colours are stretched."
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 187.019834
  dec_deg: 0.04104
  epoch_mjd: null
identifiers:
- Gaia DR3 3696751920163492352
- SDSS J122804.74+000227.8
- LAMOST DR12 obsid 902316143
- SDSS-V sdss_id 79236199
summary_rows:
- label: calcium
  value: "[Ca/H] < -4.0"
  dim: "95%; < -3.7 at 3 sigma"
- label: carbon
  value: "[C/H] = -1.8"
  dim: "+/- 0.3; about 1/60 of the Sun"
- label: iron
  value: "not measured"
  dim: "[Fe/H] < -4.1 (3 sigma) if [Ca/Fe] = +0.4"
- label: temperature
  value: "5,900 K"
  dim: "+/- 150 K"
- label: distance
  value: "20,000 light years"
  dim: "about 17,000 to 24,000"
- label: searched
  value: "21,251 stars"
  dim: "19,407 Sloan, 1,844 LAMOST"
viewer_data: {}
reproduce:
  command: python3 findings/code/sdss-j1228-no-calcium-star-candidate/measure.py
  files:
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/README.md
    label: Selection, columns and sources
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/measure.py
    label: Repeats the calcium and carbon measurement (numpy only)
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/spectra.csv
    label: The two public spectra and three control stars
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/models.csv
    label: Model spectra
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/candidates.csv
    label: The 33 lowest stars of the search, 8 of them already known
  - path: findings/code/sdss-j1228-no-calcium-star-candidate/model_spectra.jl
    label: How the models were made
  repo: null
  data_inputs: "SDSS DR20 (https://data.sdss.org/sas/dr20/), LAMOST DR12 v2.0 (https://www.lamost.org/dr12/), Gaia DR3 and DR4 (https://gea.esac.esa.int/archive/)"
credit:
  observed_by: "Sloan Digital Sky Survey V and LAMOST"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: SDSS-V, LAMOST, Gaia
  release: SDSS DR20, LAMOST DR12 v2.0
  usage_rules: "Public data. The acknowledgements of SDSS, LAMOST, Gaia and VizieR are in the README."
known_check:
  date: '2026-12-25'
  sources:
  - Published lists of metal-poor stars on VizieR that answered, among them Li+ 2018, Aoki+ 2013 and 2022, Li+ 2022, Christlieb+ 2008, Venn+ 2020, Aguado+ 2019 and Arentsen+ 2023
  - Pristine DR1 photometry (Martin+ 2024)
  - List of the most iron-poor stars in Limberg+ 2026 (arXiv:2609.13373)
  - arXiv and web searches by name, position and Gaia number
  - ESO, Keck and Gemini archives by position (no spectra of J1228+0002)
  - All Skydex entries
  result: "No publication found for J1228+0002. Its Pristine calcium photometry sits at the lower end of that scale (-4.0 as a dwarf, -3.3 as a giant), in line with our result. SIMBAD was offline and several VizieR lists did not answer, so the check is not complete. Of the other 32 stars in our table, 8 have published results or an entry here, 2 were listed from the same kind of LAMOST spectrum, 1 (DESI J0229+0220) is a candidate on our DESI J1502+3505 page, and 21 were checked only against the lists above."
reported_to: not yet
---

## Plain-language summary

Stars born soon after the Big Bang contain almost no elements heavier than helium, and the calcium line in the violet is usually the last trace to vanish. In SDSS J1228+0002, about 20,000 light years away, two telescopes on two continents see no calcium at all, only a trace of carbon, which makes it a candidate for one of the least enriched stars known.

## Introduction

Only about thirty stars are published with less than about 1/30,000 of the Sun's iron, and each one records what one or a few of the first supernovae threw out. They are hidden among millions of public survey spectra, and automatic pipelines often misread them because they have hardly any lines to fit. New public data from Sloan (DR20) and LAMOST (DR12, public since September 2026) made a fresh search worthwhile.

## Methods

**Search.** A cooler star should show a stronger calcium K line. We looked for stars that break this rule in 19,407 Sloan stars and in 1,844 LAMOST stars that the LAMOST pipeline had filed as hot A stars although Gaia shows they are too red for that. The best were fitted with model spectra, with speed, calcium, carbon and other metals free.

**Checks.** The search returned published stars without being told about them: SDSS J1029+1729, HE 0233-0343, HE 0134-1519, LAMOST J2241+2924 and SDSS J0814+3337. For J1228+0002 we went back to the single exposure and its error map: the calcium pixels were recorded normally, and other stars in the same exposure show normal calcium. A second analysis with separate code, told to break the result, agreed. Artificial calcium lines put into the real spectra at 1/10,000 of the Sun would have been noticed 88% of the time, and at 1/3,000 always.

## Results

| | Sloan | LAMOST | Both |
|---|---:|---:|---:|
| Calcium K strength (Å) | -0.10 +/- 0.19 | +0.33 +/- 0.19 | |
| [Ca/H], 95% limit | < -4.3 | < -3.4 | < -4.0 |
| [Ca/H], 3 sigma limit | < -3.7 | < -3.2 | < -3.7 |
| Carbon band (CH), significance | 6.8 sigma | 4.8 sigma | |

- **Calcium.** An ordinary halo star of this colour in the same exposure has a line of 2.3 Å. SDSS J1029+1729 has 0.45 Å in LAMOST.
- **Carbon.** The band near 4,300 Å is there in both spectra and gives [C/H] about -1.8 +/- 0.3. Strong carbon with hardly any other metal is the usual pattern among the most iron-poor stars.
- **Iron.** The spectra are too coarse to see iron directly; the iron lines alone only say [Fe/H] < -2.5 (3 sigma). With [Ca/Fe] = +0.4, usual for old stars, the calcium limit means [Fe/H] < -4.1 (3 sigma) or < -4.5 (95%).
- **The star.** Gaia's parallax and colour fit a star of about 5,900 K that has begun to swell into a giant, some 20,000 light years away. Its orbit carries it about 160,000 light years or more from the centre of the Milky Way, so it belongs to the outer halo. It does not vary.

The table `candidates.csv` lists 21 further stars with weak calcium. The brightest is Gaia DR3 1021482246786153344 (G = 13.8, [Ca/H] about -3.7), easy to observe with a large telescope.

## Discussion

This is a candidate, not a measured record. The LAMOST spectrum has a 1.8 sigma hint of calcium, Sloan has only one 15-minute exposure, and all numbers use one-dimensional models in equilibrium, which are least certain for carbon. A white dwarf, a hot star behind dust, a wrong star in the fibre and a flaw at the line were each tested and do not fit; a pulsating star is disfavoured because Gaia sees no variation. An hour or two with a high-resolution spectrograph on an 8-metre telescope would show calcium and iron, or their absence, directly.

## Corrections

- 2026-12-27: Three stars in `candidates.csv` were wrongly listed as new. SDSS J1034+0701 and 2MASS J11134777+5038548 were already published, and DESI J0229+0220 is on our DESI J1502+3505 page. The table had 24 new candidates; it now has 21.
