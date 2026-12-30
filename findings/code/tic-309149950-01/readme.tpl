# TIC 309149950.01 | Independent recovery and follow-up predictions

{disclosure}

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

## Reproduce offline

Use Python 3.12 with NumPy, SciPy, pandas, Pillow, PyYAML and Matplotlib. From the extracted directory run

```
python -B verify_309149950.py
python -B analysis.py
python -B figures.py
```

Verify before regenerating images. Local font and encoder differences can change image hashes. The verifier reruns the photometric fits, velocity and secondary tests, checks the rendered text and forecasts, and audits archived model probabilities. It does not re-download pixels, repeat the blind search, re-localize images or run TRICERATOPS.

## Files

- summary.md contains the Skydex entry. Its image links use the Skydex tree. The corresponding images are beside this file in the archive.
- notes.md gives methods, caveats, references and sector measurements. forecast.csv lists {total} midpoints in 2027 from the all-event solution.
- s*.csv contains quality-zero light curves from TESS-SPOC PDCSAP (S4–S37, crowding-corrected) and custom TESSCut apertures (S61–S95, uncorrected for crowding). q*.csv contains unseen QLP SAP. Times are BJD TDB minus 2457000 and flux is in native units before local normalization.
- rv.csv contains Gaia DR4 epoch times in days and velocities and errors in km/s. evidence.json preserves the adopted star, Gaia cone, localization summaries and model runs. results.json records both fits.
- measure.py and analysis.py reproduce measurements. claims.py and the templates render text. hashes.json lists SHA-256 digests.

[Prior ExoFOP report](https://exofop.ipac.caltech.edu/tess/target.php?id=309149950) · [MAST](https://mast.stsci.edu/) · [Gaia Archive](https://gea.esac.esa.int/archive/)
