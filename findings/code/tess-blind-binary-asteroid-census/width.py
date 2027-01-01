import os
import sys,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..')
import esearch as E, rep
res={json.load(open(f))['num']:json.load(open(f)) for f in glob.glob('../ground16/res_*.json')}
out={}
for num,R in res.items():
    P=R['P_T']/24; ws=[]
    for fn in sorted(glob.glob(f'../lc/{num}_s*.npz')):
        try: d=rep.prep(fn,num)
        except Exception: d=None
        if d is None: continue
        t,r=d[0],d[1]
        if (t.max()-t.min())<3*P: continue
        b=((t/P)%1*80).astype(int); prof=np.array([r[b==k].mean() if (b==k).sum()>2 else np.nan for k in range(80)])
        ok=np.isfinite(prof)
        if ok.sum()<60: continue
        prof=np.interp(np.arange(80),np.arange(80)[ok],prof[ok],period=80)
        sm=(np.roll(prof,1)+prof+np.roll(prof,-1))/3; base=np.median(sm); i=int(np.argmax(sm)); h=base+0.5*(sm[i]-base)
        w=1; j=i+1
        while sm[j%80]>=h and w<80: w+=1; j+=1
        j=i-1
        while sm[j%80]>=h and w<80: w+=1; j-=1
        ws.append((fn.split('_s')[-1][:-4],round(w/80,4)))
    med=float(np.median([x[1] for x in ws])) if ws else None
    out[num]=dict(name=R['name'],grp=R['grp'],P_T=R['P_T'],survey_pass=R['PASS'],sectors=ws,median_width=med,NARROW=(med is not None and med<=0.15))
json.dump(out,open('width_results.json','w'),indent=1)
for g in ('unexplained','known','impostor'):
    print('==',g)
    for x in sorted([x for x in out.values() if x['grp']==g],key=lambda x:(x['median_width'] or 9)):
        print(f"  {x['name'][:24]:24s} P {x['P_T']:6.2f} width {x['median_width']} {'NARROW' if x['NARROW'] else '-'} survey {'pass' if x['survey_pass'] else '-'} {x['sectors']}")
