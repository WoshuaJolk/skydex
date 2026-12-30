---
id: two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik
name: 'J0541+0613 and J1243+4628: two fading radio sources in nearby galaxies, probably supernovae that were missed'
short_description: 'VLASS: from 4.6 to 1.2 mJy in eight years in a spiral arm, from 3.2 to 0.8 mJy in five years beside a dwarf galaxy'
claim: 'Two radio sources outside the centers of nearby star-forming galaxies fade as radio supernovae do, and no supernova was reported at either place. J0541+0613 lies in a spiral arm of LEDA 1296707, 9.2 arcsec from its center, and fell at 3 GHz from 4.6 to 2.3, 1.6 and 1.2 mJy between October 2017 and December 2025. J1243+4628 lies 3.3 arcsec from the center of the small blue galaxy WISEA J124311.92+462802.8 and fell from 3.2 to 1.8 and 0.8 mJy between April 2019 and May 2024. FIRST and LoTSS show nothing at J1243+4628 before. RACS detects both. A variable active nucleus behind the galaxy is not excluded.'
claim_type: discovery
status: candidate
kind: 'fading radio source outside a galaxy center'
uat:
- Radio transient sources
- Supernovae
- Radio continuum emission
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/context.jpg
  figure: findings/assets/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j0541.webp
  cutouts:
  - src: findings/assets/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j1243.webp
    label: 'J1243+4628: VLASS 2019, 2021, 2024'
  - src: findings/assets/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j1243_field.webp
    label: 'The galaxy of J1243+4628 in the Legacy Survey'
  cutout_label: 'LEDA 1296707 in the Digitized Sky Survey, north up. J0541+0613 is in the box'
  fov_arcsec: 120
coords:
  ra_deg: 85.26342
  dec_deg: 6.22027
  epoch_mjd: 58028
identifiers:
- 'J0541+0613'
- 'J1243+4628'
- 'LEDA 1296707'
- 'WISEA J124311.92+462802.8'
summary_rows:
- label: 'J0541+0613, 3 GHz'
  value: '4.57, 2.30, 1.59, 1.21 mJy'
  dim: 'October 2017, August 2020, March 2023, December 2025; errors 0.14 to 0.17'
- label: 'J1243+4628, 3 GHz'
  value: '3.16, 1.76, 0.83 mJy'
  dim: 'April 2019, November 2021, May 2024; errors 0.12; position 190.79852 +46.46672'
- label: 'RACS'
  value: 'both detected at 0.9 to 1.7 GHz, 2020 to 2022'
  dim: 'J0541+0613 4.4 mJy at 0.9 GHz, J1243+4628 2.7 mJy at 0.9 GHz'
- label: 'before, J1243+4628'
  value: 'not in FIRST (1990s); 0.07 +- 0.08 mJy at 144 MHz'
  dim: 'LoTSS, June and July 2014'
- label: 'before, J0541+0613'
  value: '3.2 +- 0.5 mJy for the whole galaxy at 1.4 GHz'
  dim: 'NVSS in the 1990s, 45 arcsec beam; star formation predicts about 3 mJy'
- label: 'radio luminosity at 3 GHz'
  value: 'about 7e28 and 1.5e29 erg/s/Hz'
  dim: 'if at 110 Mpc and at z = 0.045; both distances are estimates'
- label: 'neighboring sources'
  value: 'constant to 1 to 5 percent'
  dim: 'same images'
- label: 'chance alignment in the whole search'
  value: 'about 0.02 to 0.4 cases for J0541+0613, 0.1 for J1243+4628'
  dim: 'counted with shifted positions'
reproduce:
  command: uv run --with numpy python findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/reproduce.py
  files:
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/reproduce.py
    label: 'Measures the peak at both places and the noise in the VLASS cutouts'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j0541_2017-10-02.csv
    label: 'J0541, VLASS 3 GHz, 2017-10-02, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j0541_2020-08-09.csv
    label: 'J0541, VLASS 3 GHz, 2020-08-09, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j0541_2023-03-13.csv
    label: 'J0541, VLASS 3 GHz, 2023-03-13, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j0541_2025-12-09.csv
    label: 'J0541, VLASS 3 GHz, 2025-12-09, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j1243_2019-04-15.csv
    label: 'J1243, VLASS 3 GHz, 2019-04-15, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j1243_2021-11-27.csv
    label: 'J1243, VLASS 3 GHz, 2021-11-27, 51 by 51 pixels of 1 arcsec in mJy per beam'
  - path: findings/code/two-fading-radio-sources-j0541-0613-j1243-4628-probable-missed-supernovae-hendrik/j1243_2024-05-31.csv
    label: 'J1243, VLASS 3 GHz, 2024-05-31, 51 by 51 pixels of 1 arcsec in mJy per beam'
  repo: null
  data_inputs: 'VLASS cutouts from the Canadian Astronomy Data Centre; RACS; NVSS; FIRST; LoTSS DR3'
credit:
  observed_by: 'NRAO VLA (VLASS, NVSS, FIRST); ASKAP (RACS); LOFAR; DSS and Legacy Survey (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing the passes of the VLA Sky Survey'
data:
  survey: 'VLASS'
  release: 'Quick Look images, epochs 1 to 4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'public list of the Transient Name Server'
  - 'SIMBAD'
  - 'NED'
  - 'OpenAlex'
  - 'published lists of VLASS transients'
  result: 'The galaxies are known. Neither radio source was found in the list of reported transients or in published lists of radio transients. ADS could not be searched.'
reported_to: not yet
---

## Plain-language summary

Two radio sources next to the centers of nearby galaxies have been fading for years. That is how the remains of exploded stars behave when the blast hits gas around them. No supernova was reported at either place, so both explosions were probably missed.

## Results

- **Steady decline.** J0541+0613 fades in four passes over eight years, J1243+4628 in three passes over five years.
- **Place.** J0541+0613 lies in a bright region of a spiral arm. J1243+4628 lies at the edge of a small star-forming galaxy.

## Discussion

- **Active nucleus in the background.** It could fade like this too. The chance numbers in the table speak against it, but do not exclude it.
- **J0541+0613 before 2017.** NVSS cannot separate the source from the galaxy, so it is not proven that it was absent in the 1990s.
- **Distances.** Neither galaxy has a measured redshift.

Optical spectra of both places and a radio spectrum would decide.
