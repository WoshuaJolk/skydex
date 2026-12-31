---
parent: roman-1400-xmm-lss-tnos
id: longer-roman-arcs
title: "Later Roman images show {seen} of the {acc} distant candidates again, with distances typically good to {hw1s} au"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "{date}"
summary: "{seen} of {acc} candidates reappear in later Roman images where their first detections predict. Not confirmed by our rule: {nc_ids}; {nt} not testable. Typical arc {arc1} days (was {arc0}), typical 95 per cent distance range ±{hw1s} au (was ±{hw0s}). No orbits here."
plot:
  mode: scatter
  x_label: "Distance from the Sun (au)"
  y_label: "Half width of the 95 per cent distance range (au)"
  y_log: true
  series:
  - label: "First detections only"
    color: "#94a3b8"
    style: points
    points: {plot0}
  - label: "With the later images"
    color: "#1d4ed8"
    style: points
    points: {plot1}
evidence:
- label: Verdicts by the rule fixed beforehand
  value: "{acc} candidates: {seen} seen again, {nc} not confirmed, {nt} not testable. {prov} provisional objects: {pseen} seen again, {pnc} not confirmed ({pnc_ids}), {pnt} not testable."
- label: Images the main page had not used
  value: "{new_once} of {new_n} candidates found at least once in passes 63, 75 and 76 alone; chance would give {new_chance}."
- label: False matches
  value: "0 of {shifted} shifted paths pass the same rule."
- label: Distances
  value: "Typical 95 per cent range ±{hw0} au from the first detections, ±{hw1} au now. The {kn_dist} known objects with a known distance come out within {kn_pct} per cent."
- label: Known objects
  value: "None of the {all} matches a body in JPL or SkyBoT on 28 December. Minor Planet Center files were not read again."
reproduce:
  command: python3 findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/verify.py findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs findings/followups/roman-1400-xmm-lss-tnos/longer-roman-arcs.md
  data_inputs: "Public Roman WFI program 1400 detector catalogues from MAST (exposure names in positions.csv and exposures.csv)"
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/verify.py
    label: Recomputes verdicts, orbit fits and this page's numbers from the tables (Python 3, no packages)
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/objects.csv
    label: All {all} objects with verdict and arc; distances now from the Sun (dist_au) and from Roman, on the main page from Roman (page_dist columns)
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/positions.csv
    label: Every position used, first and later, with time, error, brightness and exposure
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/exposures.csv
    label: Every later exposure that covers an object, with the chance to detect it there
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/longer-roman-arcs/prereg.md
    label: Plan written before the search, with all later notes
---

## Result
We looked for the {acc} candidates and {prov} provisional objects of the main page in the catalogues of later exposures of the same Roman program, up to 27 December 2026. The rules were fixed first and the {all} objects opened once (prereg.md). S035 here is R1400-S035 there.

| Verdict | Candidates | Brighter than AB 25 | AB 25-26 | AB 26 and fainter | Provisional |
|---|---|---|---|---|---|
| **Seen again** | {seen} | {seen_b} | {seen_m} | {seen_f} | {pseen} |
| **Not confirmed** | {nc} | {nc_b} | {nc_m} | {nc_f} | {pnc} |
| **Not testable** | {nt} | {nt_b} | {nt_m} | {nt_f} | {pnt} |

- *Seen again*: matches in at least 2 groups of exposures (one pass and filter within a fixed 3-hour bin), with less than 1 chance in 10,000 that all are false.
- *Not confirmed*: at least 3 detections expected, and less than 1 chance in 100 to see so few. These are {nc_ids}, and the provisional {pnc_ids}.
- *Not testable*: all others (objects.csv). The provisional objects stay provisional.

**Images the main page had not used.** The main page had already tested late F106 images of pass 72 and part of pass 73. In passes 63, 75 and 76 alone, {new_once} of the {new_n} candidates covered at least twice are found at least once, and {new_twice} at least twice; chance would give {new_chance}. We had already seen {early_acc} of the {acc} in these passes, in unpublished work; without those it is {newx_once} of {newx_n}. {nu_n} of the {seen} have no match in these passes, so their arcs stay at {nu_lo}-{nu_hi} days.

**Controls.** None of {shifted} paths shifted by 60 arcsec is "seen again". All {kn_n} known objects are, and the {kn_dist} with a known distance come out within {kn_pct} per cent ({kn_jpl} from JPL, {kn_pub} from Skydex pages).

## Distances
The typical arc grows from {arc0} to {arc1} days, and the typical 95 per cent range shrinks from ±{hw0} au (the same fit to the first detections alone) to ±{hw1} au. A range given here is the formal one or, if larger, the spread when any one pass is left out. No distance moved by more than 3 sigma of that fit. Distances here are from the Sun; the main page's are from Roman, {fr_lo}-{fr_hi} au less. Allowing for that, all {seen} lie inside the main page's 3-sigma ranges. {far_n} candidates lie beyond 60 au:

| Object | AB | Main page, 3 sigma, from Roman (au) | Now, from the Sun (au) | 95 per cent (au) | Perihelion above (any one pass left out) (au) |
|---|---|---|---|---|---|
{far_rows}

The perihelion limits (97.5 per cent) hold only if the object is bound. We give no semimajor axes and no classes: {arc1} days cannot carry them.

## Found after the opening
All of this was worked out after the results were known. It changes no verdict above.

- **Some failures are expected.** Up to one or two of the {tested} candidates tested would be "not confirmed" by chance ({ch_exp} expected, at most {ch_max}). The test is also harsher than its limit: {low_n} candidates that were seen again have fewer matches than it allows. "Not confirmed" does not mean "not there".
- **S035 and S060 are probably there.** Each has two matches, and nearly all their misses lie beside a much brighter source, where the catalogues lose faint ones.
- **S049 is probably there.** A source of its brightness runs beside the predicted path, {s49_73} arcsec away in {s49_73n} of {s49_73all} exposures of pass 73 and {s49_63} in all {s49_63n} of pass 63. Its first detection in pass 72 is probably another source. Without it the distance is {s49_dist} ± {s49_sig} au (95 per cent; main page {s49_lo}-{s49_hi} from Roman), but only {s49_left} first detections are left and the main page requires 6. *Added 31 December:* a [separate search](https://skydex.org/roman-1400-xmm-lss-tnos#followup-edge-of-field) has since linked 11 detections of S049 (one of them new) without that source, at 41.4-42.6 au from Roman. By this page's rule it stays not confirmed.
- **S120 and S125 are open.** S120 has two matches where more were expected. S125 has none; allowing for its brighter neighbours, about {s125_e} were expected and the chance of none is about {s125_c} per cent. The main page's image test had found both.
- **S104 and P007 are doubtful.** Neither shows a match, but both were tested less well than the rule assumes: in {s104_x} of the {s104_n} exposures deep enough to show it, S104 lies 5 arcsec from a very bright star, and the place of P007 was less certain than the area searched. Allowing for this, the chance of none is {s104_c} per cent for S104 and about {p7_c1} for P007.
- **Poor fits.** {poor_n} of the {seen_all} objects seen again fit badly ({poor_ids}). In each, one position (two for S156) lies {po_min}-{po_max} arcsec, about half a pixel, off the path. Leaving it out moves no distance by more than {po_shift} au, so these are not wrong objects. All {pa_n} positions are shifted more along the motion than across it, as are {b35_along} of all {b35} positions beyond 3.5 sigma. So a catalogue position may not always refer to the middle of its exposure, the time we assume.

## Caveats
- **Candidates, not orbits.** Same telescope, same kind of catalogue, and the first detections are part of every fit: the arcs are longer, not independent. The ranges rest on formal errors and on bound motion.
- **Images not looked at.** All {od_mall} later matches come from catalogues.
- **Known objects.** JPL and SkyBoT were asked again on 28 December. Minor Planet Center files were not read again since the main page's check of 26 December.
- MAST refused {refused} of the {planned} catalogues planned; they count as not covering.

## Earlier work
@WoshuaJolk was the first to publish later Roman detections of S059, on 28 December ([98au-object](https://skydex.org/98au-object)), at 98.5 au (likely 97-101). We opened that table only after our own matches were committed. Our {s59_n} later positions, from the same catalogue entries, agree to {s59_max} arcsec, and we find {s59_d} au ({s59_lo}-{s59_hi}).

{prior}

**Orbits since then** (added 30 December). Earlier images from DECam, a ground-based camera, have given orbits to seven of the 164: S067, S068, S084, S117 and S140 ([by James Guillochon, @guillochon](https://skydex.org/four-distant-worlds-roman-1400-orbits), S084 after @VictorLiwentao), and S126 and S146 ([by us](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-orbits-d026-d044-and-check)). In all seven the distance lies inside the 95 per cent range we give here. All use these Roman detections too.

We sent nothing to the Minor Planet Center; @WoshuaJolk reported S059 to it on 28 December.

{code_line}
