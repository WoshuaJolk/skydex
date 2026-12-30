"""Reproduce the measurements with Python 3, NumPy, SciPy and Astropy."""
import csv
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

root=Path(__file__).resolve().parent
cat=list(csv.DictReader((root/'catalog.csv').read_text().splitlines()))
def read(k,b):
    t,y,e,g=np.loadtxt(root/f'{k}_{b}.csv',delimiter=',',skiprows=1).T
    return t,y,e,g
def basis(t,fs):
    return np.column_stack([fn(2*np.pi*t*f) for f in fs for fn in [np.sin,np.cos]])
def offsets(g):
    return (g[:,None]==np.unique(g)).astype(float)
def project(a,X):
    return a-X@np.linalg.lstsq(X,a,rcond=None)[0]
def scan(data,lo,hi):
    t,y,e,g=data
    t=t-t.min()
    X=offsets(g)/e[:,None]
    z=project(y/e,X)
    span=np.ptp(t)
    step=1/(8*span)
    ls=LombScargle(t,z*e,e)
    # Retain the best local maxima, then refit offsets at each frequency.
    def chi(f):
        r=project(z,np.column_stack([X,basis(t,[f])/e[:,None]]))
        return r@r
    if len(np.unique(g))>1:
        # For multi-object-ID fits, project out a separate mean for each
        # ID on the entire grid, including from both trial basis vectors.
        q=np.linalg.qr(X)[0]
        best=(-1.,None)
        for start in range(0,int((hi-lo)/step)+1,2048):
            freq=lo+step*(start+np.arange(2048))
            freq=freq[freq<=hi]
            ang=(2*np.pi*freq[:,None])*t
            c=np.cos(ang)/e
            s=np.sin(ang)/e
            c-=(c@q)@q.T
            s-=(s@q)@q.T
            cc,ss,cs=[np.sum(a*b,axis=1) for a,b in [(c,c),(s,s),(c,s)]]
            cy,sy=c@z,s@z
            p=(ss*cy**2+cc*sy**2-2*cs*cy*sy)/(cc*ss-cs**2)
            i=np.argmax(p)
            best=max(best,(p[i],freq[i]))
        opt=minimize_scalar(lambda x:chi(best[1]+x*step),bounds=(-1.3,1.3),method='bounded')
        return best[1]+step*opt.x,1-opt.fun/(z@z)
    peaks=[]
    for start in range(0,int((hi-lo)/step)+1,120000):
        freq=lo+step*(start+np.arange(120000))
        freq=freq[freq<=hi]
        if len(freq)<4:continue
        p=ls.power(freq,method='fast',assume_regular_frequency=True)
        m=np.flatnonzero((p>=np.r_[0,p[:-1]])&(p>=np.r_[p[1:],0]))
        peaks.extend((p[j],freq[j]) for j in m[np.argsort(p[m])[-25:]])
    best=min((chi(f),f) for _,f in sorted(peaks,reverse=True)[:80])[1]
    opt=minimize_scalar(lambda x:chi(best+x*step),bounds=(-1.3,1.3),method='bounded')
    f=best+step*opt.x
    return f,1-opt.fun/(z@z)
def holdout(data,fs):
    t,y,e,g=data
    X=offsets(g)/e[:,None]
    z=project(y/e,X)
    A=project(basis(t,fs)/e[:,None],X)
    def score(B):
        loss=[]
        for v in np.unique(g):
            test=g==v
            if test.sum()<2:continue
            b=np.linalg.lstsq(B[~test],z[~test],rcond=None)[0]
            loss.append(np.sum((z[test]-B[test]@b)**2))
        return np.array(loss)
    a=score(A[:,:-2]); b=score(A)
    return 1-b.sum()/a.sum(),sum(b<a),len(b)
def conditional(data,fs):
    # Fixed-frequency null. Independent Gaussian noise after projecting out
    # group offsets and earlier sinusoids. This omits selection and red noise.
    t,y,e,g=data
    X=offsets(g)
    if len(fs)>1:X=np.column_stack([X,basis(t,fs[:-1])])
    X=X/e[:,None]
    z=project(y/e,X)
    A=project(basis(t,fs[-1:])/e[:,None],X)
    Q=np.linalg.qr(A)[0]
    gain=np.sum((Q.T@z)**2)/(z@z)
    rng=np.random.default_rng(721)
    sim=rng.beta(1,(len(z)-X.shape[1]-2)/2,10000)
    return gain,int(sum(sim>=gain)),2*np.linalg.norm(np.linalg.lstsq(A,z,rcond=None)[0])
def run():
    for r in cat:
        k=r['key']
        fs=[float(r['trial_cpd'])]+[float(x) for x in r['additional_cpd'].split('|') if x]
        print(r['gaia'],'trial minutes',np.round(1440/np.array(fs),7))
        bands={b:read(k,b) for b in ['Gaia','ztfg','z','r'] if (root/f'{k}_{b}.csv').exists()}
        wd=(root/'sectors.csv').exists()
        if wd and 'ztfg' in bands:
            bands['joint']=np.hstack([bands['ztfg'],bands['r']])
        for b,data in bands.items():
            gain,null,pp=conditional(data,fs)
            print(f'{k} {b} N={len(data[0])} incremental_power={gain:.4f} conditional_null_exceedances={null}/10000 last_term_pp={pp:.4f}',end=' ')
            if len(fs)>1:
                red,wins,n=holdout(data,fs)
                print(f'holdout_gain={red:.2%} improved={wins}/{n}')
                if b=='Gaia':
                    keep=data[2]<500
                    print('Excluding visits with error >= 500 mmag',keep.sum(),holdout(np.array(data)[:,keep],fs))
            else:
                lo,hi=((8,24) if k=='b' else (24,720)) if wd else (144,720)
                f,p=scan(data,lo,hi)
                print(f'peak={86400/f:.6f} s {1440/f:.7f} min power={p:.4f}',flush=True)
                if b=='Gaia' and not wd:
                    print('Gaia halves (s)',[round(86400/scan(x,lo,hi)[0],5) for x in np.array_split(np.array(data),2,axis=1)],flush=True)
    if (root/'sectors.csv').exists():
        rows=list(csv.DictReader((root/'sectors.csv').read_text().splitlines()))
        print('TESS positive real components',sum(float(r['real'])>0 for r in rows),'of',len(rows))
if __name__=='__main__':run()

if __name__ == '__main__':
    import runpy
    from pathlib import Path
    runpy.run_path(str(Path(__file__).with_name('verify1302.py')), run_name='__main__')
