---
id: cool-waves-on-schedule
name: 'Three cool white dwarfs that vary every 3 to 41 minutes, on schedule in surveys not used to find them'
short_description: Surveys not used in the search show the waves of three cool white dwarfs on time, and of four more less clearly
claim: 'Periods of seven cool white dwarfs (about 7,000 to 8,850 K by catalogue estimates), out of twelve tested: three firm, four candidates. Period, moment and shape were fixed with Gaia DR4 and, for six stars, ZTF green and red light, and then tested in survey data that did not help to find the waves (ATLAS, DECam, TESS, Pan-STARRS and ZTF i band). WDJ1957-2504 (200.196 s), WDJ0840-1428 (1303.116 s) and WDJ0529+0131 (2477.049 s) are firm: one survey alone shows each wave on time at 4 sigma or more, and all those data together at 5.4 to 8.2 sigma. WDJ0529+0131 returns at about 0.6 of the predicted size, and by the letter of our plan one of two analyses rejects it. WDJ0138+0614 (4245.13 s), WDJ0917+1942 (3091.84 s), WDJ0134-3946 (699.707 s) and WDJ0744+6004 (677.94 s) match at 3.9 to 5.7 sigma in all those data together. They stay candidates, because this needs a test or a data cut that was chosen after some results were seen. For WDJ0744+6004 the match needs the full cycle of two unequal waves; its 677.94 s wave alone reaches 2.9 sigma. For each star, none of 2,000 random schedules matches the whole light curve as well. In four stars the full cycle is probably twice the wave. The cause is open. For five of the seven, a public table by Bustabad Alonso (2026) already holds the full cycle or a one-day copy of the wave, without marking the star as variable.'
claim_type: 'measurement: periods of catalogued stars (no earlier claim found as of 2026-12-26)'
kind: periodic cool white dwarfs
uat:
- White dwarf stars
- Periodic variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
batch_count: 7
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/cool-waves-on-schedule/figure.webp
  figure_caption: 'Top: two cycles of each wave, brighter upwards. Grey: the curve fixed with Gaia and ZTF green and red light (J0134-3946: Gaia alone), smoothed by the exposure times, not fitted to the points. Blue: averages of all data that did not help to find the wave. Bottom: how well those data match the real schedule (blue) and 2,000 random schedules (grey, full range). Second of two analyses. J0744+6004: 4.8 sigma for the full cycle, 2.9 for its wave alone. J0719+7141 is a known case.'
coords:
  ra_deg: 23.581317
  dec_deg: -39.777221
  epoch_mjd: null
identifiers:
- WDJ013419.42-394638.00
- Gaia DR4 5008636349149085824
- WDJ195719.86-250400.64
- Gaia DR4 6851224460696822528
- WDJ074423.82+600432.68
- Gaia DR4 1086097585917670784
- WDJ084035.16-142852.10
- Gaia DR4 5734548116378449920
- WDJ052947.34+013149.95
- Gaia DR4 3222024473357675136
- WDJ091750.96+194201.44
- Gaia DR4 636002193165577472
- WDJ013852.13+061414.51
- Gaia DR4 2562385597691900288
summary_rows:
- label: Shortest wave
  value: 200.196 s, J1957-2504
- label: Longest wave
  value: 4245.13 s (70.8 min), J0138+0614
  dim: a candidate; longest firm one 2477.05 s (41.3 min), J0529+0131
- label: Full cycles
  value: 400 s (6.7 min) to 8,490 s (141.5 min)
  dim: twice the wave in four stars, open in one
- label: Stars
  value: 3 firm, 4 candidates
  dim: of 12 tested
- label: Match in unused data
  value: 3.9 to 8.2 sigma, star by star
  dim: whole light curve, all surveys together, two analyses with separate code
- label: Gaia's timing seen in ZTF
  value: 5.3 to 6.7 sigma, six stars
  dim: both surveys helped to find the stars
- label: Random schedules that match as well
  value: 0 of 2,000 for each star
reproduce:
  command: cd findings/code/cool-waves-on-schedule/ && uv run --with numpy,pandas python check_schedule.py --clocks 300
  files:
  - path: findings/code/cool-waves-on-schedule/README.md
    label: What each file is, how the light was measured, changes to the plan, second analysis
  - path: findings/code/cool-waves-on-schedule/check_schedule.py
    label: Fixes each period with Gaia and ZTF, then tests it in the unused data (under a minute; four with 2,000 random schedules)
  - path: findings/code/cool-waves-on-schedule/gaia_then_ztf.py
    label: Fixes the wave with Gaia alone and looks for it in ZTF
  - path: findings/code/cool-waves-on-schedule/make_figure.py
    label: Draws the figure
  - path: findings/code/cool-waves-on-schedule/stars.csv
    label: The stars, with full cycle, spectral type and where a period was public before
  - path: findings/code/cool-waves-on-schedule/results.csv
    label: Every match, by star and survey
  - path: findings/code/cool-waves-on-schedule/discovery.csv
    label: Gaia and ZTF green and red measurements
  - path: findings/code/cool-waves-on-schedule/unused.csv
    label: DECam, Pan-STARRS and ZTF i band measurements
  - path: findings/code/cool-waves-on-schedule/unused_atlas_1.csv
    label: ATLAS, two stars
  - path: findings/code/cool-waves-on-schedule/unused_atlas_2.csv
    label: ATLAS, two more stars
  - path: findings/code/cool-waves-on-schedule/tess_J0134-3946.csv
    label: TESS, J0134-3946
  - path: findings/code/cool-waves-on-schedule/tess_J0744+6004.csv
    label: TESS, J0744+6004
  - path: findings/code/cool-waves-on-schedule/tess_J0840-1428.csv
    label: TESS, J0840-1428
  - path: findings/code/cool-waves-on-schedule/tess_J0529+0131.csv
    label: TESS, J0529+0131
  - path: findings/code/cool-waves-on-schedule/tess_J0917+1942.csv
    label: TESS, J0917+1942
  - path: findings/code/cool-waves-on-schedule/tess_J0138+0614.csv
    label: TESS, J0138+0614
  - path: findings/code/cool-waves-on-schedule/tess_J0719+7141.csv
    label: TESS, J0719+7141
  repo: null
  data_inputs: Public survey data, listed under data. The measurements used are attached; images are not.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ATLAS; DECam; Pan-STARRS; TESS; SDSS; DESI
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All seven are catalogued as white dwarf candidates by Gentile Fusillo et al. (2021), the source of the temperatures and masses. Luis Bustabad Alonso (2026, doi:10.5281/zenodo.25558495) tabulated the probable full cycle of J1957-2504, J0744+6004 (and its wave), J0917+1942 and J0138+0614, and a one-day copy of the wave of J0529+0131, before us. Spectral types: Vincent et al. (2024) and García-Zamora et al. (2023) from Gaia low-resolution spectra, Kilic et al. (2026) from DESI.'
data:
  survey: Gaia DR4; ZTF; ATLAS; DECam; Pan-STARRS; TESS; SDSS; DESI
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); ATLAS forced photometry; NOIRLab Source Catalog DR2 (DECam); Pan-STARRS1 DR2 detections; TESS full-frame images, sectors 29 to 110; SDSS DR17 and DR20 spectra; DESI DR1 spectrum and type (arXiv:2606.25377)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. NOIRLab Source Catalog: Nidever et al. 2021; Astro Data Lab at NSF NOIRLab. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016. TESS: NASA; Pan-STARRS and TESS data through MAST at STScI. SDSS and SDSS-V (www.sdss.org). DESI DR1.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries, data files and pull requests, by Gaia number, name and position (2026-12-26)
  - ADS full text by star name and Gaia number; the newest arXiv papers on white dwarf periods (2026-12-26)
  - GitHub code search by Gaia number (2026-12-26); Zenodo tables of December 2026 that mention Gaia DR4 or white dwarfs, by Gaia number (2026-12-26)
  - AAVSO VSX by position (2026-12-23; J0134-3946 2026-12-26); VizieR by position, all catalogues for five stars (2026-12-26), 45 white dwarf and variable star tables for J0917+1942 and J0138+0614 (2026-12-23)
  - Automatic ZTF catalogue SCoPe (Healy et al. 2026), by position, for J0744+6004, J0840-1428, J0529+0131, J0917+1942 and J0138+0614; table of TESS rotation periods of Oliveira da Rosa et al. (2024), by TIC number, for J0744+6004 and J0840-1428 (2026-12-26)
  - SDSS DR20 and DESI DR1 for spectra (2026-12-23) and NED (2026-12-24), by position
  result: 'No earlier claim of a period found for the seven. Bustabad Alonso (2026) tabulates the probable full cycle of J1957-2504, J0744+6004, J0917+1942 and J0138+0614 and a one-day copy of the wave of J0529+0131, sorted as quiet or false detections. The automatic variability table of Gaia DR4 (vari_classifier_feature) holds the wave of J0138+0614. The automatic ZTF catalogue SCoPe (Healy et al. 2026, doi:10.5281/zenodo.20057104) gives that star a nearby but different period in i band, 4,254 s, which fits Gaia and ZTF clearly worse. Its periods for J0744+6004, J0840-1428, J0529+0131 and J0917+1942 are not ours. Burdge & Householder (2026, arXiv:2612.20959) searched the same Gaia data and count 13,724 candidates below 30 minutes, 132 of them white dwarf candidates, without listing them all. J0134-3946 is probably among them: by our estimate it meets their published cuts, and the other six do not. Not checked: SIMBAD, which was offline. A text search can miss stars that stand only in tables.'
reported_to: not yet
---

## Plain-language summary
Seven burnt-out stars brighten and fade every 3 to 71 minutes. Gaia, with help from ZTF for six of them, told us when each should be bright. Other surveys show the light on time, clearly for three stars and less clearly for four. Why they vary is open.

## Methods
Gaia and, for all but J0134-3946, ZTF (green, red) fixed period, moment and shape. Only the size was then fitted in the data that did not help to find the waves. Sigma says how far a match stands above chance. Our plan, written before we saw any DECam or TESS result, tested the main wave in ATLAS, DECam and TESS, one survey at a time. Pooling, the whole curve, Pan-STARRS and ZTF i band were added after some results were seen.

## Results
Of twelve stars tested, three are firm: J1957-2504, J0840-1428 and J0529+0131. One survey alone shows each of them on time; J0529+0131 returns at about 0.6 of the predicted size, and by the letter of the plan one of our two analyses rejects it (see Limits). J0138+0614, J0917+1942, J0134-3946 and J0744+6004 are candidates, because they need a test or a data cut that was chosen after some results were seen (see Limits). Four others were weaker still (README). J0719+7141, already published (Burdge & Householder 2026), returns too, at 4.7 and 4.3 sigma. Positions: `stars.csv`.

| Star | G | Temperature (K), mass (Sun = 1) | Wave (s) | Full cycle (s) | Size, middle to top (%) | Match of the whole light curve in all unused data (sigma, two analyses) | Carried by (sigma alone) | Spectrum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1957-2504 | 18.0 | 8,850±320, 0.92±0.05 | 200.19585±0.00001 | 400.39 | 1.5 | 6.2, 6.7 | ATLAS 6.8 | hydrogen (Gaia) |
| J0744+6004 | 18.1 | 7,430±260, 0.78±0.06 | 677.9417±0.0001 | 1355.88 | 0.8 | 5.0, 4.8 (its wave alone: 2.9) | Pan-STARRS 3.0, TESS 2.9, ATLAS 2.6 | no lines or hydrogen (Gaia) |
| J0134-3946 | 19.7 | 8,200±620, 0.85±0.15 | 699.7074±0.0002 | same | 2.4 | 4.3, 3.9 | DECam 3.1 | hydrogen (Gaia); SDSS too noisy |
| J0840-1428 | 17.3 | 8,700±170, 0.69±0.03 | 1303.1157±0.0002 | same | 1.0 | 8.2, 8.1 | TESS 7.5, Pan-STARRS 2.8 | hydrogen (Gaia) |
| J0529+0131 | 18.2 | 7,000±190, 0.71±0.05 | 2477.049±0.001 | same or double | 1.6 | 7.9, 5.4 | TESS 4.5, ATLAS 4.1, Pan-STARRS 3.2 | hydrogen (Gaia) |
| J0917+1942 | 18.6 | 8,050±540, 0.79±0.12 | 3091.844±0.002 | 6183.69 | 1.9 | 5.7, 5.3 | Pan-STARRS 3.9, DECam 3.0 | no absorption lines, hydrogen emission suspected (SDSS 2005, 2024) |
| J0138+0614 | 19.4 | 7,370±600, 0.64±0.18 | 4245.134±0.003 | 8490.27 | 2.7 | 5.3, 4.8 | TESS 3.3 | no lines (DESI) |

With the clock set by Gaia alone, ZTF shows the wave of each of the six stars it covers, at 5.3 to 6.7 sigma. Both surveys helped to find the stars, so this is only a check.

One wave is one rise and fall of the light. In four stars alternate waves differ in Gaia and ZTF, so the full cycle is probably two waves. Unused data alone show this clearly only in J0744+6004 (4.3 sigma; others 2.1 to 2.7).

**Ruled out**

| Explanation | Why |
| --- | --- |
| Chance | for each star, 0 of 2,000 random schedules match the whole light curve as well |
| One-day or one-year copy of another period (a false period made by regular gaps in observing) | fits Gaia and ZTF worse, by more than 40 in chi-square |
| A Gaia neighbour | none within 6 arcsec; one 8.9 arcsec from J0744+6004 lacks the wave; one 8.9 arcsec from J0529+0131 is ten times fainter than the star and varies far too little to make it |
| J0134-3946 is a quasar (NED; Iovino et al. 1996) | Gaia DR4 parallax 5.4±0.2 mas |

## Discussion
Hydrogen white dwarfs of ordinary mass pulsate at 10,400 to 12,400 K (Córsico et al. 2019). These look cooler, so fast spin is the likelier cause, but we have not shown it, and close pairs are not excluded. J0917+1942 may belong to the magnetic white dwarfs with hydrogen emission, known near 8,000 K (Reding et al. 2023).

Limits:
- The plan's rule (one survey alone, chance below 1 in 1,000) is passed by J1957-2504, J0840-1428, J0529+0131 and, only after the data cut described below, J0138+0614; by J0917+1942 and J0134-3946 only in our first analysis; by J0744+6004 in neither. The 677.94-second wave of J0744+6004 alone reaches only 2.9 sigma in all unused data (1 of 2,000 random schedules as good); the 4.8 to 5.0 sigma come from its full cycle of two unequal waves.
- J0134-3946 is weak too: ATLAS match known before the plan, no ZTF data, 2.5 sigma without DECam. It is probably also among the unlisted Gaia candidates of Burdge & Householder.
- J0138+0614: we dropped one TESS sector (star on the unlit detector edge) after seeing that it hides the match. Without TESS: 3.5 sigma, 1 of 2,000 random schedules as good.
- We had no ATLAS data for J0840-1428, J0917+1942 and J0138+0614.
- The waves return at about 0.7 of the predicted size (README).
- J0529+0131 returns at about half size in ATLAS and DECam. By the letter of the plan, our first analysis rejects it. We keep it because ATLAS and TESS each show the wave at 4 sigma or more.
- Temperatures and masses assume hydrogen atmospheres.

## Corrections
- 2026-12-27: The title said seven stars; it now counts the three firm ones. The other four are called candidates, because their match needs a test or a data cut that was chosen after some results were seen. J0529+0131 stays among the firm ones because ATLAS and TESS each show its wave at 4 sigma or more, although by the letter of the plan one of our two analyses rejects it; the claim now says so. Fast rotation is no longer named as the likely cause in the claim, the type or the tags. The measurements are unchanged.
