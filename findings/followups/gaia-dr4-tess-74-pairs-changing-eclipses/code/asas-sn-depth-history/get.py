"""ASAS-SN Sky Patrol V3 light curves of the pairs brighter than G 14.9. One request at a time; waits as long as the server asks."""
import requests,pandas as pd,os,time
B='https://asassn-v3.ifa.hawaii.edu/v3';T=pd.concat([pd.read_csv(f't/table{i}_{n}.csv',dtype=str) for i,n in((1,'changing_pairs'),(2,'probable_pairs'))]);T=T[T.g_mag.astype(float)<14.9]
def ask(u,tries=6):
    for k in range(tries):
        try:r=requests.get(u,timeout=60)
        except Exception as e:time.sleep(10);continue
        if r.status_code in(429,503):w=r.headers.get('Retry-After','');time.sleep(min(300,int(w)+1 if w.isdigit() else 20*(k+1)));continue
        time.sleep(3);return r
    return None
for r in T.itertuples():
    f=f'v3/{r.number}.csv'
    if os.path.exists(f):continue
    j=ask(f'{B}/stars/gaia/dr3/{r.gaia_dr4_id}');m=j.json().get('matches') if j is not None and j.ok else None
    if not m:print(r.number,'no match',None if j is None else j.status_code,r.g_mag,flush=True);continue
    t=ask(f"{B}/stars/{m[0]['star_id']}/lc?format=csv")
    if t is not None and t.ok:open(f,'w').write(t.text);print(r.number,len(t.text),flush=True)
    else:print(r.number,'no light curve',flush=True)
print('END',flush=True)
