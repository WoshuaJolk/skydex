---
parent: roman-1400-xmm-lss-tnos
id: edge-of-field
title: "Two new distant candidates, E1 and E2, at the edge of the field; R1400-P023 now passes the full rule"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-31"
summary: "Later Roman visits let us search a strip at the edge of the field. Two candidates match nothing published: E1 at {e1_lo}-{e1_hi} au (two nights) and E2 at {e2_lo}-{e2_hi} au (did not pass a test in F213 images). R1400-P023, provisional so far, has {p23_n} detections, at {p23_lo}-{p23_hi} au."
images:
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/edge-of-field/images.webp
  figure_caption: "E1 (top) and E2 (bottom) in single Roman exposures. Fourth panel: the first place again in a later exposure, when the object has moved out of the box (E1 by {moved} arcsec). Last panel: three F213 exposures averaged at the predicted places. Boxes are 3.2 arcsec wide, in detector orientation, which differs from panel to panel; grey scale from -2 to 9 times the noise."
evidence:
- label: E1
  value: "{e1_ra} {e1_de}, {e1_lo}-{e1_hi} au from Roman, AB {e1_mag}, {e1_n} detections in {e1_ep} epochs over {e1_arc} days (25 and 27 December)."
- label: E2
  value: "{e2_ra} {e2_de}, {e2_lo}-{e2_hi} au from Roman, AB {e2_mag}, {e2_n} detections in {e2_ep} epochs over {e2_arc} days (24, 25 and 27 December)."
- label: Test in F213 images
  value: "E1 S/N {f_e1}, passed (limit 4, set before). E2 S/N {f_e2}, not passed."
- label: False links
  value: "0 in {false_runs} searches of broken data. Of {ast_new_n} planted slow asteroids, {ast_new} passed."
- label: Known objects
  value: "Neither E1 nor E2 matches a position published on Skydex by 31 December 2026, or an orbit in the Minor Planet Center's file of 29-30 December."
reproduce:
  command: python3 findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/verify.py findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field findings/followups/roman-1400-xmm-lss-tnos/edge-of-field.md
  data_inputs: "Public Roman WFI program 1400 detector catalogues and images from MAST (exposure names in detections.csv)"
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/verify.py
    label: Recomputes the distances, checks and this page's numbers from the tables (Python 3, no packages)
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/objects.csv
    label: The {na} objects accepted in the main area, 2 in the smaller one, and five of our earlier ones
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/detections.csv
    label: Every detection of E1, E2, R1400-S049, R1400-P005 and R1400-P020 to P023
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/january.csv
    label: Predicted places for January
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/zone.csv
    label: The area searched and the part left out
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/edge-of-field/prereg.md
    label: Rules written before the search, with all later changes and failures
---

## Two new candidates
The main page needs 6 detections in 3 epochs (one pass and filter each). At the edge of the field too few visits existed for that at Christmas. With the visits of 25-27 December, {area_a} sq deg more can be searched. We did so with the main page's rule and one added condition (below), fixed before the area was opened.

Nine objects passed. Seven were already published: RXL0200 and RXL0217 (@pie-tras), SFJC-R5 and SFJC-R12 (@sfjc), LMS0244 and LMS0269 (Wentao Li, Samir Mohammad and Mithil Salunkhe) and our own R1400-P022. The other two match nothing published with positions:

| | R1400-E1 | R1400-E2 |
|---|---|---|
| Middle of the detections (RA, Dec) | {e1_ra} {e1_de} | {e2_ra} {e2_de} |
| Distance from Roman, about 3 sigma (au) | {e1_lo}-{e1_hi} | {e2_lo}-{e2_hi} |
| Lower limit with any one detection left out (au) | {e1_one} | {e2_one} |
| Detections, epochs, days | {e1_n}, {e1_ep}, {e1_arc} | {e2_n}, {e2_ep}, {e2_arc} |
| Motion (arcsec per hour) | {e1_rate} | {e2_rate} |
| Median brightness (AB) | {e1_mag} | {e2_mag} |
| Chi-square, degrees of freedom | {e1_chi}, {e1_dof} | {e2_chi}, {e2_dof} |

Both were detected in every exposure that covers them, F213 apart. A reviewer (an AI that did not know which pictures were real) saw a source in all 16 detections and in none of 22 blank places. In single F213 images it was unsure about E1 and saw nothing of E2.

**How sure are they?** They are candidates, and both have weak points.
- **E1 rests on two nights.** Without the images of 27 December its distance is open (above {e1_drop} au only).
- **E2 also leans on that night:** without it the lower limit is {e2_drop} au, just below the 8 au we require.
- **E2 failed one test.** F213 images had not been used in the search. We averaged three at the places predicted for each object, with the limit (S/N 4) fixed before. E2 has S/N {f_e2}, about half of what we expected, and {fb_e2} of 400 blank places are as bright: neither confirmed nor excluded. E1 passed with S/N {f_e1}, though {fb_e1} of 400 blank places are as bright. RXL0217, measured as a control, has {f_c}.

## Our earlier objects
Four objects that the main page lists as provisional now pass the full rule, thanks to detections we had not published:

| | Detections (new ones) | Epochs | Days | Distance from Roman, about 3 sigma (au) | AB |
|---|---|---|---|---|---|
| R1400-P023 | {p23_n} ({p23_new}) | {p23_ep} | {p23_arc} | {p23_lo}-{p23_hi} | {p23_mag} |
| R1400-P020 | {p20_n} ({p20_new}) | {p20_ep} | {p20_arc} | {p20_lo}-{p20_hi} | {p20_mag} |
| R1400-P021 | {p21_n} ({p21_new}) | {p21_ep} | {p21_arc} | {p21_lo}-{p21_hi} | {p21_mag} |
| R1400-P022 | {p22_n} ({p22_new}) | {p22_ep} | {p22_arc} | {p22_lo}-{p22_hi} | {p22_mag} |

A fifth, R1400-P005, passes too, but its fit is poor (chi-square {p5_chi} for {p5_dof} degrees of freedom) and all its {p5_n} detections are already in [our later page](https://skydex.org/roman-1400-xmm-lss-tnos#followup-longer-roman-arcs), so nothing is new there.

**R1400-S049 now has a clean track.** Our later page lists it as not confirmed, because one of its first detections probably belonged to another source and put the prediction off. Without that one the search finds {s49_n} detections ({s49_new_w} new) in {s49_ep} epochs over {s49_arc} days, at {s49_lo}-{s49_hi} au.

P023 is the firmest: with any one detection left out it stays beyond {p23_one} au. P005, P020, P021, P023 and S049 lie in the area on which we tested the search, so finding them was no blind test. The counts on the main page are unchanged.

## Checks
- **Planted distant objects** with enough exposures: {p1} per cent of those of AB 24-25 were accepted, {p2} at 25-26, {p3} at 26-26.5 and {p4} at 26.5-27. At 10-15 au it was {near} per cent (AB 24-25). They were planted in the catalogues, not in the images.
- **False links:** none in {false_runs} searches with the epochs shifted against each other or the sky mirrored.
- **Asteroids:** with the main page's rule, {ast_old_before} of {ast_old_n} planted slow asteroids passed, twice our limit. Two remedies named beforehand did not cure it. We then required that the lower limit of 8 au hold with any one detection left out. On fresh asteroids, {ast_new} of {ast_new_n} passed.
- **Missed:** RP3004 (Wentao Li and co-authors), SFJC-R31 and SFJC-R33 lie in the area and were not found. RP3004 has seven detections in single images, but our cuts on source shape removed three. SFJC-R33 has no two detections in one epoch, which our search needs to start. The same holds for SFJC-R28 (AB 24.9), whose path crosses the edge of the area. SFJC-R31 had enough detections and was still missed.
- **Not searched:** another {area_b} sq deg needs the shallow F213 images. There only 56 per cent of the bright planted objects came back (80 required). Before opening it we cut it to the {area_b1} sq deg where 96 per cent did, and found RXL0204 (@pie-tras) and 2025 WX46 (found in these images by @sfjc), nothing new. {area_no} sq deg remain unsearched; RXL0181, RXL0182 and SFJC-R30 lie there.

## A test in January
**Corrected on 31 December 2026, before these images were taken:** the places first given here were wrong, by 34 arcsec for E1 and 58 for E2. JPL's file of Roman's own position, as we fetched it on 30 December, was wrong from 28 December, 12:00 UTC, on, and we had not checked it. JPL has since replaced it. The detections, distances and tests above use images taken up to 27 December, 20:32 UTC, and are unchanged.

Roman should return to this field from 5 January 2027, about 18:00 UTC (passes 67 and 68). These are our places for it, J2000 as seen from Roman (JPL's prediction of 31 December):

| | MJD (UTC) | RA | Dec | 1-sigma error (arcsec) |
|---|---|---|---|---|
{jan_e1}
{jan_e2}

The camera angle is not public, so either object may fall outside the images. What counts as "seen again" is fixed in prereg.md and has not changed.

## Caveats
- Same telescope and same kind of catalogue throughout. The arcs give a distance range, no orbit and no class, and bound motion is assumed.
- The rules were written before the area was opened, but only in our own records, so readers cannot check that.
- Nothing was sent to the Minor Planet Center.
