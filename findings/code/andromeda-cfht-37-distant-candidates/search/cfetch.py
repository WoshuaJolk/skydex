"""usage: cfetch.py list.csv nthreads  (column observationID). Downloads CFHT processed images + Gaia DR3 stars per pointing."""
import sys,os,io,time,requests,pandas as pd,numpy as np; from concurrent.futures import ThreadPoolExecutor
IMG='data/cfht/img/'; GA='data/cfht/gaia/'; S=requests.Session()
def img(i):
    f=f'{IMG}{i}p.fits.fz'
    if os.path.exists(f): return i,'have'
    for k in range(5):
        try:
            with requests.get(f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:CFHT/{i}p.fits.fz',stream=True,timeout=60) as r:
                r.raise_for_status(); n=int(r.headers.get('Content-Length',0))
                with open(f+'.part','wb') as o:
                    for b in r.iter_content(1<<20): o.write(b)
            if n and os.path.getsize(f+'.part')!=n: raise IOError('short')
            os.rename(f+'.part',f); return i,'ok'
        except Exception as e: err=str(e)[:80]; time.sleep(5*(k+1))
    return i,'FAIL '+err
def gkey(ra,de): return f'{GA}{round(ra*2)/2:.1f}_{round(de*2)/2:.1f}.parquet'
def gaia(p):
    ra,de=p; f=gkey(ra,de)
    if os.path.exists(f): return f,'have'
    ra=round(ra*2)/2; de=round(de*2)/2; h=.85/np.cos(np.radians(de)); lo,hi=ra-h,ra+h; c=f'ra BETWEEN {lo} AND {hi}' if lo>=0 and hi<=360 else f'(ra>{lo%360} OR ra<{hi%360})'
    q=f"SELECT ra,dec,pmra,pmdec,phot_g_mean_mag AS g,bp_rp FROM gaiadr3.gaia_source WHERE phot_g_mean_mag<20.8 AND phot_g_mean_mag>15 AND {c} AND dec BETWEEN {de-.85} AND {de+.85}"
    for k in range(6):
        try:
            r=requests.post(('https://gea.esac.esa.int/tap-server/tap/sync','https://gaia.ari.uni-heidelberg.de/tap/sync')[k%2],data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=100); r.raise_for_status(); d=pd.read_csv(io.StringIO(r.text)); assert len(d)>500; d.to_parquet(f); return f,len(d)
        except Exception as e: err=str(e)[:80]; time.sleep(6*(k+1))
    return f,'FAIL '+err
if __name__=='__main__':
    L=pd.read_csv(sys.argv[1]); nt=int(sys.argv[2]); t=time.time(); P=sorted({(round(a*2)/2,round(b*2)/2) for a,b in zip(L.s_ra,L.s_dec)})
    with ThreadPoolExecutor(3) as g, ThreadPoolExecutor(nt) as x:
        G=g.map(gaia,P); 
        for n,(i,s) in enumerate(x.map(img,L.observationID)): print(n+1,i,s,round(time.time()-t),flush=True)
        for r in G: print('gaia',*r,flush=True)
