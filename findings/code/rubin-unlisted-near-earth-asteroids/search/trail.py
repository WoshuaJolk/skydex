# independent check: do the measured streak angles of each object's dots line up with its motion?
import numpy as np,pandas as pd; from linkall import loadn
f=pd.read_pickle('fast3.pkl'); o=pd.read_pickle('orbits.pkl'); G=o[(o.pneo>.99)].grp.tolist()
for g in G:
    out=[]
    for _,r in f[f.grp==g].iterrows():
        d=loadn(r.night); d=d[d.measurement_id.isin(r.ids)&d.traillength.notna()]; 
        if len(d)<3: continue
        da=(d.trailangle.values-r.pa+90)%180-90; exp=r.rate*3600/2880
        z=np.exp(2j*np.radians(da)).mean(); out.append(f"night {r.night}: {len(d)} streaks, expected length {exp:.2f}\", measured {d.traillength.median():.2f}\", mean angle off {np.degrees(np.angle(z))/2:+.0f} deg, alignment {abs(z):.2f} (chance {1/np.sqrt(len(d)):.2f})")
    print(g,' | '.join(out) or 'no streak data')
