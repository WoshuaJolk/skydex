# HARPS speeds (RVBank, before the 2015 fibre change) for the comparison stars: slope and scatter from a second instrument
import csv,sys,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
names=sorted({r[0] for r in csv.reader(open('std_all.csv'))})
def job(n):
    for _ in range(3):
        try: t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'J/A+A/636/A74/rvbank','Name':'=='+n,'-out':'BJD,DRVmlcnzp,e_DRVmlcnzp','-out.max':'9999'},timeout=60).text; break
        except Exception: t=''
    d=[]
    for l in t.splitlines():
        p=l.split('\t')
        try: d.append([float(x) for x in p[:3]])
        except ValueError: pass
    d=np.array([x for x in d if len(x)==3]); 
    if len(d)<6: return None
    d=d[d[:,0]<2457160]
    if len(d)<6 or np.ptp(d[:,0])<1400: return None
    t=(d[:,0]-2455000)/365.25; k=abs(d[:,1]-np.median(d[:,1]))<200; t,v=t[k],d[k,1]; n_=np.round(t*365.25); u=np.unique(n_); t,v=np.array([[t[n_==x].mean(),np.median(v[n_==x])] for x in u]).T
    if len(t)<5 or np.ptp(t)<3.8: return None
    A=np.c_[np.ones(len(t)),t]; q=np.linalg.lstsq(A,v,rcond=None)[0]; r=v-A@q; s=r.std(ddof=2); return n,len(t),np.ptp(t),q[1],s/np.sqrt(((t-t.mean())**2).sum()),s
with ThreadPoolExecutor(8) as p: R=[r for r in p.map(job,names) if r]
csv.writer(open('harps.csv','w'),lineterminator='\n').writerows(R); print(len(names),'stars,',len(R),'with HARPS speeds over 3.8+ years; flat (slope < 1 m/s/yr, scatter < 6 m/s):',sum(abs(r[3])<1 and r[5]<6 for r in R))
