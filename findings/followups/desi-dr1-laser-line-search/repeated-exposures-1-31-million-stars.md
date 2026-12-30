---
parent: desi-dr1-laser-line-search
id: repeated-exposures-1-31-million-stars
title: "The same data, repeated exposures: no steady laser line in 1.31 million DESI DR1 stars seen at least twice"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-29'
summary: "A search of DESI DR1 found no steady red or near-infrared laser line in 1,311,379 stars seen at least twice. It caught 94 to 96% of fake lines at strengths of 32 to 1,000 where the spectrum is usable, and 848 of 1,000 at random wavelengths. The parent reaches fainter lines."
repo: https://doi.org/10.5281/zenodo.25744630
evidence:
- label: Data checked
  value: DESI DR1 spectra of 4,099,824 stars; the archive lists two or more exposures for 1,311,379 of them
- label: Real spikes with two or more exposures
  value: 2,328 checked, 14 pass, none looks like a laser (8 lines of galaxies behind the star, 1 hydrogen line of a red dwarf, 5 with a bad camera fit)
- label: Fake lines caught
  value: 94 to 96% at strengths of 32 to 1,000, away from the star's own lines, masked pixels, camera seams and the ends of the spectrum; 848 of 1,000 at random wavelengths with nothing left out
- label: Not covered
  value: blue light (no fake lines there in the final test) and lines as faint as the parent's
- label: Stars seen once
  value: 29 spikes stay undecided; they are not laser candidates
reproduce:
  command: python3 findings/followups/desi-dr1-laser-line-search/code/repeated-exposures-1-31-million-stars/reproduce.py
  files:
  - path: findings/followups/desi-dr1-laser-line-search/code/repeated-exposures-1-31-million-stars/reproduce.py
    label: Recounts the numbers of this page from the two tables
  - path: findings/followups/desi-dr1-laser-line-search/code/repeated-exposures-1-31-million-stars/spikes-checked.csv
    label: The 5,078 real spikes that were checked, with what became of each
  - path: findings/followups/desi-dr1-laser-line-search/code/repeated-exposures-1-31-million-stars/fake-lines.csv
    label: The 2,000 fake lines of the test
  data_inputs: "DESI DR1 combined star spectra through SPARCL and single-exposure spectra (public, CC BY 4.0); star list from the SpecDis catalogue, version 2.1"
plot:
  mode: scatter
  x_label: 'Strength of the fake line (signal-to-noise ratio, middle of the range)'
  y_label: 'Fake lines caught, in % (line: the 80% bar set beforehand)'
  x_log: true
  y_ref: 80
  series:
  - label: Stars seen twice
    color: '#e8a33d'
    style: points
    points: [[51, 94.4], [126, 95.3], [447, 95.0]]
  - label: Stars seen 3 or more times
    color: '#2a78d6'
    style: points
    points: [[51, 93.8], [126, 94.1], [447, 96.0]]
---

## Findings

- **What this adds.** Ricardo Pinho's entry (13 December 2026) searched 249 single exposures and came before mine. My search uses the same data release, so it is not independent data. It starts from the combined spectra of 4,099,824 stars and then checks the 5,078 spikes left after automatic filters in the single exposures I found. A cosmic ray is in one exposure, a steady laser is in all of them.
- **Result.** For 2,328 spikes I found two or more exposures. Of these, 2,103 are absent in an exposure that should show them. Fourteen pass the checks: 8 are lines of galaxies behind the star, 1 is the hydrogen glow of an active red dwarf, and 5 fit the camera's image of a point of light far worse than night-sky lines do (7832.8, 7843.2, 8039.2, 8388.8 and 8947.2 Å). I take those five as faults on the camera.
- **Test with fake lines.** I added 2,000 fake lines to the single exposures of 500 stars kept aside, with the rules frozen before. The checks caught 94 to 96% at strengths of 32 to 1,000, about 5,760 to 9,824 Å, away from the star's own lines, masked pixels, camera seams and the ends of the spectrum. Of the 1,000 put at random wavelengths, with nothing left out, 848 were caught.
- **Against the parent's 81 lines.** None of them is among my 5,078 spikes or in one of their stars. This says nothing for or against them: my threshold is a strength of 27 for stars with two or more exposures and 39 for the others, and the parent's four repeating lines were found at 7 to 9. The parent's 249 exposures hold 137 of my spikes. One of these is in its wider list of peaks and not in its final list: 3905.6 Å in DESI target 39628330311354150, a galaxy line.

## What this does not show

- Nothing is claimed for blue light. It was searched, but the final test had no fake lines there.
- A strength of 32 is a line of about 8 × 10⁻¹⁶ erg/s/cm² (middle value). Of the 2,328 spikes, 1,623 have strengths of 27 to 32, below the range tested with fake lines.
- A laser is missed if its power changes by much more than 5%, or if its wavelength moves by more than 1 pixel (0.8 Å) between exposures.
- The camera-fit rule was written after I had seen the five. It alone also rejects 89 spikes that had no usable second look or were clear in one exposure and faint in another. It is not part of the shares caught.
- The fake lines were added after DESI's own cosmic-ray cleaning, so the test does not show whether that cleaning would remove a very bright real line.
- Of the 2,750 spikes with one exposure, 29 stay undecided. A second spectrum of each star would settle them.
- The spike stars were not looked up in SIMBAD, which did not answer when I tried.

## Others

Besides the parent, I know of three earlier searches of DESI DR1 for laser lines: trimcrae/Seti (GitHub, June 2026), C. C. Norton's seti-tools (GitHub, October 2026) and Open-Space, request 130 (GitHub, November 2026). None claims a laser. Javier Aparicio's entry (14 December 2026) deals with the parent's 81 lines only. The note names what each covered, and searches in other data that reach far fainter lines in far fewer stars.

The full note, version 1, not peer reviewed: doi:10.5281/zenodo.25744630.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Licence CC BY 4.0. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI).
