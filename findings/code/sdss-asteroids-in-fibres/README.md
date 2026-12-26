# Asteroid light in SDSS spectra: what each file is, and details left out of the page

| file | content |
|---|---|
| `passes.csv` | all 641 predicted passes that could be measured, detected ones first |
| `controls.csv` | the three controls, same rule: 402 passes of the same asteroids on a shifted sky, 6,009 exposures with no asteroid, 2,032 standard stars in the predicted exposure |
| `other_spectra.csv` | the 138 targets with asteroid light and no warning that have another confident spectrum |
| `light_left.csv` | the 55 targets with over 30% asteroid light and no warning: redshift fit and emission lines without the asteroid exposure, and whether they support the published redshift |
| `share_control.csv` | the "share of asteroid light" measured where there was no asteroid |
| `fit_test.csv` | a redshift fit without the asteroid exposure, tried on 108 galaxies with a confident published redshift. Not a test of `refit.py`: it comes from an earlier script with the same method and a mean spectrum of 70 galaxies |
| `spectra.csv` | the six targets of the table: published, without the asteroid exposure (with weights), and the extra light |
| `galaxy_template.csv` | our mean spectrum of 45 luminous galaxies, used by `refit.py` |
| `asteroid_light.csv` | extra light of (41768) 2000 VB37 and sunlight times a smooth curve, as drawn |
| `check_counts.py` | recounts the numbers on the page from the tables (plain Python) |
| `refit.py` | redshifts of the six targets without the asteroid exposure (numpy, no downloads) |
| `measure.py` | the second, separately written measurement for one spectrum, from the SDSS files (needs downloads). It gives `signal_independent` (601 in its example), not the column `signal` (620) |
| `make_figure.py` | the figure |
| `orbit_check.csv` | closest approach of all 641 passes by a second orbit code |
| `orbit_check.py` | that code (needs two public files, named in its first lines) |
| `third_measurement.csv` | a third measurement of all passes and of the shifted sky, with the standard stars used |
| `third_measurement.py` | that measurement for one spectrum (needs SDSS files) |
| `data_releases.csv` | what SDSS's own data releases DR12 to DR19 say about eight of these spectra |

The tables cannot give these numbers: the sunlight stack, the position check, and the separate orbit search. They are described below.

## Which passes were predicted
Orbits: the 1,385,868 asteroids seen at two or more oppositions in the Minor Planet Center's orbit file, moved to the dates of the exposures with our own integrator (Sun, planets and Moon from JPL's DE440, four large asteroids). Plates: SDSS-I/II, BOSS and eBOSS plates within about 30 degrees of the ecliptic. A pass has predicted V below 21.5 and comes within 1.3 arcsec of the centre of a 2-arcsec BOSS fibre, or 1.8 arcsec of a 3-arcsec SDSS-I/II fibre, during an exposure. "Core" passes: V below 20.5 and within 1.0 or 1.5 arcsec.

Position check: 34 positions of nine asteroids measured in SDSS's own images from the same mountain (Minor Planet Center, station 645, 1998 to 2009) differ from ours by 0.10 arcsec (median; 90% within 0.38). Against IMCCE's SkyBoT the median difference is 0.12 to 0.34 arcsec on eight plates; on a ninth (4216) it is 178 seconds of motion, probably because the saved table was made for another time. `orbit_check.py`, a separate program with its own integration, gives the same closest approach within 0.1 arcsec for 586 of the 641 passes and within 0.3 arcsec for 615. Most of the others are in SDSS-I/II, 17 to 26 years before the epoch of the orbits, where the rounding of the printed orbits matters. Two of the 641 fall outside our distance limits with it, by 0.02 and 0.06 arcsec. Against the same 34 SDSS positions it gives 0.13 arcsec (median). It repeats the predicted passes but does not search for others. For 3647-56219-0802, 8757-58428-0293, 4468-55894-0165 and 4211-55446-0437, a separate search with a different integrator, through all 1.6 million catalogued orbits, found the listed asteroid within 1.3 arcsec in the listed exposure, and no other brighter than V 20. SkyBoT, asked on 2026-12-26 for the middle of the exposure, puts the listed asteroid 0.1 to 3.0 arcsec from the fibre for all six targets of the table; each moves 2 to 13 arcsec during the exposure.

`closest_mjd_utc`, `ra_deg` and `dec_deg` in `passes.csv` let anyone check a pass with an ephemeris service (observer: Apache Point).

## How the light was measured
The BOSS pipeline multiplies the exposures of a fibre so that they agree. In 3647-56219-0802 this cut the asteroid's blue light more than tenfold. We went back to detected electrons and calibrated them with two standard stars of the same plate, exposure and spectrograph. `signal` combines 4,300 to 5,500 and 6,400 to 7,500 angstroms: this exposure minus the mean of the others, over the error, summed over both and divided by the square root of 2. The error includes the usual change from exposure to exposure. Detected: signal above 4, both above 1, and the brightest exposure of the file.

`round`: in the first round (BOSS and eBOSS plates observed in one night, 148 detections) the rule was changed twice after 60 files had been measured: how to treat exposures just before and after a pass, and undoing the pipeline's scaling. Before the change 1 of 131 shifted passes and 32 of 1,570 exposures without an asteroid counted as detected. In the second round (213 detections) the rule was fixed beforehand.

`signal_independent`: a second measurement with separately written code. It misses 15 of the 361; all but one have a signal between 4 and 5.

`third_measurement.csv`: a third code, simpler than both. It finds 352 of the 361 (343 are found by all three). Its own count is 384 of 640 passes, with 9 of 401 on the shifted sky, so it lets in slightly more chance hits. A test without any error estimate: the predicted exposure is the brightest of its file in blue and in red in 444 of 640 passes, but in only 31 of 401 on the shifted sky.

The pipeline's scaling also works the other way: it raised the exposures without the asteroid. In 3647-56219-0802 their red light is 1.1 in the file, but 0.49 when calibrated with standard stars, and 0.33 to 0.42 in four other SDSS spectra of the same target (6,400 to 7,500 angstroms, in 1e-17 erg/s/cm2/A). So leaving out the asteroid exposure repairs the redshift, not the brightness. The curves in the figure and in `spectra.csv` keep the pipeline's scaling.

## Sunlight
The extra light of many passes was stacked and compared with a solar spectrum (3,900 to 5,450 angstroms, smooth shape removed). "Depth" is the depth of the absorption lines, 1 for the Sun; "scatter" is how much it varies at wrong shifts.

| stack | passes | depth at rest | scatter | same exposures without an asteroid |
|---|---|---|---|---|
| BOSS and eBOSS, signal below 64 | 246 | 1.00 | 0.10 | -0.06 |
| BOSS and eBOSS, all | 272 | 1.18 | 0.10 | 0.01 |
| BOSS and eBOSS, signal below 8 | 61 | 0.79 | 0.20 | -0.24 |
| SDSS-I/II, signal below 64 | 66 | 0.87 | 0.09 | -0.01 |

The best shift is 0 in every row. The depth depends on the selection by more than the scatter, and we have not explained why, so we only say "about the Sun's depth". Our first code gave 1.42 (scatter 0.11, control 0.21) for 250 BOSS and eBOSS passes and 1.85 (scatter 0.26) for 55 from SDSS-I/II. It used the fluxes as the pipeline had rescaled them; the table uses fluxes calibrated with standard stars. A third stack, made for the last check, gives 1.08 +- 0.08 (BOSS and eBOSS, signal below 64, 251 passes), 1.17 +- 0.02 (all 280) and 1.27 +- 0.14 (SDSS-I/II, signal below 64, 77 passes), strongest within two steps of 69 km/s of rest; other exposures of the same files give -0.12 +- 0.10, -0.03 +- 0.03 and 0.31 +- 0.25. For most single objects this test is too weak.

Solar spectrum: `sun_reference_stis_002.fits` from CALSPEC (Space Telescope Science Institute; Bohlin, Dickinson and Calzetti 2001, AJ 122, 2118). The column `sunlight` in `asteroid_light.csv` is that spectrum times a smooth curve.

## Share of asteroid light in the published spectrum
Three estimates, for blue and red. (a) one minus the mean of the other exposures over the published spectrum; (b) the same, allowing for the pipeline's scaling of the asteroid exposure. 45 targets without a warning are above 30% by method a, and 55 by method b, which includes those 45. Method a puts 1 of 382 targets without an asteroid above 30%; method b has no such control. (c, `share_blue_third` and `share_red_third` in `third_measurement.csv`) the weight of the asteroid exposure in the published spectrum times its light, times the asteroid's part of that light: 63 targets, 53 of them among the 55, and 3 of 401 spectra on the shifted sky. With (c), 33 of the 63 have another confident spectrum and 29 agree; the four that do not are the same. So the number is about 55, and 45 to 63 depending on the method. The page uses the 55. `asteroid_share_over_30` in `other_spectra.csv` means that (a) or (b) is above 30%.

"Agrees" means within 1,500 km/s of at least one other spectrum without a warning (SDSS DR17 and DR20, DESI DR1). The one disagreement with weak asteroid light, 4545-55567-0250 (0.883 in SDSS, 0.633 in DESI), was not followed up.

## Targets with over 30% asteroid light
Of the 55 without a warning, 28 have another confident spectrum: 24 agree and 4 do not. For the other 27 we looked at the light left without the asteroid exposure, with a rule set before this check was run, though after a first look at some of these spectra (`light_left.csv`; galaxy fit with a gain above 100 and 1.8 times the runner-up, or emission lines with a score above 7 and 1.5 above any other redshift):

- 12 support the published redshift: 9440-58072-0271, 9548-57785-0573, 1934-53357-0413, 8746-58396-0453, 1193-52652-0036, 7912-57310-0515, 1753-53383-0227, 4423-55889-0371, 4767-55946-0103, 4345-55569-0471, 9380-58081-0847 and 5370-56003-0673.
- 2 contradict it: 4211-55446-0437 and 5122-55841-0834.
- 13 stay undecided: too little light is left, or the published class is a star or a distant quasar, which this rule cannot test. The two suspects below are among them.

Among the 28 with another spectrum the same rule supports 11 published redshifts and contradicts 2, and the other spectra agree with it each time.

## The six targets of the table
Redshift without the asteroid exposure, from three fits by separate codes (two with our own galaxy template, one with the templates of the BOSS pipeline, idlspec2d, Bolton et al. 2012, AJ 144, 144):

| spectrum | three fits | other spectra |
|---|---|---|
| 3647-56219-0802 | 0.7399 to 0.7410 | six without a warning, 0.7408 to 0.7415 |
| 8757-58428-0293 | 0.6615 to 0.6620 | 8756-57687-0989, 0.6615 |
| 4468-55894-0165 | 0.5525 to 0.5530 | DESI DR1, 0.5532 |
| 4211-55446-0437 | 0.4950 to 0.4955 | none found |
| 5122-55841-0834 | see below | none found |

`refit.py`, on spectra binned to 138 km/s, gives 0.7415, 0.6615, 0.5530 and 0.4950, and 0.2104 for 5122-55841-0834 from its emission lines. A fourth fit, written for the last check with the BOSS pipeline's galaxy spectra and a cubic, gives 0.7396, 0.6619, 0.5529, 0.4949 and 0.2102. On its own the light left in 3647-56219-0802 is weak evidence; the six other spectra settle it. For 7607-56902-0448 the galaxy fit gives nothing. At the redshift of its DESI spectrum (quasar, 1.624) three quasar lines stand out together at about 10 sigma; at 271 other redshifts they reach at most 3.9.

DR16Q (Lyke et al. 2020), in its wider list of objects, gives 0.741 by visual inspection for all spectra of 3647-56219-0802. It lists 7607-56902-0448 with the pipeline's redshift of 0, while its QuasarNET column says 1.635. It repeats the pipeline's 0.937 for 5122-55841-0834. The other three are not in it.

4211-55446-0437: SDSS's images show an extended source of g 22.3 and r 20.5, and SDSS's own redshift estimate from the colours is 0.489 +- 0.027 (DR17 table Photoz). Other published estimates from colours are 0.494 +- 0.066 (Legacy Surveys DR8, VizieR VII/292), 0.46 to 0.53 (Legacy Surveys DR10, four methods, VII/300) and 0.475 (SCUSS, J/ApJ/862/12). A quasar at 6.365 would be invisible in g. All this supports 0.495, but none of it is a spectrum.

5122-55841-0834 (published galaxy 0.937, asteroid (4942) Munroe, V 16.3): the asteroid gives up to 92% of the blue and 85% of the red light. The three exposures without it show nothing at [O II] for 0.937. Their two strongest features, near 4,512 and 7,944 angstroms (14 and 10 sigma, present in each exposure), have the wavelength ratio of [O II] 3728 to H alpha, 1.761; we found no other pair of common galaxy or quasar lines that fits as well. That gives z 0.210. [N II] 6585 is at 3 sigma in this stack, but a second measurement of the single exposures does not see it. H beta falls on a night-sky line. [O III] 4960 and 5008 are at 3 to 4 sigma, but they fall near the noisy join of the two arms and 5008 is not the stronger one, as it should be. A fit with the BOSS pipeline's galaxy templates, which include emission lines, gives 0.2103 on its own. Our own galaxy template has no such lines and finds nothing. Seven random lines score as high in 6 of 2,000 trials. The image shows a point-like source of r 21.6, with no redshift from colours. [O II] is also there in the asteroid exposure itself, because an asteroid adds no narrow lines. SDSS had 0.2103 for this spectrum in DR12 and DR13, without a warning; DR14 and DR15 gave 1.001, and DR16 to DR19 give 0.937 (`data_releases.csv`). NED still lists the DR13 value.

## Labels change with the data release
`data_releases.csv` has the automatic class and redshift of the six targets and the two suspects from SDSS's SkyServer, DR12 to DR19. Page and tables use DR17; DR18 and DR19 repeat it, and so does DR20 for the six targets of the page (SkyServer, 2026-12-26; not in the table). 3647-56219-0802 was a quasar at 5.502, 1.162, 5.650 and 5.707 in turn, with a warning only in DR12 and DR13. 4211-55446-0437 was a star in DR12 and DR13 and a quasar at 6.830 in DR14. In DR17, SDSS marks the asteroid spectrum as the main one of its target for 3647-56219-0802 and 8757-58428-0293, although it has other spectra of both. NED's redshift 1.541 for the first target is from another weak SDSS spectrum in DR13 (3647-56596-0807), which carried a warning; DR17 gives that one 0.743.

## Suspect, not settled
9219-57923-0392 (published quasar 4.770, asteroid (5851) Inagawa) and 3776-55209-0718 (published quasar 5.977, asteroid (3187) Dalian) have over 30% asteroid light, but too little light remains for a redshift. SDSS's images show both in the g band (22.9 +- 0.25 and 21.59 +- 0.06), where quasars at these redshifts would be nearly invisible, so both published values are probably wrong; we do not know the right ones. For 9219-57923-0392 one of our fits prefers 0.949, another 0.613; the oxygen line that 0.949 needs lies among night-sky lines and is not clearly there, so we accept neither. 10000-57716-0397 (5.013, really 0.610) already carries a warning.

## What did not work
- Asteroid types. The strength of the band near 0.9 micron in 23 newly found asteroids did not follow their Gaia DR3 spectra (correlation -0.30; we had required 0.6). Slopes failed too. The spectra are not usable for this one by one.
- SDSS-V (DR20). Too many false hits on the shifted sky (10 of 150), so none are counted.
