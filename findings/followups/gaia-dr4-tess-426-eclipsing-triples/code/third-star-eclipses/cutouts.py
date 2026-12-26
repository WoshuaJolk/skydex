"""Gaia neighbours (for blends) and comparison stars on the same part of the detector."""
import pandas as pd,numpy as np,requests,io,os,zipfile
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from gq import q
X=pd.read_csv('conj.csv').drop_duplicates('tic').set_index('tic');EV={455325454:(65,3080.65),464629838:(64,3043.90),444847320:(36,2299.69),441738417:(54,2786.02)}
def cut(name,ra,dec,k,n=13):
    f=f'near/{name}_{k}.npz'
    if os.path.exists(f):return
    try:
        r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=dec,y=n,x=n,units='px',sector=k),timeout=60);z=zipfile.ZipFile(io.BytesIO(r.content));h=fits.open(io.BytesIO(z.read(z.namelist()[0])));d=h[1].data;w=WCS(h[2].header)
        g=pd.read_csv(f'near/gaia_{name.split("_")[0]}.csv');xy=np.array(w.all_world2pix(np.c_[g.ra,g.dec],0));np.savez(f,t=d['TIME'],F=d['FLUX'].astype('f4'),q=d['QUALITY'],xy=xy,G=g.phot_g_mean_mag.values,me=w.all_world2pix([[ra,dec]],0)[0])
    except Exception as e:print(name,k,repr(e)[:90],flush=True)
if __name__=='__main__':
    os.makedirs('near',exist_ok=True)
    def ga(t):
        r=X.loc[t]
        q(f"select source_id,ra,dec,phot_g_mean_mag from gaiadr3.gaia_source where 1=contains(point(ra,dec),circle({r.ra},{r.dec},0.045)) and phot_g_mean_mag<17.5",f'near/gaia_{t}.csv',wait=50)
        q(f"select top 40 source_id,ra,dec,phot_g_mean_mag from gaiadr3.gaia_source where 1=contains(point(ra,dec),circle({r.ra},{r.dec},0.5)) and phot_g_mean_mag between 10 and 11.8 order by random_index",f'near/comp_{t}.csv',wait=50)
    with ThreadPoolExecutor(4) as p:list(p.map(ga,EV))
    J=[]
    for t,(k,_) in EV.items():
        J.append((str(t),X.ra[t],X.dec[t],k))
        for i,c in enumerate(pd.read_csv(f'near/comp_{t}.csv').head(7).itertuples()):J.append((f'{t}_c{i}',c.ra,c.dec,k))
    with ThreadPoolExecutor(8) as p:list(p.map(lambda a:cut(*a),J))
    print(len(os.listdir('near')))
