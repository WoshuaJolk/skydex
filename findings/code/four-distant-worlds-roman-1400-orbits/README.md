# Orbits of nine objects found in Roman program 1400

`verify.py` runs offline and recomputes the page's orbits and scores.

- `orbits.csv`: orbital elements. `a_au` to `epoch_jd_tdb` are heliocentric, ecliptic J2000, for the viewer. The `_bary` columns and the state vector (ICRS, au, au/day, same epoch) are barycentric. Errors are formal.
- `older_images.csv`: DECam images before 2024 that show the place of S140, S068, S117 or D031, with archive file, best-path position and signal-to-noise there. `archive_hdu_idx` does not count the primary header, so add 1 when downloading.
- `shifted_scores.csv`: best score of the same test on 1,000 shifted skies per object.
- `planted.csv`: planted objects recovered by the same test.
- `rule.md`: the test rule, written before the older images were listed.

The later DECam images, and all images of S067, are listed in the follow-ups `decam-s140-s068-s117` and `decam-s067-s009` of `roman-1400-xmm-lss-tnos`, with their own tests.

Scripts, in order: `refC.py` (refit and freeze), `oldC.py` (older images on the path), `testC.py` (test, shifted skies, planted objects), `finC.py` (final orbits, left-out years), `elem.py`, `buildD.py` (tables and pictures). They are working scripts and use the shared code and inputs described in those follow-ups.

## Added 2026-12-29: D031, D042, D021, D030 and S084

- `new_images.csv`: DECam images from June 2024 on, with the position and signal-to-noise there. `use` says whether an image was searched or set aside for the test. Set-aside positions come from the orbit frozen before the test.
- `new_shifted_scores.csv`: the set-aside test on 2,000 shifted places per object.
- `new_search.csv`: search scores, 40 searches of shifted sky, and planted objects recovered.
- `new_rule.md`: the rules, written before the images were downloaded.

Scripts, in order: `new_search.py` (search), `new_test.py` (refit, freeze, test), `new_split.py` (alternate nights left out), `new_final.py` (older images joined, years left out), `new_build.py` (tables and pictures). They import the working scripts above. S084 was first recovered by Wentao Li (follow-up `s084-909-day-arc`); its search covered only orbits near the published one.
