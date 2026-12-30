# how long do transits last compared with the longest one for a circular orbit? confirmed planets against false positives in the ExoFOP TOI list
import csv,numpy as np
f=lambda x:float(x) if x not in('',None) else np.nan
A=[]
for r in csv.DictReader(open('toi.csv')):
    p,D,R,g,dep,rp,e=[f(r[k]) for k in('Period (days)','Duration (hours)','Stellar Radius (R_Sun)','Stellar log(g) (cm/s^2)','Depth (ppm)','Planet Radius (R_Earth)','Duration (hours) err')]
    if not np.isfinite([p,D,R,g,dep]).all() or p<=0 or D<=0 or R<=0: continue
    q=D/(13*(p/365.25)**(1/3)*(10**(g-4.438)/R)**(-1/3)*(1+min(dep,2.5e5)**.5/1e3)); A.append((r['TOI'],r['TFOPWG Disposition'],p,q,R,rp,f(r['Planet SNR']),g,e/D if e==e else np.nan))
d=np.array([a[1] for a in A]); P,q,R,rp,snr,g,er=np.array([a[2:] for a in A]).T; good=np.isin(d,('CP','KP')); bad=np.isin(d,('FP','FA')); print('usable',len(A),'planets',good.sum(),'false',bad.sum())
for nm,m in(('all, dwarfs (log g > 4.2), P < 10 d',(P<10)&(g>4.2)),('  and radius below 6 Earths',(P<10)&(g>4.2)&(rp<6)),('  and radius below 6, P < 5 d',(P<5)&(g>4.2)&(rp<6)),('  and radius below 6, P 5-10 d',(P>=5)&(P<10)&(g>4.2)&(rp<6)),('  and radius below 6, duration error < 15%',(P<10)&(g>4.2)&(rp<6)&(er<.15))):
    a,b=q[m&good],q[m&bad]; print(nm,'| planets',len(a),'false',len(b),'| median %.2f %.2f'%(np.median(a),np.median(b)),'|',' '.join('>%.2f: %d (%.1f%%) / %d (%.1f%%)'%(c,(a>c).sum(),100*(a>c).mean(),(b>c).sum(),100*(b>c).mean()) for c in(1.1,1.2,1.3)))
m=(P<10)&(g>4.2)&(rp<6)&good&(q>1.2)
for i in np.where(m)[0]: print(A[i][0],d[i],'P %.2f ratio %.2f R* %.2f Rp %.1f err %.2f'%(P[i],q[i],R[i],rp[i],er[i]))
