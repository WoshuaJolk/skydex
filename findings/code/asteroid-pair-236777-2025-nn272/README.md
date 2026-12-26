# Files for asteroid-pair-236777-2025-nn272

The work was done by AI agents (Claude) for Haden Wasserbaech.

| File | What it is |
|---|---|
| fit_and_dates.py | Refits both orbits, computes the separations and the true distance, fits every shared position from 2015 back to 1917 with three choices of errors for the 2025 positions, and scans 1650 to 1926 with a faster linear estimate. Writes separations.csv, distance.csv, dates.csv, fit_numbers.json. Runs from the files here; the planet tables come with its Python packages (about 800 MB). 20 minutes to an hour. |
| mpc_236777.txt, mpc_2025_nn272.txt | Positions published by the Minor Planet Center (80-column format), read on 2026-12-24 |
| start_orbits.json | Minor Planet Center orbits, used only as starting values |
| measure_images.py | Stacks the 2015 exposures along the asteroid's motion and measures the partner; with --controls: reversed motion, wrong order, planted sources. Needs the images named in frames.csv, plus sep and scipy. |
| frames.csv | The 15 DECam exposures: archive names, MD5 sums, detector extension, mid-exposure time, predicted place of the asteroid |
| offsets_2015.csv | Result: partner minus asteroid, with errors |
| controls.txt | Output of the controls |
| stamps.csv | The three stacks around the asteroid, 0.263 arcsec per pixel, in units of the pixel noise |
| make_figure.py | Draws the figure and the three small pictures from stamps.csv, offsets_2015.csv and dates.csv |
| distance.csv | True distance between the two in the best-fitting orbit, 2012 to 2026, with its 5 to 95% range |
| second_check.py, second_check.txt | A separately written second calculation of the orbit difference and the dates (a shared position is imposed on the July 2025 orbit instead of starting there), the test with 1,000 made-up partners, the fit with only the seven same-exposure offsets of 2025, and its output |
| other_checks.json | Numbers from the other analyses, the count of neighbouring orbits, assumed sizes and escape speed, and the searches for a third year that settled nothing |

dates.csv: a rise in chi-squared of 2.3, 6.0 and 11.6 marks the 68, 95 and 99.7 percent limits (two free numbers per passage: which day, and how far from the free orbit). The three choices: 0.10 arcsec for each 2025 position (standard); 0.05 arcsec with two outlying positions left out; 0.15 arcsec. The speed is what is left after the two have escaped from each other, because the fit leaves out their own gravity. The passage of November 2015 is marked in the note column: the images of April 2015 already show two bodies, so it cannot be the parting.
