# DECam search for R1400-S067 and S009

`verify.py` runs offline and recomputes the S067 scores and orbit from the tables here.

Tables
- `images.csv`: the images that show the place of S067, with archive file, position and signal-to-noise there. Positions are from the orbit fitted to Roman, 2024 and 2015-2018 images, before the 2013-2014 images were opened. `archive_hdu_idx` does not count the primary header, so add 1 when downloading.
- `shifted_2015_2018.csv`: best score of the same test on 1,000 shifted skies.
- `shifted_2013_2014.csv`: score at 1,756 positions 8 to 60 arcsec from the prediction. Neighbours are not fully independent.
- `controls.csv`: searches on shifted sky and planted objects, for both objects.
- `orbit.csv`: barycentric state vector of S067 (ICRS, au, au/day) and elements from all images, with formal errors.
- `rule.md`: decision rule, with the changes made later.

Scripts, in order: `orbB.py` (allowed orbits), `runB.py` (search, controls), `plantB.py` (planted objects), `refB.py` (orbit, then frozen), `oldB.py` and `old2.py` (older images on the path), `ls10.py` (known sources to mask), `test2015.py`, `finB.py`, `test2013.py`, `buildB.py` (tables, figure).

These are the working scripts. They also need the shared scripts and inputs listed in the README of the follow-up `decam-s140-s068-s117`, with planet tables from 2012 on and `NS=1010` in `orb.py`. The masked images and star lists are not included.

Planted magnitudes are tied to Gaia G and are approximate.
