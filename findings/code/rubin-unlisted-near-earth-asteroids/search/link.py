import pandas as pd,numpy as np,sys,time
from scipy.spatial import cKDTree
def load(files,box=None):
    d=pd.concat([x for x in (pd.read_parquet(f) for f in files) if len(x)]).astype({"ra":float,"dec":float,"mjd":float}).drop_duplicates('measurement_id')
    if box: d=d[d.ra.between(box[0],box[1])&d.dec.between(box[2],box[3])]
    for c in ('isnegative','isdipole','pixelflags_streakcenter','pixelflags_edge'):
        d=d[~(d[c].astype(str).str.lower().isin(['true','1','1.0']))]
    return d.sort_values('mjd').reset_index(drop=True)
def link(d,vmax=20.,wmin=1.0,wmax=16.,minhit=5,tol=0.35,vmin=0.03):
    """vmax deg/day; windows in minutes. returns list of index arrays"""
    ra0,de0=np.median(d.ra),np.median(d.dec)
    X=((d.ra.values-ra0+180)%360-180)*np.cos(np.radians(d.dec.values))*3600; Y=(d.dec.values-de0)*3600; T=(d.mjd.values-d.mjd.min())*1440.
    v=vmax*3600/1440 # arcsec/min
    R=v*wmax; tree=cKDTree(np.c_[X,Y,T*v]) # cone |dx|<=v dt
    vis=d.visit.values; used=np.zeros(len(d),bool); out=[]
    for i in range(len(d)):
        if used[i]: continue
        nb=np.array(tree.query_ball_point([X[i],Y[i],T[i]*v],R*1.42),int)
        nb=nb[(T[nb]>T[i])&(~used[nb])]
        if len(nb)<minhit-1: continue
        dt=T[nb]-T[i]; dx=X[nb]-X[i]; dy=Y[nb]-Y[i]; r=np.hypot(dx,dy)
        ok=(r<=v*dt)&(dt<=wmax); nb,dt,dx,dy,r=nb[ok],dt[ok],dx[ok],dy[ok],r[ok]
        s=np.where((dt>=wmin)&(r>1.0)&(r/dt>vmin*2.5))[0]
        if len(nb)<minhit-1 or len(s)==0: continue
        vx,vy=dx[s]/dt[s],dy[s]/dt[s]
        ex=dx[None]-vx[:,None]*dt[None]; ey=dy[None]-vy[:,None]*dt[None]
        lim=tol*(1.4+dt[None]/dt[s][:,None])
        hit=(np.hypot(ex,ey)<lim); cnt=hit.sum(1); b=np.argmax(cnt)
        if cnt[b]+1<minhit: continue
        mem=np.r_[i,nb[hit[b]]]
        # grow with polynomial over the night
        for it in range(8):
            t0=T[mem].mean(); deg=1 if np.ptp(T[mem])<12 else (2 if np.ptp(T[mem])<70 else 3)
            cx=np.polyfit(T[mem]-t0,X[mem],deg); cy=np.polyfit(T[mem]-t0,Y[mem],deg)
            lo,hi=T[mem].min(),T[mem].max(); sp=hi-lo
            m=(T>=lo-max(sp*.7,4))&(T<=hi+max(sp*.7,4))&~used
            res=np.hypot(X-np.polyval(cx,T-t0),Y-np.polyval(cy,T-t0)); rr=np.sqrt(np.median(res[mem]**2)) if len(mem)>4 else .3
            over=np.maximum(np.maximum(lo-T,T-hi),0)/max(sp,1)
            new=np.where(m&(res<np.maximum(0.6,3*rr)*(1+2.5*over)))[0]
            # one per visit
            o=np.argsort(res[new]); _,k=np.unique(vis[new][o],return_index=True); new=np.sort(new[o][k])
            if len(new)<minhit: break
            if len(new)==len(mem) and (new==np.sort(mem)).all(): break
            mem=new
        if len(mem)<minhit: continue
        used[mem]=True
        t0=T[mem].mean(); c1=np.polyfit(T[mem]-t0,X[mem],1); c2=np.polyfit(T[mem]-t0,Y[mem],1)
        rate=np.hypot(c1[0],c2[0])*1440/3600; pa=np.degrees(np.arctan2(c1[0],c2[0]))%360
        out.append(dict(mem=np.sort(mem),n=len(mem),rate=rate,pa=pa,span=np.ptp(T[mem]),ra=d.ra.values[mem].mean(),dec=d.dec.values[mem].mean(),mag=31.4-2.5*np.log10(np.median(np.abs(d.psfflux.values[mem]))),t0=d.mjd.values[mem].mean(),len=np.median(d.traillength.values[mem])))
    return out
if __name__=='__main__':
    import pickle
    from multiprocessing import Pool
    N=[61381,61382,61387,61388,61389,61390,61391,61392,61394,61395]
    def job(n):
        t=time.time(); d=load([f'al/n{n}.parquet',f'al/m{n}_cosmos.parquet'],(147.5,153,-.5,5)); L=link(d); pickle.dump((d,L),open(f'al/L{n}.pkl','wb')); return n,len(d),L,time.time()-t
    import multiprocessing as mp; mp.set_start_method('fork')
    with mp.Pool(6) as p:
        for n,nd,L,t in p.imap(job,N):
            print(f'== {n} dets {nd} tracks {len(L)}  ({t:.0f}s)')
            for l in sorted(L,key=lambda l:-l['rate'])[:14]: print(f"   n={l['n']:3d} rate={l['rate']:6.3f} deg/d pa={l['pa']:5.0f} span={l['span']:5.0f} min mag={l['mag']:.1f} RA {l['ra']:.4f} Dec {l['dec']:.4f} trail {l['len']:.2f}")
