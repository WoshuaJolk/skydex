---
id: at-2018kld-late-radio-emission-years-after-discovery-hendrik
name: 'AT 2018kld: radio source appeared years after an unclassified explosion in a spiral galaxy'
short_description: 'Nothing in 2017, 1.0 mJy in 2020, 2.4 mJy in 2023, 0.8 mJy in 2025 at 3 GHz, 6 arcsec from the galaxy center'
claim: 'The unclassified transient AT 2018kld (discovered 22 December 2018) is followed by a radio source at the same position. VLASS shows nothing in November 2017 and peaks of 1.0 mJy in October 2020, 2.4 mJy in March 2023 and 0.8 mJy in November 2025 at 3 GHz. ASKAP sees it below 1 GHz from 2023 on. The source lies 6 arcsec from the center of the host galaxy, so an active nucleus is practically excluded. The likely reading is a supernova whose debris reached gas shed by the star earlier, as in SN 2014C.'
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
  cutout: findings/assets/at-2018kld-late-radio-emission-years-after-discovery-hendrik/context.jpg
  figure: findings/assets/at-2018kld-late-radio-emission-years-after-discovery-hendrik/radio.webp
  cutout_label: 'Host galaxy of AT 2018kld in the Legacy Surveys, north up, position in the box'
  fov_arcsec: 60
coords:
  ra_deg: 28.46151
  dec_deg: -8.50328
  epoch_mjd: 60020
identifiers:
- 'AT 2018kld'
- 'ZTF18acvbqaz'
- 'ATLAS18bcei'
summary_rows:
- label: '3 GHz, 26 November 2017'
  value: 'nothing, below 0.4 mJy'
  dim: 'VLASS 1.1, before the explosion'
- label: '3 GHz, 14 October 2020'
  value: '1.0 +- 0.17 mJy per beam'
  dim: 'VLASS 2.1, 22 months after discovery'
- label: '3 GHz, 17 March 2023'
  value: '2.4 +- 0.14 mJy per beam'
  dim: 'VLASS 3.1'
- label: '3 GHz, 23 November 2025'
  value: '0.8 +- 0.15 mJy per beam'
  dim: 'VLASS 4.1'
- label: 'ASKAP'
  value: '1.9 mJy (RACS-high), 1.5 mJy (RACS-low3), 1.1 to 1.6 mJy at 888 MHz (VAST)'
  dim: 'values from the search; missing in RACS-low in 2019/20 and April 2022'
- label: 'position'
  value: '0.1 to 0.2 arcsec from the transient, 6 arcsec from the galaxy center'
  dim: 'WISEA J015351.06-083007.3'
- label: 'distance'
  value: 'z about 0.04 (0.02 to 0.055), estimated from galaxy colors'
  dim: 'SDSS 0.047 +- 0.018, Legacy Surveys 0.039 +- 0.012; no spectrum'
reproduce:
  command: uv run --with numpy python findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/reproduce.py
  files:
  - path: findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/reproduce.py
    label: 'Prints the peak brightness in each pass'
  - path: findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/at2018kld_2017-11-26.csv
    label: 'VLASS cutout of 2017-11-26, mJy per beam'
  - path: findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/at2018kld_2020-10-14.csv
    label: 'VLASS cutout of 2020-10-14, mJy per beam'
  - path: findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/at2018kld_2023-03-17.csv
    label: 'VLASS cutout of 2023-03-17, mJy per beam'
  - path: findings/code/at-2018kld-late-radio-emission-years-after-discovery-hendrik/at2018kld_2025-11-23.csv
    label: 'VLASS cutout of 2025-11-23, mJy per beam'
  repo: null
  data_inputs: 'VLASS quick-look images'
credit:
  observed_by: 'NRAO (VLASS); CSIRO ASKAP (RACS, VAST); ATLAS and ZTF (transient); Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while measuring the places of thousands of known supernovae and outbursts in all passes of VLASS'
data:
  survey: 'VLASS'
  release: 'quick look, epochs 1.1, 2.1, 3.1 and 4.1'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED and SIMBAD through a mirror'
  - 'OpenAlex full text by all three names'
  - 'arXiv'
  result: 'The transient is known and has no classification. No mention of radio emission was found. The page at the Transient Name Server and the Astronomer Telegrams could not be checked. Levine et al. 2026 (arXiv 2607.10047) count 41 VLASS transients with counterparts at the Transient Name Server without naming them, so this one may be among them.'
reported_to: not yet
---

## Plain-language summary

In December 2018 something exploded in a distant spiral galaxy. It looked ordinary and nobody took a spectrum. Years later radio light appeared at the same spot, became brighter and is now fading. The debris probably ran into gas that the star had thrown off long before its death.

## Methods

The search measured the places of thousands of known supernovae and outbursts in all passes of VLASS. I measured the four images again with separate code.

## Results

- **New after the explosion.** The place is empty in 2017, 13 months before the discovery.
- **High frequencies first.** At 3 GHz the source is there in 2020, below 1 GHz only from 2023 on. That fits a shock wave that slowly becomes transparent.
- **Away from the center.** The center of the galaxy is empty in radio light.
- **Bright.** At the estimated distance the peak is about 7e28 erg/s/Hz (2.5e28 to 1.4e29).
- **Speed.** A simple shock model gives a mean speed of roughly 9,000 km/s (5,600 to 12,700).

## Discussion

- **No spectrum.** The type of the explosion is unknown. In ZTF the green light fell by 1.9 mag in about 15 days and the red light by 0.9 mag. That fits a supernova without a thick hydrogen envelope (Ib, Ic or IIb) best.
- **Distance.** It rests on galaxy colors only, so the luminosity is uncertain by a factor of two to three either way.
- **Many places were searched.** The match within 0.2 arcsec, the empty image before and the second telescope make chance very unlikely.

A radio measurement at several frequencies and a spectrum of the host galaxy are the next steps.
