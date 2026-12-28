"""Gaia DR4 visit times and visit spectra of all stars in all.csv -> npz/<id>.npz (needs about 100 kB per star instead of 15 MB)"""
import sys,io,re,zipfile,os,time,requests,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from rv import get
U='https://gea.esac.esa.int/data-server/data'
def one(s):
    if os.path.exists(f'npz/{s}.npz'):return s,'have'
    try:
        if not os.path.exists(f'rv_{s}.csv'):
            if get(int(s))[1]==0:return s,'no visits table'
        a=pd.read_csv(f'rv_{s}.csv').set_index('transit_id')
        if len(a)==0:return s,'no visits table'
        for k in range(8):
            try:
                b=requests.get(U,params=dict(ID=f'Gaia DR4 {s}',RETRIEVAL_TYPE='EPOCH_SPECTRUM_RVS',FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=60).content;z=zipfile.ZipFile(io.BytesIO(b));break
            except Exception:z=None;time.sleep(1.5)
        if z is None:return s,'no spectra'
        F,E,T,I=[],[],[],[]
        for n in z.namelist():
            m=re.search(r'-(\d+)\.csv',n)
            if not m or int(m[1]) not in a.index:continue
            d=pd.read_csv(z.open(n),usecols=['wavelength','flux','flux_error']);F.append(d.flux.values);E.append(d.flux_error.values);T.append(a.obs_time_rv[int(m[1])]-1802.5);I.append(int(m[1]))
        if len(F)<5:return s,'only %d'%len(F)
        o=np.argsort(T);np.savez_compressed(f'npz/{s}.npz',lam=d.wavelength.values,F=np.array(F,'f4')[o],E=np.array(E,'f4')[o],T=np.array(T)[o],I=np.array(I)[o]);return s,len(F)
    except Exception as e:return s,repr(e)[:70]
if __name__=='__main__':
    os.makedirs('npz',exist_ok=True);x=pd.read_csv('all.csv',dtype={'id':str});i,n=int(sys.argv[1]),int(sys.argv[2])
    with ThreadPoolExecutor(6) as t:
        for r in t.map(one,x.id[i::n]):print(*r,flush=True)
