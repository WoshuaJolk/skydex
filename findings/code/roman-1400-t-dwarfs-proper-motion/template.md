---
id: roman-1400-t-dwarfs-proper-motion
name: '{n} T-dwarf candidates with measured motions in Roman images of the XMM-LSS field'
batch_count: {n}
short_description: '{n} T-dwarf candidates in the Roman XMM-LSS field, with motions measured since VISTA images; no spectra'
claim: '{n} point sources in Roman program 1400 (XMM-LSS field) have the colours of T4 and later dwarfs and moved since the VISTA VIDEO images taken 10 to 17 years earlier. They are candidates: none has a spectrum. J is {jlo} to {jhi} (Vega), the motions are {pmlo} to {pmhi} mas/yr. All cuts were fixed before any candidate was seen; about {leak} ordinary stars are expected to pass them. More were found than the {exp8} T4 to T9 dwarfs expected, and the excess is in one of the three VISTA tiles; the reason is not known. One object, {v23}, was already called a likely brown dwarf from its colours (Varadaraj+2023), and {gold} was listed as a very distant galaxy candidate (GOLDRUSH). SIMBAD did not answer and was not checked for any of the {n}. Five are weaker than the rest: for {unsure} the image check could not tell whether it moved, {w_a} and {w_b} are at the faint limit, and {w_t2} and {w_t2b} have colours at the edge, where T2 or T3 is possible. {nxw} more turned up after two corrections to the search; they are listed apart and are not in the {n}.'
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
- '{n} objects, see candidates.csv'
summary_rows:
- label: Candidates
  value: '{n}, no spectra; two were in earlier lists'
  dim: '{v23} as a likely brown dwarf, {gold} as a distant-galaxy candidate; SIMBAD not checked'
- label: Weaker ones
  value: '5 of the {n}'
  dim: '{unsure} (image check undecided), {w_a} and {w_b} (5.3 sigma, faint limit; the second also looks wider than a star), {w_t2} and {w_t2b} (colours at the edge)'
- label: Found after two corrections
  value: '{nx} more, not counted in the {n}'
  dim: '{xk1}, {xk2} and {xnew}; {xexp} were expected'
- label: Spitzer check (added 30 December 2026)
  value: '{sp_clear} sources clearly pass, {sp_marg} is marginal, {sp_rest} were not measured'
  dim: 'colours of T dwarfs at 3.6 and 4.5 microns in archival images; not spectra'
- label: Ordinary stars expected to pass
  value: '{leak} (95 per cent upper bound {leaku})'
  dim: 'late M, L, thick-disc and halo stars; image faults and rare types not included; limit set in advance: 2.0'
- label: False motions
  value: '{fmn} of {fmt} compact galaxies ({fm} per cent)'
  dim: 'galaxies cannot move; measured once, on sky not used for tuning'
- label: T4 to T9 dwarfs expected
  value: '{exp8} ({e6lo} to {e6hi}), fewer than the {n} found'
  dim: 'chance of {n} or more: {p26} per cent; the excess is in the east tile; the forecast, first {exp0}, was corrected after the {n} were known'
- label: Blind image check (AI reviewers)
  value: '{moved} of {n} judged to have moved, 1 undecided'
  dim: 'controls: {mcok} of {nmc} moving stars and {scbad} of {nsc} still stars judged to have moved'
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
  result: 'One already called a likely brown dwarf (Varadaraj+2023), one listed as a distant-galaxy candidate (GOLDRUSH); no claim found for the other {nother}. SIMBAD failed on every try and is not checked. A restricted T and Y candidate list (Zenodo 25670802) names no field and may overlap'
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
T dwarfs are cool brown dwarfs. Late ones have Roman colours that ordinary stars lack, and the near ones drift across the sky. We looked for point sources in the area shared by Roman program 1400 and the deep VISTA VIDEO survey ({area} sq deg, bad areas taken out) that show both.

| Candidate | J (Vega) | F129 (AB) | F106-F129 | F129-F146 | RA motion | Dec motion | Error | Years | Sigma |
|---|---|---|---|---|---|---|---|---|---|
{table}

Motions are in mas/yr; "sigma" is the size of the J shift over its error. Names give the place in Roman's images (2026.95). {two1} and {two2} lie on two J images; their motion uses both. If they are single T4 to T7 dwarfs, the brightest is about {dn} pc away and the faintest about {df} pc.

**Five weaker ones.** {unsure}: the second image reviewer could not tell whether it moved. {w_a} and {w_b}: at the faint limit, 5.3 sigma where 5 is required. The VISTA image of {w_b} is also {wd} arcsec wide where stars have {ws}, our refit of it gives a shift of {wfit} arcsec against {wcat} in the catalogue, and it has no H position and no F213, so it may not be a single star. {w_a} has no H position and no F213 either. {w_t2} and {w_t2b}: inside the cuts, but F087-F129 is {e1} and {e2} where T4 and later should exceed 2.5; T2 or T3 is possible.

## Found after two corrections
The search missed sources in two ways. We compared the Y and J shifts as if the images were from the same years, which throws out fast movers. And the photometry searched within 0.3 arcsec of a place that was itself up to 0.3 arcsec off, so {lk_no} of {lk_mv} moving sources were never tested on colour ({lw} per cent in the west tile, {lc} in the centre, {le} in the east). After the {n} were known, we wrote down one extra pass over the missed sources, with the same cuts and zero points (A8, commit {h_a8}), and the number expected ({h_a8b}), and ran it once. {nophot} of the {scope} sources in its scope still have no Roman photometry, and {lefte} other movers, lost because the empty-place rule was applied at the wrong place, were left out by its rules and not looked at. The pass found {nx} where {xexp} were expected:

| Source | J (Vega) | F129 (AB) | F106-F129 | F129-F146 | RA motion | Dec motion | Error | Years | Sigma |
|---|---|---|---|---|---|---|---|---|---|
{xtable}

They are candidates like the {n}, but not counted with them. {xk1} and {xk2} were already known to us from the review when the pass was written, so only {xnew} is a new result of it. With the date-corrected rule {gx} of {gxt} compact galaxies seem to move, the same number as with the first rule (one Roman exposure per galaxy; the {fmn} under Tests counts a galaxy if any of its exposures passes). Blind image check: {xsum} (controls, reused from the first check: {mc3ok} of {nmc3} moving and {sc3bad} of {nsc3} still ones judged to have moved). {xnew} is faint: it has no H position and is not detected in F087, so its motion rests on J and Y and one colour cut on the detection limit. In the sources searched no paper singles out any of the three as a brown dwarf or a distant galaxy, but all three are entries in survey catalogues, where automatic galaxy fits put {zx} at redshifts of up to {zxhi}; SIMBAD was not checked for them either, and VizieR only in part.

## How they were chosen
**Colours.** F129-F146 below -0.10, F106-F129 above 0.38, F087-F129 above 2.0, F129-F213 below 0.05 and VIDEO J-H not red, with allowance for errors. The cuts come from published spectra only. T0 to T3 dwarfs are lost by design.

**Motion.** A shift of at least 0.30 arcsec and 5 sigma in J, the same shift in every one of H and Y that has a position, no blend, and nothing else at the old or the new place. Positions are tied to galaxies within 3 arcmin. Of {col} sources that pass the colour cuts, {fmot} fail this test: {bld} are blended, {small} moved too little and {rest} fail another rule, two of which the extra pass recovered.

**Order of work.** Motion test written (commit {h_motion}), changed after tuning (A2, {h_a2}), then measured once ({h_eval}). Colour cuts and star limit fixed ({h_colour}) before any Roman colour in this field was formed. Selection script committed ({h_select}), then run once.

## Tests
**False motions.** On sky not used for tuning, {fmn} of {fmt} compact galaxies seem to move ({fm} per cent, below {fmu} at 95 per cent).

**Ordinary stars.** From real star colours, repeated exposures, published densities and velocities we expect {leak} stars to pass both steps, against a limit of 2.0 set in advance. None of {ngal} compact galaxies passes the colour cuts. As a check of the model, {real} real stars on the red side, which cannot be T dwarfs, pass the motion test; the model gives {model}, so it errs on the safe side.

**Two dates, one motion.** {two1}, the brightest, lies on two J images taken {gap} years apart. Measured separately they give {pm1} and {pm2} mas/yr.

**Y against J.** VISTA took Y and J in different years, so a real motion must look larger or smaller in Y by a factor that depends on the tile. {nmv} other moving sources give {rw}, {rc} and {re} (west, centre, east); the candidates' medians are {cw}, {cc} and {ce}. This was looked at after the selection.

**Planted T dwarfs.** {surv} per cent of T4 to T9 dwarfs with J in reach survive both steps. This was done in the catalogues, not in the images.

**A known dwarf.** SHELLQs J022144.40-053008.6 (T2) moved by {t2off} arcsec in our data and fails the colour cuts, as a T2 should. No published T4 or later dwarf in the field is bright enough to test the whole search.

**Images.** AI reviewers judged numbered pictures without knowing which were candidates. In the first round {mcok} of {nmc} moving controls and {scbad} of {nsc} still controls were judged to have moved; only {bigm} of the moving ones had shifts above 0.5 arcsec. One candidate had been drawn from an empty part of an image. After a fix (A5) a second reviewer judged it again with the two least certain ones and {nmc2} moving and {nsc2} still controls; all nine controls were judged correctly. In the end {moved} of {n} moved and 1 is undecided.

**Direction.** {along} of the {n} move within 90 degrees of the direction in which nearby stars should drift, where {half} would by chance; {against} do not. This was looked at afterwards.

## Spitzer check
Added on 30 December 2026. We chose {sp_seven} of the {nall} sources above in advance to test in archival Spitzer images at 3.6 and 4.5 microns (DeepDrill, Lacy+2021). Only {sp_four} proved testable. Our rules said to stop below five; we waived that, and had also revised the noise estimate, before measuring any source.

{sp_clearnames} clearly have the colours expected of T dwarfs. **{sp_m} is marginal:** it passes with the revised noise estimate ({sp_new} sigma at 3.6 microns) but falls below our limit of 5 with the first one ({sp_old}). For the {sp_four}, [3.6]-[4.5] is {sp_c1} to {sp_c2} mag (Vega), and they are {sp_d1} to {sp_d2} mag (AB) fainter at 3.6 microns than in J. {sp_b} is blended with another source about 2 arcsec away; its light was fitted separately.

Around the places measured, {sp_gp} of {sp_gn} galaxies of similar J brightness pass the same test ({sp_gr} per cent), but {sp_hp} of these are among the {sp_hn} around {sp_h} ({sp_hr} per cent). At most 1 per cent of simulated ordinary red stars pass. VIDEO 581947 (02:21:21.42 -04:53:18.7), which has T colours but moved too little for our list, passes too, so a pass is support, not proof. The other {sp_rest} sources were not measured, and there are still no spectra.

Published forced photometry of the same images (Nyland+2023) already lists {sp_k} of the {sp_four} at both wavelengths, with colours that pass as well; we looked at their values only afterwards.

## Expected number
| VIDEO tile | Years to Roman | Expected (corrected) | Found |
|---|---|---|---|
| West | 10.8 | {xw} | {tw} |
| Centre | 14.2 | {xc} | {tc} |
| East | 16.6 | {xe} | {te} |
| All | | {exp8} | {n} |

Tiles are split half-way between their centres. Three candidates near an edge do not follow this split: {oth}, counted as centre, was measured on the west image, and {two1} and {two2}, counted as east, on both the centre and the east image.

**More were found than expected, and the excess is in the east tile.** The chance of {n} or more is {p26} per cent; the east tile alone has {te} where {xe} are expected (chance {peast} per cent, before allowing for three tiles). If both losses were fully repaired, {fixt} ({fxlo} to {fxhi}) would be expected; with the extra pass {nall} are found (chance {pall} per cent); the excess stays in the east tile, {te2} against {xe2} (chance {pe2} per cent). This can be luck, a forecast that is too low, or objects of another kind in the list; we cannot tell which.

The first forecast was {exp0}. It was corrected four times after the {n} were known, for the tile dates, for missing motions and stars ({exp6}), for the different years of Y and J, which lose fast movers ({exp7}), and for the sources never tested on colour ({exp8}); leak_notes.md has the steps (A4, A6 to A8). Other published densities and disc heights give {e6lo} to {e6hi}. The number found does not confirm the sample. Cuts and list were not touched.

## Caveats
- **No spectra.** Colour and motion make other classes unlikely; they do not prove a T dwarf.
- **Not in the star estimate:** faults that only images show, and rare types without a template spectrum.
- **Changes on the way.** A2 lowered the 5-sigma limit in arcsec by a better error curve, although the plan allowed only raising it; the minimum shift was doubled to 0.30 arcsec in return, before the final measurement. The star-leak code was first tried on about half of the F213 catalogues, with counts only; the cuts did not change.
- **Missing data.** MAST refused one of the 2,014 catalogues fetched for F213 and F106.
- **Filters.** {n87} of the {n} are not detected in F087; there the cut rests on the detection limit. {n213} have no usable F213, so that cut was not applied to them.

## Prior work
- **{v23}** is in Varadaraj+2023 (arXiv 2304.02494, section 4.1), who preferred a brown dwarf to a galaxy at redshift 7 from its colours. Before that it was a distant-galaxy candidate in GOLDRUSH (Harikane+2022, Zenodo 5512721). The motion and the Roman colours are new here. The second likely brown dwarf named there (02:18:11.39 -05:29:56.6) also passes our colour cuts but moved by less than 0.1 arcsec, so it is not in the list.
- **{gold}** is a distant-galaxy candidate in the same GOLDRUSH release. Its motion speaks against that.
- For the other {nother} we found no claim, but several are entries in survey catalogues. Automatic galaxy fits there put at least {nz} of them ({zc}) at redshifts of {zlo} to {zhi} (photoz.csv; other fits of some of them give low values). Their motions speak against that. **SIMBAD was not checked:** it failed on every try. Only part of VizieR was searched, and the full list of objects that Varadaraj+2023 rejected as dwarfs is not published.
- A restricted list of T and Y candidates from public space-telescope data was posted on 26 December 2026 (Zenodo 25670802). Its field is not stated; it may overlap.
- An earlier colour search for late T dwarfs covered two parts of this field and kept none (Lodieu+2009, arXiv 0902.3326). In 0.77 sq deg of the UKIDSS DXS (depth K of about 20.4) it had three candidates and rejected them because they are seen in optical images (sections 2 and 5.2). In the UKIDSS UDS, where its authors put the depth for point sources at J of about 20.0, it had none, nor in a later release deeper in J (section 5.3). roman-wfi-t-dwarf-candidates on Skydex (@pmcao) covers other Roman fields.

## What would settle it
Near-infrared spectra, first of the brightest ones. A second Roman epoch would settle the motion of the weak ones.

## Reproduce
verify.py reapplies the colour cuts and the main motion rules to candidates.csv. The full plan, with every change, is in the four prereg files and leak_notes.md.

Code and history: https://github.com/lbillings-pixel/skydex/tree/{pub_tip}/analysis/roman-1400-t-dwarfs-proper-motion
