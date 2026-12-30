"""How fast does J1021 turn? Its spectrum against the mean of 12 ordinary red dwarfs smeared by a spin of 0 to 300 km/s. Written by the second reader. Needs numpy. python spin.py exam | star"""
import numpy as np,sys,csv,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
c=299792.458; W=[(7000,7150),(7640,7760),(8140,8260),(8380,8480)]
R=np.genfromtxt('red-dwarf-spectra.csv',delimiter=',',names=True); n=R.dtype.names; T=np.array([R[n[0]],R['j1021'],R['j1021_weight']]); C=[np.array([R[n[0]],R[f'dwarf{i}'],R[f'dwarf{i}_weight']]) for i in range(12)]
V0=[float(r['sodium_speed']) for r in csv.DictReader(open('red-dwarf-speeds.csv'))]
dv=15.; lam=np.exp(np.arange(np.log(6900.),np.log(8650.),dv/c))
def kern(vs): # spin profile, limb darkening 0.6
    if vs<dv: return np.array([1.])
    n=int(np.ceil(vs/dv))+1; fine=np.arange(-n*20,n*20+1)*dv/20; x=np.clip(1-(fine/vs)**2,0,None); k=.8*np.sqrt(x)+np.pi*.3*x
    b=np.array([k[(fine>=(i-.5)*dv)&(fine<(i+.5)*dv)].sum() for i in range(-n,n+1)]); return b/b.sum()
tpl=[np.interp(lam,s[0]/(1+v/c),s[1]) for s,v in zip(C,V0)]; iv=[np.interp(lam,s[0]/(1+v/c),s[2]) for s,v in zip(C,V0)]
def mean(ids):
    out=np.ones(len(lam))
    for lo,hi in W:
        k=(lam>lo-20)&(lam<hi+20); a=[tpl[i][k]/np.median(tpl[i][k]) for i in ids]; w=[iv[i][k]*np.median(tpl[i][k])**2 for i in ids]; out[k]=np.sum(np.array(a)*w,0)/np.sum(w,0)
    return out
def chi(s,t,vels,spins):
    out=np.zeros((len(spins),len(vels)))
    for a,vs in enumerate(spins):
        g=np.convolve(t,kern(vs),'same')
        for b,v in enumerate(vels):
            for lo,hi in W:
                w0=s[0]/(1+v/c); k=(w0>lo)&(w0<hi)&(s[2]>0); x=(w0[k]-(lo+hi)/2)/((hi-lo)/2); m=np.interp(w0[k],lam,g); q=np.sqrt(s[2][k]); A=np.stack([m,m*x,m*x*x],1)*q[:,None]; y=s[1][k]*q; r=A@np.linalg.lstsq(A,y,rcond=None)[0]-y; out[a,b]+=r@r
    return out
def measure(s,t,v0):
    sp=np.arange(0,301,10.); ve=v0+np.arange(-60,61,10.); h=chi(s,t,ve,sp); j=np.unravel_index(h.argmin(),h.shape); return sp[j[0]],ve[j[1]],h.min(),h.min(1),sp
sig=np.where(T[2]>0,1/np.sqrt(np.maximum(T[2],1e-9)),0); red=(T[0]>7000)&(T[0]<8500)&(T[2]>0); rng=np.random.default_rng(23)
if 'exam' in sys.argv:
    ok=n=0
    for vs in (0,100,200):
        got=[]
        for i in list(range(12))*3:
            g=np.convolve(tpl[i],kern(vs),'same'); f=np.interp(T[0]/(1+383./c),lam,g); s=np.array([T[0],f*np.median(T[1][red])/np.median(f[red])+rng.normal(0,1,len(f))*sig,T[2]]); r=measure(s,mean([j for j in range(12) if j!=i]),383.); got.append(r[0]); n+=1; ok+=min((0,100,200),key=lambda q:abs(q-r[0]))==vs
        print('smeared by %d: found %.0f in the middle, 68 of 100 between %.0f and %.0f'%(vs,np.median(got),*np.percentile(got,[16,84])),flush=True)
    print('nearest to the right one: %d of %d'%(ok,n))
if 'star' in sys.argv:
    r=measure(T,mean(range(12)),383.); n=sum(((T[0]/(1+383/c)>lo)&(T[0]/(1+383/c)<hi)&(T[2]>0)).sum() for lo,hi in W); k=r[2]/n; print('J1021: smeared by %.0f km/s, speed %+.0f, chi2 %.0f for %d points'%(*r[:3],n)); print('worse than the best by (chi2, scaled):',{int(a):round(float((b-r[2])/k),1) for a,b in zip(r[4],r[3]) if a%20==0})
    print('the ordinary stars themselves:',[int(measure(C[i],mean([j for j in range(12) if j!=i]),V0[i])[0]) for i in range(12)])
