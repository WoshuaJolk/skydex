"""APOGEE spectra: best-fit files (sp/) for all, single-visit files (vis/) for targets and 40 controls of each kind"""
import subprocess,os,pandas as pd
from concurrent.futures import ThreadPoolExecutor
d=pd.read_csv('list.csv',dtype=str).drop_duplicates('APOGEE');d=pd.concat([g.head(75) for _,g in d.groupby('set')])
J=[]
for r in d.itertuples():
    J.append((f'sp/{r.APOGEE}.fits',f'aspcap/dr17/synspec_rev1/{r.Tel}/{r.Field}/aspcapStar-dr17-{r.APOGEE}.fits'))
for s,g in d.groupby('set'):
    if s in('giant','hip','cgiant','chip'):
        for r in g.head(40).itertuples():J.append((f'vis/{r.APOGEE}.fits',f'redux/dr17/stars/{r.Tel}/{r.Field}/{r.File}'))
J.sort(key=lambda j:('2M11105688' not in j[0] and '2M02283617' not in j[0]))
def g(j):
    o,p=j
    for k in range(8):
        if os.path.exists(o):return 1
        h=('data.sdss.org','data.sdss5.org')[k%2];subprocess.run(['curl','-sfL','-m','90','-o',o+'.t',f"https://{h}/sas/dr17/apogee/spectro/{p}".replace('+','%2B')])
        if os.path.exists(o+'.t') and os.path.getsize(o+'.t')%2880==0 and os.path.getsize(o+'.t')>2e5:os.rename(o+'.t',o)
    return 0
with ThreadPoolExecutor(8) as p:print(sum(p.map(g,J)),len(J))
