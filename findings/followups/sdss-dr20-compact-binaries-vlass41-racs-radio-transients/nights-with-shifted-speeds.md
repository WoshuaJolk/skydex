---
parent: sdss-dr20-compact-binaries-vlass41-racs-radio-transients
id: nights-with-shifted-speeds
title: "27 nights of SDSS-V DR20 whose star speeds are shifted together, named by field and date"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-29'
summary: "On 27 nights (one field on one date) the BOSS speeds of SDSS-V DR20 are shifted together, by about 25 to 517 km/s. Stars and night-sky lines both show it. Two of these nights had already spoiled stars in the parent's table. The list is not complete."
repo: https://doi.org/10.5281/zenodo.25855675
evidence:
- label: Data checked
  value: SDSS-V DR20 BOSS velocities (spAll v6_2_1, column xcsao_rv), 343,515 spectra of 234,874 stars against Gaia DR3 and 1,607,791 star spectra against the same stars' other nights; night-sky lines in up to 8 spectra a night
- label: Nights found
  value: 27, in 25 fields; 23 measured by both star checks, 4 by one
- label: Night-sky lines
  value: shifted in the same direction as the stars on all 27, by the same size within the margin on 20
- label: Already tied to a fault on SkyDex
  value: 2 of the 27, 110255/60575 (parent entry) and 110202/60673 (Haden Wasserbaech's follow-up)
reproduce:
  command: python3 findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/nights-with-shifted-speeds/reproduce.py
  files:
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/nights-with-shifted-speeds/reproduce.py
    label: Recounts this page's numbers on the nights from the table, or looks up one field and MJD
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/nights-with-shifted-speeds/shifted-nights.csv
    label: The 27 nights with both star shifts, the sky-line shift and remarks
  data_inputs: "SDSS-V DR20 spAll table and BOSS spectra; Gaia DR3 radial velocities"
plot:
  mode: scatter
  x_label: Shift of the star speeds (km/s)
  y_label: Shift of the night-sky lines (km/s)
  series:
  - label: Sky lines agree in size
    color: '#2a78d6'
    style: points
    points: [[-517.2, -518.5], [-444.0, -400.9], [443.6, 464.2], [-404.2, -374.5], [-389.1, -365.5], [344.7, 348.6], [-339.5, -333.4], [327.2, 332.5], [326.3, 326.9], [-315.2, -296.6], [-300.2, -307.2], [-293.1, -309.5], [-154.2, -180.8], [-141.9, -174.6], [-126.1, -112.8], [-84.2, -78.5], [-71.5, -86.9], [52.1, 57.7], [44.0, 47.8], [30.3, 45.2]]
  - label: Sky lines move more than the stars
    color: '#e8a33d'
    style: points
    points: [[-193.7, -274.1], [71.2, 214.5], [56.1, 112.1], [-55.1, -84.9], [37.4, 88.8], [32.7, 57.9], [31.7, 75.7]]
---

## Findings

- **Why under this entry.** The parent rejects J050212.1-563707 because of a wavelength jump on MJD 60575. The only SDSS entry of that star on that date is in field 110255. Haden Wasserbaech's follow-up here of 26 December 2026 showed that the 530 km/s of J051805.3-695836 is a wavelength fault in field 110202 on MJD 60673. Both nights are in the list below, which names 25 more.
- **What a night means.** One field on one date, not the whole night of the telescope. On the dates of the 27, the same telescope took 376 other fields that I could look up, and 365 of them look normal; those limits were chosen after looking.
- **The list.** 27 nights in 25 fields, from 4 February 2023 to 29 December 2024, 24 at Las Campanas and 3 at Apache Point. The star speeds are shifted by about 25 to 517 km/s.
- **Two checks with stars.** A night is listed when the median of at least 5 stars is off by more than 30 km/s, and by more than 5 times its error, against Gaia DR3 or against the same stars' other nights. The two checks agree within 15 km/s on 22 of the 23 nights that both could measure. Nights already found off, or with widely spread speeds, were left out of the other nights, so the second check leans on the first.
- **One check without stars.** The night-sky lines should not move. They are shifted in the same direction as the stars on all 27 nights. On 20 the size agrees within 25 km/s or 25 per cent, whichever is larger. On the other 7 the sky lines move more than the stars, and I cannot explain why.
- **How to use it.** The safe way is to leave out the spectra of these fields on these dates. Subtracting the shift against Gaia still leaves 17 per cent of the speeds off by more than 15 km/s. Never subtract on 110280/60599 or 103804/59979, where one number does not describe the night, and never subtract the sky-line shift.
- **What the nights do to a search for pairs.** Of 2,183 stars whose SDSS-V speeds differ between two dates by more than 100 km/s and by more than five times their combined error (with 14.2 km/s of scatter added to each stated error), 595 no longer do so without the 27 nights, and another 398 are left with too few dates to judge. Counted are good-quality speeds only (signal-to-noise ratio above 10, stated error below 30 km/s, zwarning 0), and white dwarfs and cataclysmic variables are left out as far as SDSS names them, so the shares below say nothing about the white dwarfs that fill most of the parent's table. The cut is mine, and the share changes with the cut and with which fields were seen: of the stars that can still be judged, 33 per cent drop out with this cut (95 per cent range 15 to 47 when whole fields are drawn again) and 10 per cent with a cut of 50 km/s and no condition on the error. A star that drops out is not shown to be single. The table of these stars is in the record, not here.

## What this does not show

- **That such nights exist was known.** The SDSS DR20 pages on velocities and on spectra say so without naming them. The public program boss-stellar-pipelines (J. Villaseñor, 27 November 2026) looks for them, and white-dwarfs-2026 (A. Zarco, since 19 October 2026) drops exposures with shifted sky lines. An audit of hot subdwarfs (S. Stahl, 13 December 2026, doi:10.5281/zenodo.25164409) left out one spectrum on each of two of these nights, 110255/60575 and 24763/60120. I found no public list of the nights.
- **The list is not complete.** Of 15,490 nights, 493 had too few stars, and shifts below about 10 to 30 km/s are not reliably caught. A night that is missing here is not shown to be sound.
- Only the red half of the spectrum is tested. The blue-half fault in field 104691 on MJD 60491, which J. Wolk reported on SkyDex on 15 December 2026, looks normal in my checks.
- Four nights rest on one star check: 109558/60654 and 109937/60263 on Gaia, 110202/60673 and 106003/60433 on repeat visits. Night 105442/60569 is borderline: 25 km/s against Gaia, 32 km/s on repeat visits.
- Two controls failed. On normal nights the Gaia medians scattered 2.35 times more than their errors, which matters for small shifts and not above 30 km/s. On the faulty nights galaxies and quasars differ from the stars by 25 km/s in the middle (median of 4 nights), where I allowed 10, so only stars decide the list.
- My rule for the sky lines could be read in two ways. I chose the reading after seeing the result; read strictly, the 7 nights would have stopped that check.
- **The parent's other rows.** I have now compared them with this list, by date only. Of its 80 other rows (not verified or known pairs, and not rejected), 2 have a date on a listed night. J051805.3-695836 is left with one date and can't be judged; Haden Wasserbaech showed its wavelength fault first, on 26 December 2026. J050640.4-551050 was seen on 110280/60599 and still passes the parent's cut without that night, because the two spectra that differ most are from other dates. None of the 19 verified or known pairs has a date on a listed night. The parent rejected J050212.1-563707 without this list. The parent measured its own speeds, so for J050640.4-551050 I can't tell whether the shift of that night is in them.
- A star seen on one of these nights can still be a real binary: only its speed from that night is in doubt.

The full note, with 23 weaker candidates, the table of the 2,183 stars and all limits, is at doi:10.5281/zenodo.25855675 (version 2, 1 January 2027, not peer reviewed).

## Corrections

- 2027-01-01: Added what the nights do to a search for pairs. The line that said I had not compared the parent's other rows with this list is replaced by the result. The control on galaxies and quasars now says that its value comes from 4 nights. The link now leads to version 2 of the record. The 27 nights and their table are unchanged.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Licence CC BY 4.0.
