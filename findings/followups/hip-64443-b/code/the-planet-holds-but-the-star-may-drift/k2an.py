# K2-template stars: jump per star, and does a faint exposure shift the speed?
import csv,numpy as np
D={}
for r in csv.reader(open('k2.csv')): D.setdefault(r[0],[]).append([float(x) for x in r[1:7]]+[float(r[8])])
mad=lambda x:1.4826*np.median(abs(x-np.median(x))); T=[]; Z=[[],[]]
for n,v in D.items():
    if '64443' in n: continue
    a=np.array(v); i=a[:,0]<2454272; A,B=a[i],a[~i]
    if len(A)<3 or len(B)<3: continue
    s=[mad(x[:,2]) for x in(A,B)]
    if max(s)>20: continue
    yr=np.median(B[:,0])/365.25-np.median(A[:,0])/365.25
    T.append((n,np.median(B[:,2])-np.median(A[:,2]),np.hypot(max(s[0],4)*1.25/len(A)**.5,max(s[1],4)*1.25/len(B)**.5),np.median(A[:,1]),np.median(B[:,1]),len(A),len(B),yr,np.median(A[:,4]),np.median(B[:,3])))
    for k,x in enumerate((A,B)):
        hi=x[:,1]>np.percentile(x[:,1],50)
        for q in x[~hi]: Z[k].append((q[1],q[2]-np.median(x[hi,2]),q[3],np.median(x[hi,1])))
T.sort(key=lambda t:t[1]); j=np.array([t[1] for t in T]); print(len(T),'quiet K2-template stars: median jump %.1f, robust scatter %.1f; 16-84%% %.0f to %.0f; 96 or more: %d'%(np.median(j),mad(j),*np.percentile(j,[16,84]),(j>=96.4).sum()))
for t in T: print('%-12s jump %6.1f +- %4.1f snr %.0f %.0f n %d %d years %.1f line width %.1f, speed error %.2f'%t)
for k,l in enumerate(('old','new')):
    z=np.array(Z[k])
    for lo,hi in((8,12),(12,15),(15,19),(19,25),(25,35)):
        m=(z[:,0]>=lo)&(z[:,0]<hi)&(z[:,3]>1.3*z[:,0])&(abs(z[:,1])<100); print(l,'snr %d-%d: %d faint exposures minus the star\'s brighter ones: median %.1f +- %.1f, scatter %.1f'%(lo,hi,m.sum(),np.median(z[m,1]) if m.any() else 0,1.25*mad(z[m,1])/max(m.sum(),1)**.5 if m.any() else 0,mad(z[m,1]) if m.any() else 0))
f=np.array([t[3] for t in T]); m=abs(j-np.median(j))<40; q,cv=np.polyfit(f[m],j[m],1,cov=True); print('jump against snr of the old spectra (%d stars within 40 of the median): slope %.2f +- %.2f per unit; at snr 14: %.1f'%(m.sum(),q[0],cv[0,0]**.5,np.polyval(q,14)))
lo=f<22; print('stars with old snr < 22:',lo.sum(),'median jump %.1f scatter %.1f'%(np.median(j[lo]),mad(j[lo])),np.round(np.sort(j[lo])))
