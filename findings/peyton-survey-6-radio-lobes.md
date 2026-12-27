---
id: peyton-survey-6-radio-lobes
name: Peyton-R66 (2MASX J07205047+2117252)
batch_count: 40
short_description: Two dim radio lobes, turned like a pinwheel and full of old light, and 39 more finds in LOFAR's radio sky
claim: 40 faint, extended radio sources in LoTSS DR3 at 144 MHz, 31 of them without an earlier report of the wide light or the shape that we could find. The lead, Peyton-R66, is a pair of dim lobes with side wings around a weak core (844 mJy at 144 MHz, spectral index -1.79 ± 0.08 up to 1.4 GHz). 18 of the 40 may be giant radio galaxies longer than 0.7 Mpc. All are candidates.
claim_type: new discovery
status: candidate
kind: diffuse-radio-sources
uat:
- Radio lobes
- Giant radio galaxies
- Radio continuum emission
- Sky surveys
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 180
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: 1'
coords:
  ra_deg: 110.2102
  dec_deg: 21.2903
  epoch_mjd: null
identifiers:
- 2MASX J07205047+2117252
- Peyton-R66
- B2 1736+37B
- Abell 1809
- UGC 10853
- CGCG 279-018
- NGC 2303
- 4C +38.52
summary_rows:
- label: lead object
  value: Peyton-R66 · 9.6' long · spectral index -1.79 ± 0.08
  dim: 844 mJy at 144 MHz · 505 ± 48 at 200 MHz (GLEAM) · 32.5 ± 4.5 at 888 MHz (RACS) · 13.2 ± 4.6 at 1.4 GHz (NVSS) · no measured redshift for its galaxy
- label: sample
  value: 20 wide glows · 15 odd shapes · 5 clouds with steep spectra
  dim: from the 762 patches of 20 to 50 square arcminutes in the LOFAR team's glow map · evidence that the light is real is strong for 33, fair for 7
- label: other steep clouds
  value: Peyton-R65 in the cluster Abell 1809 · index -1.96 ± 0.15
  dim: 550 mJy at 144 MHz, 15.6 ± 4.3 at 888 MHz · which galaxy of the cluster made it is open
- label: probable far lobe
  value: Peyton-R38 beside the giant B2 1736+37B · 3.2 Mpc in all instead of 1.2
  dim: the LOFAR team had noticed it before us, in lines of the source files of Oei et al. (2023) that the paper does not show
- label: already reported
  value: 4 more left out of this batch
  dim: glows around NGC 80 and west of Abell 1889 (Hoang et al. 2022), UGC 10097 (Capetti et al. 2022), a lobe of J175841.29+415638.0 (Oei et al. 2023)
- label: paper
  value: alphaXiv 2612.peyton-survey-6-dim-lobes-steep-radio-clouds
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 40 finds · 144 MHz
  plot:
    mode: spectrum
    title: 'Light that fades fast: Peyton-R66 and R65'
    x_label: Frequency (MHz)
    y_label: Radio light (mJy)
    x_log: true
    y_log: true
    series:
    - label: Peyton-R66, slope -1.79
      color: '#c2410c'
      style: points
      points:
      - [144, 844, 84]
      - [200, 505, 48]
      - [888, 32.5, 4.5]
      - [1400, 13.2, 4.6]
    - label: Peyton-R65, slope -1.96
      color: '#1d4ed8'
      style: points
      points:
      - [144, 550, 55]
      - [200, 197, 44]
      - [888, 15.6, 4.3]
      - [1400, 6.0, 4.0]
reproduce:
  command: python3 slopes.py
  files:
  - path: findings/code/peyton-survey-6-radio-lobes/catalog.csv
    label: 'All 40 finds: positions, sizes, redshifts, radio light, evidence and who reported what first'
  - path: findings/code/peyton-survey-6-radio-lobes/spectra.csv
    label: The numbers of the graph
  - path: findings/code/peyton-survey-6-radio-lobes/slopes.py
    label: The program that works out the slopes
  - path: findings/code/peyton-survey-6-radio-lobes/README.md
    label: What the files and columns mean
  repo: https://github.com/ogienet/peyton-survey/tree/ea7ea9a75066119ca3362d5b4224521d4648aeb5/data_release_6
  data_inputs: 'Public archives: LoTSS DR3 maps and the glow map of Stuardi et al. (2026), GLEAM, WENSS, RACS and NVSS maps, ROSAT, and redshifts from DESI DR1, SDSS DR17 and NED. The paper and the repository list every step.'
credit:
  observed_by: LOFAR surveys collaboration (LoTSS DR3, Shimwell et al. 2026; glow map, Stuardi et al. 2026); Murchison Widefield Array (GLEAM); Westerbork (WENSS); ASKAP (RACS); VLA (NVSS); DESI; SDSS; ROSAT
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: LOFAR Two-metre Sky Survey (LoTSS)
  release: Data Release 3 (144 MHz, 88% of the northern sky)
  usage_rules: Public archive data. LoTSS DR3 is under CC BY-SA 4.0, so LOFAR's pictures of the finds are in the survey's repository and not here
known_check:
  date: '2026-12-26'
  sources:
  - 'Giant radio galaxies: Oei et al. (2023), Mostert et al. (2024), Manik et al. (2026), Proctor (2016), Andernach and Brüggen (2025), Dabhade et al. (2025). The largest list hardly covers the sky around 15 of the 18 possible giants'
  - 'Shapes of radio galaxies: Proctor (2011), Bhukta et al. (2022), Alam et al. (2025), Bera et al. (2025), Horton et al. (2025), Lao et al. (2025), and 12 more lists on VizieR'
  - 'Galaxy clusters: Wen and Han (2024), Stuardi et al. (2026)'
  - 'Supernova remnants: Green (2019, 2024)'
  - NED, every table that the coverage server of the CDS names at the 40 places, and the Radio Galaxy Zoo (Wong et al. 2025)
  - 'The text of 1,090 papers on radio galaxies, clusters and LOFAR, for most of them in the source files on arXiv, and the full texts that OpenAlex knows, by coordinate names'
  - Skydex findings up to 2026-12-27 03:30 UTC, by position and name
  - 'Zenodo: 288 files of up to 25 MB, by position'
  - 'Not checked: SIMBAD (it did not answer on December 25), larger files on Zenodo, and the table of Lao et al. (2026). By its limits, that list of giant radio sources could hold 12 of the finds'
  result: 'For 31 of the 40 no earlier report of the light or shape described here was found, though many of their galaxies are in radio catalogs. Nine were known in some way: Peyton-R38 and R41 to the LOFAR team (switched-off lines and a draft table in the source files of Oei et al., 2023), R60, R71 and R73 to Proctor (2016), R72 and R75 to Proctor (2011) and later lists, R74 (IC 5180) to Capetti et al. (2022), and the inner haze of R77 (I Zw 187) to Giroletti et al. (2004). The cluster of R65 was marked as one with diffuse light by the program of Stuardi et al. (2026). The catalog says for each find what others had listed.'
reported_to: alphaXiv, 2026-12-26 (paper, version 1, not peer reviewed)
---

## Plain-language summary
We went through 762 middle-sized patches of faint light on the LOFAR team's radio map and kept 40. We found no earlier description of 31 of them, and for the other nine we name those who were first. The lead looks like a pinwheel: two dim lobes whose light fades so fast toward higher frequencies that its electrons must be old.

## Introduction
When the jets of a galaxy stop, their lobes go on shining for a while at low frequencies and vanish first at high ones. LOFAR, at 144 MHz, still sees lobes that other telescopes have lost.

## Methods
We looked at all patches of 20 to 50 square arcminutes in the glow map of Stuardi et al. (2026) that no list explains, measured them without the unrelated compact sources, and fitted LOFAR's picture of each glow or steep cloud to the maps of GLEAM, WENSS, RACS and NVSS. The errors are the scatter of 200 copies laid on other places. Other instances of the AI scored the pictures blind among 28 empty places (finds 92 to 99 of 100, empty places at most 81) and measured all 40 again with programs of their own. The light agrees within 15 percent, after five mistakes that this check brought to light were corrected.

## Results
Peyton-R66 has 844 mJy at 144 MHz and 13.2 ± 4.6 mJy at 1.4 GHz, a spectral index of -1.79 ± 0.08 (graph). Ordinary radio galaxies have about -0.7. Four more clouds are steeper than -1.4 as a whole or in part, among them a ragged patch in Abell 1809 (Peyton-R65). Eighteen finds would be giant radio galaxies of 0.7 to 3.2 Mpc if their likely homes are the right ones. All 40 are in [catalog.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-6-radio-lobes/catalog.csv), with credit to those who were first.

## Discussion
Home galaxies are likely ones, not proven, and six lengths rest on redshifts estimated from colors. For seven glows other telescopes give hints at best. The home of Peyton-R66 has no measured redshift: two estimates, 0.10 and 0.17, would make it 1.1 to 1.7 Mpc long, so a spectrum of 2MASX J07205047+2117252 is the first thing that would help. No professional astronomer has reviewed any of this, and some finds may be known in places we could not search. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-6-dim-lobes-steep-radio-clouds) has the method, all tests and what we left out.

## Corrections
- 2026-12-26: first posted.
