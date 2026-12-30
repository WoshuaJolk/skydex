"""The same two waves in neighbouring K2 stars (same campaign, same cadence): is 4.09 per day the spacecraft's 5.9-hour thruster cycle?"""
import glob,csv,numpy as np
from light import fit,curves
F0=2.045216; W={'everest':'eve','k2sff':'k2s'}; me=curves(); off=[-.31,-.23,-.17,-.11,-.06,.06,.11,.17,.23,.31]
rows=[]
for nm,s in W.items():
    mine=me['EVEREST' if s=='eve' else 'K2SFF']; A=[]
    for f in sorted(glob.glob(f'k2/ctl/*_{s}.npz')):
        z=np.load(f); t=z['t']+4833; y=z['y']; g=np.isfinite(t)&np.isfinite(y)&(y!=0); t,y=t[g],y[g]
        if len(t)<2500 or np.median(y)<=0: continue
        y=y/np.median(y)-1; c,e,sc,n=fit(t,y); A.append((f[7:16],float(np.median(z['y'])),sc,np.hypot(c[0],c[1]),np.hypot(c[2],c[3]),abs(c[0])))
        rows.append((nm,)+A[-1])
    a=np.array([x[1:] for x in A]); c,e,sc,n=fit(*mine); k=a[:,1]<2*sc
    print(f'{nm}: {len(a)} control stars, {k.sum()} with scatter below twice the target ({sc:.1f})'); 
    print('   target: once %.2f, twice %.2f'%(np.hypot(c[0],c[1]),np.hypot(c[2],c[3])))
    for q,j in(('once',2),('twice',3)): v=a[k,j]; T=np.hypot(*(c[:2] if j==2 else c[2:])); print(f'   controls {q}: median {np.median(v):.2f}, 90% below {np.percentile(v,90):.2f}, largest {v.max():.2f}; {int((v>=T).sum())} of {k.sum()} reach the target')
    # same star, other frequencies
    o=[fit(*mine,f=F0+d)[0] for d in off]; print('   target at 10 nearby frequencies: once, rms per component %.2f; twice %.2f'%(np.sqrt(np.mean([x[:2]**2 for x in o])),np.sqrt(np.mean([x[2:]**2 for x in o]))))
    G=np.arange(4.05,4.12,.0005); P=[np.hypot(*fit(*mine,f=g/2)[0][2:]) for g in G[::4]]; i=np.argmax(P); print('   strongest twice-wave at %.4f per day (entry 4.0904), size %.2f'%(G[::4][i],P[i]))
with open('ctl_k2.csv','w') as h: w=csv.writer(h); w.writerow('light_curve,epic,flux,scatter,once,twice,abs_cos_once'.split(',')); w.writerows([[r[0],r[1]]+[round(float(x),3) for x in r[2:]] for r in rows])
# thruster cycle from the pointing record
from astropy.io import fits
d=fits.open('k2/pdc.fits')[1].data; t=d['TIME']; p=d['POS_CORR1']; q=np.isfinite(t)&np.isfinite(p); t,p=t[q],p[q]-np.median(p[q]); k=abs(p)<3; t,p=t[k],p[k]
G=np.arange(1.9,4.3,.002); A=[]
for f in G: M=np.c_[np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t),np.ones(len(t))]; c=np.linalg.lstsq(M,p,rcond=None)[0]; A.append(np.hypot(c[0],c[1]))
A=np.array(A); i=A.argmax(); print('pointing (pixels): strongest at %.3f per day, size %.3f; at 4.090 %.3f, at 2.045 %.4f; median %.4f'%(G[i],A[i],A[abs(G-4.0904).argmin()],A[abs(G-2.0452).argmin()],np.median(A)))
