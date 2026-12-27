"""The searched sample, from the DESI DR1 stellar catalogue mwsall-pix-iron.fits (all redrock types), first turned into data/desi.parquet with its Gaia DR3 and sn_r columns.
Writes data/sample.parquet: 33,944 rows, 28,378 targets, 27,673 Gaia DR3 stars. Needs duckdb."""
import duckdb

duckdb.sql("""copy (with t as (select *, g_phot_g_mean_mag + 5*log10(g_parallax/100) mg, g_phot_bp_mean_mag - g_phot_rp_mean_mag c
                                from 'data/desi.parquet' where g_parallax/g_parallax_error > 5)
                    select * from t where c between -0.1 and 1.15 and mg > 3.6*c + 5.0 and mg < 20 and sn_r > 2)
              to 'data/sample.parquet' (format parquet)""")
print(duckdb.sql("select count(*), count(distinct targetid), count(distinct g_source_id) from 'data/sample.parquet'").fetchall())
