# Amendment A8: one extra pass over the sources the search missed

Written after the 26 were known, after red-team review 1 and an audit by the owner's supervising session, and before any colour of a never-searched source was opened. Asked for by the owner.
The 26, their cuts and their list stay as they are. Whatever this pass finds goes into a separate table, "found after two corrections", and is never counted in the 26.

## Why sources were missed
1. phot.py looked for the Roman source within 0.3 arcsec of VIDEO's detection place plus the J shift. VIDEO's frame is offset from Roman's by an amount that changes over the field, and the
   detection place is not the J place. Part of the point sources therefore got no photometry and were never tested on colour.
2. The motion test asks for equal shifts in Y, H and J. The bands are not from the same years (A7), so real fast movers fail.

## Scope, fixed now
Only (a) point sources that got no F129 photometry in the first run and (b) sources that had it and fail only because H or Y shift differs from the J shift. Nothing else is looked at again.
A source that was searched and failed only because rule e was applied at the wrong Roman place is outside this scope: the number is reported, the sources are not opened.

## Rules, fixed now
- Colour cuts K1 to K5 and J limit: RULES2.json, unchanged. Zero points and the F087 limit: photometry.json, unchanged and not measured again.
- Photometry: phot.py, with the look-up place moved by the local frame offset (median of the 25 nearest still stars: J 19 to 22.5 ESO, J shift under 0.15 arcsec). Used for (a) only.
- Motion test: A2, unchanged (0.30 arcsec, 5 sigma in J, 3 sigma in every one of H and Y that has a position, F146 within 0.06 arcsec, no blend), except:
  - H and Y shifts are divided by the ratios in epochs.json before they are compared with J. These were measured on ordinary moving stars that do not pass the colour cuts and are fixed:
    Y/J 1.173, 0.853, 0.798 and H/J 1.089, 0.995, 0.985 (west, centre, east). In the two tile overlaps (RA 34.86 to 35.07 and 35.93 to 36.14) either tile's ratio may fit.
    A never-searched source may also pass by the uncorrected rule.
  - rule e (nothing else at the old and new place) is applied at the right Roman place.
- Before the pass, on counts only: the share of movers not searched, by tile and brightness; the false-motion number of compact galaxies with the corrected rule, in the evaluation cells;
  the forecast with the loss, and the number this pass should find.
  If more than 0.3 per cent of the compact galaxies pass the corrected rule, the pass is not run.
- The pass is run once (rescue.py open).

## Already known, so not a blind result
Two sources of kind (b), VIDEO rows 1169020 and 457041, are known from the red-team review to pass the colour cuts and the corrected rule. They will come out again.

## After the pass
Each extra object gets the blind image check of prereg_images.md (fresh judge, moving and still controls, same rules and same drop rule) and the prior-claim check of the 26.
Wording: "N more sources found after two corrections made when the 26 were known; candidates, no spectra". If none beyond the two known ones: say so.

## Names
The names and places on the first draft were VIDEO's detection place plus the J shift, up to 0.3 arcsec from the Roman place. They are replaced by the median Roman F129 position. Motions do not change.
