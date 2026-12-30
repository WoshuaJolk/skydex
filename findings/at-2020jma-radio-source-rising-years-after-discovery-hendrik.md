---
id: at-2020jma-radio-source-rising-years-after-discovery-hendrik
name: 'AT 2020jma: radio source rises at an unclassified explosion one to four years after its discovery'
short_description: 'Nothing in April 2019, 0.6 mJy in November 2021, 1.5 mJy in June 2024 at 3 GHz; ASKAP sees it from December 2024 on'
claim: 'A radio source appeared at the unclassified transient AT 2020jma (discovered 10 May 2020) and was still rising four years later. VLASS shows nothing in April 2019 and peaks of 0.63 mJy in November 2021 and 1.46 mJy in June 2024 at 3 GHz. ASKAP lists the source at 888 MHz in its last three images from December 2024 to April 2025 with 1.7 to 2.9 mJy. In visible light the transient reddened and faded like a supernova. The likely reading is a supernova whose debris reached denser gas. Because it lies near the middle of a small galaxy, a flickering nucleus is not strictly excluded.'
claim_type: discovery
status: candidate
kind: 'late radio emission of a supernova candidate'
uat:
- Radio transient sources
- Core-collapse supernovae
- Circumstellar matter
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/at-2020jma-radio-source-rising-years-after-discovery-hendrik/context.jpg
  figure: findings/assets/at-2020jma-radio-source-rising-years-after-discovery-hendrik/radio.webp
  cutout_label: 'Host galaxy of AT 2020jma in the Legacy Surveys, north up, position in the box'
  fov_arcsec: 60
coords:
  ra_deg: 168.47936
  dec_deg: -5.6357
  epoch_mjd: 60477
identifiers:
- 'AT 2020jma'
- 'ZTF20aazftuw'
- 'ATLAS20lvv'
- 'PS20eed'
summary_rows:
- label: '3 GHz, 2 April 2019'
  value: 'nothing, below 0.5 mJy'
  dim: 'VLASS 1.2, before the explosion'
- label: '3 GHz, 16 November 2021'
  value: '0.63 +- 0.13 mJy per beam'
  dim: 'VLASS 2.2, 18 months after discovery'
- label: '3 GHz, 16 June 2024'
  value: '1.46 +- 0.15 mJy per beam'
  dim: 'VLASS 3.2'
- label: '888 MHz (ASKAP)'
  value: '0.0 +- 0.3 mJy in 2019/20; 2.9, 1.8 and 1.7 mJy from December 2024 to April 2025'
  dim: 'RACS-low and VAST, from the search'
- label: 'position'
  value: 'radio source 0.3 +- 0.2 arcsec from the flash and 0.6 +- 0.2 arcsec from the center of its galaxy'
  dim: 'after correcting the 2024 VLASS image for a shift of about 0.8 arcsec; WISEA J111355.10-053807.6, r = 18.8'
- label: 'visible light'
  value: 'g from 19.2 to 20.7 in 16 days, reddening'
  dim: 'ZTF'
reproduce:
  command: uv run --with numpy python findings/code/at-2020jma-radio-source-rising-years-after-discovery-hendrik/reproduce.py
  files:
  - path: findings/code/at-2020jma-radio-source-rising-years-after-discovery-hendrik/reproduce.py
    label: 'Prints the peak brightness in each pass'
  - path: findings/code/at-2020jma-radio-source-rising-years-after-discovery-hendrik/at2020jma_2019-04-02.csv
    label: 'VLASS cutout of 2019-04-02, mJy per beam'
  - path: findings/code/at-2020jma-radio-source-rising-years-after-discovery-hendrik/at2020jma_2021-11-16.csv
    label: 'VLASS cutout of 2021-11-16, mJy per beam'
  - path: findings/code/at-2020jma-radio-source-rising-years-after-discovery-hendrik/at2020jma_2024-06-16.csv
    label: 'VLASS cutout of 2024-06-16, mJy per beam'
  repo: null
  data_inputs: 'VLASS quick-look images'
credit:
  observed_by: 'NRAO (VLASS); CSIRO ASKAP (RACS, VAST); ATLAS, ZTF and Pan-STARRS (transient); Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while measuring the places of thousands of known supernovae and outbursts in all passes of VLASS'
data:
  survey: 'VLASS'
  release: 'quick look, epochs 1.2, 2.2 and 3.2'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED and SIMBAD through a mirror'
  - 'OpenAlex full text by names'
  - 'arXiv'
  result: 'The transient is known and has no classification. No mention of radio emission was found. The page at the Transient Name Server and the Astronomer Telegrams could not be checked. Levine et al. 2026 (arXiv 2607.10047) count 41 VLASS transients with counterparts at the Transient Name Server without naming them, so this one may be among them.'
reported_to: not yet
---

## Plain-language summary

In May 2020 something exploded in a small blue galaxy. It faded within weeks and nobody took a spectrum that we know of. Radio light appeared afterwards and kept getting brighter for years. The debris probably ran into gas around the star.

## Methods

The search measured the places of thousands of known supernovae and outbursts in all passes of VLASS. I measured the images again with separate code.

## Results

- **New after the explosion.** The place is empty 13 months before the discovery.
- **Second telescope.** ASKAP sees nothing in 2019/20 and lists the source in all three of its latest images.
- **No sign of an active nucleus.** The infrared color of the galaxy is normal, and NEOWISE shows no trend from 2014 to 2024.

## Discussion

- **Near the center.** The flash was about 0.5 arcsec from the center of the small galaxy. The radio source lies off the center by only about 3 sigma, so a weak nucleus is not strictly excluded.
- **Weak signal in 2021.** The image of November 2021 has less than 5 sigma. The rise rests on the images of 2019 and 2024.
- **No firm distance.** Galaxy colors give a redshift of 0.09 +- 0.05, and with it the luminosity is uncertain.

A spectrum of the galaxy and a radio measurement at several frequencies are the next steps.
