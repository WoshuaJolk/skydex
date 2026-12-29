# DECam search for R1400-S140, S068 and S117

`verify.py` runs offline and recomputes the page's scores, orbits and position checks from the tables here.

Tables
- `images.csv`: every DECam image used, with the archive file and detector, the position predicted by the frozen orbit, and the signal-to-noise there. `set` is `fit` (used to find the orbit) or `test` (not used). `archive_hdu_idx` does not count the primary header, so add 1 when downloading. `night` is the local calendar date of the archive.
- `shifted_scores.csv`: the same test at 1,756 positions 8 to 60 arcsec from the prediction. Neighbouring positions are not fully independent.
- `controls.csv`: results of the whole search repeated on shifted sky, and of planted objects.
- `orbits.csv`: barycentric state vectors (ICRS, au, au/day), the Sun's state, and orbital elements with formal errors.
- `later_roman.csv`: later Roman positions from the follow-up `longer-roman-arcs`, minus these orbits (x is east, y is north).
- `rule.md`: decision rule written before the search, with the dated changes made later.

Scripts, in order: `cover.py` (which detectors), `meas.py` and `fetch.py` (download, Gaia tie, matched filter), `pk.py`, `run2.py` (original statistic), `run3.py` with `mins.py` (night-capped statistic, controls, planted objects), `refine.py` (orbit, then frozen), `holdlist.py`, `fetch_unused.py`, `holdtest.py` (test on unused images), `final.py`, `late.py` and `joint_late.py` (later Roman positions), `near.py` and `itf.py` (Minor Planet Center files), `stack.py` (figure). `orb.py` and `search.py` are shared libraries.

These are the working scripts. They expect the finding's `objects.csv` and `detections.csv` in `../f/`, the later positions in `../lra/`, JPL Horizons barycentric vectors for the Sun, giant planets, Earth and Roman as `.npy` files, and a Gaia DR3 star list in `gaia.npy`.

`r` magnitudes of planted objects are tied to Gaia G and are approximate.
