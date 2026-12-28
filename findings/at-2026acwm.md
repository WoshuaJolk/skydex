---
id: at-2026acwm
name: 'AT 2026acwm, reported as a new light, is a star with one 93.2257-minute clock from 2020 to 2026'
short_description: 'This "new light" of September 2026 is a star: bright on and off since 2019, repeating every 93 minutes'
claim: 'AT 2026acwm (ZTF19abxfaon), entered on the Transient Name Server in September 2026, is a variable star and not a one-time explosion. In ZTF its light rises and falls by about 0.6 mag every 93.2257 ± 0.0001 minutes, on one clock from 2020 to 2026. The seasons 2020, 2024 and 2026 each show this period on their own, and the thinner data of 2023 agree. Its red magnitude had yearly medians of 18.9 to 19.7 in 2019, 2020, 2023, 2024 and 2026, and of 20.4 to 21.3 in 2018, 2022 and 2025. An automatic table of the ALeRCE broker already held 93.246 minutes, as one of seven periods that disagree. We found no spectrum, and the type of the star is open.'
claim_type: 'new measurement: the period of a reported transient'
kind: short-period variable star
uat:
- Variable stars
- Periodic variable stars
- Cataclysmic variable stars
- Time domain astronomy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/at-2026acwm/figure.webp
  figure_caption: 'Top: brightness in ZTF, 2018 to 2026. Bottom: the four best-covered seasons, folded with one and the same period.'
coords:
  ra_deg: 326.82834
  dec_deg: -13.47469
  epoch_mjd: null
identifiers:
- AT 2026acwm
- ZTF19abxfaon
- Gaia DR4 6843385320745090688
summary_rows:
- label: Period
  value: 93.2257 ± 0.0001 minutes
  dim: '695 exposures on 292 nights'
- label: Size of the change
  value: about 0.6 mag
  dim: 'fitted curve, highest to lowest; 0.6 to 0.7 in single seasons'
- label: Chance
  value: 'power 0.36; at most 0.08 in 200 shuffled copies'
  dim: 'power = share of the scatter that the repeating curve explains'
- label: Bright years
  value: 'red magnitude 18.9 to 19.7'
  dim: 'yearly medians, 2019, 2020, 2023, 2024 and 2026 (2026 from alerts)'
- label: Faint years
  value: 'red magnitude 20.4 to 21.3'
  dim: 'yearly medians, 2018, 2022 and 2025; about 23 in stacked deep images'
reproduce:
  command: 'cd findings/code/at-2026acwm/ && uv run --with numpy,astropy python period.py'
  files:
  - path: findings/code/at-2026acwm/README.md
    label: What each file is, and the controls
  - path: findings/code/at-2026acwm/period.py
    label: Finds and tests the period
  - path: findings/code/at-2026acwm/numbers.json
    label: The numbers quoted here
  - path: findings/code/at-2026acwm/alerts.csv
    label: ZTF alert magnitudes, 2019 to 2026
  - path: findings/code/at-2026acwm/catalogue.csv
    label: ZTF data-release magnitudes, 2018 to 2025
  - path: findings/code/at-2026acwm/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ZTF; Pan-STARRS1; DESI Legacy Imaging Surveys
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The light: ZTF; reported to the Transient Name Server by Z. Mai, H. Liang and Z. Xiong. The period: listed by ALeRCE''s automatic pipeline (93.246 minutes, among six other values); tested and measured by Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: ZTF; Pan-STARRS1; DESI Legacy Imaging Surveys
  release: ZTF public alerts through ALeRCE (to 19 December 2026); ZTF data-release light curves through SNAD (to July 2025); Pan-STARRS1 DR2 stack; Legacy Surveys DR9 and DR10
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation. ALeRCE broker: Förster et al. 2021. SCoPe: Healy et al. 2024. SNAD ZTF viewer: Malanchev et al. 2023. Fink broker: Möller et al. 2021. Pan-STARRS1: Chambers et al. 2016, via MAST at STScI. DESI Legacy Imaging Surveys: Dey et al. 2019, via the Astro Data Lab at NSF NOIRLab. Searches used NASA ADS, VizieR (CDS), arXiv and the Gaia archive (ESA/Gaia/DPAC).'
known_check:
  date: '2026-12-28'
  sources:
  - 'NASA ADS full text: only the discovery report 2026TNSTR3873; none of the classification reports of 2026 in ADS names it (two other transients were found there as a control)'
  - 'Skydex entries, code files and pull requests; arXiv; GitHub code search; an index of Zenodo records; the SCI archive (ag8) and copies of 21 other public archives of Gaia DR4 and TESS results: not found'
  - 'VSX, GCVS, Ritter and Kolb''s catalogue, Gaia DR3 variability tables, the ZTF lists of cataclysmic variables of Szkody et al. (2020, 2021), all through VizieR: not listed. All journal tables in VizieR, within 2 arcsec: no match. ROSAT 1RXS and 2RXS: no X-ray source within 60 arcsec (AM Herculis found in VSX, Ritter and Kolb, 1RXS and 2RXS as a control)'
  - 'DESI DR1 and SDSS DR20: no spectrum. SIMBAD, as asked by the Fink broker for the ZTF alerts: no entry (its own service did not answer today)'
  - 'Mauri de Souza Meneguzzo''s catalogue of Gaia DR4 transient candidates (Zenodo 25661024): listed'
  - 'ALeRCE, automatic values: classes that disagree, and seven combined periods from 68 minutes to one day, one of them 93.246 minutes'
  - 'SCoPe catalogue of ZTF stars (Healy et al. 2024, Zenodo 20057104), automatic: listed as variable, with periods of 511 and 569 days'
  - 'Gaia DR4 variability tables: not listed (a known variable star was found there as a control). The star is in DR4''s table of photometry for all sources, not in its main table'
  result: 'No tested period and no text that calls it a repeating star found; ALeRCE''s automatic table holds nearly the same period (see Already known). Not seen: the object''s own page on the Transient Name Server, which does not answer scripts. Two public copies of its list, at Fink and at rochesterastronomy.org, lack the object.'
reported_to: not yet
---

## Plain-language summary
In September 2026 this light was entered on the public list of new lights in the sky, where people look for exploding stars. It is no explosion: the same spot has shone on and off since 2019, and it swells and fades with a steady beat of 93.2 minutes.

## Results
- **One clock for six years.** ZTF, a robotic sky survey in California, sends an alert when a spot is brighter than on its older comparison image. We searched these alerts for any period between 40 minutes and 3 hours. The best is 93.2257 ± 0.0001 minutes. 2020, 2024 and 2026, each searched alone, give the same to 0.002 minutes; so do green, red and near-infrared light, to 0.0005.
- **2023 is too thin to count alone.** Its best period is the same (93.222 minutes), but shuffled copies of its 81 exposures score as high. The other years do predict its ups and downs (correlation 0.47; at most 0.37 in 2,000 shuffles).
- **The beat holds.** The main hump keeps its place in the cycle in all four years; a second is clear in 2024 and 2026.
- **Bright and faint years.** In ZTF's catalogue (only images that show the star) the median red magnitude is 18.9 in 2020 and 19.0 in 2024, but 20.6 in 2022 and 21.3 in June and July 2025. In 2021 it faded: 18.6 in early January (10 exposures), 20.8 and 21.2 in single exposures of late August and early September.

## Ruled out
| Could it be | Result |
|---|---|
| One explosion | Bright in five separate years, with one beat in the four well-covered ones |
| Something passing by | All 739 alerts lie within 1.4 arcsec of one point |
| Chance | Power 0.36; shuffled copies reach 0.08 at most |
| A wrong period | 87.5 and 99.7 minutes (one cycle a day more or less) and 46.6 (half) fit worse: power 0.24, 0.25 and 0.26 |

## Limits
- One telescope only. ZTF's own catalogue magnitudes give the same period (93.2257 minutes, power 0.37), but mostly from the same images. Alerts exist only while the star is bright, so nothing is known about the beat in faint years.
- Whether 93.2 minutes is an orbit or a rotation is open. Such periods, with bright and faint years, are typical of white dwarfs that take gas from a small companion, above all magnetic ones (polars). Here that is a guess; a spectrum would decide.
- We did not look at Gaia DR4's own light curve of it. DR4's lists of variable stars do not hold it.

## Already known
Z. Mai, H. Liang and Z. Xiong reported the light in September 2026. Mauri de Souza Meneguzzo had it in a catalogue of Gaia DR4 transient candidates (seen October to December 2019), matched it with AT 2026acwm and noted a faint star-like source there.

ALeRCE's computers had nearly this beat before us. Its public table gives seven combined periods, one from each of seven software versions. One is 93.246 minutes, apparently from the alerts up to early December 2020, and would be about seven cycles off by 2026; the others run from 68 minutes to one day. ALeRCE's classes disagree too: several say cataclysmic variable or nova (up to 98%), others supernova. The SCoPe catalogue of ZTF stars (Healy et al. 2024), also automatic, lists it as variable, with periods of 511 and 569 days; one of its two entries scores it 0.91 as a cataclysmic variable.

This page adds the tests, the exact value and one clock for six years. Danielius Stasiulis had shown a similar case, the listed nova AT 2024rma, which changes every 80 minutes (Skydex, at-2024rma-not-a-nova).

A separate AI agent that was not told the result found the same period with its own code.
