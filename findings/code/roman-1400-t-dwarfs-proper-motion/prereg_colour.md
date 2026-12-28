# Pre-registration, part 2: colour cuts, star leak, planted dwarfs

Written after the motion test was evaluated and before any Roman colour of a real source in this field was formed. Thresholds: `RULES2.json`.

## What was used to choose the cuts
Published spectra only: Sanghi+2024 synthetic Roman magnitudes (Zenodo 11199779; M6 to T9) and synthetic colours of 310 SpeX spectra from the SPLAT library,
71 of them metal-poor (synth.py). No F087 in Sanghi+2024: from the SpeX spectra.
- T4 and later: F129-F146 near -0.2, F129-F213 -0.2 to -1.1, F106-F129 0.45 to 0.7, F087-F129 above 2.5 (AB).
- M and L dwarfs: F129-F146 near 0 or positive. T0 to T3 overlap them: this search is for T4 AND LATER; earlier types are lost, not claimed.
- Metal-poor M and early L dwarfs are as blue as T dwarfs in F129-F146 and F129-F213; they differ in F106-F129 (0.1 to 0.25) and F087-F129 (under 1.5).

## Cuts (all must hold)
Point source in F129; PSF magnitudes, each filter shifted so that ordinary bright stars (F106-F129 under 0.45) lie on the template locus.
K1 F129-F146 < -0.10 and, plus 2 sigma, < 0.02. K2 F106-F129 > 0.38 and, minus 2 sigma, > 0.10. K3 F087-F129 > 2.0, by detection or by the 3 sigma limit.
K4 F129-F213 < 0.05 when F213 is detected at 3 sigma, otherwise its 3 sigma limit must not contradict it (no cut). K5 VIDEO J-H (Vega) minus 2 sigma < 0.35.
Then the frozen motion test (prereg_motion.md, A2), VIDEO J < 24.2 (ESO aperture).

## Star leak: number of ordinary stars expected to pass colour cuts AND motion test, by VIDEO J bin
a. Late K and M dwarfs, thick-disc and halo stars together, from the field itself: "ordinary" = point sources with F106-F129 < 0.45. Colours are taken from bright ones
   (F129 20 to 21.5) that pass the motion test, dimmed to each magnitude with residuals measured from repeated exposures (real errors, tails included). Their number per
   bin is the real number of ordinary stars that pass the motion test there. Only counts are printed; no source is listed.
b. L dwarfs (and M8 to M9 redder than 0.45): Kirkpatrick+2021 densities, Sanghi+2024 colours, same residuals, thin disc 290 pc; thick disc 12% locally, 900 pc; halo 0.5%
   locally with SpeX metal-poor L templates and halo velocities (Juric+2008 fractions; velocities as quoted by Faherty+2009).
Not covered: rare types without a template; compact galaxies (reported separately from the motion test's false rate).

## Planted T dwarfs
T0 to T9 with Sanghi+2024 colours (F087 from SpeX), published densities and brightness, placed at random real positions, same residuals, VIDEO detection by band
measured from the catalogue, blending and the frozen motion test applied. Reported: surviving fraction by type and J bin. Catalogue-level, not images.

## Limit for the star leak, fixed now
Total expected leak at most 2.0 objects AND at most 10% of the surviving T4+ dwarfs; its 95% upper bound at most 20%; no J bin above 25%.
If missed: cuts may only be TIGHTENED, by amendment, and the owner is told. No candidate is opened either way: stop and show expected real and false side by side.

## Claim wording, fixed now
Survivors: "N point sources in Roman program 1400 have the colours of T4 and later dwarfs and moved since the VIDEO images; none found in the lists checked. Candidates: no spectra."
claim_type candidate. None: null result with the surviving fraction. "Confirmed" and "Y dwarf" are not used.
