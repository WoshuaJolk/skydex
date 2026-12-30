"""Download the past TESS light curves Roberts used (his manifest) and TESScut cutouts for Sectors 110-111.
usage: python fetch.py <dir with past_lcs.csv, blind_110_111.csv, candidate_catalogue_520_v3.csv> <out dir>"""
import os, sys, time, json, urllib.request, urllib.parse, hashlib, pandas as pd
R, O = sys.argv[1:3]
lcs = pd.read_csv(os.path.join(R, 'past_lcs.csv'), dtype={'source_id': str})
b = pd.read_csv(os.path.join(R, 'blind_110_111.csv'), dtype={'source_id': str})
c = pd.read_csv(os.path.join(R, 'candidate_catalogue_520_v3.csv'), dtype={'source_id': str}, low_memory=False).set_index('source_id')
def get(url, path, method='GET', data=None, tries=6):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, method=method)
            with urllib.request.urlopen(req, timeout=600) as r:
                if method == 'POST':
                    return r.geturl()
                tmp = path + '.part'; open(tmp, 'wb').write(r.read()); os.replace(tmp, path); return path
        except Exception as e:
            print('retry', k, url[-80:], e, flush=True); time.sleep(10 * (k + 1))
    return None
# 1. past light curves (checked against Roberts' sha256)
for _, r in lcs.iterrows():
    d = os.path.join(O, 'lc', r.source_id); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, r.mast_uri.split('/')[-1])
    if os.path.exists(p): continue
    u = 'https://mast.stsci.edu/api/v0.1/Download/file?uri=' + urllib.parse.quote(r.mast_uri, safe=':/')
    if get(u, p):
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        if h != r.sha256: print('SHA MISMATCH', p, flush=True)
print('past light curves done', flush=True)
# 2. TESScut cutouts for the blind sectors
for _, r in b.drop_duplicates(['source_id', 'sector']).iterrows():
    d = os.path.join(O, 'cut'); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f'{r.source_id}_s{r.sector}.zip')
    if os.path.exists(p): continue
    ra, de = c.loc[r.source_id, 'ra'], c.loc[r.source_id, 'dec']
    q = urllib.parse.urlencode(dict(ra=ra, dec=de, x=11, y=11, sector=int(r.sector))).encode()
    for k in range(6):
        loc = None
        try:
            req = urllib.request.Request('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', data=q, method='POST')
            opener = urllib.request.build_opener(type('NR', (urllib.request.HTTPRedirectHandler,), {'redirect_request': lambda *a, **k: None}))
            try: opener.open(req, timeout=900)
            except urllib.error.HTTPError as e:
                if e.code in (301, 302, 303): loc = e.headers['Location']
                else: raise
        except Exception as e:
            print('cut retry', k, r.source_id, r.sector, e, flush=True); time.sleep(15 * (k + 1)); continue
        if loc and get(loc, p): break
print('cutouts done', flush=True)
