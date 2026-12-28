---
id: sdss-sky-fibres-storm-glow
name: "Magnetic storms show up in the blank-sky fibres of SDSS: nitrogen glow over New Mexico and Chile"
short_description: "SDSS's blank-sky fibres recorded the violet nitrogen glow of magnetic storms over New Mexico and Chile"
claim: "On 31 of 39 storm nights (Dst at or below -100 nT; counted per site: 32 dates in 28 storms, 2000 to 2025), the 3914 angstrom band of ionised nitrogen in SDSS sky spectra from Apache Point and Las Campanas is brighter than on 99% of calm nights at the same site and period. For the 4278 angstrom band it is 23 of 39. With the storm index moved to other dates, 1.6% of storm nights pass on average (3914). The glow is a known effect (Meriwether & Walker 1980, Tinsley et al. 1984) and had been seen in telescope spectra of the October 2003 storms (Sharpee et al. 2008); we found no earlier report of it from the sky fibres of a survey. Its brightness is uncertain by about a factor of two."
claim_type: archival record of a known effect
kind: storm-time glow of the upper air (low-latitude aurora)
uat:
- Night sky brightness
- Aurorae
- Earth atmosphere
- Solar-terrestrial interactions
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/sdss-sky-fibres-storm-glow/figure.webp
  figure_caption: "Top: blank sky over Apache Point on 31 March 2001 and on calm nights. Bottom left: extra light on storm nights, with the calculated nitrogen band in grey; the peak at 3889, where Sharpee et al. (2008) reported helium light in storms, was not analysed. Bottom right: the 3914 band on every night against the strength of the storm (logarithmic above 5 and below -5 rayleigh)."
identifiers:
- SDSS DR17 sky spectra, Apache Point 2000-2020
- SDSS DR20 sky spectra, Apache Point 2020-2025 and Las Campanas 2023-2025
summary_rows:
- label: Storm nights with extra glow, 3914 A
  value: 31 of 39
  dim: above 99% of calm nights
- label: The same, 4278 A
  value: 23 of 39
  dim: second band of the same ion
- label: With the dates of the storms moved
  value: 1.6% on average, at most 22%
  dim: 782 shifts, 3914 A (true dates 79%)
reproduce:
  command: 'cd findings/code/sdss-sky-fibres-storm-glow/ && uv run --with numpy,pandas python check_numbers.py'
  files:
  - path: findings/code/sdss-sky-fibres-storm-glow/README.md
    label: What each file is, how the measurement works, and the history of the tests
  - path: findings/code/sdss-sky-fibres-storm-glow/check_numbers.py
    label: Recomputes the quoted numbers from the tables
  - path: findings/code/sdss-sky-fibres-storm-glow/nights.csv
    label: Every night, with Dst and the brightness of both bands and four control windows
  - path: findings/code/sdss-sky-fibres-storm-glow/measure.py
    label: Measures the bands from SDSS's public files
  - path: findings/code/sdss-sky-fibres-storm-glow/make_tables.py
    label: Makes the tables
  - path: findings/code/sdss-sky-fibres-storm-glow/make_figure.py
    label: Draws the figure from the tables
  - path: findings/code/sdss-sky-fibres-storm-glow/shifted_dst.csv
    label: The test with the storm dates moved
  - path: findings/code/sdss-sky-fibres-storm-glow/two_spectrographs.csv
    label: Nights measured with both spectrographs
  - path: findings/code/sdss-sky-fibres-storm-glow/frozen_test_2000_2020.csv
    label: Nights of the earlier test with rules fixed beforehand
  - path: findings/code/sdss-sky-fibres-storm-glow/hydroxyl.csv
    label: Hydroxyl airglow, a check of the brightness scale
  - path: findings/code/sdss-sky-fibres-storm-glow/storm_minus_calm.csv
    label: Extra light on storm nights (figure)
  - path: findings/code/sdss-sky-fibres-storm-glow/spectrum_2001_03_31.csv
    label: Sky spectrum of 31 March 2001 and of calm nights (figure)
  - path: findings/code/sdss-sky-fibres-storm-glow/files.csv
    label: The 14,359 SDSS spectra used
  - path: findings/code/sdss-sky-fibres-storm-glow/files_second_spectrograph.csv
    label: The 462 spectra from the other spectrograph
  repo: null
  data_inputs: SDSS spectra from rsync://dtn.sdss.org (13 GB) and NASA's hourly OMNI files. They are not attached.
credit:
  observed_by: Sloan Digital Sky Survey (Apache Point 2.5-metre, Las Campanas du Pont telescope); WDC for Geomagnetism, Kyoto (Dst)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The effect was found by others (Meriwether & Walker 1980; Tinsley et al. 1984; Sharpee et al. 2008).
data:
  survey: SDSS; Dst index
  release: SDSS DR17 (2000-2020) and DR20 (2020-2025), single exposures; OMNI hourly data set, Dst final to 2020, provisional from 2021
  usage_rules: "Public data. Funding for the Sloan Digital Sky Survey has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, the Heising-Simons Foundation, the National Science Foundation and the participating institutions (www.sdss.org); SDSS DR17: Abdurro'uf et al. 2022; SDSS DR20: SDSS Collaboration 2026, arXiv:2607.26149. Dst: Nose, Sugiura, Kamei, Iyemori and Koyama 2015, WDC for Geomagnetism, Kyoto, doi:10.17593/14515-74000 (not for commercial use), through NASA/GSFC's OMNI data set (Papitashvili and King 2020, doi:10.48322/1shr-ht18)."
known_check:
  date: '2026-12-27'
  sources:
  - ADS (abstracts and full text), arXiv, OpenAlex, web search
  - Skydex entries (2,934, copied 2026-12-27) and pull requests; GitHub repositories; a local copy of the Zenodo titles
  result: 'No report of storm glow in the sky fibres of SDSS or another survey found. The glow itself is known (papers named on the page). Wyse & Gilmore (1992, MNRAS 257, 1), on sky subtraction with fibres, already named aurora and its 3914 A band as part of the sky light. ADS records from Wiley and Springer Nature, which include the main journals of this field, may not be shown to AI tools, so a paper there could have been missed. Meriwether & Walker 1980, Tinsley et al. 1984, Kendall et al. 2006 and Sharpee et al. 2008 were read as abstracts only, Wyse & Gilmore 1992 only in search-engine excerpts.'
reported_to: not yet
---

## Plain-language summary
The Sloan Digital Sky Survey points some fibres at empty sky, to remove the sky's own light from its spectra. On most nights with strong magnetic storms they recorded a faint violet glow of ionised nitrogen, a weak aurora far from the poles, over New Mexico and Chile. The effect is known. We found no earlier report of it from a survey's sky fibres.

## Introduction
Dst is an hourly measure, in nanotesla (nT), of how far a storm weakens the magnetic field near the Earth's equator; more negative means a stronger storm. Meriwether & Walker (1980, JGR 85, 1279) saw the 4278 Å band brighten over Arecibo as Dst fell. Tinsley et al. (1984, GRL 11, 572) took spectra of such aurorae in Texas and attributed them to the ring current around the Earth. Kendall et al. (2006, AGU, SA41B-1418) set up a photometer for this light in Chile. Sharpee, O'Neill & Slanger (2008, JGR 113, doi:10.1029/2007JA013010) saw the 3914 Å band in telescope spectra from the October 2003 storms. Patat (2008, A&A 481, 575) reported both bands in spectra taken at Paranal, Chile, on 8 November 2004. N. Castro and M. Garcia had noticed them and proposed distant lightning, which he found plausible. Dst was between -179 and -374 nT during the exposures. Hart (2019, PASP 131, 015003) studied the airglow in SDSS spectra.

## Methods
We used 26,467 exposures with the Moon down and no sunlight below 1,000 km on the line of sight. Bands are measured against neighbouring wavelengths, in windows chosen without looking at Dst. Storm nights reached Dst ≤ -100 nT during the exposures; calm nights stayed above -30 nT. Brightness is in rayleigh, the usual unit of sky glow, above an average night. The limit is what 1% of calm nights exceed at that site and period.

## Results

| Site and years | Nights | Storm nights | Above limit, 3914 Å | Above limit, 4278 Å |
|---|---|---|---|---|
| Apache Point 2000-2009 | 817 | 18 | 12 | 12 |
| Apache Point 2009-2020 | 1,205 | 6 | 6 | 3 |
| Apache Point 2020-2025 | 564 | 8 | 7 | 4 |
| Las Campanas 2023-2025 | 414 | 7 | 6 | 4 |
| All | 3,000 | 39 | 31 | 23 |

Nights are counted per site: the 39 storm nights are 32 dates in 28 storms. Seven dates were seen from both sites; on five, 3914 Å is above the limit at both.

**Ruled out**

| Explanation | Check at 3914 Å |
|---|---|
| Chance, season, solar cycle | Dst moved by 10 to 400 days: 1.6% pass on average, at most 22%; by 2 to 13 years: at most 12.5% (true dates: 79%) |
| Sunlit air | no sunlight below 5,000 km: still 19 of 25 |
| Clouds, lamps, calibration | four nearby windows without bands of ionised nitrogen (N2+): 1, 0, 0 and 2 of 39 |
| A faulty spectrograph | the second one, with its own sky fibres, agrees (2000-2020; correlation 0.99 and 0.93) |

## Discussion
- This is a trend, not a law: storms of equal Dst differ several-fold.
- On 8 November 2004, the night of Patat's spectra, SDSS recorded the 3914 Å band over Apache Point too (21 rayleigh). His bands were therefore probably storm glow, not lightning. Against this: the green oxygen line was not bright, and his comparison night three days later, with Dst still near -100 nT, showed no bands. We have not looked at his spectra.
- Brightness is uncertain by about a factor of two: hydroxyl airglow, which should look similar everywhere, differs that much between the four rows. Very roughly, 4278 Å gains 1 to 3 rayleigh per 100 nT; Meriwether & Walker measured 0.4 to 0.5 over Arecibo.
- An earlier test, with rules fixed on 2021-2025 data, put 18 of 26 storm nights of 2000-2020 above its limit at 4278 Å, but failed by its own rules: it narrowly missed its demands on slope, shifted dates and a third band. A test on DESI spectra (Kitt Peak), with a rule fixed beforehand, failed too; it had no exposure in unlit sky at Dst ≤ -100 nT.

## Corrections
- 2026-12-27: The claim now names the earlier work on this glow, which so far stood only in the introduction. Nothing else is changed.
