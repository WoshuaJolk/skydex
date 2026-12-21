import os, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
import pandas as pd
from io import StringIO
from astroquery.vizier import Vizier
from astropy.coordinates import SkyCoord
import astropy.units as u

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

def load_vizier_tsv(path):
    with open(path) as f:
        lines = [l for l in f if l.strip() and not l.startswith('#')]
    return pd.read_csv(StringIO(lines[0] + '\n' + '\n'.join(lines[3:])), sep='\t', low_memory=False)

def _query_chunk(args):
    start, ra_c, dec_c, catalog, columns, radius_arcsec = args
    v = Vizier(columns=columns, row_limit=-1, vizier_server='vizier.cfa.harvard.edu')
    v.TIMEOUT = 60
    sc = SkyCoord(ra=ra_c*u.deg, dec=dec_c*u.deg)
    for attempt in range(4):
        try:
            res = v.query_region(sc, radius=radius_arcsec*u.arcsec, catalog=catalog)
            if len(res) > 0:
                t = res[0].to_pandas()
                t['_orig_idx'] = t['_q'].astype(int) - 1 + start
                return start, t
            return start, pd.DataFrame()
        except Exception as e:
            time.sleep(2 * (attempt + 1))
    print(f'  FAILED chunk {catalog} start={start}', flush=True)
    return start, pd.DataFrame()

def batch_match_vizier_parallel(ra, dec, catalog, columns, radius_arcsec=2.0, batch_size=100, workers=4):
    tasks = []
    n = len(ra)
    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        tasks.append((start, ra[start:end], dec[start:end], catalog, columns, radius_arcsec))
    dfs = []
    t0 = time.time()
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_query_chunk, tk) for tk in tasks]
        for f in as_completed(futs):
            st, df_c = f.result()
            done += 1
            if len(df_c) > 0:
                dfs.append(df_c)
            if done % 8 == 0 or done == len(tasks):
                print(f'  {catalog}: {done}/{len(tasks)} batches ({time.time()-t0:.1f}s)', flush=True)
    if not dfs:
        return pd.DataFrame()
    out = pd.concat(dfs, ignore_index=True)
    c1 = SkyCoord(ra=ra[out['_orig_idx'].values]*u.deg, dec=dec[out['_orig_idx'].values]*u.deg)
    c2 = SkyCoord(ra=out['RAJ2000'].values*u.deg, dec=out['DEJ2000'].values*u.deg)
    out['_sep_arcsec'] = c1.separation(c2).arcsec
    out = out.sort_values('_sep_arcsec').drop_duplicates('_orig_idx', keep='first').sort_values('_orig_idx')
    return out

rak_cols = [
    'SDSS', 'RAJ2000', 'DEJ2000', 'z', 'S/N', 'PLnorm', 'PLslope',
    'HostFR4200', 'HostFR5100', 'FBCFR3000',
    'logL1350', 'q_logL1350', 'logL3000', 'q_logL3000', 'logL4400', 'logL5100', 'q_logL5100',
    'logLFe-UV', 'EWFe-UV', 'logLFe-OP', 'EWFe-OP',
    'FWHMCIV', 'e_FWHMCIV', 'sigmaCIV', 'EWCIV', 'e_EWCIV', 'PeakCIV', 'e_PeakCIV', 'logLCIV', 'q_logLCIV', 'Line-med-SHCIV',
    'FWHMCIII', 'sigmaCIII', 'EWCIII', 'PeakCIII', 'logLCIII', 'q_logLCIII', 'Line-med-SHCIII',
    'FWHMMgII-BR', 'e_FWHMMgII-BR', 'sigmaMgII-BR', 'EWMgII-BR', 'e_EWMgII-BR', 'PeakMgII-BR', 'logLMgII-BR', 'q_logLMgII', 'Line-med-SHMgII',
    'FWHMHb-BR', 'sigmaHb-BR', 'EWHb-BR', 'PeakHb-BR', 'logLHb-BR', 'q_logLHb', 'EWOIII5007', 'EWHeII4687-BR',
    'logMBH', 'q_logMBH', 'logMBHMgII-VO09', 'logMBHCIV-VP06', 'logMBHHb-VP06',
    'logLbol', 'LogREdd', 'BI-CIV', 'BAL-flag'
]

dr14_cols = [
    'SDSS', 'RAJ2000', 'DEJ2000', 'z', 'z.PCA', 'zMgII', 'BI(CIV)',
    'umag', 'gmag', 'rmag', 'imag', 'zmag', 'Extu', 'Extg', 'Extr', 'Exti', 'Extz',
    'W1mag', 'W2mag', 'W3mag', 'W4mag', 'FIRST', 'iMAG'
]

# 1. Lusso+2020
l20 = load_vizier_tsv(f'{DATA_DIR}/lusso2020.tsv')
print(f'=== 1. Lusso+2020 (N={len(l20)}) ===', flush=True)
l20_rak = batch_match_vizier_parallel(l20['RAJ2000'].values, l20['DEJ2000'].values, 'J/ApJS/249/17', rak_cols, batch_size=100, workers=4)
l20_rak.to_csv(f'{DATA_DIR}/lusso2020_rakshit.csv', index=False)
print(f'  Lusso+2020 -> Rakshit+2020: {len(l20_rak)}/{len(l20)}', flush=True)

l20_dr14 = batch_match_vizier_parallel(l20['RAJ2000'].values, l20['DEJ2000'].values, 'VII/286', dr14_cols, batch_size=100, workers=4)
l20_dr14.to_csv(f'{DATA_DIR}/lusso2020_dr14q.csv', index=False)
print(f'  Lusso+2020 -> VII/286: {len(l20_dr14)}/{len(l20)}', flush=True)

# 2. Bisogni+2021 unique quasars
b21 = load_vizier_tsv(f'{DATA_DIR}/bisogni2021.tsv')
b21_u = b21.drop_duplicates('Name').reset_index(drop=True)
def sdss_name_to_radec(names):
    ras, decs = [], []
    for s in names:
        s = str(s).strip()
        sign = 1.0 if '+' in s else -1.0
        parts = s.replace('+', ' ').replace('-', ' ').split()
        rh, rm, rs = float(parts[0][0:2]), float(parts[0][2:4]), float(parts[0][4:])
        dd, dm, ds = float(parts[1][0:2]), float(parts[1][2:4]), float(parts[1][4:])
        ras.append((rh + rm/60.0 + rs/3600.0) * 15.0)
        decs.append(sign * (dd + dm/60.0 + ds/3600.0))
    return np.array(ras), np.array(decs)

b_ra, b_dec = sdss_name_to_radec(b21_u['Name'].values)
b21_u['RA_parsed'] = b_ra
b21_u['DEC_parsed'] = b_dec
b21_u.to_csv(f'{DATA_DIR}/bisogni2021_unique.csv', index=False)

print(f'=== 2. Bisogni+2021 unique (N={len(b21_u)}) ===', flush=True)
b21_rak = batch_match_vizier_parallel(b_ra, b_dec, 'J/ApJS/249/17', rak_cols, batch_size=100, workers=4)
b21_rak.to_csv(f'{DATA_DIR}/bisogni2021_rakshit.csv', index=False)
print(f'  Bisogni+2021 -> Rakshit+2020: {len(b21_rak)}/{len(b21_u)}', flush=True)

b21_dr14 = batch_match_vizier_parallel(b_ra, b_dec, 'VII/286', dr14_cols, batch_size=100, workers=4)
b21_dr14.to_csv(f'{DATA_DIR}/bisogni2021_dr14q.csv', index=False)
print(f'  Bisogni+2021 -> VII/286: {len(b21_dr14)}/{len(b21_u)}', flush=True)

# 3. eFEDS: Download ALL Rakshit+2020 & VII/286 in eFEDS sky box (RA 126..146, Dec -3..6) in ONE query!
print('=== 3. eFEDS sky-box download of Rakshit+2020 & VII/286 ===', flush=True)
ef1 = load_vizier_tsv(f'{DATA_DIR}/efeds_agn.tsv')
ef2 = load_vizier_tsv(f'{DATA_DIR}/efeds_t2.tsv')
ef = ef1.merge(ef2[['ID-SRC', 'RAcdeg', 'DEcdeg', 'ExtLike']], on='ID-SRC', how='inner')
ef = ef[ef['RAcdeg'].notna() & ef['DEcdeg'].notna() & (ef['DetLike'] >= 10.0) & (ef['ExtLike'] == 0)].reset_index(drop=True)
ef.to_csv(f'{DATA_DIR}/efeds_point.csv', index=False)

for tag, src, cols in [('rakshit', 'J/ApJS/249/17', rak_cols), ('dr14q', 'VII/286', dr14_cols)]:
    url = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?' + urllib.parse.urlencode({
        '-source': src,
        '-out.max': 'unlimited',
        '-out': ','.join(cols),
        'RAJ2000': '126..146',
        'DEJ2000': '-3..6'
    })
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'}), timeout=120) as r:
        data = r.read().decode('utf-8', errors='replace')
    lines = [l for l in data.splitlines() if l.strip() and not l.startswith('#')]
    df_box = pd.read_csv(StringIO(lines[0] + '\n' + '\n'.join(lines[3:])), sep='\t', low_memory=False)
    # Local exact sky cross-match within 3 arcsec
    sc_ef = SkyCoord(ra=ef['RAcdeg'].values*u.deg, dec=ef['DEcdeg'].values*u.deg)
    sc_box = SkyCoord(ra=df_box['RAJ2000'].values*u.deg, dec=df_box['DEJ2000'].values*u.deg)
    idx, d2d, _ = sc_ef.match_to_catalog_sky(sc_box)
    mask = d2d.arcsec <= 3.0
    matched = df_box.iloc[idx[mask]].copy().reset_index(drop=True)
    matched['_orig_idx'] = np.where(mask)[0]
    matched['_sep_arcsec'] = d2d.arcsec[mask]
    matched.to_csv(f'{DATA_DIR}/efeds_{tag}.csv', index=False)
    print(f'  eFEDS box {src} (box N={len(df_box)}) -> matched {len(matched)}/{len(ef)} eFEDS point sources!', flush=True)

print('ALL CATALOGS FETCHED SUCCESSFULLY!')
