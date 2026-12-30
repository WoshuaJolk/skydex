import sys,json,csv,re,urllib.request; from orb import *; import pickle; from concurrent.futures import ThreadPoolExecutor as TP
i=sys.argv[1]; o=objs([i])[i]; p,ch=pickle.load(open(f'orbit_{i}.pkl','rb'))
def sky(m):
    m=np.atleast_1d(m); w=o.sky(p,utc2tdb(m),obs_ctio(m))[0]; return np.degrees(np.arctan2(w[:,1],w[:,0]))%360,np.degrees(np.arcsin(w[:,2]))
def q(a):
    lo,hi=a; m=np.arange(Time(lo).mjd,Time(hi).mjd+1); r,d=sky(m)
    b={"outfields":["md5sum","dateobs_center","caldat","ifilter","exposure","proposal","archive_filename","release_date","depth","hdu:hdu_idx","hdu:ra_min","hdu:ra_max","hdu:dec_min","hdu:dec_max"],"search":[["instrument","decam"],["proc_type","instcal"],["prod_type","image"],["hdu:ra_center",r.min()-.18,r.max()+.18],["hdu:dec_center",d.min()-.1,d.max()+.1],["caldat",lo,hi]]}
    for t in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://astroarchive.noirlab.edu/api/adv_search/find/?rectype=hdu&limit=50000',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=90))[1:]
        except Exception as e: err=e
    print(a,err); return []
S=[('2023-07-01','2023-09-30'),('2023-10-01','2024-02-28'),('2024-06-01','2024-08-31'),('2024-09-01','2024-10-20'),('2024-10-21','2024-11-15'),('2024-11-16','2025-02-28'),('2025-06-01','2026-02-28')]
with TP(3) as ex: D=sum(ex.map(q,S),[])
v={}; 
for x in D:
    k=x['dateobs_center']; n=int((re.search(r'_v(\d+)',x['archive_filename']) or [0,-1])[1]); v[k]=max(v.get(k,(-9,'')),(n,x['md5sum']))
out=[]
for x in D:
    if v[x['dateobs_center']][1]!=x['md5sum'] or x['release_date'][:10]>'2026-12-28': continue
    b=x['ifilter'].split()[0]
    if x['caldat']>='2025-06-01' and b!='g': continue      # r,i of this season were used in the search
    if b not in 'gri' : continue
    m=Time(x['dateobs_center'].rstrip('Z'),scale='utc').mjd; r,d=sky(m); r,d=r[0],d[0]; e=.003
    if float(x['hdu:ra_min'])+e<r<float(x['hdu:ra_max'])-e and float(x['hdu:dec_min'])+e<d<float(x['hdu:dec_max'])-e:
        h=70/3600; out.append(dict(obj=i,mjd=m,band=b,exp=float(x['exposure']),depth=x['depth'],md5=x['md5sum'],hdu=x['hdu:hdu_idx'],frac=1+(m>60400),ra_lo=r-h,ra_hi=r+h,de_lo=d-h,de_hi=d+h,caldat=x['caldat'],prop=x['proposal']))
w=csv.DictWriter(open(f'hold_{i}.csv','w',newline=''),out[0].keys()); w.writeheader(); w.writerows(out)
import collections; print(i,len(out),collections.Counter((x['caldat'][:4] if x['mjd']<60750 else 'g25',x['band']) for x in out),'nights',len({x['caldat'] for x in out}))
