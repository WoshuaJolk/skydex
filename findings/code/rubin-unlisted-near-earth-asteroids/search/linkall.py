import sys,glob,re,os,pickle,time,numpy as np,pandas as pd; from link import link
from multiprocessing import Pool; import multiprocessing as mp
def loadn(n):
    fs=[f'yr/n{n}.parquet']; fs=[f for f in fs if os.path.exists(f)]
    if not fs: return None
    d=pd.read_parquet(fs[0]).astype({'ra':float,'dec':float,'mjd':float})
    for c in ('isnegative','isdipole','pixelflags_streakcenter','pixelflags_edge'): d=d[~(d[c].astype(str).str.lower().isin(['true','1','1.0']))]
    return d.sort_values('mjd').reset_index(drop=True)
def fields(d):
    v=d.groupby('visit').agg(x=('ra',lambda r:np.cos(np.radians(r)).mean()),y=('ra',lambda r:np.sin(np.radians(r)).mean()),dec=('dec','median'),n=('oid','size')).reset_index(); v['ra']=np.degrees(np.arctan2(v.y,v.x))%360
    c=np.c_[np.cos(np.radians(v.dec))*np.cos(np.radians(v.ra)),np.cos(np.radians(v.dec))*np.sin(np.radians(v.ra)),np.sin(np.radians(v.dec))]; un=np.ones(len(v),bool); F=[]
    cnt=(c@c.T>np.cos(np.radians(1.3))).sum(1)
    while un.any():
        i=np.argmax(np.where(un,cnt,-1)); near=(c@c[i])>np.cos(np.radians(1.5)); F.append((v.visit.values[near],v.ra[i],v.dec[i])); un&=~near
    return F
def job(a):
    n,vis,ra,dec,mh=a; d=loadn(n); d=d[d.visit.isin(vis)].reset_index(drop=True)
    if len(d)<mh or len(d)>150000: return n,ra,dec,len(vis),len(d),[]
    L=link(d,minhit=mh,vmax=12. if len(d)<60000 else 5.)
    out=[]
    for l in L: m=l['mem']; out.append(dict(night=n,n=len(m),nv=d.visit.values[m].size,t=l['t0'],ra=l['ra'],dec=l['dec'],rate=l['rate'],pa=l['pa'],span=l['span'],mag=l['mag'],tl=l['len'],ids=list(d.measurement_id.values[m]),field=(round(ra,1),round(dec,1)),nvis=len(vis)))
    return n,ra,dec,len(vis),len(d),out
if __name__=='__main__':
    mp.set_start_method('fork'); done=pickle.load(open('done.pkl','rb')) if os.path.exists('done.pkl') else {}
    J=[]
    for f in sorted(glob.glob('yr/n*.parquet')):
        n=int(re.search(r'n(\d+)',f)[1])
        if n in done: continue
        d=loadn(n); done[n]=[]
        for vis,ra,dec in fields(d):
            if len(vis)>=6: J.append((n,vis,ra,dec,5))
    t=time.time()
    with Pool(6) as p:
        for n,ra,dec,nv,nd,o in p.imap_unordered(job,J): done[n]+=o; print(f"{n} field {ra:.1f} {dec:.1f} visits {nv} dets {nd} tracks {len(o)} fast {sum(x['rate']>.45 for x in o)}",flush=True)
    pickle.dump(done,open('done.pkl','wb')); print(len(J),'fields',time.time()-t)
