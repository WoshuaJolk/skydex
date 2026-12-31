# Pre-registration: young stars in the North America Nebula that brightened or faded by 1 magnitude or more in K, 2006 to 2026

Written before any comparison outside one calibration detector. Thresholds are in `RULES.json`; the code reads them from there.

## Question
Which sources in the Roman program 1089 mosaic of 18 December 2026 (F213) differ by at least 1.0 mag in K from UKIDSS GPS
(K epoch 1 in 2005-2007, epoch 2 in 2010-2012), which of them are likely young stars, and is any of them in a long eruption not yet reported?

## What was seen before writing this
One detector (r0108909002001004018_0001_wfi17_f213, 3 arcmin cone at its centre, UKIDSS DR6 from the Cape Town VizieR copy): F213(AB, PSF) - K = 1.94,
scatter 0.02 at K 12 to 14, 0.04 at 15 to 16, 0.08 at 16.5; no change of offset with H-K between 0 and 0.6. Of 1,064 UKIDSS rows with K 11.5 to 16.5 there, 37 differ by more than 0.6 mag:
36 carry a UKIDSS quality flag (18 of them only the deblending bit, mostly beside bright stars) and the last lies in the halo of a bright star; none was followed up. That detector stays in the search.
Also known beforehand: the 18 variables of Lucas+2017 in the box, and the list of 58 known variables.

## Data
Roman: per-detector F213 catalogues, all 1,506 (2 to 3 exposures per place), MAST. UKIDSS: GPS DR11PLUS gpsSource, Edinburgh archive (main);
if it cannot deliver, II/316 (DR6, first K epoch only) from the Cape Town VizieR copy, said on the page. Known young stars: Guieu+2009, Rebull+2011 and later member lists found in VizieR.

## Measurement
- UKIDSS K: 2 arcsec aperture magnitude (AperMag3) of each epoch. Quality: tier A = error bits 0 or 64 only; tier B = bit 16 (deblended) also allowed;
  any other bit is not used. Overlapping detections of one star at the same epoch are kept together; if a tier A one shows no change, the source is dropped.
- Roman: psf_flux of each exposure, position offset to UKIDSS solved per detector, zero point per detector from its own stars (K 12.5 to 16).
  "single" = the brightest Roman source within 0.6 arcsec. "sum" = all Roman sources within 2 arcsec, weighted by the share of a 0.85 arcsec wide star that
  falls in the UKIDSS aperture. Value used: median over exposures; they must agree to 0.15 mag, otherwise tier B.
- Bright limit: Roman K 12.0 and UKIDSS K 11.5. Sources brighter than that are listed apart ("too bright to measure") and never counted.

## A change counts when
- brightened: single is brighter than UKIDSS by 1.0 mag or more (blending cannot cause this), or a Roman source of K 16.0 or brighter has no UKIDSS K source within 1.0 arcsec
  although UKIDSS covered the place ("appeared");
- faded: sum is fainter than UKIDSS by 1.0 mag or more (blending cannot cause this), including no Roman source at all;
- in every case the brighter value is K 16.5 or brighter, and the change is at least 5 times its error (scatter measured from ordinary stars of that magnitude, in quadrature with the catalogue error);
- it is not a fast mover: no opposite partner (one vanished, one appeared, within 0.5 mag) within 4 arcsec, and no Gaia proper motion above 100 mas/yr;
- it is not within the halo of a bright star: distance limits by magnitude are set from ordinary stars before the candidate list is opened.
Either epoch may show the change. A source already listed by Lucas+2017 is credited to them, whatever Roman adds.

## First gate (all three; if one fails after one documented repair, stop and tell the owner)
G1 Known variables: at least 12 of the 15 likely young stars of Lucas+2017 pass the quality cuts (tier A or B) in UKIDSS and have a valid Roman value; the same code applied to the two
   UKIDSS epochs finds at least 12 of them as changes of 1 mag. How many also differ from Roman by 1 mag is reported, not required: a variable may be back between its old values.
G2 False changes: "ordinary" = tier A, K 12.5 to 16.5, H-K below 0.6, J-H below 1.3, more than 60 arcsec from any listed young star. At most 1 in 5,000 of them may show a change
   (counted before any image is looked at). The rate is also given within 60 arcsec of listed young stars.
G3 Planted changes: at the positions of the listed young stars with K 12.5 to 16, the Roman flux of the counterpart is multiplied for a change of 1.5 mag up and down, everything around it left as it is.
   At least 70% must be found.
Only counts are printed until G1 to G3 are passed; then the list is opened once.

## After the list is opened
1. Known variables (prior/eruptive/known_to_exclude.csv plus UGPS J205008.1+442659.9; Hillenbrand+2022; Bhardwaj+2019; SIMBAD long-period variables and variable stars; the unTimely variable list) matched within 2 arcsec
   and labelled known. They stay in the table, not in the count of new ones.
2. Images: a UKIDSS K cut-out of each epoch and the Roman F213 image for each candidate, mixed with an equal number of unchanged stars of the same magnitudes and places. A fresh reviewer who sees no
   magnitudes or labels says: brighter, fainter, same, or cannot tell. A candidate is kept if the answer agrees with the catalogue. The review is valid if at least 90% of the unchanged stars are called "same" or "cannot tell".
3. Dating: AllWISE and NEOWISE single exposures (2010 to 2024) averaged per visit, ZTF where visible, SPHEREx 2025-2026 where bright and isolated enough. WISE is used only if one Roman/UKIDSS source dominates
   its 6 arcsec beam; otherwise "not dated".
4. Class, by rule: "likely young" = in a published list of young stars, or infrared excess (Spitzer class I, flat or II colours, or W1-W2 > 0.5 with K-W2 excess after dereddening) AND inside the cloud
   outline, AND no regular period of 80 to 1,000 days; "likely giant" = regular period of 80 to 1,000 days in WISE or ZTF, or in a list of giants; the rest "unclassified".

## Words
- "Long eruption candidate": likely young; Roman K brighter than every UKIDSS epoch by at least 1.5 mag; and WISE W1 or W2 brighter by at least 0.7 mag, for at least 2 years up to the last visit, than its earlier level.
- "Recent brightening, duration unknown": the same in K, with no rise in WISE up to 2024 or no usable WISE.
- "Long fade": likely young; Roman K fainter than every UKIDSS epoch by at least 1.5 mag with WISE fainter by at least 0.7 mag for at least 2 years.
- Everything else: "variable by 1 mag or more between N dates". Three or fewer K dates never give the type of variation. "FU Ori star", "EX Lup star" and "confirmed" are not used: there is no spectrum.

## Claim, by outcome
- New likely young ones found: "N likely young stars in the North America Nebula changed by at least 1 mag in K between 2006 or 2011 and December 2026; M of them are in none of the variability lists checked."
  claim_type candidate; the count of M is "not found in the lists checked", never "first".
- At least one long eruption candidate: that object leads, with its dates and its weak points.
- Only known or unclassified ones: said so, as a null result with G1 to G3 as the measure of what would have been found.
