---
id: galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik
name: 'Radio core of the spiral galaxy 2MFGC 1722 switched on between 2019 and 2024'
short_description: 'VLASS and RACS both show the center 11 to 17 times brighter, with no outburst in visible or infrared light'
claim: 'The center of the edge-on spiral galaxy 2MFGC 1722 rose at 3 GHz from 0.73 mJy in July 2019 to 2.91 mJy in February 2022 and 12.2 mJy in October 2024 in VLASS. RACS shows the same rise at 0.9 GHz, from 1.2 mJy in 2019 to 12.5 mJy in January 2024. ZTF and NEOWISE show no outburst, and the infrared colors give no hint of an active nucleus. A young jet from a black hole that began to feed is the most likely reading. Flickering of a weak nucleus that was already active and late radio emission of an unseen tidal disruption event are not excluded.'
claim_type: discovery
status: candidate
kind: 'radio source brightening in a galaxy center'
uat:
- Radio transient sources
- Active galactic nuclei
- Spiral galaxies
- Radio continuum emission
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/context.jpg
  figure: findings/assets/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/radio.webp
  cutout_label: '2MFGC 1722 in the Legacy Surveys, north up. The radio source is in the center of the box'
  fov_arcsec: 60
coords:
  ra_deg: 33.44443
  dec_deg: -21.13091
  epoch_mjd: 60586
identifiers:
- '2MFGC 1722'
- 'LEDA 174913'
summary_rows:
- label: '3 GHz (VLASS)'
  value: '0.73, 2.91 and 12.22 mJy'
  dim: '1 July 2019, 15 February 2022, 3 October 2024; errors 0.13 to 0.16'
- label: '0.9 GHz (RACS)'
  value: '1.16, 2.66 and 12.46 mJy'
  dim: 'April 2019, 2022, 6 January 2024; errors 0.16 to 0.27'
- label: 'own check of the VLASS images'
  value: '0.6, 2.6 and 11.1 mJy at the peak'
  dim: 'a neighboring source stays constant'
- label: 'added luminosity'
  value: 'about 6e29 to 2e30 erg/s/Hz at 3 GHz'
  dim: '210 to 370 Mpc; the redshifts 0.048 (NED) and 0.081 +- 0.012 are estimated from colors, none is measured'
- label: 'position'
  value: '0.25 arcsec from the center'
  dim: 'Legacy Surveys; within the position error'
- label: 'infrared'
  value: 'W1 - W2 = 0.04, steady 2014 to 2024'
  dim: 'NEOWISE'
- label: 'visible light'
  value: 'no outburst 2018 to 2025'
  dim: 'ZTF'
reproduce:
  command: uv run --with numpy python findings/code/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/reproduce.py
  files:
  - path: findings/code/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/reproduce.py
    label: 'Prints the radio rise, its luminosity and the yearly brightness in visible and infrared light'
  - path: findings/code/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/radio.csv
    label: 'Radio measurements'
  - path: findings/code/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/neowise.csv
    label: 'NEOWISE exposures'
  - path: findings/code/galaxy-core-2mfgc-1722-switched-on-in-radio-2019-2024-hendrik/ztf.csv
    label: 'ZTF measurements'
  repo: null
  data_inputs: 'VLASS quick-look images; RACS catalogs and images; ZTF; NEOWISE'
credit:
  observed_by: 'NRAO (VLASS); CSIRO ASKAP (RACS); ZTF; NASA NEOWISE; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing the three passes of VLASS in randomly chosen fields'
data:
  survey: 'VLASS'
  release: 'quick look, epochs 1.2, 2.2 and 3.2; RACS-low 1 to 3'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED and SIMBAD through a mirror'
  - 'Transient Name Server, public daily copy'
  - 'OpenAlex by name'
  result: 'The galaxy is cataloged. No mention of the radio rise was found.'
reported_to: not yet
---

## Plain-language summary

The black hole in the middle of a galaxy is quiet most of the time. In 2MFGC 1722 the center has become more than ten times brighter in radio light within five years. Either the black hole has started to feed, or it tore a star apart earlier and nobody noticed.

## Methods

The search compared the three passes of the VLASS radio survey in 5,983 randomly chosen fields and then looked up each changing source in other surveys. I measured the VLASS images again with separate code.

## Results

- **Two telescopes agree.** VLASS and RACS show the same rise at different frequencies. Seven neighboring sources stay the same within 3 percent, according to the search.
- **It is a point in the center.** The position agrees with the middle of the galaxy within the error.
- **Nothing else happened.** Visible and infrared light stayed the same. The disk is seen edge-on, so dust could have hidden a flash.

## Discussion

- **An old, weak nucleus** could flicker this strongly. No spectrum of the galaxy and no X-ray source was found. Dozens of similar flares of weak nuclei are known.
- **Red light in 2024.** The six red ZTF points of that year are 0.2 mag brighter than usual. They come from nights with blurred images, which distort the brightness of an extended galaxy, and the 35 green points show nothing. I do not count this as an outburst.
- **Distance.** No redshift has been measured. The two estimates from colors differ by almost a factor of two.
- **More data exist.** ASKAP observed the place seven more times between July 2023 and August 2025. These images need a login and are not included.
- **A flash before 2018** would have been missed by ZTF.
- **Quick-look images** of VLASS have flux errors of several percent, far too little to matter here.

A spectrum of the center and a radio measurement at several frequencies would tell a young jet from an old one.
