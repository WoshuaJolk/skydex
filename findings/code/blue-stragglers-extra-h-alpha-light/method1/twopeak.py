"""False two-peak rate of natplot.py's finder: quiet stars at native resolution + ONE Gaussian of the partner's strength (or pure extra light)."""
import numpy as np,pandas as pd
H=pd.read_parquet('data/ha4.parquet',columns=['TARGETID']); h=np.load('data/ha4.npz'); ix={t:i for i,t in enumerate(H.TARGETID)}; vg=h['vg']; PP=h['P']
def find(w,f,iv,vr,P,add=None,dil=0):
    v=(w/6564.61-1)*299792.458-vr; c=(np.abs(v)>1800)&(np.abs(v)<4500)&(iv>0); y=f/np.polyval(np.polyfit(v[c]/1e3,f[c],1),v/1e3)
    if dil: y=1-(1-y)*(1-dil)
    if add: y=y+add[0]/(add[1]*6564.61/299792.458*2.5066)*np.exp(-.5*((v-add[2])/add[1])**2)
    Q=np.interp(v,vg,P); s=np.convolve(y,[.25,.5,.25],'same'); D=s-Q; k=np.abs(v)<700; b=D[k]; vb=v[k]; er=np.median(1/np.sqrt(iv[c]))/np.median(f[c])*.61; pk=[i for i in range(1,len(b)-1) if b[i]>=b[i-1] and b[i]>b[i+1] and b[i]>4*er]; best=None
    for i in pk:
        for j in pk:
            if vb[j]-vb[i]>120:
                dip=min(b[i],b[j])-b[i:j+1].min()
                if dip>4*er and (best is None or min(b[i],b[j])>best[0]): best=(min(b[i],b[j]),vb[i],vb[j],dip/er)
    hw=vb[b>b.max()/2]; return best,hw.max()-hw.min()
def run(npz,meta,mk,lab):
    z=np.load(npz); I={t:i for i,t in enumerate(z['tid'])}; n=0; t=0; S=[]; F=[]
    for r in meta.itertuples():
        if r.TARGETID not in I: continue
        i=I[r.TARGETID]; add,dil=mk(r); b,fw=find(z['w'],z['f'][i].astype(float),z['v'][i].astype(float),r.VRAD,PP[ix[r.TARGETID]],add,dil); n+=1; F.append(fw)
        if b: t+=1; S.append(b[2]-b[1])
    print('%s: two peaks %d of %d; median separation %.0f; median FWHM measure %.0f'%(lab,t,n,np.median(S) if S else np.nan,np.median(F)))
A={int(x) for x in open('data/artefacts.txt').read().split()}
c=pd.read_csv('data/catalogue.csv'); c=c[c.em_desi].rename(columns={'vrad':'VRAD'}); run('data/nat4.npz',c,lambda r:(None,0),'emission stars (artefacts out)')
q=pd.read_csv('sceptic1/natctrl.csv'); r0=np.random.default_rng(5)
run('sceptic1/natctrl.npz',q,lambda r:(None,0),'quiet stars')
for fw in(150,250,330,450): run('sceptic1/natctrl.npz',q,lambda r:((r.E_mate,fw/2.355,r0.normal(0,30)),0),'quiet + one Gaussian FWHM %d'%fw)
for d in(.2,.4,.6): run('sceptic1/natctrl.npz',q,lambda r:(None,d),'quiet + extra light %.0f%%'%(100*d))
