# Rubin discoveries: DECam precoveries

`catalog.csv` has one row per object; its column `psv` names the file with my positions of that object.

- `psv/archival_positions_ades.psv`: the ancillary file of arXiv:2611.38833, byte-identical (1,501 rows, 517 objects).
- `psv/<designation>.psv`: one file for each of the 51 objects with rows beyond the paper (sent to the MPC, or found later). It repeats the paper rows of that object.

Each per-object file has up to three blocks, each with its own ADES header:
1. rows from the ancillary file `archival_positions_ades.psv` of arXiv:2611.38833. These measurements were not sent to the MPC; for 10 objects, 58 of the same exposures were measured again in my survey and sent (block 2), so those exposures appear twice with independent measurements;
2. rows sent to the MPC, one block per submission, exactly as sent (trkSub = my survey id at the time);
3. my other rows of the object, never sent (rows identical to a block-1 or block-2 row are not repeated).

No Rubin (X05) or other observers' rows are included.

Columns of `catalog.csv`:
- `designation`, `discovery`: MPC designation, discovery station and date (MPC get-obs, 2026-12-18).
- `our_id`: my survey id (GCP/GCT/GCS registry, or the 2024 T3 field link). GCP numbers replace the GCT number given in brackets.
- `source`: arXiv:2611.38833 tier (secure/probable), registry, T3 2024.
- `our_first`, `our_last`, `n_rows_paper`, `n_rows_sent`, `n_rows_other`: my rows.
- `arc_before_d`, `arc_after_d`: published arc and arc with my rows (paper values for paper objects; joint fit for the others).
- `paper_rms_arcsec`, `paper_a_after_au`, `paper_controls`, `earlier_designation`: from Table 1 of the paper.
- `jointfit_*`: joint Find_Orb (DE440) fit of my registry/T3 rows with all published MPC rows (MPC get-obs downloaded 2026-12-18; for the 22 objects added on 2026-12-31, at their registration in late December; for 2025 OP345 on 2027-01-01, with MPC rows downloaded in November 2026): rows used/total, my rows used/total, rms, barycentric a, arc.
- `sent_to_mpc`: submission ID, ACK date and rows, or "not sent". Every ACK says "accepted for processing"; none of these rows was in the MPC database on 2026-12-18.
- `also_on_skydex`: other Skydex entries that name the same object.
