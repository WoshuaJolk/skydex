An independent score of blind TESS eclipse-timing forecasts for 81 candidate triple stars
Dimitrios Kapsoulis, 28 December 2026. Not peer reviewed.
Tests the TESS Sector 110-111 forecasts of A. Roberts, doi:10.5281/zenodo.25456074 (version 3, 21 Dec 2026).

Files
  note.pdf                      the note (3 pages)
  scores_final.csv              one row per sector forecast (119): TIC, sector, measured light-time offset and error (s),
                                Roberts' prediction and error, z, constant-period residual, detect_sigma, err_tot_s (incl. 30 s term)
  fits.csv                      one row per system (77): past sectors, chi2 with A fixed and with A = 0, free-A check
  calibration_same_sector.csv   15 past sectors timed from Roberts' light curve and from a TESScut cutout
  summary.json                  the table in the note
  fetch.py                      downloads Roberts' past light curves (his manifest, SHA-256 checked) and the Sector 110-111 cutouts
  score.py                      timing, ephemeris fits and scores;  calib.py  the same-sector check;  summary.py  the table
  fig.py, fig1.png              figure 1
Inputs (from doi:10.5281/zenodo.25456074): forecast_tess_sectors_110_121.csv, lightcurve_input_manifest_520.csv,
candidate_catalogue_520_v3.csv (v3 data files) and cht_vetted.csv.gz (v2 archive, inputs/legacy/data/).
fetch.py and score.py also expect blind_110_111.csv (the Sector 110-111 rows of the forecast file) and past_lcs.csv
(manifest rows with role containing "timing", for those systems) in the inputs folder.
Run: python fetch.py <inputs> <data>; python score.py <inputs> <data> out; python calib.py <inputs> <data> out; python summary.py
Data: NASA TESS (MAST: QLP, TESS-SPOC, SPOC, TESScut); ESA Gaia DR4.
The analysis code and text were produced by Claude (Anthropic), an AI assistant, at the author's direction.
Licence: CC BY 4.0.
