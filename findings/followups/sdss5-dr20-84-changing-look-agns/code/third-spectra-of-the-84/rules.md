# Rules for re-measuring the 84 (written 2027-01-02, before any of their spectra was measured here)

Target: skydex.org/sdss5-dr20-84-changing-look-agns (Brian Jordan). Code: the published method of
skydex.org/desi-repeats-51-fast-changing-black-holes (Kristof), written for DESI repeats, unchanged cuts.
Disclosure: Kristof has published a related list.

Test 1, same spectra, different code. Fetch the two spectra of all 84. Scale on [O III] 5007, fit the difference and both epochs.
 - Direction: does the broad line move the way the catalog says?
 - Pass: all cuts of the 51-galaxy list (change > 6 sigma, > 3x a 10% scale error, factor > 1.5 with and without [O III] scaling,
   other line not opposite, 2-sigma lower limit of the factor > 1.5). "Without scaling" is a harsher demand here than within DESI,
   because fibre size (3 arcsec to 2 arcsec) and calibration differ, so results are also given with scaling only.
 - Line-free check: flux summed above a straight continuum, no line fit; same direction at > 3 sigma.
Test 2, spectra the author did not use. Every other public SDSS DR17 and DESI DR1 spectrum of the 84 (within 1.5 arcsec).
 Scaled to [O III], is its broad flux nearer the early or the late state? A DESI spectrum within 1.5 years of the later one should be nearer
 the late state. This checks the later spectrum with another instrument.
Control: AGN with a broad line and the same kind of spectrum pair that are NOT in the list, drawn by lot, through the same code.
 The list should pass far more often than the control.
Not decided in advance: nothing will be dropped silently; failures are listed by name with the reason.
