import os
import urllib.request, urllib.parse, time
import numpy as np, pandas as pd
from io import StringIO
from astropy.coordinates import SkyCoord
import astropy.units as u

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
ef = pd.read_csv(f'{DATA_DIR}/efeds_point.csv')
print(f'eFEDS point sources: {len(ef)}')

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

strips = [(126, 131), (131, 136), (136, 141), (141, 146)]
for tag, src, cols in [('rakshit', 'J/ApJS/249/17', rak_cols), ('dr14q', 'VII/286', dr14_cols)]:
    parts = []
    for ra1, ra2 in strips:
        url = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?' + urllib.parse.urlencode({
            '-source': src,
            '-out.max': 'unlimited',
            '-out': ','.join(cols),
            'RAJ2000': f'{ra1}..{ra2}',
            'DEJ2000': '-3..6'
        })
        for att in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'}), timeout=60) as r:
                    data = r.read().decode('utf-8', errors='replace')
                break
            except Exception as e:
                print(f'  retry {src} {ra1}..{ra2}: {e}')
                time.sleep(2)
        lines = [l for l in data.splitlines() if l.strip() and not l.startswith('#')]
        if len(lines) > 3:
            parts.append(pd.read_csv(StringIO(lines[0] + '\n' + '\n'.join(lines[3:])), sep='\t', low_memory=False))
        print(f'  {src} RA {ra1}..{ra2}: {max(0, len(lines)-3)} rows', flush=True)
    df_box = pd.concat(parts, ignore_index=True).drop_duplicates('SDSS')
    sc_ef = SkyCoord(ra=ef['RAcdeg'].values*u.deg, dec=ef['DEcdeg'].values*u.deg)
    sc_box = SkyCoord(ra=df_box['RAJ2000'].values*u.deg, dec=df_box['DEJ2000'].values*u.deg)
    idx, d2d, _ = sc_ef.match_to_catalog_sky(sc_box)
    mask = d2d.arcsec <= 3.0
    matched = df_box.iloc[idx[mask]].copy().reset_index(drop=True)
    matched['_orig_idx'] = np.where(mask)[0]
    matched['_sep_arcsec'] = d2d.arcsec[mask]
    matched.to_csv(f'{DATA_DIR}/efeds_{tag}.csv', index=False)
    print(f'eFEDS {tag}: box N={len(df_box)} -> matched {len(matched)}/{len(ef)}!', flush=True)
