# join night-tracks of one object, add its loose dots on other nights, fit the distance
import sys,glob,re,pickle; import numpy as np,pandas as pd,multiprocessing as mp
from farfit import FF,obspos,GM; import one
S=3600.; NI=sorted(int(re.search(r'n(\d+)',f)[1]) for f in glob.glob('yr/n*.parquet'))
def pred(F,y,t,O=None):
    T=t-F.t0; X0,V=y[:3],y[3:]; r3=np.linalg.norm(X0)**3; Q=X0+V*T[:,None]-.5*GM*X0/r3*(T**2)[:,None]-GM*V/r3*(T**3)[:,None]/6-(obspos(t) if O is None else O); return np.degrees(np.arctan2(Q[:,1],Q[:,0]))%360,np.degrees(np.arcsin(Q[:,2]/np.linalg.norm(Q,axis=1)))
def mk(A): return FF(A.mjd.values,A.ra.values,A.dec.values,np.full(len(A),.12),obspos(A.mjd.values))
def best(F,zs=np.geomspace(20,400,200)):
    sc=F.scan(zs); ok=sc[sc.u<1]; ok=ok if len(ok) else sc; m=ok.loc[ok.c.idxmin()]; k=max(1,m.c/max(1,2*len(F.t)-5)); rg=ok[ok.c<m.c+6*k]; return m.z,m.c/max(1,2*len(F.t)-5),rg.z.min(),rg.z.max(),rg.z.values
def grow(a):
    key,ids,mag,ra,dec,t0=a; near=[]
    for n in NI:
        if abs(n+.8-t0)>32: continue
        d=one.load(f'yr/n{n}.parquet')
        if d is None: continue
        d=d[(np.abs(d.dec-dec)<1.1)&(np.abs((d.ra-ra+180)%360-180)*np.cos(np.radians(dec))<1.1)]; d=d.assign(night=n); near.append(d[['ra','dec','mjd','mag','visit','measurement_id','night']])
    D=pd.concat(near,ignore_index=True); A=D[D.measurement_id.isin(ids)]
    for it in range(8):
        F=mk(A); z,c,z1,z2,rg=best(F); W=[np.nan]; got=[A]; lo,hi=A.mjd.min(),A.mjd.max(); reach=3+1.5*(hi-lo)+ (4 if it>3 else 0); C=D[(D.mjd>lo-reach)&(D.mjd<hi+reach)&(np.abs(D.mag-mag)<1.1)&~D.measurement_id.isin(A.measurement_id)]
        if not len(C): break
        zz=np.unique(np.r_[z,z1,z2,rg[::max(1,len(rg)//12)]]); bst=np.full(len(C),9e9)
        for q in zz:
            y=F.solve(q)[4]; r,e=pred(F,y,C.mjd.values); bst=np.minimum(bst,np.hypot(((C.ra.values-r+180)%360-180)*np.cos(np.radians(dec)),C.dec.values-e)*S)
        Th=(A.mjd.values-A.mjd.mean())*24; sv=.13/max(np.sqrt(np.sum(Th**2)),1e-3); tol=np.minimum(.6+2.5*sv*np.abs(C.mjd.values-A.mjd.mean())*24,4.); near_=np.minimum(np.abs(C.mjd.values-lo),np.abs(C.mjd.values-hi)); m_=bst<tol; first=near_[m_].min()+.6 if m_.any() else 0; E=C[m_&(near_<=first)]
        if not len(E): 
            if it>4: break
            continue
        B=pd.concat([A,E]).sort_values('mjd'); 
        for _ in range(6):
            F=mk(B); z=best(F)[0]; _,_,ex,ey,_=F.solve(z); e=np.hypot(ex,ey); bad=e>max(.45,3*np.median(e))
            if not bad.any() or len(B)<4: break
            B=B[~((e==e.max()))]
        if len(B)<=len(A): break
        A=B.drop_duplicates('visit')
    F=mk(A); z,c,z1,z2,_=best(F); _,u,ex,ey,y=F.solve(z); rh=np.linalg.norm(y[:3]); m=A.mag.median()
    return dict(key=key,nn=A.night.nunique(),dots=len(A),arc=np.ptp(A.mjd),t=A.mjd.iloc[len(A)//2],ra=A.ra.iloc[len(A)//2],dec=A.dec.iloc[len(A)//2],z=z,z1=z1,z2=z2,rh=rh,chi=c,rms=np.sqrt(np.mean(ex**2+ey**2)),mag=m,H=m-5*np.log10(z*rh),nights=' '.join(f'{k}:{v}' for k,v in A.groupby('night').size().items())),A
def linkpairs(T):
    # tracks on different nights that one bound orbit fits
    from itertools import combinations
    t=T.t.values; par=list(range(len(T)))
    def root(x):
        while par[x]!=x: x=par[x]
        return x
    cd=np.cos(np.radians(T.dec.values)); n=0
    for i,j in combinations(range(len(T)),2):
        dt=(t[j]-t[i])*24
        if T.night.iloc[i]==T.night.iloc[j] or abs(dt)>24*25: continue
        dx=((T.ra.iloc[j]-T.ra.iloc[i]+180)%360-180)*cd[i]*S; dy=(T.dec.iloc[j]-T.dec.iloc[i])*S
        if np.hypot(dx-T.vx.iloc[i]*dt,dy-T.vy.iloc[i]*dt)>.45*np.hypot(T.vx.iloc[i],T.vy.iloc[i])*abs(dt)+3*T.sn.iloc[i]*abs(dt)+5 or abs(T.mag.iloc[i]-T.mag.iloc[j])>1: continue
        A=pd.concat([DOT[T.night.iloc[k]].loc[lambda d,k=k:d.measurement_id.isin(T.ids.iloc[k])] for k in (i,j)]).sort_values('mjd'); F=mk(A); z,c,*_=best(F); _,u,ex,ey,_=F.solve(z)
        if c<1.6 and u<1 and np.hypot(ex,ey).max()<.6: par[root(j)]=root(i); n+=1
    return [root(i) for i in range(len(T))],n
if __name__=='__main__':
    G=pd.read_pickle('trk1.pkl'); f=G[(G.rms<.3)&((G.zmin>26)|((G.zb>27)&(G.nd>=3)&(G.sig>8)))].sort_values('nd',ascending=False).reset_index(drop=True); DOT={n:one.load(f'yr/n{n}.parquet') for n in f.night.unique()}; f['g'],n=linkpairs(f); J=[(k,sum(q.ids.tolist(),[]),q.mag.median(),q.ra.iloc[0],q.dec.iloc[0],q.t.mean()) for k,q in f.groupby('g')]; print(len(f),'tracks,',n,'joins,',len(J),'groups to follow',flush=True)
    with mp.get_context('spawn').Pool(5) as p: R=p.map(grow,J,chunksize=1)
    o=pd.DataFrame([r for r,_ in R]); used=[];keep=[]
    for i in o.sort_values(['nn','dots'],ascending=False).index:
        s=set(R[i][1].measurement_id)
        if any(len(s&q)>=2 for q in used): continue
        used.append(s); keep.append(i)
    o=o.loc[keep].sort_values('H').reset_index(drop=True); pickle.dump((o,{r['key']:A for r,A in R}),open('chase.pkl','wb')); o['D']=1329/np.sqrt(.12)*10**(-o.H/5); o.to_pickle('objs.pkl'); pd.set_option('display.width',250); print(len(o),'separate objects'); print(o[['nn','dots','arc','ra','dec','z','z1','z2','chi','rms','mag','H','D','nights']].round(2).head(int(sys.argv[1]) if len(sys.argv)>1 else 40).to_string())
