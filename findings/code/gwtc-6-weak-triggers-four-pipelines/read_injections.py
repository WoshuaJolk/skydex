"""Read LVK's simulated signals for O4a+O4b+O4c (Zenodo 22286580, samples-rpo4abc-1366933504-81649152.hdf, 4.4 GB; Essick et al. 2025).

usage: read_injections.py <samples file> <injections.parquet>
Keeps the rows found by at least one pipeline with a false-alarm rate below 2 per day, inside the official run times.
By default it reads the 61 stretches of 8 MB used for this entry (11.7% of the rows, spread evenly in time); add 'all' for every row.
"""
import sys
import h5py, numpy as np, pandas as pd
STRETCH = 8 << 20; YEAR = 365.25; NAMES = {'cwb-bbh': 'cwb', 'gstlal': 'gstlal', 'mbta': 'mbta', 'pycbc': 'pycbc'}
RUNS = dict(O4a=(1368975618, 1389456018), O4b=(1396796418, 1422118818), O4c=(1422118818, 1447516818))

def table(e):
    q = pd.DataFrame(dict(t=e['time_geocenter'], w=e['weights'], m1=e['mass1_source'], m2=e['mass2_source'], z=e['z'], a1=e['spin1_magnitude'], a2=e['spin2_magnitude'],
        c1=np.cos(e['spin1_polar_angle']), c2=np.cos(e['spin2_polar_angle']), lnp_m=e['lnpdraw_mass1_source'] + e['lnpdraw_mass2_source_GIVEN_mass1_source'], lnp_z=e['lnpdraw_z'],
        lnp_s=sum(e['lnpdraw_' + x] for x in ('spin1_magnitude', 'spin1_polar_angle', 'spin2_magnitude', 'spin2_polar_angle'))))
    for s, v in NAMES.items():
        q[v + '_far'] = e[s + '_far'] / YEAR; q[v + '_snr'] = e[s + '_rec_snr_net']           # per year in this file, per day from here on
        for x in 'HLV': q[f'{v}_snr{x}'] = e[f'{s}_rec_snr_{x}']
        if v != 'pycbc': q[v + '_p'] = e[s + '_p_astro']                                       # PyCBC has none in this file
        if v == 'cwb': q['cwb_mc'] = e['cwb-bbh_chirp_mass_detector']; continue
        m1, m2 = e[s + '_mass1_detector'], e[s + '_mass2_detector']; q[v + '_mc'] = (m1 * m2)**.6 / (m1 + m2)**.2; q[v + '_q'] = np.minimum(m1, m2) / np.maximum(m1, m2)
        q[v + '_chi'] = e['gstlal_chi_eff'] if v == 'gstlal' else (m1 * e[s + '_spin1z'] + m2 * e[s + '_spin2z']) / (m1 + m2)
    far = q[[v + '_far' for v in NAMES.values()]].to_numpy(); return q[np.where(np.isfinite(far), far, np.inf).min(1) < 2]

if __name__ == '__main__':
    d = h5py.File(sys.argv[1], 'r')['events']; size, start, n = d.dtype.itemsize, d.id.get_offset(), len(d); whole = (start + n * size) // STRETCH
    pick = range(whole + 1) if 'all' in sys.argv[3:] else sorted({0} | {int((i + .5) * whole / 60) for i in range(60)})
    out = []
    for i in pick:
        a = max(0, -(-(i * STRETCH - start) // size)); b = min(n, ((i + 1) * STRETCH - start) // size)
        if b > a: out.append(table(d[a:b]))
    s = pd.concat(out, ignore_index=True); s['run'] = ''
    for r, (a, b) in RUNS.items(): s.loc[(s.t >= a) & (s.t < b), 'run'] = r
    s = s[s.run != '']; s.to_parquet(sys.argv[2]); print(len(pick), 'stretches,', len(s), 'rows kept:', s.groupby('run').size().to_dict())
