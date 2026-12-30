# position of the star in 2000 from UCAC5, and how well UCAC5 does for neighbours of similar brightness
import csv,json,numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f) if l.strip() and l[0]!='#']; h=[x.strip() for x in L[0]]; return [dict(zip(h,[x.strip() for x in l])) for l in L[3:]]
def fac(t,ra,de):
    p=get_body_barycentric('earth',Time(t,format='jyear')).xyz.to_value('au'); a,d=np.radians([ra,de]); return p[0]*np.sin(a)-p[1]*np.cos(a),p[0]*np.cos(a)*np.sin(d)+p[1]*np.sin(a)*np.sin(d)-p[2]*np.cos(d)
f=lambda x:float(x) if x else np.nan
U=tsv('uc.tsv'); G=tsv('dr3.tsv'); gp=np.array([[f(g[k]) for k in('RA_ICRS','DE_ICRS','Plx','pmRA','pmDE','RUWE','Gmag')] for g in G]); gp=gp[np.isfinite(gp[:,:6]).all(1)]; out=[]
for u in U:
    ep=f(u['EPucac']); ra,de=f(u['RAgaia']),f(u['DEgaia']); pr,pd=f(u['pmRA']),f(u['pmDE']); c=np.cos(np.radians(de)); dt=15-(ep-2000)
    # UCAC position itself, relative to the DR3 place in 2016
    k=np.argmin(np.hypot((gp[:,0]-gp[:,3]/3.6e6/c-ra)*c,gp[:,1]-gp[:,4]/3.6e6-de)); g=gp[k]
    if np.hypot((g[0]-g[3]/3.6e6/c-ra)*c,g[1]-g[4]/3.6e6-de)*3600>.3: continue
    x=((ra-g[0])*c*3.6e6-pr*dt,(de-g[1])*3.6e6-pd*dt); a,b=fac(ep,g[0],g[1]); T=ep-2016
    r=(x[0]-g[3]*T-g[2]*a,x[1]-g[4]*T-g[2]*b); out.append([f(u['f.mag']),f(u['Nu']),ep,g[2],np.hypot(g[3],g[4]),g[5],*r,f(u['e_pmRA'])*dt,f(u['e_pmDE'])*dt,*x,a,b,*g[:2]])
O=np.array(out); i=np.argmin(np.hypot(O[:,14]-200.3945512,O[:,15]-3.7651498)); t=O[i]; m=(np.arange(len(O))!=i)&(O[:,5]<1.4)&(O[:,0]<12.6)
print('target: UCAC mag %.2f images %d epoch %.3f, parallax offset removed (%.1f, %.1f) mas'%(t[0],t[1],t[2],t[3]*t[12],t[3]*t[13]),'catalogue error %.0f %.0f mas'%(t[8],t[9]))
for lo,hi in((8,12.6),(10.8,12.2),(11.2,12)):
    k=m&(O[:,0]>lo)&(O[:,0]<hi); md=np.median(O[k,6:8],0); s=1.4826*np.median(abs(O[k,6:8]-md),0); print('neighbours mag %g-%g: %d, median offset %.1f %.1f, robust scatter %.1f %.1f mas, catalogue error %.0f'%(lo,hi,k.sum(),*md,*s,np.median(O[k,8])),'beyond 60 mas:',(abs(O[k,6:8]-md)>60).any(1).sum())
print('target against its straight DR3 path: %.1f %.1f mas'%(t[6],t[7]))
json.dump(dict(epoch=t[2],ra2016=t[14],de2016=t[15],dx=t[10]-md[0],dy=t[11]-md[1],fa=t[12],fd=t[13],s=[float(max(a,b)) for a,b in zip(s,t[8:10])]),open('ucac.json','w'))
