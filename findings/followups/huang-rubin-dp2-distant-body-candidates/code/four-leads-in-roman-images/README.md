# Four Rubin candidates in Roman's images
- `orbits.csv`: one row per object. C018 and C059 are the two known objects used as controls. Place for MJD 61398.25 (UTC) as seen from Roman; `radius95`/`radius99_9`: circle that holds 95 or 99.9 per cent of 400 orbits that fit the detections; `huang_minus_ours`: distance between the author's prediction for 24 December 2026 and ours, both seen from the Earth's centre; `v_mag`: the author's prediction (controls: from the listed H); `brightest_u`, `brightest_other`: brightest detection in the u band and in the other bands.
- `coverage.csv`: radius searched, and Roman exposures and epochs (pass and filter) that cover the best orbit and the least covered of the 400 orbits.
- `found.csv`: every source that keeps step with a predicted path; `shifted` rows come from the same search at places nearby and show what turns up without a candidate: 2015 TP362 again, R1400-S122 and R1400-D004 of roman-1400-xmm-lss-tnos (magnitude 26), and two chance alignments, each in 4 epochs only.
- `exposures.csv`: exposures that cover the best place. `recovery.csv`: from planted.csv of roman-1400-xmm-lss-tnos (nearer than 100 au, covered twice in 4 or more epochs). `tp362.csv`: distance of 2015 TP362 from each detection of R-m2_10-13.
- `verify.py` recomputes the page's numbers from these tables. It does not repeat the fits or the search.

To repeat it (Python 3.12; numpy, scipy, astropy, pyarrow, matplotlib), put into one folder:
- from huggingface.co/datasets/huangzs/decam-tno-candidates, revision 8a4843a7ce89: rubin_detections.csv, rubin_ephemerides.csv, and bodies/C018/positions.csv and bodies/C059/positions.csv saved as C018.csv and C059.csv. We link to these and do not copy them. For the controls only the DECam rows are used.
- catalog.csv of huang-rubin-dp2-distant-body-candidates as huang_dp2_catalog.csv, and of huang-decam-distant-body-candidates as huang_decam_catalog.csv.
- mpc_check/roman_xyz.csv of roman-1400-xmm-lss-tnos.
- tp362_horizons.csv: columns utc, ra_deg, dec_deg; JPL Horizons, 2015 TP362 seen from X05 at the five times in tp362.csv.

Then `python3 orbits.py <folder> <work>` and `python3 search.py <folder> <work> <lists>`, where `<lists>` holds the level 2 source lists (`*_cat.parquet`) of Roman program 1400, 23-25 December 2026, from the public archive.
