"""ASAS-3 text files (one per star, named <Gaia DR4 number>.txt) and Gaia DR4 epoch photometry -> the small tables used by measure.py.
usage: python reduce.py ASAS_FOLDER GAIA_EPOCHS.parquet [aperture 0-4, default 0]
The raw files are not attached (12 MB); each one comes from
https://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?HHMMSS-DDMM.m,asas3

ASAS-3 keeps a separate 'dataset' for each field, and sometimes several for one field. Each has its own zero point,
and THE ORDER OF THE APERTURE COLUMNS IS NOT THE SAME IN ALL OF THEM, so the column names are read from the file."""
import sys
import numpy as np, pandas as pd

def read(path, ra, dec):
    rows, head, names, key = [], {}, None, 0
    for l in open(path, errors='replace'):
        if l.startswith('#dataset='): key += 1; head = dict(field=l.split(';')[1].split()[-1])
        elif l.startswith('#cra='): head['ra'] = float(l.split('=')[1].split()[0])*15
        elif l.startswith('#cdec='): head['sep'] = np.hypot((head['ra']-ra)*np.cos(np.radians(dec)), float(l.split('=')[1].split()[0])-dec)*3600
        elif l.startswith('#') and 'HJD' in l and 'MAG_0' in l: names = l[1:].split()
        elif l[0] != '#' and l.strip():
            v = l.split()
            if len(v) >= 12 and v[11] in 'AB':
                d = dict(zip(names, v)); rows.append((key, head['field'], head['sep'], float(d['HJD']), *[float(d[f'MAG_{i}']) for i in range(5)]))
    return pd.DataFrame(rows, columns=['key', 'field', 'sep', 't', 'm0', 'm1', 'm2', 'm3', 'm4'])

def curve(x, ap):
    """one scale for all datasets of a star: the largest is the reference, the others are shifted by the median difference of shared 30-day bins"""
    x = x[x[ap] < 20].copy(); x = x[x.key.map(x.key.value_counts()) >= 15]
    if not len(x): return x
    x['frame'] = (x.t*1000).round().astype(int); x = x.sort_values('sep').drop_duplicates(['field', 'frame'])   # the same picture filed twice
    x['m'] = x[ap]; x['b'] = np.floor(x.t/30).astype(int); keys = x.key.value_counts().index; done = [x[x.key == keys[0]]]
    for k in keys[1:]:
        y = x[x.key == k].copy(); d = (y.groupby('b').m.median() - pd.concat(done).groupby('b').m.median()).dropna()
        if len(d) >= 3: y['m'] -= d.median(); done.append(y)
    return pd.concat(done)

if __name__ == '__main__':
    s = pd.read_csv('stars.csv', dtype={'gaia_dr4': str}); ap = 'm' + (sys.argv[3] if len(sys.argv) > 3 else '0'); out = []
    for r in s.itertuples():
        x = curve(read(f'{sys.argv[1]}/{r.gaia_dr4}.txt', r.ra, r.dec), ap)
        if len(x): g = x.groupby('b').agg(t=('t', 'mean'), V=('m', 'median'), n=('m', 'size')).reset_index(drop=True); g.insert(0, 'star', r.star); out.append(g)
    a = pd.concat(out); a['t'] = a.t.round(1); a['V'] = a.V.round(4); a.to_csv('asas3_bins.csv' if ap == 'm0' else f'asas3_bins_{ap}.csv', index=False); print(len(a), 'bins of', a.star.nunique(), 'stars')
    if ap == 'm0':
        e = pd.read_parquet(sys.argv[2]); e['gaia_dr4'] = e.source_id.astype(str); e = e[e.g_mag.notna()].merge(s[['star', 'gaia_dr4']]); e['v'] = (e.g_obs_time//5).astype(int)   # visits within 5 days joined
        g = e.groupby(['star', 'v']).agg(t=('g_obs_time', 'mean'), G=('g_mag', 'median')).reset_index().drop(columns='v'); g['t'] = g.t.round(1); g['G'] = g.G.round(4); g.to_csv('gaia_visits.csv', index=False); print(len(g), 'Gaia visits of', g.star.nunique(), 'stars')
        rows = []                                                                                  # BP and RP on the same visits
        for star, x in e.groupby('star'):
            z = x.groupby('v')[['g_mag', 'bp_mag', 'rp_mag']].median(); d = z-z.median(); i = d.g_mag.idxmax()
            rows.append(dict(star=star, visits=len(z), bp_visits=int(z.bp_mag.notna().sum()), rp_visits=int(z.rp_mag.notna().sum()), bp_scatter=d.bp_mag.std(ddof=0), rp_scatter=d.rp_mag.std(ddof=0), g_fade=d.g_mag[i], bp_at_g_minimum=d.bp_mag[i], rp_at_g_minimum=d.rp_mag[i]))
        pd.DataFrame(rows).round(4).to_csv('gaia_colours.csv', index=False)
