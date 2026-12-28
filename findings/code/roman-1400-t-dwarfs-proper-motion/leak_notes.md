# Star leak and planted T dwarfs: result and deviations (no candidate opened)
Result: leak.json; limits of RULES2.json met. Sensitivity runs leak_s1 to leak_s6 (colour errors of 0.1 mag, scatter x 1.5) also meet them.
Deviations from the pre-registration text, none of which changes a cut or a limit:
- M8 to M9 densities and brightness from Bardalez Gagliuffi+2019, not named in the pre-registration. Halo fraction 0.51%, not 0.5%.
- Added: 95% bound with L and M8-M9 leak x 1.8; count of real movers with F106-F129 >= 0.45 and F129-F146 > 0.02, which the cuts exclude.
  Real 42, model 80; the excess is the thick-disc term (published densities already include such stars). It overstates the leak, not the T yield.
- A partial-data run (half of F213) preceded the final one, to find errors in the code. One F213 catalogue was refused by the archive and skipped.
Not looked up: mean lags 46 and 220 km/s, J error formula, VIDEO H completeness line.
Not covered: faults seen only in images, rare types without a template.

## Amendment A4 (after the selection): time gap by tile
The forecast used one mean gap of 15.4 years. The VIDEO J stacks date from 2009.9-2010.9 (east), 2011.8-2013.7 (centre) and 2015.7-2016.7 (west). With 16.5, 14.2 and 10.7
years the expected number is 16.7 T4+ and 0.02 stars (tiles.json), not 18.3 and 0.03. The motion test is in arcsec, so the cuts and the survivors do not change.
Found 26 (6 west, 6 centre, 14 east) against 3.7, 6.0 and 7.0. This correction was made after the 26 were known and lowers the forecast, away from the number found.

## Amendment A6 (after the 26 were known): forecast corrected
Asked for by the owner's supervising session after the count was known. Cuts and list unchanged (forecast.py, forecast.json).
1. J detection was looked up at each star's F129. T dwarfs are about 0.5 mag brighter in J (AB) than in F129, ordinary stars about 0.2. Now looked up at J: 16.6 (16.65; 16.7 in A4) becomes 17.8.
2. The Sun's motion and the disc's drift were left out. Now Soubiran+2003 velocities relative to the Sun, and the Sun's U and W from Schoenrich+2010: 20.7.
3. The thick disc was left out for T dwarfs. Now 12% locally, 900 pc, taken out of the published density, which counts all stars: 24.7.
Range 18.0 to 28.8 (disc height 200 or 400 pc, or the densities of Best+2021). All three steps raise the forecast towards the 26 found, so the agreement is not an independent test.
The star leak was not redone: it keeps the thick disc on top of the full density and a slightly larger drift (58 and 232 km/s relative to the Sun), both of which overstate it.
The lags of 46 and 220 km/s used there remain not looked up.

## Amendment A7 (after the first red-team review): VIDEO's bands are not from the same years
The motion pre-registration says Y, J and H cover the same years. That is wrong: Y runs to 2017 in all three tiles, J ends in 2010, 2013 and 2016 (east, centre, west; ESO archive).
Measured on moving sources that do not pass the colour cuts (epochs.py, epochs.json): Y shift over J shift 1.17, 0.85, 0.80 (west, centre, east), H over J 1.09, 1.00, 0.99.
The rule that Y and J shifts agree therefore loses fast movers. Cuts and list stay as they were; what changes is the forecast and what the page says.
1. Forecast: 24.7 (A6) becomes 19.1, range 14.1 to 22.8; survival 26 per cent. Chance of 26 or more: 8 per cent; of 14 or more in the east (6.7 expected): 0.9 per cent.
   A6 corrected only effects that raise the forecast; this one lowers it.
2. Two sources (VIDEO rows 1169020 and 457041) pass the colour cuts and fail only this rule; with the measured ratios they pass. They are named on the page, not added to the list.
   All 26 also pass with the ratio of the tile whose J image they are on.
3. Motions: in the overlap of two tiles the catalogue's J place mixes both dates. All 26 were refitted on each J image; the two that lie on two images now have the motion through
   both fits. For 23 of the other 24 the refit and the catalogue agree within 0.05 arcsec, for row 1243896 within 0.13 (2 sigma); their motions are unchanged.
4. Labels added: VIDEO row 1243896 looks wider than a star in J; rows 624226 and 1089603 have F087-F129 below the 2.5 expected of T4.
The star leak was not redone. Its model of L and thick-disc stars also assumed equal dates, which overstates the number that pass the motion test, so the leak is not understated.

## Amendment A8 (after red-team review 1 and an audit by the owner's supervising session): sources never tested, extra pass, names
Rules in prereg_rescue.md, written and committed before the pass. Results:
1. 11,472 of 110,307 point sources had no Roman photometry because it was looked up at a place up to 0.3 arcsec wrong; 204 of 3,068 moving sources were among them, most in the west tile
   (rescue_count.json). In the forecast this lowers 19.1 (A7) to 17.3, range 12.4 to 20.4; survival 23 per cent. Chance of 26 or more: 3 per cent; 14 or more in the east: 0.9 per cent.
2. Compact galaxies with the date-corrected rule: 38 of 42,046 pass in the evaluation cells (limit set beforehand: 0.3 per cent).
3. Extra pass, run once: 342 sources in scope, 3 pass the colour cuts (rescue.json); 6.3 were expected. Two of them were known before. With both losses repaired 23.6 are expected in all
   (17.5 to 28.1) and 29 are found.
4. Outside the scope and not opened: 6 searched sources that failed only because rule e was applied at the wrong place. 8 others passed rule e only at the wrong place; none of the 26 is among them.
5. Blind image check of the 3 with 12 controls of the first review, fresh judge: all 3 moved; moving controls 6 of 6, still controls 0 of 6 (judged3.json).
6. Names and coordinates now are Roman's own F129 positions (places.py); 25 of the 26 names changed in the last digits.
