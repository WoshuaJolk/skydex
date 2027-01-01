"""Magnitudes of the target and of constant stars of like brightness on the event plates, with one amplitude->B curve per plate."""
import sys,numpy as np,pandas as pd,look,phot,near
from scipy.ndimage import map_coordinates
k=sys.argv[1]; P=sys.argv[2].split(','); lo,hi=float(sys.argv[3]),float(sys.argv[4])
e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.set_index('p'); have={n.split('_')[0]:n for n in look.names(k)}
g=near.load(k); B=g.B.values; x,y=g.x.values,g.y.values
from scipy.spatial import cKDTree
ib=np.where(B<19.5)[0]; T=cKDTree(np.c_[x[ib],y[ib]])
iso=np.array([i for i in np.where((B<18.2)&(abs(x)<540)&(abs(y)<540)&(g.r>8))[0] if all(ib[j]==i or B[ib[j]]>B[i]+2 for j in T.query_ball_point((x[i],y[i]),16))])
M=[];tar=[];Zs=[]
for p in P:
    yr,s=phot.yrof(p,e); o=phot.run(k,look.load(k,have[p]),yr,full=True); F=o['F']; X,Y=o['X'],o['Y']
    v=lambda a,b:map_coordinates(F,[np.atleast_1d(b),np.atleast_1d(a)],order=1)     # forced, no peak search
    rng=np.random.default_rng(3); C=rng.uniform(30,805,(3000,2)); tb=cKDTree(np.c_[X[B<17.8],Y[B<17.8]]); C=C[tb.query(C)[0]>8]; c=v(*C.T); m=np.median(c); sg=1.4826*np.median(abs(c-m))
    a=(v(X[iso],Y[iso])-m)/sg; t=(v(o['TX'],o['TY'])[0]-m)/sg
    # smooth monotone curve: fit ln(flux) -> amplitude with a quadratic in flux for stars lo-1.5..hi+1
    f=10**(-.4*(B[iso]-16.5)); q=(B[iso]>lo-1.2)&(B[iso]<hi+1.2); A=np.c_[f,f**2][q]; w=np.ones(q.sum())
    for _ in range(25): co=np.linalg.lstsq(A*w[:,None],a[q]*w,rcond=None)[0]; r=a[q]-A@co; w=1/np.sqrt(1+(r/(1.5+.15*a[q].clip(0)))**2)
    fg=np.linspace(-1,15,3000); cv=co[0]*fg+co[1]*fg**2; 
    if co[1]<0: top=-co[0]/2/co[1]; fg=fg[fg<top]; cv=co[0]*fg+co[1]*fg**2
    inv=lambda s:np.interp(s,cv,fg); M.append(inv(a)); tar.append((p,s[:16],t,inv(t),inv(t+1)-inv(t),o['B50'])); z=o['z']
    gg=np.arange(-20,21); Zs.append(map_coordinates(z,[o['TY']+gg[:,None]+0*gg,o['TX']-(-gg)+0*gg[:,None]],order=1)/sg)
M=np.array(M); mean=M.mean(0); mb=-2.5*np.log10(mean.clip(1e-3))+16.5
T_=np.array([t[3] for t in tar]); E_=np.array([t[4] for t in tar]); Tm=T_.mean(); mag=lambda f:16.5-2.5*np.log10(f) if f>0 else np.nan
print(k,'target per plate'); 
for t in tar: print('  ',t[0],t[1],f'S/N={t[2]:.1f} B={mag(t[3]):.2f} (-{mag(t[3]-t[4])-mag(t[3]):.2f}/+{mag(t[3])-mag(t[3]+t[4]):.2f} noise) B50={t[5]:.2f}')
like=(mean>Tm*.6)&(mean<Tm*1.6)&(B[iso]>lo-.8)&(B[iso]<hi+.8)
off=(mb-B[iso])[like]; sc=np.sqrt(((M/mean-1)**2).sum(0)/(len(P)-1))[like]; ts=np.sqrt(((T_/Tm-1)**2).sum()/(len(P)-1))
print(f'  mean-flux B={mag(Tm):.2f}; {like.sum()} like stars: measured-Gaia B median {np.median(off):+.2f}, 16-84% {np.percentile(off,16):+.2f} {np.percentile(off,84):+.2f}; plate-to-plate relative scatter target {ts:.2f}, stars {np.median(sc):.2f} ({np.percentile(sc,16):.2f}-{np.percentile(sc,84):.2f}), stars with more scatter {(sc>=ts).mean():.2f}')
t_=np.arange(len(P)); dd=np.array([pd.Timestamp(t[1]).timestamp()/86400 for t in tar]); dd-=dd.mean()
if len(P)>2:
    sl=lambda f:np.polyfit(dd,f/f.mean(),1)[0]; ss=np.array([sl(M[:,i]) for i in np.where(like)[0]]); print(f'  slope {sl(T_)*1.0857:+.3f} (flux trend, mag/day, + = brightening) stars sd {ss.std()*1.0857:.3f}')
np.save(f'tables/stack_{k}.npy',np.array(Zs))
