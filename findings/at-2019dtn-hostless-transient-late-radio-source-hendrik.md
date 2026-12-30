---
id: at-2019dtn-hostless-transient-late-radio-source-hendrik
name: 'AT 2019dtn: radio source appeared years after an unclassified explosion without a visible galaxy'
short_description: 'Nothing 10 weeks after discovery, 1.2 mJy in 2021 and 0.9 mJy in 2024 at 3 GHz; no host down to g = 25.4'
claim: 'A radio source appeared at the unclassified transient AT 2019dtn (discovered 3 February 2019). VLASS shows nothing on 19 April 2019 and peaks of 1.19 mJy on 1 December 2021 and 0.93 mJy on 30 April 2024 at 3 GHz, on the position of the transient. No host galaxy is visible down to g = 25.4 and r = 24.7. In ZTF the transient rose for at least twelve days, then faded and reddened like a supernova. A supernova in a very faint dwarf galaxy with late radio emission from a central engine, an off-axis jet or circumstellar gas is possible. A distant blazar that flared briefly in 2019 is not excluded.'
claim_type: discovery
status: candidate
kind: 'late radio emission of a hostless transient'
uat:
- Radio transient sources
- Supernovae
- Circumstellar matter
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/at-2019dtn-hostless-transient-late-radio-source-hendrik/context.jpg
  figure: findings/assets/at-2019dtn-hostless-transient-late-radio-source-hendrik/radio.webp
  cutout_label: 'Position of AT 2019dtn in the Legacy Surveys, north up. No galaxy is visible in the box'
  fov_arcsec: 60
coords:
  ra_deg: 156.25115
  dec_deg: 21.95835
  epoch_mjd: 59549
identifiers:
- 'AT 2019dtn'
- 'ZTF19aahisoz'
- 'ATLAS19ddm'
- 'PS19cun'
summary_rows:
- label: '3 GHz, 19 April 2019'
  value: 'nothing, below 0.4 mJy'
  dim: 'VLASS 1.2, 10 weeks after discovery'
- label: '3 GHz, 1 December 2021'
  value: '1.19 +- 0.12 mJy per beam'
  dim: 'VLASS 2.2'
- label: '3 GHz, 30 April 2024'
  value: '0.93 +- 0.12 mJy per beam'
  dim: 'VLASS 3.2; 0.96 in the single-epoch image; a separate fit gives 1.33 and 1.10 for the two dates'
- label: '144 MHz (LOFAR)'
  value: '0.13 +- 0.07 mJy, no detection'
  dim: 'LoTSS DR3 image, field observed mainly in 2022, from the search'
- label: 'ASKAP'
  value: 'no catalog entry'
  dim: 'limit about 1 to 1.5 mJy, from the search'
- label: 'host galaxy'
  value: 'none, g > 25.4 and r > 24.7'
  dim: '3 sigma, Legacy Surveys, from the search'
- label: 'visible light'
  value: 'r 20.1 on 31 January, g 19.4 on 12 February, g 20.7 on 25 February 2019'
  dim: 'ZTF'
reproduce:
  command: uv run --with numpy python findings/code/at-2019dtn-hostless-transient-late-radio-source-hendrik/reproduce.py
  files:
  - path: findings/code/at-2019dtn-hostless-transient-late-radio-source-hendrik/reproduce.py
    label: 'Prints the peak brightness in each pass'
  - path: findings/code/at-2019dtn-hostless-transient-late-radio-source-hendrik/at2019dtn_2019-04-19.csv
    label: 'VLASS cutout of 2019-04-19, mJy per beam'
  - path: findings/code/at-2019dtn-hostless-transient-late-radio-source-hendrik/at2019dtn_2021-12-01.csv
    label: 'VLASS cutout of 2021-12-01, mJy per beam'
  - path: findings/code/at-2019dtn-hostless-transient-late-radio-source-hendrik/at2019dtn_2024-04-30.csv
    label: 'VLASS cutout of 2024-04-30, mJy per beam'
  repo: null
  data_inputs: 'VLASS quick-look images'
credit:
  observed_by: 'NRAO (VLASS); LOFAR (LoTSS); ATLAS, ZTF and Pan-STARRS (transient); Legacy Surveys (image)'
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
  result: 'The transient is known and has no classification. NED lists only its name. No mention of radio emission was found. The page at the Transient Name Server and the Astronomer Telegrams could not be checked. Levine et al. 2026 (arXiv 2607.10047) count 41 VLASS transients with counterparts at the Transient Name Server without naming them, so this one may be among them.'
reported_to: not yet
---

## Plain-language summary

In early 2019 something exploded at a spot where even deep images show no galaxy. Years later a radio source stands exactly there. Its galaxy must be tiny or very far away.

## Methods

The search measured the places of thousands of known supernovae and outbursts in all passes of VLASS. I measured the images again with separate code and checked the LOFAR image.

## Results

- **New after the explosion.** The place is empty ten weeks after the discovery and shows a source in both later passes.
- **Same place.** Radio source and transient agree within the error of the radio images.
- **Not an ordinary radio galaxy.** That would be about 10 mJy at 144 MHz, where LOFAR sees nothing.
- **Light like a supernova.** In 154 ZTF images measured again there is nothing before, a peak in mid February 2019 and then clear reddening.

## Discussion

- **No spectrum and no distance.** The light curve has only a handful of points. The slow rise speaks against the afterglow of a gamma-ray burst.
- **Active nucleus.** A flickering one in a galaxy too faint to see is not strictly excluded.
- **Level or decline.** The two bright passes do not show a certain change.
- **One radio telescope.** Only VLASS has seen the source, in two passes with 8 to 10 sigma each.

A deep image, a spectrum of any host and a radio measurement at several frequencies are the next steps.
