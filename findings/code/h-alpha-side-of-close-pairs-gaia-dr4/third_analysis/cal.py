import sys; sys.path.insert(0,'scripts')
from common import *; from model import *
import pandas as pd,glob,re,os
P=pd.read_csv('raw/calpairs.csv'); SC=pd.read_csv('raw/scan_ctrl.csv')
for f in sorted(glob.glob('raw/ctrl_*.parquet')):
    fid=int(re.search(r'(\d+)',f).group(1))
    for r in P[(P.file==fid)&(P.ga<12.6)&(P.gb-P.ga<1.8)].itertuples():
        for star,pa in ((r.a,r.pa),(r.b,(r.pa+180)%360)):
            try: o=clean(loadc(star,f))
            except Exception as ex: continue
            if len(o['th'])<35: continue
            R=template(o); D=r.rho*1000/58.9*np.cos(np.radians(pa-o['th'])); c0=disent(o,R,None)[0]; q=[]
            for s in (-1.2,-1,-.8,.8,1,1.2): q.append(disent(o,R,s*D)[0])
            D9=r.rho*1000/58.9*np.sin(np.radians(pa-o['th'])); t=[disent(o,R,s*D9)[0] for s in (-1,1)]
            print(star,'A' if star==r.a else 'B','G %.1f/%.1f rho %.2f pa %.0f n %d'%(r.ga,r.gb,r.rho,pa,len(o['th'])),'one %.0f'%c0,'s=-1.2,-1,-.8:',np.round(q[:3]).astype(int),'+.8,1,1.2:',np.round(q[3:]).astype(int),'turned:',np.round(t).astype(int),flush=True)
