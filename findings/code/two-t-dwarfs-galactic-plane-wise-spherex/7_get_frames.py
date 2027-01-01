import json,sys,numpy as np,concurrent.futures as cf,urllib.request as U,os,pandas as pd
sys.path.insert(0,'work'); from find import hdr,B,R
from astropy.coordinates import SkyCoord,BarycentricTrueEcliptic as E
import astropy.units as u
H=json.load(open('work/H.json')); k=list(H); v=np.array([H[x][:3] for x in k],float)
c=SkyCoord(v[:,0],v[:,1],unit='deg')
ce=c.transform_to(E())
T={'J1351':(207.827,-55.051),'J2320':(350.052,65.963)}
ex=cf.ThreadPoolExecutor(24); L=[]
for n,(a,d) in T.items():
    t=SkyCoord(a,d,unit='deg'); te=t.transform_to(E())
    dl=((ce.lon-te.lon).wrap_at(180*u.deg).deg)
    # scan half-orbits keep roughly constant lon between poles
    cand=[i for i in range(len(k)) if abs(dl[i])<1.5 or (abs(ce.lat[i].deg)>75 and abs(dl[i])<5)]
    def track(i):
        s=k[i]; f0=int(H[s][3].split('/')[-2]); best=None
        seen={}
        f=f0
        for _ in range(7):
            h=hdr(s,f); 
            if not h: break
            p=SkyCoord(h[0],h[1],unit='deg'); seen[f]=p.separation(t).deg
            if len(seen)==1:
                h2=hdr(s,f+4); 
                if not h2: break
                l1=p.transform_to(E()).lat.deg; l2=SkyCoord(h2[0],h2[1],unit='deg').transform_to(E()).lat.deg
                r=(l2-l1)/4
            l=p.transform_to(E()).lat.deg
            st=round((te.lat.deg-l)/r)
            if st==0: break
            f+=st
        out=[]
        for g in range(f-1,f+2):
            h=hdr(s,g)
            if h:
                p=SkyCoord(h[0],h[1],unit='deg')
                if p.separation(t).deg<.42: out.append((h[3],h[2],p.separation(t).deg))
        return out
    fr=[x for o in ex.map(track,cand) for x in o]
    print(n,'2010 cand',len(cand),'frames',len(fr),sorted({int(x[1]) for x in fr}))
    L+=[(n,2010,x[0],x[1]) for x in fr]
    for r in pd.read_csv(f'work/{n}_11.csv').itertuples():
        s=r.scan_id; L.append((n,2024,f'{B}wise/neowiser/images/p1bm_frm/{s[-2:]}/{s}/{int(r.frame_num):03d}/{s}{int(r.frame_num):03d}-w2-int-1b.fits',r.mjd))
def dl(x):
    for w in('w1','w2'):
        u_=x[2].replace('-w2-','-'+w+'-'); p='work/f/'+u_.split('/')[-1]
        if not os.path.exists(p):
            try: open(p,'wb').write(U.urlopen(u_,timeout=90).read())
            except Exception as e: print(u_,e); return None
    return x
os.makedirs('work/f',exist_ok=True)
L=[x for x in ex.map(dl,L) if x]
pd.DataFrame(L,columns=['n','y','u','mjd']).to_csv('work/frames.csv',index=False); print(pd.DataFrame(L).groupby([0,1]).size())
