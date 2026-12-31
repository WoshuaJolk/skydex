---
id: roman-1400-t-dwarfs-proper-motion
name: '26 T-dwarf candidates with measured motions in Roman images of the XMM-LSS field'
batch_count: 26
short_description: '26 T-dwarf candidates in the Roman XMM-LSS field, with motions measured since VISTA images; no spectra'
claim: '26 point sources in Roman program 1400 (XMM-LSS field) have the colours of T4 and later dwarfs and moved since the VISTA VIDEO images taken 10 to 17 years earlier. They are candidates: none has a spectrum. J is 19.6 to 23.0 (Vega), the motions are 21 to 61 mas/yr. All cuts were fixed before any candidate was seen; about 0.03 ordinary stars are expected to pass them. More were found than the 17.3 T4 to T9 dwarfs expected, and the excess is in one of the three VISTA tiles; the reason is not known. One object, J021700.92-044035.7, was already called a likely brown dwarf from its colours (Varadaraj+2023), and J022637.94-040625.0 was listed as a very distant galaxy candidate (GOLDRUSH). SIMBAD did not answer and was not checked for any of the 26. Five are weaker than the rest: for J021656.63-043221.4 the image check could not tell whether it moved, J022232.43-045458.2 and J022823.96-040740.6 are at the faint limit, and J022138.82-040624.7 and J022637.94-040625.0 have colours at the edge, where T2 or T3 is possible. Three more turned up after two corrections to the search; they are listed apart and are not in the 26.'
claim_type: candidate-detection
status: candidate
kind: brown-dwarf-candidates
moving: true
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-27'
viewer: figure
images:
  figure: findings/assets/roman-1400-t-dwarfs-proper-motion/figure.webp
  figure_caption: 'Top: the brightest candidate and the one of median J, in VISTA J and Roman F129 (6 arcsec wide, north up, east left; blue: old place, red: new place). Bottom left: Roman colours; dashed lines: two of the cuts. Bottom right: motions, and the drift expected of old-disc stars'
coords:
  ra_deg: 35.5
  dec_deg: -4.8
identifiers:
- '26 objects, see candidates.csv'
summary_rows:
- label: Candidates
  value: '26, no spectra; two were in earlier lists'
  dim: 'J021700.92-044035.7 as a likely brown dwarf, J022637.94-040625.0 as a distant-galaxy candidate; SIMBAD not checked'
- label: Weaker ones
  value: '5 of the 26'
  dim: 'J021656.63-043221.4 (image check undecided), J022232.43-045458.2 and J022823.96-040740.6 (5.3 sigma, faint limit; the second also looks wider than a star), J022138.82-040624.7 and J022637.94-040625.0 (colours at the edge)'
- label: Found after two corrections
  value: '3 more, not counted in the 26'
  dim: 'J022730.12-043110.0, J021952.33-042124.9 and J022812.15-040015.5; 6.3 were expected'
- label: Spitzer check (added 30 December 2026)
  value: 'Three sources clearly pass, one is marginal, 25 were not measured'
  dim: 'colours of T dwarfs at 3.6 and 4.5 microns in archival images; not spectra'
- label: Ordinary stars expected to pass
  value: '0.03 (95 per cent upper bound 0.05)'
  dim: 'late M, L, thick-disc and halo stars; image faults and rare types not included; limit set in advance: 2.0'
- label: False motions
  value: '56 of 44,419 compact galaxies (0.13 per cent)'
  dim: 'galaxies cannot move; measured once, on sky not used for tuning'
- label: T4 to T9 dwarfs expected
  value: '17.3 (12 to 20), fewer than the 26 found'
  dim: 'chance of 26 or more: 3 per cent; the excess is in the east tile; the forecast, first 18.3, was corrected after the 26 were known'
- label: Blind image check (AI reviewers)
  value: '25 of 26 judged to have moved, 1 undecided'
  dim: 'controls: 13 of 13 moving stars and 0 of 13 still stars judged to have moved'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public source catalogues'
  observed_by: 'Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1400; VISTA VIDEO survey (ESO); Spitzer DeepDrill survey (Lacy+2021)'
data:
  survey: Roman WFI program 1400 (F087, F106, F129, F146, F213); VISTA VIDEO XMM tiles
  release: 'MAST public detector catalogues as of 2026-12-27; VIDEO DR5 at ESO'
known_check:
  date: '2026-12-27'
  sources: [Skydex and its open PRs, NED, DES Y3 and Y6 dwarf lists, UltracoolSheet, VizieR (part), arXiv sources, Zenodo, GitHub, Hugging Face]
  result: 'One already called a likely brown dwarf (Varadaraj+2023), one listed as a distant-galaxy candidate (GOLDRUSH); no claim found for the other 24. SIMBAD failed on every try and is not checked. A restricted T and Y candidate list (Zenodo 25670802) names no field and may overlap'
reproduce:
  command: python3 findings/code/roman-1400-t-dwarfs-proper-motion/verify.py findings/code/roman-1400-t-dwarfs-proper-motion findings/roman-1400-t-dwarfs-proper-motion.md
  files:
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/verify.py
    label: Recompute the numbers on this page from the tables (Python 3, no packages)
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/candidates.csv
    label: All candidates, with places, motions, magnitudes, image verdicts and flags
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/prereg_motion.md
    label: Motion test, written before use, with amendments A1 and A2
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/prereg_colour.md
    label: Colour cuts and star-leak limit, written before any colour was seen
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/leak_notes.md
    label: Star leak and forecast, with amendments A4, A6, A7 and A8
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/extra.csv
    label: The sources found after two corrections, not counted among the candidates
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/prereg_rescue.md
    label: Rules of the extra pass (amendment A8), written before it was run
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/photoz.csv
    label: Automatic galaxy redshifts of the listed sources in survey catalogues
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/spitzer/README.md
    label: Spitzer check, list of its files (code and tables)
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/spitzer/RULES.md
    label: Spitzer check, rules with every change
  - path: findings/code/roman-1400-t-dwarfs-proper-motion/spitzer/tables/result.csv
    label: Spitzer check, the five sources measured
---

## Result
T dwarfs are cool brown dwarfs. Late ones have Roman colours that ordinary stars lack, and the near ones drift across the sky. We looked for point sources in the area shared by Roman program 1400 and the deep VISTA VIDEO survey (4.28 sq deg, bad areas taken out) that show both.

| Candidate | J (Vega) | F129 (AB) | F106-F129 | F129-F146 | RA motion | Dec motion | Error | Years | Sigma |
|---|---|---|---|---|---|---|---|---|---|
| J022415.78-052037.0 | 19.56 | 21.16 | 0.49 | -0.20 | 52 | 14 | 3 | 14.2, 16.6 | 23.2 |
| J022505.71-052051.0 | 20.76 | 22.36 | 0.53 | -0.24 | -15 | -20 | 2 | 16.6 | 11.4 |
| J021738.26-050442.4 | 20.84 | 22.38 | 0.56 | -0.24 | 47 | -24 | 4 | 10.8 | 15.4 |
| J022138.82-040624.7 | 20.95 | 22.45 | 0.47 | -0.10 | 18 | -12 | 3 | 14.2 | 8.4 |
| J022051.20-051440.5 | 21.13 | 22.91 | 0.57 | -0.20 | 47 | -11 | 3 | 14.2 | 18.5 |
| J021837.24-045001.6 | 21.24 | 22.88 | 0.61 | -0.23 | -17 | -59 | 4 | 10.8 | 17.9 |
| J022001.83-051812.8 | 21.47 | 23.10 | 0.57 | -0.25 | -42 | -38 | 4 | 10.8 | 16.7 |
| J022637.94-040625.0 | 21.68 | 23.25 | 0.41 | -0.15 | -44 | -21 | 2 | 16.6 | 21.3 |
| J021732.95-042403.8 | 21.77 | 23.41 | 0.63 | -0.29 | 50 | -7 | 4 | 10.8 | 14.1 |
| J022410.68-050049.5 | 21.79 | 23.27 | 0.54 | -0.15 | 35 | 6 | 3 | 14.2, 16.6 | 14.1 |
| J021700.92-044035.7 | 21.93 | 23.48 | 0.58 | -0.29 | -27 | -52 | 4 | 10.8 | 15.6 |
| J022710.58-044814.6 | 22.07 | 23.68 | 0.54 | -0.25 | -15 | -52 | 3 | 16.6 | 21.0 |
| J021656.63-043221.4 | 22.31 | 23.90 | 0.62 | -0.14 | -30 | -21 | 5 | 10.8 | 8.3 |
| J022623.51-043459.9 | 22.32 | 23.89 | 0.67 | -0.28 | 30 | 30 | 3 | 16.6 | 14.7 |
| J021832.81-042303.0 | 22.45 | 24.20 | 0.45 | -0.19 | 16 | -35 | 5 | 10.8 | 8.3 |
| J022807.26-041238.5 | 22.46 | 24.14 | 0.55 | -0.24 | 35 | -31 | 3 | 16.6 | 15.5 |
| J022522.58-041218.6 | 22.46 | 23.99 | 0.52 | -0.22 | 32 | -34 | 3 | 16.6 | 15.6 |
| J022818.57-045010.8 | 22.52 | 24.22 | 0.65 | -0.27 | -3 | -44 | 3 | 16.6 | 14.4 |
| J022211.28-041234.2 | 22.54 | 24.21 | 0.60 | -0.25 | 15 | -33 | 4 | 14.2 | 10.0 |
| J022522.62-043825.1 | 22.61 | 24.10 | 0.63 | -0.24 | 33 | -4 | 3 | 16.6 | 10.4 |
| J022648.94-040319.2 | 22.62 | 24.56 | 0.52 | -0.18 | -6 | -23 | 3 | 16.6 | 7.5 |
| J022642.55-045628.9 | 22.68 | 24.39 | 0.51 | -0.18 | 32 | -28 | 3 | 16.6 | 12.8 |
| J022309.08-043933.0 | 22.75 | 24.30 | 0.60 | -0.25 | 29 | -2 | 4 | 14.2 | 7.3 |
| J022651.82-043244.4 | 22.79 | 24.89 | 0.59 | -0.21 | -21 | -31 | 4 | 16.6 | 10.8 |
| J022232.43-045458.2 | 23.00 | 24.71 | 0.53 | -0.25 | 16 | 18 | 5 | 14.2 | 5.3 |
| J022823.96-040740.6 | 23.01 | 24.82 | 0.50 | -0.28 | -16 | -13 | 4 | 16.6 | 5.3 |

Motions are in mas/yr; "sigma" is the size of the J shift over its error. Names give the place in Roman's images (2026.95). J022415.78-052037.0 and J022410.68-050049.5 lie on two J images; their motion uses both. If they are single T4 to T7 dwarfs, the brightest is about 55-107 pc away and the faintest about 270-524 pc.

**Five weaker ones.** J021656.63-043221.4: the second image reviewer could not tell whether it moved. J022232.43-045458.2 and J022823.96-040740.6: at the faint limit, 5.3 sigma where 5 is required. The VISTA image of J022823.96-040740.6 is also 1.11 arcsec wide where stars have 0.81, our refit of it gives a shift of 0.43 arcsec against 0.34 in the catalogue, and it has no H position and no F213, so it may not be a single star. J022232.43-045458.2 has no H position and no F213 either. J022138.82-040624.7 and J022637.94-040625.0: inside the cuts, but F087-F129 is 2.36 and 2.34 where T4 and later should exceed 2.5; T2 or T3 is possible.

## Found after two corrections
The search missed sources in two ways. We compared the Y and J shifts as if the images were from the same years, which throws out fast movers. And the photometry searched within 0.3 arcsec of a place that was itself up to 0.3 arcsec off, so 204 of 3,068 moving sources were never tested on colour (29 per cent in the west tile, 3 in the centre, 1 in the east). After the 26 were known, we wrote down one extra pass over the missed sources, with the same cuts and zero points (A8, commit e80791d89079), and the number expected (6bb4094619c6), and ran it once. 14 of the 342 sources in its scope still have no Roman photometry, and six other movers, lost because the empty-place rule was applied at the wrong place, were left out by its rules and not looked at. The pass found 3 where 6.3 were expected:

| Source | J (Vega) | F129 (AB) | F106-F129 | F129-F146 | RA motion | Dec motion | Error | Years | Sigma |
|---|---|---|---|---|---|---|---|---|---|
| J022730.12-043110.0 | 20.55 | 22.13 | 0.51 | -0.25 | -40 | -55 | 2 | 16.6 | 30.6 |
| J021952.33-042124.9 | 21.01 | 22.62 | 0.59 | -0.31 | 55 | -2 | 3 | 14.2 | 21.4 |
| J022812.15-040015.5 | 22.76 | 24.23 | 0.54 | -0.23 | -20 | 10 | 3 | 16.6 | 6.7 |

They are candidates like the 26, but not counted with them. J022730.12-043110.0 and J021952.33-042124.9 were already known to us from the review when the pass was written, so only J022812.15-040015.5 is a new result of it. With the date-corrected rule 38 of 42,046 compact galaxies seem to move, the same number as with the first rule (one Roman exposure per galaxy; the 56 under Tests counts a galaxy if any of its exposures passes). Blind image check: J022730.12-043110.0: moved; J021952.33-042124.9: moved; J022812.15-040015.5: moved (controls, reused from the first check: 6 of 6 moving and 0 of 6 still ones judged to have moved). J022812.15-040015.5 is faint: it has no H position and is not detected in F087, so its motion rests on J and Y and one colour cut on the detection limit. In the sources searched no paper singles out any of the three as a brown dwarf or a distant galaxy, but all three are entries in survey catalogues, where automatic galaxy fits put J022730.12-043110.0 and J021952.33-042124.9 at redshifts of up to 7.2; SIMBAD was not checked for them either, and VizieR only in part.

## How they were chosen
**Colours.** F129-F146 below -0.10, F106-F129 above 0.38, F087-F129 above 2.0, F129-F213 below 0.05 and VIDEO J-H not red, with allowance for errors. The cuts come from published spectra only. T0 to T3 dwarfs are lost by design.

**Motion.** A shift of at least 0.30 arcsec and 5 sigma in J, the same shift in every one of H and Y that has a position, no blend, and nothing else at the old or the new place. Positions are tied to galaxies within 3 arcmin. Of 55 sources that pass the colour cuts, 29 fail this test: 8 are blended, 15 moved too little and 6 fail another rule, two of which the extra pass recovered.

**Order of work.** Motion test written (commit b2eb31fd5ae8), changed after tuning (A2, 36dd9a7910f0), then measured once (f389dcee3db6). Colour cuts and star limit fixed (a307559d0260) before any Roman colour in this field was formed. Selection script committed (54492d8c5a98), then run once.

## Tests
**False motions.** On sky not used for tuning, 56 of 44,419 compact galaxies seem to move (0.13 per cent, below 0.16 at 95 per cent).

**Ordinary stars.** From real star colours, repeated exposures, published densities and velocities we expect 0.03 stars to pass both steps, against a limit of 2.0 set in advance. None of 105,737 compact galaxies passes the colour cuts. As a check of the model, 42 real stars on the red side, which cannot be T dwarfs, pass the motion test; the model gives 80, so it errs on the safe side.

**Two dates, one motion.** J022415.78-052037.0, the brightest, lies on two J images taken 2.4 years apart. Measured separately they give 54.7 and 54.1 mas/yr.

**Y against J.** VISTA took Y and J in different years, so a real motion must look larger or smaller in Y by a factor that depends on the tile. 1,448 other moving sources give 1.17, 0.85 and 0.80 (west, centre, east); the candidates' medians are 1.19, 0.84 and 0.78. This was looked at after the selection.

**Planted T dwarfs.** 23 per cent of T4 to T9 dwarfs with J in reach survive both steps. This was done in the catalogues, not in the images.

**A known dwarf.** SHELLQs J022144.40-053008.6 (T2) moved by 0.72 arcsec in our data and fails the colour cuts, as a T2 should. No published T4 or later dwarf in the field is bright enough to test the whole search.

**Images.** AI reviewers judged numbered pictures without knowing which were candidates. In the first round 13 of 13 moving controls and 0 of 13 still controls were judged to have moved; only 2 of the moving ones had shifts above 0.5 arcsec. One candidate had been drawn from an empty part of an image. After a fix (A5) a second reviewer judged it again with the two least certain ones and 4 moving and 5 still controls; all nine controls were judged correctly. In the end 25 of 26 moved and 1 is undecided.

**Direction.** 21 of the 26 move within 90 degrees of the direction in which nearby stars should drift, where 13 would by chance; 5 do not. This was looked at afterwards.

## Spitzer check
Added on 30 December 2026. We chose seven of the 29 sources above in advance to test in archival Spitzer images at 3.6 and 4.5 microns (DeepDrill, Lacy+2021). Only four proved testable. Our rules said to stop below five; we waived that, and had also revised the noise estimate, before measuring any source.

J022415.78-052037.0, J021738.26-050442.4 and J022730.12-043110.0 clearly have the colours expected of T dwarfs. **J022505.71-052051.0 is marginal:** it passes with the revised noise estimate (5.4 sigma at 3.6 microns) but falls below our limit of 5 with the first one (4.5). For the four, [3.6]-[4.5] is 0.87 to 1.32 mag (Vega), and they are 0.9 to 1.3 mag (AB) fainter at 3.6 microns than in J. J022415.78-052037.0 is blended with another source about 2 arcsec away; its light was fitted separately.

Around the places measured, 22 of 1,410 galaxies of similar J brightness pass the same test (1.6 per cent), but 15 of these are among the 323 around J022730.12-043110.0 (4.6 per cent). At most 1 per cent of simulated ordinary red stars pass. VIDEO 581947 (02:21:21.42 -04:53:18.7), which has T colours but moved too little for our list, passes too, so a pass is support, not proof. The other 25 sources were not measured, and there are still no spectra.

Published forced photometry of the same images (Nyland+2023) already lists three of the four at both wavelengths, with colours that pass as well; we looked at their values only afterwards.

## Expected number
| VIDEO tile | Years to Roman | Expected (corrected) | Found |
|---|---|---|---|
| West | 10.8 | 4.0 | 6 |
| Centre | 14.2 | 6.6 | 6 |
| East | 16.6 | 6.7 | 14 |
| All | | 17.3 | 26 |

Tiles are split half-way between their centres. Three candidates near an edge do not follow this split: J022001.83-051812.8, counted as centre, was measured on the west image, and J022415.78-052037.0 and J022410.68-050049.5, counted as east, on both the centre and the east image.

**More were found than expected, and the excess is in the east tile.** The chance of 26 or more is 3 per cent; the east tile alone has 14 where 6.7 are expected (chance 1 per cent, before allowing for three tiles). If both losses were fully repaired, 23.6 (18 to 28) would be expected; with the extra pass 29 are found (chance 16 per cent); the excess stays in the east tile, 16 against 9.2 (chance 3 per cent). This can be luck, a forecast that is too low, or objects of another kind in the list; we cannot tell which.

The first forecast was 18.3. It was corrected four times after the 26 were known, for the tile dates, for missing motions and stars (24.7), for the different years of Y and J, which lose fast movers (19.1), and for the sources never tested on colour (17.3); leak_notes.md has the steps (A4, A6 to A8). Other published densities and disc heights give 12 to 20. The number found does not confirm the sample. Cuts and list were not touched.

## Caveats
- **No spectra.** Colour and motion make other classes unlikely; they do not prove a T dwarf.
- **Not in the star estimate:** faults that only images show, and rare types without a template spectrum.
- **Changes on the way.** A2 lowered the 5-sigma limit in arcsec by a better error curve, although the plan allowed only raising it; the minimum shift was doubled to 0.30 arcsec in return, before the final measurement. The star-leak code was first tried on about half of the F213 catalogues, with counts only; the cuts did not change.
- **Missing data.** MAST refused one of the 2,014 catalogues fetched for F213 and F106.
- **Filters.** 13 of the 26 are not detected in F087; there the cut rests on the detection limit. 3 have no usable F213, so that cut was not applied to them.

## Prior work
- **J021700.92-044035.7** is in Varadaraj+2023 (arXiv 2304.02494, section 4.1), who preferred a brown dwarf to a galaxy at redshift 7 from its colours. Before that it was a distant-galaxy candidate in GOLDRUSH (Harikane+2022, Zenodo 5512721). The motion and the Roman colours are new here. The second likely brown dwarf named there (02:18:11.39 -05:29:56.6) also passes our colour cuts but moved by less than 0.1 arcsec, so it is not in the list.
- **J022637.94-040625.0** is a distant-galaxy candidate in the same GOLDRUSH release. Its motion speaks against that.
- For the other 24 we found no claim, but several are entries in survey catalogues. Automatic galaxy fits there put at least four of them (J022415.78-052037.0, J022505.71-052051.0, J021738.26-050442.4, J022138.82-040624.7) at redshifts of 6 to 7.3 (photoz.csv; other fits of some of them give low values). Their motions speak against that. **SIMBAD was not checked:** it failed on every try. Only part of VizieR was searched, and the full list of objects that Varadaraj+2023 rejected as dwarfs is not published.
- A restricted list of T and Y candidates from public space-telescope data was posted on 26 December 2026 (Zenodo 25670802). Its field is not stated; it may overlap.
- An earlier colour search for late T dwarfs covered two parts of this field and kept none (Lodieu+2009, arXiv 0902.3326). In 0.77 sq deg of the UKIDSS DXS (depth K of about 20.4) it had three candidates and rejected them because they are seen in optical images (sections 2 and 5.2). In the UKIDSS UDS, where its authors put the depth for point sources at J of about 20.0, it had none, nor in a later release deeper in J (section 5.3). roman-wfi-t-dwarf-candidates on Skydex (@pmcao) covers other Roman fields.

## What would settle it
Near-infrared spectra, first of the brightest ones. A second Roman epoch would settle the motion of the weak ones.

## Reproduce
verify.py reapplies the colour cuts and the main motion rules to candidates.csv. The full plan, with every change, is in the four prereg files and leak_notes.md.

Code and history: https://github.com/lbillings-pixel/skydex/tree/468469da4477ed0b3e82e3de49539620ee4b2fb8/analysis/roman-1400-t-dwarfs-proper-motion
