"""which_star.py <KIC> : own check of a rejected Kepler signal, written separately. A: depth and strength in the light curves (raw = sap, corrected = pdc; for the pulsating star also with 30 waves removed), against the same clock started at other moments.
B: which star gets fainter? Loss of light in every pixel, fitted with star images whose shape is measured in the same pixels."""
import sys,json,glob,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.timeseries import LombScargle; from scipy.optimize import least_squares
K=int(sys.argv[1]); B=''; P,T0,D={9092496:(94.1787,859.52,7.4/24),7124026:(15.74540,854.085,13.4/24),7210749:(17.58593,859.792,4.2/24),8109107:(6.67410577,136.9407,3.645/24)}[K]; out={'kic':K}; rng=np.random.default_rng(7)
def one(t,y,c,deg):      # mean loss inside the dip against a smooth line through the light beside it; y may hold many pixels
    h=t-c; i=np.abs(h)<.42*D; a=np.abs(h); w=max(1.3*D,.35); o=(a>.6*D)&(a<.6*D+w)
    if i.sum()<.6*.84*D*48.9 or (o&(h<0)).sum()<.5*w*48.9 or (o&(h>0)).sum()<.5*w*48.9: return None
    A=np.vander(h[o],deg+1); p=np.linalg.lstsq(A,y[o],rcond=None)[0]; return np.vander(h[i],deg+1).mean(0)@p-y[i].mean(0)
# --- A
z=np.load(B+'light_curves/%d.npz'%K); bad=(z['q'].astype(int)&(1|2|4|8|64|128|256|32768))!=0; qb=np.concatenate([[0],np.cumsum(np.diff(z['t'])>.9)]) if np.isfinite(z['t']).all() else None
def curve(n):
    ok=np.isfinite(z['t'])&np.isfinite(z[n])&~bad; t,y=z['t'][ok],z[n][ok].astype(float); c=np.concatenate([[0],np.cumsum((np.diff(t)>.4)|(np.abs(np.diff(y))>.02*np.median(y)))])
    for k in np.unique(c): y[c==k]/=np.median(y[c==k])
    for _ in range(2): r=y-np.convolve(np.pad(y,24,mode='edge'),np.ones(49)/49,'valid'); g=r<4*1.4826*np.median(np.abs(r)); t,y=t[g],y[g]
    return t,1e6*(y-1)
def clean(t,y,n=30):
    F=[]; r=y.copy(); f=np.arange(.08,6,.1/1500)
    for _ in range(n): F.append(f[np.argmax(LombScargle(t,r).power(f,method='fast',assume_regular_frequency=True))]); A=np.hstack([np.stack([np.sin(2*np.pi*g*t),np.cos(2*np.pi*g*t)],1) for g in F]+[np.ones((len(t),1))]); r=y-A@np.linalg.lstsq(A,y,rcond=None)[0]
    return r
L={n:curve(n) for n in ('sap','pdc')}
if K==9092496: L['sap_30_waves']=(L['sap'][0],clean(*L['sap'])); L['pdc_30_waves']=(L['pdc'][0],clean(*L['pdc']))
for n,(t,y) in L.items():
    def train(s): return [(m,one(t,y,T0+m*P+s,2)) for m in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2)]
    S=np.array([s for s in rng.uniform(1.4*D,P-1.4*D,500)]); X=[[v for _,v in train(s) if v is not None] for s in S]; sd=1.4826*np.median(np.abs(np.concatenate(X)-np.median(np.concatenate(X)))); R=np.array([np.mean(x)/sd*len(x)**.5 for x in X if len(x)>3]); w=R.std()
    d=[(m,v) for m,v in train(0) if v is not None]; v=np.array([b for _,b in d]); odd=np.array([a%2 for a,_ in d]); e=sd*max(w,1); near=[(round(24*s,1),round(float(np.mean([b for _,b in train(s) if b is not None])))) for s in np.arange(-1.5,1.51,.5)*D]
    out[n]=dict(dips=len(v),dark=int((v>0).sum()),depth_ppm=round(v.mean()),error=round(e/len(v)**.5),sigma=round(v.mean()/e*len(v)**.5,1),strongest_other_moment=round(R.max()/max(w,1),1),deepest_brightening=round(R.min()/max(w,1),1),odd=[round(v[odd==1].mean()),round(e/max((odd==1).sum(),1)**.5)],even=[round(v[odd==0].mean()),round(e/max((odd==0).sum(),1)**.5)],half_an_orbit_later=round(np.mean([b for _,b in train(P/2) if b is not None])/e*len(v)**.5,1),shifted_hours_depth=near); print(n,json.dumps(out[n]),flush=True)
# --- B
import os; G=[l.split('\t') for l in open('gaia_%d.tsv'%K if os.path.exists('gaia_%d.tsv'%K) else B+'gaia_%d.tsv'%K,encoding='utf8') if l[:1].isdigit()]; G=np.array([[float(x) if x.strip() else 99 for x in l[:4]] for l in G if len(l)>=4]); G=G[(G[:,2]<19.8)&(G[:,3]<26)]; G=G[np.argsort(G[:,3])]; tg=int(np.argmin(G[:,3]+3*np.abs(G[:,2]-{9092496:14.8,7124026:13.2,7210749:17.2,8109107:19.03}[K]))); G=np.vstack([G[tg:tg+1],np.delete(G,tg,0)])
sub=(np.arange(4)+.5)/4-.5; sx,sy=[a.ravel() for a in np.meshgrid(sub,sub)]
def psf(p,dx,dy):          # two tilted Gaussians, averaged over each pixel
    x=dx[...,None]+sx; y=dy[...,None]+sy; s1,ax,th,s2,f=p; c,s=np.cos(th),np.sin(th); u,v=c*x+s*y,-s*x+c*y; g=lambda a: np.exp(-.5*((u/a)**2+(v/a/ax)**2))/(2*np.pi*a*a*ax); return ((1-f)*g(s1)+f*g(s1*s2)).mean(-1)
grid=np.arange(-8,8.01,.5); num=np.zeros(len(G)); den=num.copy(); fnum=np.zeros((len(grid),)*2); fden=fnum.copy(); joint=[np.zeros((2,2)),np.zeros(2)]; log=[]; allD=[]
nb=1+int(np.argmin(np.where(G[1:,3]<16,G[1:,2],99)))
for f in sorted(glob.glob(B+'pixel_files/%09d_q*.fits.gz'%K),key=lambda s:int(s.split('_q')[1].split('.')[0])):
    q=int(f.split('_q')[-1].split('.')[0]); H=fits.open(f); d=H[1].data; t=np.array(d['TIME'],float); Q=np.array(d['QUALITY']).astype(int); Y=np.array(d['FLUX'],float); ap=np.array(H[2].data); ok=np.isfinite(t)&((Q&(1|2|4|8|64|128|256|32768))==0); use=(ap&1>0)&(np.isfinite(Y[ok]).mean(0)>.95); t=t[ok]; Y=Y[ok][:,use]; ok=np.isfinite(Y).all(1); t,Y=t[ok],Y[ok]; yy,xx=[a[use] for a in np.mgrid[:ap.shape[0],:ap.shape[1]]]; w=WCS(H[2].header); xy=w.wcs_world2pix(G[:,:2],0); J=w.wcs_world2pix(np.array([[G[0,0]+1/3600/np.cos(np.radians(G[0,1])),G[0,1]],[G[0,0],G[0,1]+1/3600]]),0)-xy[0]
    if len(t)<200: continue
    dip=[v for m in range(-60,260) for v in [one(t,Y,T0+m*P,1)] if v is not None]
    if not dip: continue
    fk=[]; 
    while len(fk)<120:
        c=rng.uniform(t[0],t[-1]); ph=(c-T0+P/2)%P-P/2
        if abs(ph)>1.3*D:
            v=one(t,Y,c,1)
            if v is not None: fk.append(v)
    im=np.median(Y,0); W=1/np.sqrt(np.abs(im)+(.015*im.max())**2/1+100); fl=10**(-.4*(G[:,2]-G[0,2])); inside=(xy[:,0]>xx.min()-1)&(xy[:,0]<xx.max()+1)&(xy[:,1]>yy.min()-1)&(xy[:,1]<yy.max()+1); free=[j for j in range(len(G)) if inside[j] and (j==0 or G[j,2]<G[0,2]+1)]
    def M(p): S=np.stack([psf(p[2:],xx-x-p[0],yy-y-p[1]) for x,y in xy],1); rest=[j for j in range(len(G)) if j not in free]; A=[S[:,j] for j in free]; A[0]=A[0]+S[:,rest]@fl[rest]; return S,np.stack(A+[np.ones(len(xx))],1)
    def rs(p): A=M(p)[1]; return (A@np.linalg.lstsq(A*W[:,None],im*W,rcond=None)[0]-im)*W
    p=least_squares(rs,[0,0,.45,1,.3,2.5,.2],bounds=([-1.5,-1.5,.2,.6,-2,1.3,0],[1.5,1.5,1.5,1.7,2,6,.8])).x; S,A=M(p); c=np.linalg.lstsq(A*W[:,None],im*W,rcond=None)[0]; mis=np.abs(A@c-im).sum()/im.sum()
    X=np.array(fk); X=X-X.mean(0); C=X.T@X/len(X); C=.7*C+.3*np.diag(np.diag(C))+1e-6*np.eye(len(C)); Ci=np.linalg.inv(C)*len(dip); Dm=np.mean(dip,0); num+=S.T@Ci@Dm; den+=np.einsum('ij,ik,kj->j',S,Ci,S); T=S[:,[0,nb]]; joint[0]+=T.T@Ci@T; joint[1]+=T.T@Ci@Dm
    if K==8109107: b=c[free.index(nb)]; U=T*np.array([b*10**(-.4*(G[0,2]-G[nb,2])),b]); share=share if log else [np.zeros((2,2)),np.zeros(2),[]]; share[0]+=U.T@Ci@U; share[1]+=U.T@Ci@Dm; share[2].append((q,np.linalg.solve(U.T@Ci@U,U.T@Ci@Dm)[0],np.linalg.inv(U.T@Ci@U)[0,0]**.5))      # loss as a share of each star's own light, quarter by quarter
    for a,e in enumerate(grid):
        for b,n in enumerate(grid): m=psf(p[2:],xx-xy[0,0]-p[0]-e*J[0,0]-n*J[1,0],yy-xy[0,1]-p[1]-e*J[0,1]-n*J[1,1]); fnum[a,b]+=m@Ci@Dm; fden[a,b]+=m@Ci@m
    log.append((q,len(dip),round(c[0],1),round(c[free.index(nb)],1) if nb in free else None,round(100*mis,1))); print('Q%d dips %d target %.0f e/s, neighbour %s, misfit %.1f%%, shift %.2f %.2f'%(q,len(dip),c[0],log[-1][3],100*mis,p[0],p[1]),flush=True)
g=np.where(num>0,num,0)**2/den; lossT=np.average([l[2] for l in log],weights=[l[1] for l in log])
out['stars']=[dict(sep=round(G[j,3],1),G=round(G[j,2],2),loss_e_s=round(num[j]/den[j],2),error=round(den[j]**-.5,2),chi2_worse_than_target=round(g[0]-g[j],1)) for j in np.argsort(-g)[:8]]; C=np.linalg.inv(joint[0]); a=C@joint[1]; out['together']=dict(target=[round(a[0],2),round(C[0,0]**.5,2)],neighbour=[round(a[1],2),round(C[1,1]**.5,2)],neighbour_G=G[nb,2],neighbour_sep=G[nb,3],target_light=round(lossT,1),true_depth_percent=round(100*a[0]/lossT,3))
if K==8109107:      # the star that dims is far fainter than its neighbour: its light is taken from the neighbour's light and Gaia's magnitudes, not from a free fit
    V=np.linalg.inv(share[0]); v=V@share[1]; h=np.array(share[2]); out['together'].update(share_lost_percent=round(100*v[0],3),share_error=round(100*V[0,0]**.5,3),neighbour_share_lost_percent=round(100*v[1],4),neighbour_share_error=round(100*V[1,1]**.5,4),quarters=[[int(x[0]),round(100*x[1],2),round(100*x[2],2)] for x in h],quarters_chi2=round(float((((h[:,1]-v[0])/h[:,2])**2).sum()),1)); [out['together'].pop(x) for x in ('target_light','true_depth_percent')]
f=np.where(fnum>0,fnum,0)**2/fden; i=np.unravel_index(np.argmax(f),f.shape); near=f>f.max()-2.3; out['free_place']=dict(east=grid[i[0]],north=grid[i[1]],better_than_target=round(f.max()-g[0],1),east_range=[grid[near.any(1)][0],grid[near.any(1)][-1]],north_range=[grid[near.any(0)][0],grid[near.any(0)][-1]])
print(json.dumps({k:out[k] for k in ('stars','together','free_place')},default=float)); json.dump(out,open('%d.json'%K,'w'),indent=1,default=float)
