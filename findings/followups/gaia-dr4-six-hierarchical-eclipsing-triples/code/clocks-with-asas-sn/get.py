"""ASAS-SN light curves of the six stars, one request at a time; TESS sectors with pixels."""
import requests,time,os,pandas as pd
B='https://asassn-v3.ifa.hawaii.edu/v3';T=pd.read_csv('../../../../code/gaia-dr4-six-hierarchical-eclipsing-triples/triples_summary.csv',dtype=str)
def ask(u):
    for k in range(6):
        r=requests.get(u,timeout=60)
        if r.status_code in(429,503):w=r.headers.get('Retry-After','');time.sleep(int(w)+1 if w.isdigit() else 15);continue
        time.sleep(2);return r
for r in T.itertuples():
    s=sorted(int(x['sector']) for x in requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',params=dict(ra=r.ra_deg,dec=r.dec_deg),timeout=30).json()['results']);print(r.gaia_dr4_id,r.tic_id,'sectors',s,flush=True)
    if not os.path.exists(f'v3/{r.gaia_dr4_id}.csv'):
        m=ask(f'{B}/stars/gaia/dr3/{r.gaia_dr4_id}').json().get('matches')
        if m:t=ask(f"{B}/stars/{m[0]['star_id']}/lc?format=csv").text;open(f'v3/{r.gaia_dr4_id}.csv','w').write(t);print(len(t),flush=True)
        else:print('no match')
