---
id: late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik
name: 'Supernova SN 2019wqq with late radio light, and three late radio flares in galaxy centers after AT 2021mhn, SN 2018hon and AT 2022cxi'
short_description: 'Four outbursts of 2018 to 2022 became bright at 3 GHz two to four and a half years later'
claim: 'VLASS images show radio sources that appeared years after four outbursts. At the unclassified flash AT 2021mhn (z 0.075) the peak rose from 0.4 to 2.9 mJy between November 2021 and July 2024. At SN 2019wqq (type IIb, 49 Mpc) it rose from 0.4 to 3.1 mJy between November 2021 and May 2024. At SN 2018hon (type II, z 0.081) it rose from 0.5 to 1.8 mJy between April 2019 and December 2021 and was gone in June 2024. At AT 2022cxi, a flash without a type or distance, nothing above 0.3 mJy was seen in May 2019 and October 2021 and 2.5 mJy in May 2024. At SN 2019wqq the source lies on the supernova and off the galaxy center; debris hitting gas shed earlier is likely. The other three sources lie in the galaxy centers, so a link to the outburst is possible but not shown. No earlier report of the radio emission was found.'
claim_type: discovery
status: candidate
kind: 'late radio brightening'
uat:
- Supernovae
- Radio transient sources
- Core-collapse supernovae
- Radio continuum emission
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_context.jpg
  figure: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_radio.webp
  cutouts:
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_light.webp
    label: 'AT 2021mhn: the flash of 2021 and the radio light'
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2019wqq_radio.webp
    label: 'SN 2019wqq at 3 GHz'
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2018hon_radio.webp
    label: 'SN 2018hon at 3 GHz'
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2019wqq_context.jpg
    label: 'SN 2019wqq in the Legacy Surveys, 90 arcsec, north up'
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2018hon_context.jpg
    label: 'SN 2018hon in the Legacy Surveys, 60 arcsec, north up'
  - src: findings/assets/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2022cxi_radio.webp
    label: 'AT 2022cxi at 3 GHz'
  cutout_label: 'AT 2021mhn in the Legacy Surveys, north up'
  fov_arcsec: 60
coords:
  ra_deg: 167.09336
  dec_deg: 28.55498
  epoch_mjd: 60497
identifiers:
- 'AT 2021mhn'
- 'SN 2019wqq'
- 'SN 2018hon'
- 'AT 2022cxi'
summary_rows:
- label: 'AT 2021mhn (167.09336 +28.55498)'
  value: '0.27, 0.43, 2.86 mJy per beam'
  dim: 'April 2019, November 2021, July 2024; errors 0.12 to 0.15'
- label: 'AT 2021mhn, spectrum in 2024'
  value: 'slope +1.3 +- 0.3 between 2 and 4 GHz'
  dim: 'VLASS catalog; points to a young, compact source'
- label: 'AT 2021mhn, flash'
  value: 'g 19.25 at best, absolute about -18.4, gone after a month'
  dim: 'ZTF, May and June 2021'
- label: 'SN 2019wqq (158.77014 +46.56060)'
  value: '0.35, 0.45, 3.15 mJy per beam'
  dim: 'May 2019 (before the explosion), November 2021, May 2024'
- label: 'SN 2019wqq, position'
  value: '0.3 arcsec from the supernova, 3.4 arcsec from the galaxy center'
  dim: 'from a second check with separate code'
- label: 'SN 2018hon (295.31533 +63.19820)'
  value: '0.52, 1.80, 0.27 mJy per beam'
  dim: 'April 2019, December 2021, June 2024'
- label: 'AT 2022cxi (66.04441 +42.42180)'
  value: '0.28, 0.29, 2.52 mJy per beam'
  dim: 'May 2019, October 2021, May 2024; noise 0.13, the first two are not detections'
- label: 'luminosity at 3 GHz'
  value: '4e29, 1e28 and 3e29 erg/s/Hz'
  dim: 'AT 2021mhn, SN 2019wqq and SN 2018hon at their brightest'
reproduce:
  command: uv run --with numpy python findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/reproduce.py
  files:
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/reproduce.py
    label: 'Measures the peak brightness and noise in every cutout'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_ztf.csv
    label: 'ZTF brightness of the flash'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_2019-04-13.csv
    label: 'AT 2021mhn, VLASS cutout of 2019-04-13, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_2021-11-29.csv
    label: 'AT 2021mhn, VLASS cutout of 2021-11-29, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2021mhn_2024-07-06.csv
    label: 'AT 2021mhn, VLASS cutout of 2024-07-06, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2018hon_2019-04-12.csv
    label: 'SN 2018hon, VLASS cutout of 2019-04-12, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2018hon_2021-12-01.csv
    label: 'SN 2018hon, VLASS cutout of 2021-12-01, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2018hon_2024-06-19.csv
    label: 'SN 2018hon, VLASS cutout of 2024-06-19, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2019wqq_2019-05-26.csv
    label: 'SN 2019wqq, VLASS cutout of 2019-05-26, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2019wqq_2021-11-27.csv
    label: 'SN 2019wqq, VLASS cutout of 2021-11-27, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/sn2019wqq_2024-05-31.csv
    label: 'SN 2019wqq, VLASS cutout of 2024-05-31, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2022cxi_2019-05-14.csv
    label: 'AT 2022cxi, VLASS cutout of 2019-05-14, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2022cxi_2021-10-24.csv
    label: 'AT 2022cxi, VLASS cutout of 2021-10-24, mJy per beam'
  - path: findings/code/late-radio-at-2021mhn-sn-2019wqq-sn-2018hon-hendrik/at2022cxi_2024-05-25.csv
    label: 'AT 2022cxi, VLASS cutout of 2024-05-25, mJy per beam'
  repo: null
  data_inputs: 'VLASS images from the Canadian Astronomy Data Centre; ZTF alerts; RACS'
credit:
  observed_by: 'NRAO; ZTF; CSIRO; Legacy Surveys (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while measuring known supernovae and outbursts in all passes of VLASS'
data:
  survey: 'VLASS'
  release: 'VLASS'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'Transient Name Server, public daily copy'
  - 'OpenAlex and arXiv'
  result: 'The four outbursts are known. SN 2018hon appears by name in lists on Skydex, without radio data. No report of the radio emission was found. Levine et al. 2026 (arXiv 2607.10047) count 41 VLASS transients with counterparts at the Transient Name Server without naming them, so these four may be among them.'
reported_to: not yet
---

## Plain-language summary

When a star explodes, radio light usually comes soon or not at all. Sometimes it comes years late, for example when the debris reaches gas that the star shed long before. We found one clear and three uncertain cases in images that the VLASS survey takes every few years.

## Methods

The search measured the places of thousands of known supernovae and outbursts in all passes of VLASS. I measured the four cases again from the public images with separate code. According to the search, neighboring sources stayed the same within 4 to 9 percent.

## Results

- **AT 2021mhn** was a blue flash of about a month that nobody classified. Its place was faint half a year later and bright after three years. The star formation of the galaxy explains only the faint level.
- **SN 2019wqq** is the clearest case. The source lies on the supernova and away from the center of its galaxy. It resembles SN 2014C. In 2024 the source was still brighter at higher frequencies (slope +0.36 +- 0.07), as expected from a dense shell. In ZTF images measured by difference the spot stays about 9 microjansky brighter in g from 2020 to 2025 than before the explosion (about 4 sigma), and four control spots do not. That is a hint that debris is still hitting gas.
- **SN 2018hon** rose and fell again within five years.
- **AT 2022cxi** was reported once, by ATLAS at magnitude 19.3 in February 2022, without a public light curve. ZTF has a gap at that time. The radio source appeared at some point between October 2021 and May 2024, possibly before the flash, so a link is plausible but not shown. The galaxy stayed constant in the infrared from 2010 to 2024 and shows no sign of an active nucleus.

## Discussion

- **One bright image each.** The course between the passes is unknown, and only one telescope saw the bright phase.
- **AT 2021mhn.** The radio source sits on the center of the galaxy within about 0.1 arcsec, and Gaia reported the flash (Gaia21cjl) at the same place. The flash stayed blue as it faded. A star torn apart by the central black hole fits best, but a flare of the core unrelated to the flash is possible. An SDSS spectrum of 2006 shows star formation and no active nucleus.
- **SN 2018hon.** Radio source, supernova and a compact galaxy center coincide within 0.14 arcsec. The outburst reached about magnitude -19.7 and cooled like a very luminous type II supernova. Whether the radio flare came from it or from the galaxy core is open.
- **Neighbor of SN 2019wqq.** NED lists a quasar candidate 0.2 arcsec away, from SDSS colors only. The colors rather fit a star-forming region of the galaxy.
- **Many places were searched.** Some nuclei that flicker by chance are expected among them. Published rates of radio flares in galaxy centers allow 0.1 to 1 chance case in this sample (rough estimate). This does not apply to SN 2019wqq, which lies off the center.

A radio observation at several frequencies would settle whether the sources are still active and what drives them.
