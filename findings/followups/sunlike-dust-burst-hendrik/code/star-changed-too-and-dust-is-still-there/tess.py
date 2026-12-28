"""TESS: light of the star per sector (centre 2 x 2 pixels against the sky), wave search and repeating dips; the same on the empty/neighbour pixels"""
import numpy as np,glob,sys
from astropy.timeseries import LombScargle as LS,BoxLeastSquares as BLS
from scipy.ndimage import median_filter
T,F,S,G=[],[],[],[]
E0=15000*10**(-.4*(14.576-10))   # expected e/s
BAD=(13,30,33,64,67)   # scatter 3 to 12 times lower than in all other sectors: the light curve there is not real
ks=sorted(k for k in (int(f[3:-4]) for f in glob.glob('tc/*.npz')) if k not in BAD)
for s in ks:
    z=np.load(f'tc/{s}.npz');x,t=z['x'].astype(float),z['t'];n=x.shape[1];yy,xx=np.mgrid[:n,:n];r=np.hypot(xx-z['px'],yy-z['py']);ref=np.median(x,0);w=np.exp(-r**2/2/.85**2);w/=w.sum()
    gy,gx=np.gradient(ref);m=r<3.6;A=np.c_[np.exp(-r**2/2/.85**2)[m]/(2*np.pi*.85**2),np.ones(m.sum()),(xx-z['px'])[m],(yy-z['py'])[m],gx[m],gy[m]];df=np.linalg.lstsq(A,(x-ref)[:,m].T,rcond=None)[0][0];sky=np.median(x,(1,2))
    ok=(sky<np.median(sky)+60)&(np.abs(df-np.median(df))<.5*E0);t,df=t[ok],df[ok]
    if len(t)<300:continue
    bs=np.array([np.median(df[abs(t-a)<1.5]) if (abs(t-a)<1.5).sum()>20 else np.nan for a in t]);bl=np.array([np.median(df[abs(t-a)<.6]) for a in t]);v=df-bs;k=np.isfinite(v);T.append(t[k]);F.append(v[k]/E0);S.append(np.full(k.sum(),s));e=1.48*np.median(np.abs(v[k]))/E0;G.append((s,e))
print('scatter per 30 min, share of the star light:',[(a,round(b,3)) for a,b in G]);t,f,s=map(np.concatenate,(T,F,S));e=np.array([dict(G)[i] for i in s]);k=abs(f)<6*e;t,f,s,e=t[k],f[k],s[k],e[k];print(len(t),'points')
fr=np.arange(.15,12,2e-4*2);P=np.zeros(len(fr));n=0
for q in sorted(set(s)):
    j=s==q;P+=LS(t[j],f[j],e[j]).power(fr,normalization='psd');n+=1
o=np.argsort(P)[::-1];pk=[]
for i in o:
    if all(abs(fr[i]-a)>.05 for a,_ in pk):pk.append((fr[i],P[i]/n))
    if len(pk)>7:break
print('waves, mean power per sector (noise 1):',[(round(1/a,3),round(b,2)) for a,b in pk],'level median %.2f 99.9%% %.2f'%(np.median(P/n),np.quantile(P/n,.999)))
per=np.exp(np.arange(np.log(.5),np.log(40),1e-5*3));r=BLS(t,f,e)
def b(per,d):
    q=r.power(per,d);j=np.argsort(q.depth_snr)[::-1][0];return q.period[j],q.depth[j],q.depth_snr[j],q.transit_time[j]
for d in((.1,.2),(.3,.5)):
    grid=np.exp(np.linspace(np.log(1 if d[0]<.2 else 3),np.log(30),120000));p,dep,sn,tt=b(grid,list(d));print('repeating dips %s d long: best period %.4f depth %.4f snr %.1f'%(d,p,dep,sn))
# single dips: 6 h bins
u=np.floor(t*4);B=np.array([(t[u==i].mean(),np.average(f[u==i],weights=1/e[u==i]**2),(1/(1/e[u==i]**2).sum())**.5,s[u==i][0]) for i in np.unique(u) if (u==i).sum()>8]);z=B[:,1]/B[:,2];i=np.argsort(z)[:8];print('6 h bins %d, error median %.4f, deepest:'%(len(B),np.median(B[:,2])),[(round(B[j,0],1),int(B[j,3]),round(B[j,1],3),round(z[j],1)) for j in i],'highest',round(z.max(),1))
np.savetxt('tess_lc.txt',np.c_[t,f,e,s],fmt='%.5f %.5f %.4f %d')
