# how far do CORALIE header speeds jump from 2004-06 to 2016-20 on other stars?
import sys,csv,numpy as np
R=[r for r in csv.reader(open(sys.argv[1]))]; D={}
for r in R: D.setdefault(r[0],[]).append([float(r[1]),float(r[2]),float(r[3]),float(r[4]),float(r[5]),float(r[6]),r[7],float(r[8])])
T=[]
for n,v in D.items():
    m=sorted(set(x[6] for x in v)); a=np.array([x[:6]+x[7:] for x in v]); i=a[:,0]<2455000; A,B=a[i],a[~i]
    if len(A)<3 or len(B)<3 or len(m)>1: continue
    s=[1.4826*np.median(abs(x[:,2]-np.median(x[:,2]))) for x in(A,B)]; j=np.median(B[:,2])-np.median(A[:,2]); e=np.hypot(max(s[0],3)*1.25/len(A)**.5,max(s[1],3)*1.25/len(B)**.5)
    T.append((n,m[0],j,e,s[0],s[1],np.median(A[:,1]),np.median(B[:,1]),np.median(A[:,4]),np.median(B[:,4]),np.median(B[:,2])/1000,np.median(A[:,5]),np.median(B[:,5])))
T.sort(key=lambda t:t[2]); Q=[t for t in T if t[4]<20 and t[5]<20]
print(len(T),'stars, quiet (scatter < 20 m/s in both periods):',len(Q))
for t in Q: print('%-12s %s jump %7.1f +- %4.1f scatter %.0f %.0f snr %.0f %.0f width %.2f %.2f speed %.1f depth %.1f %.1f'%t)
for k in ('all','G2','K2','K5','K6','G8','G9','M0','M2'):
    j=np.array([t[2] for t in Q if k in('all',t[1])]); 
    if len(j)>2: print(k,len(j),'median %.1f, robust scatter %.1f, 5-95%% %.0f to %.0f; 90 or more: %d'%(np.median(j),1.4826*np.median(abs(j-np.median(j))),*np.percentile(j,[5,95]),(j>=90).sum()))
