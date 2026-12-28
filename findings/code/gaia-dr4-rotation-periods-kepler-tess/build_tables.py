"""How the attached tables were made. Needs the raw files, which are too large to attach; paths are arguments.
python build_tables.py ROT_DIR TARS_ROWS_1 TARS_ROWS_2 KEPLER_JOIN KEPLER_CONTROL K2_CONTROL LIGHT_CURVE_RESULT

ROT_DIR          Gaia DR4 table vari_rotation_modulation, bulk parquet files of the ESA archive
TARS_ROWS_1, _2  light curves of TARS table 4 (Zenodo 19917941) from 82 and 30 random record batches (numbers in README.md): G 14 to 16,
                 contamination ratio under 0.1, joined to Gaia rows with period 0.3 to 10 d and mean_fit_amplitude of at least 0.01 mag
KEPLER_JOIN      stars whose periods in McQuillan et al. 2014 and Santos et al. 2019/2021 agree within 10%, matched to Gaia DR4 by position
                 (moved to J2000, within 2.5 arcsec, magnitude within 1), with their Gaia rows
KEPLER_CONTROL, K2_CONTROL  the same light curves of TARS for known rotators"""
import sys, os
import numpy as np, polars as pl
rot, t1, t2, kj, kc, k2c, lc = sys.argv[1:8]; out = os.path.dirname(os.path.abspath(__file__)) + '/'

def add(d, full='pts', fap='ffull'):
    """class by the script of Distefano et al. 2026; same = period of the whole series within 5% of the published one"""
    p, f, nv = d['pg'].to_numpy(), d[full].to_numpy(), d['nv'].to_numpy()
    gold = (nv > 2) | ((nv == 2) & (abs(p - f) / p > 0.2)); bronze = (nv == 1) & (p == f)
    return d.with_columns(**{'class': pl.Series(np.where(gold, 'G', np.where(bronze, 'B', 'S'))), 'full_series_agrees': pl.Series((abs(f / p - 1) < 0.05).astype(int)), 'log10_fap_full_series': pl.Series(np.round(np.log10(np.maximum(d[fap].to_numpy().astype(float), 1e-99)), 2))})
sig = lambda c: pl.col(c).cast(pl.Float64).round_sig_figs(5)
one = lambda d, i: d.filter(pl.col('first_period').is_finite()).sample(fraction=1, shuffle=True, seed=3).unique(i, keep='first', maintain_order=True)   # one random light curve per star

k = add(pl.read_parquet(kj)).sort('KIC').select(pl.col('KIC').alias('kic'), pl.col('source_id').alias('gaia_dr4_source_id'), sig('pg').alias('gaia_period_d'), 'class', 'full_series_agrees', 'log10_fap_full_series', pl.col('psan').alias('santos_period_d'), pl.col('pmc').alias('mcquillan_period_d'), pl.col('teff').round(0).cast(pl.Int32).alias('teff_k'))
k.write_csv(out + 'kepler_stars.csv'); print('Kepler', len(k))
for n, f, parts in ((1, t1, 5), (2, t2, 2)):
    d = add(one(pl.read_parquet(f), 'source_id')).select(pl.col('source_id').alias('gaia_dr4_source_id'), sig('pg').alias('gaia_period_d'), 'class', pl.col('nv').alias('num_valid_segments'), 'full_series_agrees', 'log10_fap_full_series', sig('first_period').alias('tess_period_d'), pl.col('n_secs_available').alias('tess_sectors'), pl.col('signal_score').round(2).alias('tess_signal_score'), (pl.col('ag').cast(pl.Float64) * 1000).round(1).alias('gaia_wave_mmag')).sort('gaia_dr4_source_id')
    s = -(-len(d) // parts); print('TESS draw', n, len(d))
    for i in range(parts): d[i * s:(i + 1) * s].write_csv(f'{out}tess_draw{n}_{i+1}.csv')
c = one(pl.read_parquet(kc), 'KIC').select(pl.lit('Kepler').alias('list'), pl.col('KIC').alias('kic_or_epic'), sig('p').alias('list_period_d'), sig('first_period').alias('tess_period_d'), pl.col('n_secs_available').alias('tess_sectors'), pl.col('signal_score').round(2).alias('tess_signal_score'), (pl.col('amp') * 1000).round(1).alias('list_wave_mmag'))
q = one(pl.read_parquet(k2c).filter((pl.col('HPeak') > .5) & pl.col('pk2').is_between(.3, 10) & (pl.col('Rvar') >= 1)), 'dr3_source_id').select(pl.lit('K2').alias('list'), pl.col('EPIC').alias('kic_or_epic'), sig('pk2').alias('list_period_d'), sig('first_period').alias('tess_period_d'), pl.col('n_secs_available').alias('tess_sectors'), pl.col('signal_score').round(2).alias('tess_signal_score'), (pl.col('Rvar') * 10.857).round(1).alias('list_wave_mmag'))
pl.concat([c, q]).write_csv(out + 'tess_controls.csv'); print('controls', len(c), len(q))
g = pl.read_parquet(lc).with_columns(near=((pl.col('p_max') / pl.col('PG') - 1).abs() < .1)).group_by('KIC', 's').agg(pl.col('PG').first(), pl.col('ampG').first(), pl.col('a_at_PG').max(), pl.col('a_max').max(), pl.col('near').any(), pl.len().alias('quarters')).sort('s', 'KIC')
g.select(pl.col('KIC').alias('kic'), pl.col('s').replace({'C': 'fits', 'W': 'does not fit', 'N': 'no Kepler period'}).alias('kepler_list'), sig('PG').alias('gaia_period_d'), pl.col('ampG').cast(pl.Float64).round(5).alias('gaia_wave_mag'), (pl.col('a_at_PG') / pl.col('ampG')).cast(pl.Float64).round(3).alias('wave_at_gaia_period'), (pl.col('a_max') / pl.col('ampG')).cast(pl.Float64).round(3).alias('strongest_wave'), pl.col('near').cast(int).alias('strongest_within_10pct_of_gaia'), 'quarters').write_csv(out + 'kepler_light_curves.csv'); print('light curves', len(g))
