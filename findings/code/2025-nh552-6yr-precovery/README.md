# 2025 NH552 archival precovery

Run `python findings/code/2025-nh552-6yr-precovery/check.py` from the repository root with Python 3. It checks row count, unique site and time pairs and radial RMS from the saved residuals in CSV order. It does not refit the orbit or validate the pixels.

Positions are equatorial ICRS degrees at UTC reception times. X05 rows come from the MPC discovery arc. W84 rows on 2019-08-29 are RL00k68 from the MPC Isolated Tracklet File. Other W84 rows are archival DECam measurements. Use station positions, DE440s and light-time iteration for comparison. Elements are heliocentric ecliptic J2000 at the stated TDB epoch. The viewer uses a Keplerian approximation. See controls.json for raw coverage and catalogs.json for separate dated checks.
