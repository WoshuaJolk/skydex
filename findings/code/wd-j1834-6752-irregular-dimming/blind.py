"""Period-blind search and block-shift controls. Use blind_manifest.csv for the archive manifest."""
import csv,sys,zipfile,io,math,warnings,urllib.request
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from numba import njit
from astropy.io import fits
from astropy.wcs import WCS,FITSFixedWarning
warnings.simplefilter('ignore',FITSFixedWarning)
N=99

def extract(args):
    row,root=args
    path=root/f"{row['id']}_s{row['sector']}.zip"
    base=path.with_suffix('.npz')
    if base.exists():
        with np.load(base) as data: return len(data['t'])
    if not path.exists():
        url='https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={cutout_ra}&dec={cutout_dec}&y=11&x=11&units=px&sector={sector}&product=SPOC'.format(**row)
        with urllib.request.urlopen(url,timeout=180) as response:
            raw=response.read()
            if not zipfile.is_zipfile(io.BytesIO(raw)): raise ValueError('Archive response '+url)
            path.write_bytes(raw)
    with zipfile.ZipFile(path) as z:
        name,=[n for n in z.namelist() if n.endswith('.fits')]
        with fits.open(io.BytesIO(z.read(name))) as h:
            assert int(row['sector'])==h[0].header['SECTOR']
            if h[0].header['FFI_TYPE']!='SPOC' or abs(h[1].header['TIMEDEL']*86400-200)>1:
                return -1
            x,y=WCS(h[2].header).all_world2pix([[float(row['ra']), float(row['dec'])]],0)[0]
            if not (45<=h[1].header['1CRV5P']+x<=2092 and 1<=h[1].header['2CRV5P']+y<=2048):return -2
            t=h[1].data['TIME'].astype(float)
            F=h[1].data['FLUX'].astype(float)
            k=np.isfinite(t)&(h[1].data['QUALITY']==0)&np.isfinite(F).all((1,2))
            F,t=F[k],t[k]
    if len(t)<2000:return len(t)
    c=np.median(np.diff(t))
    yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]
    bg=np.median(F.reshape(len(F),-1),1)
    r=pd.Series(bg).rolling(301,center=True,min_periods=9).median().to_numpy()
    k=(abs(bg-r)<4*1.4826*np.median(abs(bg-r))+1)&(bg<np.percentile(bg,85))
    w=np.exp(-((xx-x)**2+(yy-y)**2)/2/.7**2)
    w=np.where(w>.05,w,0)
    w/=(w*w).sum()
    L=(F[k]*w).sum((1,2))
    L=L-pd.Series(L).rolling(int(.12/c)|1,center=True,min_periods=5).median().to_numpy()
    e=1.4826*np.median(abs(L-np.median(L)))
    ok=abs(L)<6*e
    if ok.sum()>=2000: np.savez(base,t=t[k][ok],y=L[ok],c=c,e=e)
    return int(ok.sum())

@njit(cache=True)
def peaks(t,y,power,step,width):
    # The original tessblind harmonic sum, 60 distinct seeds per width,
    # 13 nearby frequencies per seed, circular box refined to 1/4 width.
    start=math.ceil(1/step)
    stop=math.floor(24/step)+1
    ranks=np.zeros(stop-start)
    for j in range(start,stop):
        v=0.
        count=0
        for h in range(1,41):
            k=j*h
            if k>=(power.size-1)*.98 or k*step*width>=.75:break
            v+=max(power[k-1],power[k],power[k+1]) if h>3 else power[k]
            count+=1
        ranks[j-start]=(v-1.35*count)/math.sqrt(max(1,count))
    order=np.argsort(-ranks)
    seeds=np.zeros(60)
    best=np.zeros((60,2))
    n=0
    for i in order[:4000]:
        f=(i+start)*step
        found=False
        for j in range(n):
            if abs(f/seeds[j]-1)<.0007:
                found=True
                break
        if found: continue
        seeds[n]=f
        for dx in range(-6,7):
            fr=f+dx*.5*step
            if not (1<=fr<=24): continue
            bins=max(12,round(4/(width*fr)))
            k=max(1,round(width*fr*bins))
            D=np.zeros(bins)
            M=np.zeros(bins)
            for l in range(len(t)):
                z=t[l]*fr
                b=int((z-int(z))*bins)
                D[b]-=y[l]
                M[b]+=1
            for b in range(bins):
                w=0.
                s=0.
                for l in range(k):
                    r=b+l
                    if r>=bins:r-=bins
                    w+=M[r]
                    s+=D[r]
                if w<=0 or w>=len(t): continue
                score=s/math.sqrt(w*(1-w/len(t)))
                if score>best[n,0]:
                    best[n,0]=score
                    best[n,1]=1/fr
        n+=1
        if n==60: break
    return best[np.argsort(-best[:,0])[:25]]

def sector(job):
    row,root=job
    target=int(row['id'])
    s=int(row['sector'])
    result=root/f'{target}_s{s}_peaks.npy'
    if result.exists():return
    with np.load(root/f'{target}_s{s}.npz') as data:
        t,flux,c,e=(data[k] for k in ['t','y','c','e'])
    rng=np.random.default_rng([20261224,target,s])
    u=t-t[0]
    y=(flux-flux.mean())/e
    idx=np.rint(u/c).astype(int)
    size=2**int(np.ceil(np.log2(idx.max()*10)))
    x=np.zeros(size)
    edges=np.r_[0,np.flatnonzero(np.diff(u.astype(int)))+1,len(t)]
    draws=[]
    for j in range(N+1):
        z=y if not j else np.concatenate([np.roll(y[a:b],rng.integers(b-a)) for a,b in zip(edges,edges[1:])])
        x[idx]=z
        power=abs(np.fft.rfft(x))**2/(z.var()*len(z))
        draws.append(np.vstack([peaks(u,z,power,1/(size*c),d/1440) for d in [2,5]]))
    np.save(result,np.stack(draws))

def candidates(stack):
    # One vote per sector. The same star can trigger at many nearby periods.
    ix,jx=np.nonzero(stack[:,:,0]>=4)
    if len(set(ix))<2:return []
    score,p=stack[ix,jx].T
    out=[]
    for i in np.argsort(p):
        m=np.flatnonzero(abs(p/p[i]-1)<.0015)
        if len(m)<2:continue
        zs=np.zeros(len(stack))
        np.maximum.at(zs,ix[m],score[m])
        count=np.count_nonzero(zs)
        if count>=2:out.append((np.linalg.norm(zs),p[i],count))
    return sorted(out,reverse=True)

def run(manifest,root,output,workers):
    root.mkdir(exist_ok=True,parents=True)
    output.mkdir(exist_ok=True,parents=True)
    rows=list(csv.DictReader(manifest.open()))
    with ProcessPoolExecutor(workers) as pool:
        for row,k in zip(rows,pool.map(extract,[(r,root) for r in rows])):
            row['frames']=k
    df=pd.DataFrame(rows)
    keep=df[df.frames>=2000]
    ids=sorted(keep.id.value_counts().loc[lambda x:x>=2].index)
    keep=keep[keep.id.isin(ids)]
    df.to_csv(output/'blind_manifest.csv',index=False)
    print(len(ids),'targets',len(keep),'sectors',flush=True)
    # Compile once before starting workers.
    peaks(np.arange(20,dtype=float),np.ones(20),np.ones(128),.5,2/1440)
    with ProcessPoolExecutor(workers) as pool:
        for n,_ in enumerate(pool.map(sector,[(r,root) for r in keep.to_dict('records')])):
            if n%10==0: print('finished',n+1,flush=True)
    logs=[]
    for target in ids:
        stack=np.stack([np.load(root/f'{target}_s{s}_peaks.npy') for s in keep[keep.id==target].sector],axis=1)
        for trial,v in enumerate(stack):
            good=candidates(v)
            top=good[0] if good else (0.,np.nan,0)
            logs.append([target,trial,len(v),*top,' '.join(f'{p:.9f}' for z,p,k in good if z>=8)])
    out=pd.DataFrame(logs,columns=['source_id','round','sectors','best_score','best_period_d','voting_sectors','passing_periods_d'])
    out.to_csv(output/'blind_trials.csv',index=False,float_format='%.9f')
    print('passing counts',out.assign(passed=out.best_score>=8).groupby('round').passed.sum().value_counts().to_dict())
if __name__=='__main__':
    run(*map(Path,sys.argv[1:4]), int(sys.argv[4]) if len(sys.argv)>4 else 3)
