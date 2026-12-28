import subprocess,os,pandas as pd
from concurrent.futures import ThreadPoolExecutor
d=pd.read_csv('list.csv').drop_duplicates('apogee_id')
def g(r):
    o=f'sp/{r.apogee_id}.fits'
    for k in range(6):
        if os.path.exists(o):return 1
        h=('data.sdss.org','data.sdss5.org')[k%2];u=f"https://{h}/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/{r.telescope}/{r.field}/aspcapStar-dr17-{r.apogee_id}.fits".replace('+','%2B')
        subprocess.run(['curl','-sfL','-m','45','-o',o+'.t',u])
        if os.path.exists(o+'.t') and os.path.getsize(o+'.t')==247680:os.rename(o+'.t',o)
    return 0
with ThreadPoolExecutor(6) as p:print(sum(p.map(g,d.itertuples())),len(d))
