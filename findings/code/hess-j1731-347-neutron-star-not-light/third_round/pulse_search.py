# search.py: power spectra of all sets and bands, largest powers per range, same-frequency stack
import os; os.environ['OMP_NUM_THREADS']='1'
import numpy as np,scipy.fft as sf,json,time
from scipy.stats import chi2
P='work/pulse/'; Z=np.load(P+'lists.npz',allow_pickle=True); I={(r[0],r[1]):r for r in Z['info']}
CF=dict(pn14=(.00567184/2,27),pn12=(.001,26),cc10=(.00285/3,27),pn07=(.07336496/4,22),pn13a=(.07336496/4,23),pn13b=(.07336496/4,23))   # bin, log2 of length
RG=dict(A=(1/.0114,200.),B=(1/.15,1/.0114),C=(1.,1/.15),D=(.01,1.)); FM=dict(pn14=1/.0114,pn12=200.,cc10=1/.0057,pn07=1/.15,pn13a=1/.15,pn13b=1/.15)
BN=('0.5-8','1-2','2-5')
def power(k,i,t=None):
    dt,n=CF[k]; n=2**n; t=Z[f'{k}_{i}'] if t is None else t; x=np.bincount(((t-t[0])/dt).astype(np.int64),minlength=n).astype(np.float32); F=sf.rfft(x,overwrite_x=True); df=1/(n*dt); m=int(FM[k]/df)+2; p=2*np.abs(F[:m])**2/len(t); return p,df
if __name__=='__main__':
    res=[]; st={}
    for i in range(3):
        S=None
        for k in ('pn14','pn12','cc10','pn13a','pn13b','pn07'):
            t0=time.time(); p,df=power(k,i); N,B,sp=I[k,i][2],I[k,i][3],I[k,i][6]
            for r,(a,b) in RG.items():
                b2=min(b,FM[k]); ja,jb=int(np.ceil(a/df)),int(b2/df)
                if b2<=a*1.0001: continue
                q=p[ja:jb+1]; j=q.argsort()[-3:][::-1]; nt=(b2-a)*sp*1.5; pm=float(q[j[0]]); ch=-np.expm1(nt*np.log1p(-np.exp(-pm/2))); res.append(dict(set=k,band=BN[i],range=r,N=int(N),B=float(B),span=float(sp),Pmax=pm,f=float((ja+j[0])*df),trials=nt,chance=float(ch),mean=float(q.mean()),top=[(float((ja+x)*df),float(q[x])) for x in j]))
                print(k,BN[i],r,'max %.1f at %.6f Hz (P %.6g s) trials %.3g chance %.3g mean %.3f'%(pm,res[-1]['f'],1/res[-1]['f'],nt,ch,q.mean()),flush=True)
            if k in('pn14','pn12','cc10'): st[k]=(p.astype(np.float32),df)
            elif i>=0: st[k]=(p.astype(np.float32),df)
        # stack at the same frequency
        for r,(a,b) in RG.items():
            ks=[k for k in st if FM[k]>a*1.0001]; d=st['pn14'][1] if r!='A' else st['cc10'][1]; b2=min(b,FM['cc10']) if r=='A' else b; mx=[]
            for lo in np.arange(a,b2,5.):
                f=np.arange(int(np.ceil(lo/d)),int(min(lo+5,b2)/d)+1)*d; s=0
                for k in ks: s=s+st[k][0][np.round(f/st[k][1]).astype(int)]
                j=s.argmax(); mx.append((float(s[j]),float(f[j])))
            s,f=max(mx); spm=max(I[k,i][6] for k in ks); nt=(b2-a)*spm*3; ch=min(1,nt*chi2.sf(s,2*len(ks))); res.append(dict(set='stack',band=BN[i],range=r,sets=ks,Pmax=s,f=f,trials=nt,chance=ch)); print('STACK',BN[i],r,ks,'%.1f at %.6f chance %.3g'%(s,f,ch),flush=True)
        json.dump(res,open(P+'search.json','w'),indent=0)
