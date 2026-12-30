---
id: radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik
name: 'Radio light after the flare AT 2015gi in the center of a galaxy at z = 0.067'
short_description: 'VLASS and Apertif: 1.6 mJy two years after the optical flare, faded below 0.4 mJy by 2025'
claim: 'A radio source stands at the place of the optical flare AT 2015gi (October 2015) in the center of the galaxy SDSS J135320.93+540304.8 at z = 0.067. VLASS measured 1.6 mJy at 3 GHz in November 2017, 1.2 mJy in August 2020, 0.4 mJy in February 2023 and nothing certain in October 2025. Apertif saw 1.3 mJy at 1.4 GHz in 2019. FIRST (1990s) and LoTSS (spring 2015) show nothing. NEOWISE was 0.28 mag brighter in January 2016. This fits the radio light of a tidal disruption event. A flickering weak active nucleus is not excluded.'
claim_type: discovery
status: candidate
kind: 'fading radio source after a nuclear flare'
uat:
- Radio transient sources
- Tidal disruption
- Active galactic nuclei
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/context.jpg
  figure: findings/assets/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/radio.webp
  cutout_label: 'The galaxy in the Legacy Survey, north up. The radio source is in the middle of the box'
  fov_arcsec: 60
coords:
  ra_deg: 208.33725
  dec_deg: 54.05138
  epoch_mjd: 58076
identifiers:
- 'AT 2015gi'
- 'SDSS J135320.93+540304.8'
summary_rows:
- label: 'VLASS 3 GHz'
  value: '1.58, 1.25, 0.38, 0.34 mJy'
  dim: 'November 2017, August 2020, February 2023, October 2025; noise 0.11 to 0.17, the last one is no detection'
- label: 'Apertif 1.4 GHz'
  value: '1.32 +- 0.09 mJy'
  dim: 'August and September 2019, catalog value'
- label: 'before the flare'
  value: '0.10 +- 0.13 mJy at 1.4 GHz, 0.03 +- 0.05 mJy at 144 MHz'
  dim: 'FIRST in the 1990s; LoTSS in spring 2015'
- label: 'offset from the flare'
  value: 'less than 0.2 arcsec'
  dim: 'VLASS against Gaia'
- label: 'infrared'
  value: '0.28 +- 0.03 mag brighter in W1'
  dim: 'NEOWISE in January 2016, almost normal half a year later'
- label: 'radio luminosity'
  value: '1.7e29 erg/s/Hz at 3 GHz'
  dim: '2017; in the range of radio tidal disruption events'
- label: 'neighboring sources'
  value: 'constant to 9 percent'
  dim: 'median of nine'
reproduce:
  command: uv run --with numpy python findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/reproduce.py
  files:
  - path: findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/reproduce.py
    label: 'Measures the peak at the place and the noise in the four VLASS cutouts'
  - path: findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/vlass_2017-11-19.csv
    label: 'VLASS 3 GHz, 2017-11-19, 61 by 61 pixels of 1 arcsec in mJy per beam, place in the middle'
  - path: findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/vlass_2020-08-03.csv
    label: 'VLASS 3 GHz, 2020-08-03, 61 by 61 pixels of 1 arcsec in mJy per beam, place in the middle'
  - path: findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/vlass_2023-02-09.csv
    label: 'VLASS 3 GHz, 2023-02-09, 61 by 61 pixels of 1 arcsec in mJy per beam, place in the middle'
  - path: findings/code/radio-light-after-flare-at-2015gi-in-galaxy-center-hendrik/vlass_2025-10-04.csv
    label: 'VLASS 3 GHz, 2025-10-04, 61 by 61 pixels of 1 arcsec in mJy per beam, place in the middle'
  repo: null
  data_inputs: 'VLASS cutouts from the Canadian Astronomy Data Centre; FIRST; LoTSS; Apertif DR1; NEOWISE'
credit:
  observed_by: 'NRAO VLA (VLASS, FIRST); LOFAR; Westerbork (Apertif); NEOWISE; Gaia; Legacy Survey (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while checking 22,405 places of past outbursts in radio surveys'
data:
  survey: 'VLASS'
  release: 'Quick Look images, epochs 1 to 4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'OpenAlex'
  - 'Zenodo'
  - 'NED'
  - 'arXiv papers on radio-selected tidal disruption events'
  result: 'The optical flare is known (AT 2015gi, reported by Deepnil Ray; also in the Skydex entry flares-in-galaxy-centers-2014-2020 by Owen Colegrove). The 2019 source is in the Apertif catalog without comment. No report linking radio light to the flare was found. The NED reference list, ATel and TNS AstroNotes could not be searched.'
reported_to: not yet
---

## Plain-language summary

In 2015 the center of a galaxy about 900 million light-years away flared up. Afterwards a radio source stood at the same place and faded away over the following years. A black hole that tore a star apart could be the reason.

## Results

- **Came and went.** Nothing in old radio surveys, clear signals in 2017, 2019 and 2020, almost nothing in 2023 and 2025.
- **Three kinds of light.** The flare in visible light came first, then a short infrared brightening, then radio light was seen.

## Discussion

- **Active nucleus.** An SDSS spectrum of 2003 shows weak emission between star formation and activity, and no catalog of active nuclei I searched lists the galaxy. Gaia classifies the center as an active nucleus. A weak nucleus that flickers would explain the radio light, too.
- **Beginning unknown.** There is no image near 1 to 3 GHz between the 1990s and 2017. The radio light may have begun before the flare.
- **No spectrum of the flare.** Its type is not known.

Deep radio images could show whether a faint steady core remains.
