"""Older public DECam images (2015-2022) that the frozen S067 orbit can fall on, allowing for forecast error."""
import sys,json,re,collections,urllib.request,pickle,time,csv; from orbB import *; from astropy.time import Time; from concurrent.futures import ThreadPoolExecutor as TP
i=sys.argv[1]; o=objB(i); p0,P=pickle.load(open(f'froz_{i}.pkl','rb')); P=p0+2*(P[::20]-p0)
rd=lambda w:(np.degrees(np.arctan2(w[...,1],w[...,0]))%360,np.degrees(np.arcsin(w[...,2])))
def sky(p,m): return rd(o.sky(p,utc2tdb(m),obs_ctio(m))[0])
G=np.arange(56400.,60480.,4); OB=obs_ctio(G); TD=utc2tdb(G); A=np.array([rd(o.sky(p,TD,OB)[0]) for p in P]); 
for d in ('2013-10-01','2014-10-01','2015-10-01','2017-10-01','2019-10-01','2021-10-01'): k=np.argmin(abs(G-Time(d).mjd)); q=A[:,:,k]; print(d,'ra dec',q.mean(0).round(3),'1sig"',(3600*q.std(0)).round(1))
def qy(a):
    lo,hi=a; k=(G>=Time(lo).mjd-5)&(G<=Time(hi).mjd+5); r,d=A[:,0][:,k],A[:,1][:,k]; b={"outfields":["md5sum","dateobs_center","caldat","ifilter","exposure","proposal","archive_filename","release_date","depth","hdu:hdu_idx","hdu:ra_min","hdu:ra_max","hdu:dec_min","hdu:dec_max"],"search":[["instrument","decam"],["proc_type","instcal"],["prod_type","image"],["hdu:ra_center",r.min()-.18,r.max()+.18],["hdu:dec_center",d.min()-.1,d.max()+.1],["caldat",lo,hi]]}
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://astroarchive.noirlab.edu/api/adv_search/find/?rectype=hdu&limit=50000',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=90))[1:]
        except Exception as x: err=x; time.sleep(3)
    print('QUERY FAILED',a,err); return []
S=[(f'{y}-{a}',f'{y+(b<a)}-{b}') for y in range(2013,2025) for a,b in(('07-01','08-31'),('09-01','10-31'),('11-01','02-28'))]; S=[s for s in S if s[0]<'2024-05']
with TP(3) as ex: D=sum(ex.map(qy,S),[])
v={}
for x in D: n=int((re.search(r'_v(\d+)',x['archive_filename']) or [0,-1])[1]); v[x['dateobs_center']]=max(v.get(x['dateobs_center'],(-9,'')),(n,x['md5sum']))
out=[]; seen={round(float(x['mjd']),3) for x in csv.DictReader(open('hold_'+i+'.csv'))}
for x in D:
    if v[x['dateobs_center']][1]!=x['md5sum']: continue
    m=Time(x['dateobs_center'].rstrip('Z'),scale='utc').mjd; bnd=x['ifilter'].split()[0]
    if bnd not in('g','r','i','z','VR') or float(x['exposure'])<30 or m>60475: continue
    c=np.array([[np.interp(m,G,a[0]),np.interp(m,G,a[1])] for a in A]); f=((c[:,0]>float(x['hdu:ra_min']))&(c[:,0]<float(x['hdu:ra_max']))&(c[:,1]>float(x['hdu:dec_min']))&(c[:,1]<float(x['hdu:dec_max']))).mean()
    if f<.05 or round(m,3) in seen or x['release_date'][:10]>'2026-12-28': continue
    lo,hi=c.min(0),c.max(0); h=80/3600; out.append(dict(obj=i,mjd=m,band=bnd,exp=float(x['exposure']),depth=x['depth'],md5=x['md5sum'],hdu=x['hdu:hdu_idx'],frac=f,ra_lo=lo[0]-h,ra_hi=hi[0]+h,de_lo=lo[1]-h,de_hi=hi[1]+h,caldat=x['caldat'],prop=x['proposal']))
out.sort(key=lambda r:r['mjd']); print(len(out)); snr=0
for r in out: 
    dp=float(r['depth'] or 0); r24={'r':24.75,'g':25.6,'i':24.6,'z':24.5,'VR':24.8}[r['band']]; q=5*10**(-.4*(r24-dp)) if dp else 0; snr+=q*q; print(r['caldat'],r['band'],r['exp'],r['depth'],r['hdu'],round(r['frac'],2),r['prop'],'S/N~',round(q,1))
print('total expected',round(snr**.5,1)); w=csv.DictWriter(open(f'oldC_{i}.csv','w',newline=''),out[0].keys()); w.writeheader(); w.writerows(out)
