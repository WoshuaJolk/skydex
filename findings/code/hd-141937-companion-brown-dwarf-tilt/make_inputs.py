"""Build gaia_visits.csv and velocities.csv from the raw archive downloads (paths as arguments)."""
import csv
import os
import sys
import numpy as np


def arr(s): return np.array([float(x) if x.strip() not in('','null','NaN','true','false','T','F') else {'true':1.,'T':1.}.get(x.strip(),np.nan if x.strip() in('','null','NaN') else 0.) for x in s.strip('()[]" ').split(',')])


def visits(path,floor=.05):
    o=[]
    for r in csv.DictReader(open(path,encoding='utf8')):
        t,y,e,u,a=[arr(r[k]) for k in('obs_time_tcb','centroid_pos_al','centroid_pos_error_al','used_by_agis_al','scan_pos_angle')]
        n=min(map(len,(t,y,e,u,a))); g=(u[:n]>0)&np.isfinite(t[:n]+y[:n]+e[:n]+a[:n]); p=arr(r['parallax_factor_al'])[0]
        if g.sum()<3: continue
        t,y,e,a=t[:n][g],y[:n][g],e[:n][g],np.radians(a[:n][g]); k=abs(y-np.median(y))<5*max(1.4826*np.median(abs(y-np.median(y))),.05)
        t,y,e,a=t[k],y[k],e[k],a[k]
        if len(y)<3: continue
        o.append((t.mean()/86400e9-7.5*365.25,np.median(y) if len(y)<5 else np.average(y,weights=e**-2),np.hypot(max((e**-2).sum()**-.5,y.std(ddof=1)/len(y)**.5),floor),np.arctan2(np.sin(a).mean(),np.cos(a).mean()),p))
    return np.array(sorted(o)).T


ep,udry,hires=sys.argv[1:4]; H=os.path.dirname(os.path.abspath(__file__))
t,y,s,q,pf=visits(ep,floor=0.)
with open(H+'/gaia_visits.csv','w',newline='\n') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow('days_from_j2017_5 position_mas error_mas scan_angle_rad parallax_factor'.split())
    for r in zip(t,y,s,q,pf): w.writerow([f'{v:.5f}' for v in r])
rows=[]
for l in open(udry):
    c=l.split('\t')
    if len(c)==4 and c[0].strip().isdigit(): rows.append((float(c[1])-2457936.,1000*float(c[2]),1000*float(c[3]),'CORALIE'))
for l in open(hires,encoding='utf8'):
    c=l.split('\t')
    if len(c)>5 and c[0].strip().isdigit(): rows.append((float(c[2])-2457936.,float(c[3]),float(c[4]),'HIRES'))
with open(H+'/velocities.csv','w',newline='\n') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow('days_from_j2017_5 velocity_m_s error_m_s instrument'.split())
    for r in rows: w.writerow([f'{r[0]:.5f}',f'{r[1]:.2f}',f'{r[2]:.2f}',r[3]])
print(len(t),len(rows))
