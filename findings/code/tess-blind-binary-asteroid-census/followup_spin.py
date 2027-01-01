import os
import sys,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..')
import esearch as E
res={json.load(open(f))['num']:json.load(open(f)) for f in glob.glob('res_*.json')}
out={}
for num,R in res.items():
    if not R['PASS']: continue
    sp=[]
    for fn in sorted(glob.glob(f'../lc/{num}_s*.npz')):
        L=E.load(fn)
        if L is None: continue
        t,m,c=L; k=E.trim_edges(t,m)&E.calm(t,m); t,m=t[k],m[k]
        if len(t)<200: continue
        m=E.detrend(t,m); P=R['P_T']/24
        if (t.max()-t.min())<2*P: continue
        s,(f,wd)=E.pair_stat(t,m-np.median(m),P,E.robust_sd(m),1.0,widths=(0.05,0.08))
        ph=(t/P)%1; keep=(np.abs(((ph-f+.5)%1)-.5)>0.08)&(np.abs(((ph-f-.5+.5)%1)-.5)>0.08)
        Ps,_=E.spin_fit(t[keep],m[keep])
        sp.append((fn.split('_s')[-1][:-4],round(float(Ps),4)))
    fast=[x for x in sp if 2.0<=x[1]<=4.5]
    ok=False
    for i in range(len(fast)):
        for j in range(i+1,len(fast)):
            a,b=fast[i][1],fast[j][1]
            if any(abs(a/(b*k)-1)<0.01 for k in (0.5,1,2)): ok=True
    out[num]=dict(name=R['name'],grp=R['grp'],sectors=sp,FAST=ok)
    print(R['grp'][:5],R['name'][:24],sp,'FAST' if ok else '-',flush=True)
json.dump(out,open('spin_results.json','w'),indent=1)
