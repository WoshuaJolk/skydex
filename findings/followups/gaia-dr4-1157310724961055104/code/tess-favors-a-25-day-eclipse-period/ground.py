"""Reduce four Sky Patrol V3 exports and test the fixed Gaia/TESS prediction."""
from pathlib import Path
import sys,json
import numpy as np
import pandas as pd
from astropy.time import Time

D=Path(__file__).resolve().parent
P=25.62656
T=2459714.9889
refs=[1157316600476378368,1157310621881837056,1157316531756901376]
keys=['camera','image_num']

def load(path):
    a=pd.read_csv(path,comment='#')
    med=a.groupby(['camera','field','band']).flux.transform('median')
    a['norm']=a.flux/med
    a['err']=a.flux_err/med
    return a[a.quality==0].copy()

def reduce():
    a=load('asas_live.csv')
    cols=[]
    for i,sid in enumerate(refs):
        ref=load(f'ref_{sid}.csv')
        col=f'r{i}'
        cols.append(col)
        a=a.merge(ref[keys+['norm']].rename(columns={'norm':col}),on=keys,how='left',validate='1:1')
    a['reference']=a[cols].median(axis=1)
    a['nref']=a[cols].count(axis=1)
    a['t']=(a.bjd-2457000).round(6)
    a.sort_values('t')[['t','camera','image_num','band','detected','norm','err','nref','reference']].round(6).to_csv('ground.csv',index=False)

def epochs(a,mid=T-2457000,period=P,half=.035):
    # Each orbital cycle contributes one median, regardless of exposure count.
    delta=a.t-mid
    cycle=np.rint(delta/period).astype(int)
    offset=delta-period*cycle
    z=a.assign(cycle=cycle,dt=offset)
    return z[abs(offset)<=half]

def stats(b):
    f=b.groupby('cycle')
    y=f.norm.median()
    r=f.reference.median()
    rel=f.ratio.median()
    return dict(exposures=len(b),cycles=len(y),median=y.median(),reference=r.median(),
                ratio=rel.median(),below_1=int(sum(rel<1)),range=[y.min(),y.max()])

def controls(a,offset,half,n=2048):
    # Uniform time translations of the entire train. Skip both real candidate
    # dips and require at least seven sampled cycles in a comparison window.
    x=a.t.to_numpy()-(T-2457000)
    ref=a.ratio.to_numpy()
    real=stats(epochs(a,T-2457000+offset,P,half))
    trial=[]
    for h in np.arange(n)*P/n:
        if any(abs((h-m+P/2)%P-P/2)<.22 for m in (0,-16.584)): continue
        k=np.rint((x-h)/P).astype(int)
        hit=abs(x-h-k*P)<half
        if hit.sum()<7:continue
        c=k[hit]
        uniq=np.unique(c)
        if len(uniq)<7:continue
        z=ref[hit]
        trial.append(np.median([np.median(z[c==u]) for u in uniq]))
    return dict(actual=real['ratio'],grid=n,kept=len(trial),as_low=int(np.sum(np.array(trial)<=real['ratio'])),
                min=min(trial),median=np.median(trial))
def check():
    a=pd.read_csv(D/'ground.csv')
    a['ratio']=(a.norm/a.reference).where(a.nref>=2)
    clean=a[a.nref>=2]
    mid=T-2457000
    b=epochs(a)
    eb=pd.read_csv(D/'eb.csv').iloc[0]
    # Convert every Gaia catalog mid-eclipse time from TCB to TDB.
    ps=1/eb.frequency
    day=eb.reference_time+eb.derived_primary_ecl_phase*ps
    k=np.rint((a.t+1802.5-day)/ps).astype(int)
    short=Time(2455197.5+day+k*ps,format="jd",scale="tcb").tdb.jd-2457000
    brief=a.assign(cycle=k)[abs(a.t-short)<.035]
    table=b.groupby('cycle').agg(t=('t','mean'),n=('norm','size'),detected=('detected','sum'),
          flux=('norm','median'),reference=('reference','median'),ratio=('ratio','median')).reset_index()
    return dict(n=len(a),primary=stats(b),cycles=table.to_dict(orient='records'),
        detected_only=stats(b[b.detected==1]),single_camera_omitted={c:stats(b[b.camera!=c])['median'] for c in b.camera.unique()},
        short=stats(brief),secondary=stats(epochs(a,mid-16.584,P,.075)),
        primary_control=controls(clean,0,.035),secondary_control=controls(clean,-16.584,.075),
        sensitivity=[dict(period=p,half=h,result=stats(epochs(a,mid,p,h))) for p in [25.6265,25.62656,25.6266] for h in [.02,.035,.05]])
if __name__=='__main__':
    if '--reduce' in sys.argv:
        reduce()
    else:
        report=check()
        Path('ground.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
        for key in ['primary','detected_only','short','secondary','primary_control','secondary_control']:
            print(key,report[key])
