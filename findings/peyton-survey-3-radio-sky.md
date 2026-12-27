---
id: peyton-survey-3-radio-sky
name: Peyton-R30 (UGC 3911)
batch_count: 37
short_description: Two faint radio clouds, together wider than the full Moon, and 36 more oddities in LOFAR's radio sky
claim: 37 faint, extended radio features in LoTSS DR3 at 144 MHz, 29 of them without an earlier report that we could find. The lead, Peyton-R30, is a pair of diffuse lobes 42 arcmin long (2.0 Jy). UGC 3911 (z = 0.0294) lies 1.7 arcmin from the center of their light, and the pair is 1.49 Mpc long if that galaxy is the host. All are candidates.
claim_type: new discovery
status: candidate
kind: diffuse-radio-sources
uat:
- Giant radio galaxies
- Supernova remnants
- Radio continuum emission
- Sky surveys
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 180
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: 1' (about 35 kpc at z = 0.0294)
coords:
  ra_deg: 113.529801
  dec_deg: 23.094488
  epoch_mjd: null
identifiers:
- UGC 3911
- Peyton-R30
- Silk Nebula
- SNR G159.6+7.3
- SNR G70.0-21.5
- NGC 4335
- NVGRC J043857.8+095336
summary_rows:
- label: lead object
  value: Peyton-R30 · 42' long · 1.49 Mpc if UGC 3911 is the host
  dim: 2.04 Jy at 144 MHz (2.27 Jy in the second check) · 1.30 ± 0.22 Jy at 200 MHz in GLEAM (6.1σ) · no clear core
- label: sample
  value: 7 in our galaxy · 22 odd shapes · 8 wide glows from the LOFAR team's glow map
  dim: evidence that the light is real is strong for 27, fair for 8, thin for 2
- label: in our galaxy
  value: Peyton-R2 · radio arc 8.1° long in Auriga · 11.0σ LOFAR, 8.6σ WENSS
  dim: it follows a thin arc of sulfur light on a circle 10° wide · perhaps an old supernova remnant
- label: known nebula, new radio light
  value: Silk Nebula (Peyton-R1) · 8.2° of its northern half · 8.2σ LOFAR
  dim: the nebula was found in oxygen light by SWONS, an amateur team, in 2023
- label: already reported
  value: 4 more left out of this batch
  dim: one shape is the known cluster ClG 0217+70, and three wide glows were reported in 2016, 2021 and 2026
- label: paper
  value: alphaXiv 2612.peyton-survey-3-ugc-3911-lobes-silk-nebula
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 37 finds · 144 MHz
  plot:
    mode: scatter
    title: 'Peyton-R30: radio light along the two lobes'
    x_label: Arcminutes from UGC 3911 along the lobes (northeast is positive)
    y_label: mJy per arcminute of length
    y_ref: 0
    series:
    - label: LOFAR, 144 MHz
      color: '#c2410c'
      style: points
      points:
      - [-24, 1.3, 4.2]
      - [-20, 3.3, 4.2]
      - [-16, 19.6, 4.2]
      - [-12, 37.8, 4.2]
      - [-8, 58.7, 4.2]
      - [-4, 77.4, 4.2]
      - [0, 87.4, 4.2]
      - [4, 77.2, 4.2]
      - [8, 48.5, 4.2]
      - [12, 39.8, 4.2]
      - [16, 33.8, 4.2]
      - [20, 24.4, 4.2]
      - [24, 5.9, 4.2]
    - label: GLEAM (MWA), 200 MHz
      color: '#1d4ed8'
      style: points
      points:
      - [-24, -11.5, 12.8]
      - [-20, -8.7, 12.8]
      - [-16, 13.3, 12.8]
      - [-12, 13.2, 12.8]
      - [-8, 36.2, 12.8]
      - [-4, 51.6, 12.8]
      - [0, 44.9, 12.8]
      - [4, 44.2, 12.8]
      - [8, 36.4, 12.8]
      - [12, 38.3, 12.8]
      - [16, 42.8, 12.8]
      - [20, 34.4, 12.8]
      - [24, 22.2, 12.8]
reproduce:
  command: python3 lobe_profile.py (in the folder data_release_3/code of the repository, see README.md)
  files:
  - path: findings/code/peyton-survey-3-radio-sky/catalog.csv
    label: 'All 37 finds: positions, sizes, redshifts, radio light, evidence and who reported what first'
  - path: findings/code/peyton-survey-3-radio-sky/lobe_profile.csv
    label: The numbers of the graph
  - path: findings/code/peyton-survey-3-radio-sky/lobe_profile.py
    label: The program behind the graph (it needs the programs in the repository)
  - path: findings/code/peyton-survey-3-radio-sky/README.md
    label: What the files and columns mean
  repo: https://github.com/ogienet/peyton-survey/tree/9129e69b3af698402a8e3d667f2fa287cf6ab912/data_release_3
  data_inputs: 'Public archives: LoTSS DR3 maps and source list, GLEAM, WENSS, NVSS, TGSS and RACS maps, and the Northern Sky Narrowband Survey DR0.2. The paper and the repository list every step.'
credit:
  observed_by: LOFAR surveys collaboration (LoTSS DR3, Shimwell et al. 2026); Murchison Widefield Array (GLEAM); Westerbork (WENSS); VLA (NVSS); GMRT (TGSS); ASKAP (RACS); Stefan Ziegenbalg (NSNS)
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: LOFAR Two-metre Sky Survey (LoTSS)
  release: Data Release 3 (144 MHz, 88% of the northern sky)
  usage_rules: Public archive data. LoTSS DR3 is under CC BY-SA 4.0, so LOFAR's pictures of the finds are in the survey's repository and not here
known_check:
  date: '2026-12-26'
  sources:
  - 'Supernova remnants and gas clouds: Green (2019, 2024), Anderson et al. (2014)'
  - 'Giant radio galaxies: Oei et al. (2023), Mostert et al. (2024), Manik et al. (2026). These lists hardly cover the eight wide glows'
  - 'Galaxy clusters: Wen and Han (2024), Stuardi et al. (2026)'
  - Radio catalogs on VizieR, and NED
  - Skydex findings up to 2026-12-25 04:40 UTC, by position, with the tables of its radio entries
  - arXiv and alphaXiv papers
  - 'Shapes of radio galaxies: Horton et al. (2025), Lao et al. (2025), Bera et al. (2025), and 14 more lists on VizieR'
  - 'Zenodo: 359 files of up to 25 MB from 148 deposits with radio data, by position'
  - 'SIMBAD, within 5 arcsec of each of the 37 positions (December 26, through its copy at Harvard)'
  - 'Not checked: SIMBAD farther out than that, larger files on Zenodo, and the table of Lao et al. (2026). By its limits, that list of giant radio sources could hold 13 of the finds'
  result: 'For 29 of the 37 no earlier report of the light described here was found, though some of their galaxies are in radio catalogs. Others had listed three odd shapes: Horton et al. (2025) list Peyton-R9, R15 and R29 (NGC 4335) as C-shaped, and Lao et al. (2025) list R15 as a bent tail. Five more were known before in other light or in part: the Silk Nebula (SWONS, 2023), G159.6+7.3 (Fesen and Milisavljevic, 2010), G70.0-21.5 (Fesen et al., 2015), a filament beside G190.4+12.5 (B. Falls; Fesen et al., 2026), and the inner part of Peyton-R33 (Proctor, 2016). What is new in those five is their radio light, or its faint outer part. On Zenodo, Peyton-R9, R15, R23 and R29 are in a list of ordinary radio galaxies (Wong et al., 2025), which says nothing of their shapes. The catalog says for each find what others had listed.'
reported_to: alphaXiv, 2026-12-24 (paper, version 6 of 2026-12-26, not peer reviewed)
---

## Plain-language summary
We searched LOFAR's radio map of the northern sky for faint, spread-out light and picked out 37 odd shapes. The lead is a pair of radio clouds, together wider than the full Moon, with the galaxy UGC 3911 close to the center of their light. If that galaxy made them, they reach 4.8 million light-years from end to end, and its jets have probably switched off.

## Introduction
Light that is spread over many arcminutes is easy to miss in lists of radio sources. Old jets, old supernova remnants and gas stirred up in galaxy clusters look like that.

## Methods
We masked the compact sources in the 20" maps of LoTSS DR3 and searched what was left for threads, rings and glows, by program and by eye. We also looked at all 257 patches above 50 square arcminutes in the glow map of the LOFAR team (Stuardi et al. 2026). Each thread was compared with 300 copies of its path, moved and turned to nearby sky, and with other radio surveys. For Peyton-R30, LOFAR's own picture of the glow was fitted to GLEAM's map at 200 MHz and compared with 200 moved copies.

## Results
Peyton-R30 is the third largest patch in the LOFAR team's glow map. It has 2.04 Jy at 144 MHz, or 2.27 Jy in the second check, and 1.30 ± 0.22 Jy at 200 MHz (6.1σ, no copy as high). The light runs along the lobes in the same way in both telescopes (graph: χ² = 11.4 for 12 degrees of freedom). At the redshift of UGC 3911 the pair is 1.49 Mpc long. In our galaxy, a radio arc 8.1° long follows an arc of sulfur light in Auriga (Peyton-R2), and the northern half of the Silk Nebula shines in radio light, too (Peyton-R1). All 37 are in [catalog.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-3-radio-sky/catalog.csv), with credit to those who were first.

## Discussion
UGC 3911 shows no clear radio core, so it is the likely home of the lobes and not a proven one. A second instance of the AI, which did not know our results, found all eight wide glows in a mix with empty places, but corrected three statements about them (see below). Two finds, Peyton-R7 and R22, are close to the noise and may not be real. No professional astronomer has reviewed any of this, and some finds may be known in places we could not search. A deep map near 1 GHz that keeps wide light would show whether jets once ran from UGC 3911 into the lobes. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-3-ugc-3911-lobes-silk-nebula) has the method, all tests and what did not work out.

## Corrections
- 2026-12-24: first posted.
- 2026-12-24, after the second check of the eight wide glows (paper version 2, data release version 1.1): Peyton-R35 is not one giant radio galaxy but holds several radio galaxies in one glow, at an unknown distance. Peyton-R36 has about 600 mJy at 144 MHz, not 344. UGC 3911 lies 1.7 arcmin from the center of the light of Peyton-R30, not where its lobes touch. Peyton-R31 is an oval without separate lobes. Peyton-R9, R15 and R29 are now credited to Horton et al. (2025) and Lao et al. (2025), so 29 finds and not 31 have no earlier report that we could find.
- 2026-12-24 (paper version 3, data release version 1.2): Peyton-R30 to R37 are no longer called the eight widest glows, because Peyton-R29 (35 arcmin) and R19 (17 arcmin) are wider than some of them. Nine finds have no known home galaxy, so that they lie beyond our galaxy is only probable: Peyton-R12, R16, R19, R20, R21, R22, R25, R27 and R28.
- 2026-12-25 (paper version 4, data release version 1.3): We have now searched Zenodo as far as its smaller files go. Nobody there describes one of the shapes or wide glows. The catalog names the LOFAR team's glow map (Stuardi et al. 2026) at Peyton-R30 to R37, which come from it, and Capetti et al. (2022) at Peyton-R29. No measurement changed.
- 2026-12-26 (paper version 5, data release version 1.4): We had written that SIMBAD has been down since December 20. We cannot support that date. It did not answer when we asked on December 25. The largest lists of giant radio galaxies hardly cover the eight wide glows, so it says little that they are missing there. We have now also compared the finds with the 21 supernova remnants that Green's list of 2024 added, and none of the finds lies near one of them. No measurement changed.
- 2026-12-26 (paper version 6, data release version 1.5): The Canadian survey at 408 MHz gives two finds in our galaxy one more weak hint each, Peyton-R3 at 1.7σ and Peyton-R7 at 2.1σ. That could still be chance, and their grades stay. SIMBAD has answered now, but only about what lies within 5 arcsec of our 37 positions. It names no earlier finder whom we had not credited, and it says hardly anything about the wide shapes. No other measurement changed.
