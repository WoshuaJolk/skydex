"""Speed of the carbon monoxide from the band alone (4.46 to 4.56 microns cut out) against the speed of the sharp line,
read as [Mg IV] or as [Ar VI]. Not in the plan: thought of after the planned tests.   python3 line_speed.py
"""
# extra look (not in the plan): speed of the CO from the band alone, with 4.46-4.56 um cut out, against the speed of the sharp line under each reading
import numpy as np; import co_band as t3; c=299792.458
for k in '123456':
    s=t3.load(k); w,f,e0=s[:,0],s[:,1],s[:,2]; R=np.clip(w/s[:,5],60,200); m=~((w>4.46)&(w<4.56)); e=np.hypot(e0,.07*np.percentile(f,97)); V=np.arange(-4000,7001,125.); keys=[q for q in t3.SP]; M=np.array(list(t3.SP.values())).T; X=np.full((len(V),len(keys)),np.inf); sg=1/R/2.355
    for i,v in enumerate(V):
        d=(np.log(t3.G)[None]-(np.log(w)-np.log(1+v/c))[:,None])/sg[:,None]; W=np.exp(-d**2/2); W/=W.sum(1)[:,None]; B=W@M
        for j in range(len(keys)): b=B[:,j]; A=np.stack([b/b.max(),np.ones_like(b)],1)[m]/e[m][:,None]; q=np.linalg.lstsq(A,(f/e)[m],rcond=None)[0]; X[i,j]=((f/e)[m]-A@q)@((f/e)[m]-A@q) if q[0]>0 else np.inf
    P=X.min(1); i,j=np.unravel_index(X.argmin(),X.shape); sc=max(1,X.min()/(m.sum()-5)); ok=V[P<X.min()+sc]
    # sharp line: CO fixed in shape at best v/T/N, free amp + const + line at free centre, all points
    v=V[i]; d=(np.log(t3.G)[None]-(np.log(w)-np.log(1+v/c))[:,None])/sg[:,None]; W=np.exp(-d**2/2); W/=W.sum(1)[:,None]; b=W@M[:,j]; b/=b.max(); L=np.arange(4.44,4.60,.001); Y=[]
    for l in L: A=np.stack([b,np.ones_like(b),np.exp(-((w-l)*R*2.355/l)**2/2)],1)/e[:,None]; q=np.linalg.lstsq(A,f/e,rcond=None)[0]; r=f/e-A@q; Y.append((r@r if q[2]>0 else np.inf,q[2]))
    Y=np.array(Y); A=np.stack([b,np.ones_like(b)],1)/e[:,None]; r=f/e-A@np.linalg.lstsq(A,f/e,rcond=None)[0]; x0=r@r; n=Y[:,0].argmin(); s2=max(1,Y[n,0]/(len(w)-7)); l=L[Y[:,0]<Y[n,0]+s2]
    print(f'{k}: CO alone v {v:+.0f} ({ok.min():+.0f} to {ok.max():+.0f}); line at {L[n]:.4f} ({l.min():.3f}-{l.max():.3f}) {Y[n,1]:.0f} uJy, dchi2/scale {(x0-Y[n,0])/s2:.0f}; as Mg IV {(L[n]/4.4871-1)*c:+.0f}, as Ar VI {(L[n]/4.5295-1)*c:+.0f}')
