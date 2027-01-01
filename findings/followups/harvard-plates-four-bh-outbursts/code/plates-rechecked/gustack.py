import numpy as np,pandas as pd,look,phot,near
from scipy.ndimage import map_coordinates; from scipy.spatial import cKDTree
k='GUMus'; e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.drop_duplicates('p').set_index('p'); have={n.split('_')[0]:n for n in look.names(k)}
g=near.load(k); B=g.B.values; x,y=g.x.values,g.y.values; ib=np.where(B<18)[0]; T=cKDTree(np.c_[x[ib],y[ib]])
iso=np.array([i for i in np.where((B>13)&(B<16.2)&(abs(x)<540)&(abs(y)<540)&(g.r>8))[0] if all(ib[j]==i or B[ib[j]]>B[i]+1.7 for j in T.query_ball_point((x[i],y[i]),14))])
rng=np.random.default_rng(3); cx=rng.uniform(-540,540,(6000,2)); tb=cKDTree(np.c_[x[B<16.8],y[B<16.8]]); cx=cx[tb.query(cx)[0]>12][:1500]
from astropy.wcs import WCS
def stack(ps):
    S=0;C=0;t=0
    for p in ps:
        o=phot.run(k,look.load(k,have[p]),1923.3,full=True); F=o['F']; X,Y=o['X'],o['Y']; A=np.linalg.lstsq(np.c_[np.ones(len(x[ib])),x[ib],y[ib]],np.c_[X[ib],Y[ib]],rcond=None)[0]
        v=lambda a,b:map_coordinates(F,[np.atleast_1d(b),np.atleast_1d(a)],order=1); q=np.c_[np.ones(len(cx)),cx]@A; c=v(q[:,0],q[:,1]); m=np.median(c); s=1.4826*np.median(abs(c-m)); S=S+(v(X[iso],Y[iso])-m)/s; C=C+(c-m)/s; t+=(v(o['TX'],o['TY'])[0]-m)/s
    n=np.sqrt(len(ps)); return S/n,C/n,t/n
for nm,ps in(('five earlier claimed plates, 25 Mar-18 Apr',['b53498','b53501','b53526','am16197','b53562']),('the three b plates 25 Mar-10 Apr',['b53498','b53501','b53526']),('19 Apr pair',['b53572','b53574'])):
    S,C,t=stack(ps); sd=1.4826*np.median(abs(C-np.median(C))); print(nm,f'target {t/sd:.2f} sigma; blank >= target {(C>=t).sum()}/{len(C)}')
    for lo in np.arange(13.5,16,.5):
        q=(B[iso]>=lo)&(B[iso]<lo+.5); s=S[q]/sd; print(f'   stars B {lo:.1f}-{lo+.5:.1f} n={q.sum()} median {np.median(s):.1f} (16-84% {np.percentile(s,16):.1f} to {np.percentile(s,84):.1f}); fraction at or below target {np.mean(s<=t/sd):.2f}')
