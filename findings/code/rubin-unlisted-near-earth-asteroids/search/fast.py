import pickle,numpy as np,pandas as pd
from kep import *
done=pickle.load(open('done.pkl','rb')); from linkall import loadn
rows=[]
for n,L in done.items():
    L=[l for l in L if l['rate']>.4 and l['span']>4]
    if not L: continue
    d=loadn(n).set_index('measurement_id'); d=d[~d.index.duplicated()]
    L=sorted(L,key=lambda l:-l['n']); G=[]
    def fitp(ids):
        g=d.loc[ids]; T=(g.mjd.values-n)*1440; t0=T.mean(); a0,b0=g.ra.mean(),g.dec.mean(); X=(g.ra.values-a0)*np.cos(np.radians(b0))*3600; Y=(g.dec.values-b0)*3600; k=1 if np.ptp(T)<12 else (2 if np.ptp(T)<70 else 3)
        cx,cy=np.polyfit(T-t0,X,k),np.polyfit(T-t0,Y,k); return dict(T=T,t0=t0,a0=a0,b0=b0,cx=cx,cy=cy,rms=np.sqrt(np.mean((X-np.polyval(cx,T-t0))**2+(Y-np.polyval(cy,T-t0))**2)),vx=cx[-2]*.4,vy=cy[-2]*.4)
    for l in L:
        p=fitp(l['ids']); hit=False
        for g in G:
            q=g['p']
            if np.hypot(p['vx']-q['vx'],p['vy']-q['vy'])>.15*np.hypot(q['vx'],q['vy']): continue
            dt=p['t0']-q['t0']; vx=(p['vx']+q['vx'])/2/.4; vy=(p['vy']+q['vy'])/2/.4
            ex=(p['a0']-q['a0'])*np.cos(np.radians(q['b0']))*3600-vx*dt; ey=(p['b0']-q['b0'])*3600-vy*dt
            if np.hypot(ex,ey)<3+.25*abs(dt): g['ids']=list(dict.fromkeys(g['ids']+l['ids'])); g['p']=fitp(g['ids']); hit=True; break
        if not hit: G.append(dict(ids=list(l['ids']),p=p,field=l['field'],nvis=l['nvis']))
    for g in G:
        p=g['p']; e=d.loc[g['ids']]; rows.append(dict(night=n,n=len(g['ids']),t=n+p['t0']/1440,ra=p['a0']+p['cx'][-1]/3600/np.cos(np.radians(p['b0'])),dec=p['b0']+p['cy'][-1]/3600,vx=p['vx'],vy=p['vy'],rate=np.hypot(p['vx'],p['vy']),pa=np.degrees(np.arctan2(p['vx'],p['vy']))%360,span=np.ptp(p['T']),rms=p['rms'],mag=31.4-2.5*np.log10(np.median(e.psfflux)),rel=e.reliability.median(),field=g['field'],nvis=g['nvis'],ids=g['ids']))
f=pd.DataFrame(rows); f=f[(f.rate>.45)&(f.rms<.45)].sort_values(['night','ra']).reset_index(drop=True); print('fast tracks',len(f),'nights',f.night.nunique())
N=pd.read_parquet('neo.parquet').dropna(subset=['e','q','tp','i','om','w']).reset_index(drop=True); K=[]
for _,r in f.iterrows():
    a0,b0,D=radec(N,r.t-.02); a1,b1,_=radec(N,r.t+.02); s=np.hypot(((a0-r.ra+180)%360-180)*np.cos(np.radians(r.dec)),b0-r.dec); vx=((a1-a0+180)%360-180)/.04*np.cos(np.radians(b0)); vy=(b1-b0)/.04; dv=np.hypot(vx-r.vx,vy-r.vy)/r.rate
    m=np.where((s<2.5)&(dv<.2)&(N.H.values+5*np.log10(D)<r.mag+3))[0]; m=m[np.argsort(s[m]+6*dv[m])][:2]; K.append('; '.join(f"{N.pdes[j]} {s[j]:.2f}d/{dv[j]:.2f}" for j in m))
f['known']=K; f.to_pickle('fast.pkl'); print('no NASA match:',(f.known=='').sum()); print(f.groupby('night').agg(n=('n','size'),unk=('known',lambda k:(k=='').sum())).T.to_string())
print(f[f.known==''].drop(columns=['ids','known','vx','vy','rms']).round(3).to_string())
