# removes pairs already in the Washington Double Star catalogue (WDS) or its supplement (WDSS, which holds the Gaia wide-binary lists)
import sys,re,time,urllib.request,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
U='https://www.astro.gsu.edu/wds/Supplement/wdss_summ.txt'; SIZE=785523830
def get(a,b):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(U,headers={'Range':f'bytes={a}-{b}'}),timeout=30).read().decode('latin1')
        except Exception: time.sleep(1+k)
    raise RuntimeError('range failed')
pat=re.compile(r'\n(\d{7})([+-]\d{6}) ')
def key(ra): return ra/15*3600   # seconds of time
def ks(s): return int(s[:2])*3600+int(s[2:4])*60+int(s[4:7])/10
def seek(sec):
    lo,hi=0,SIZE-1
    while hi-lo>30000:
        mid=(lo+hi)//2; m=pat.search(get(mid,mid+500))
        if not m: hi=mid; continue
        if ks(m[1])<sec: lo=mid
        else: hi=mid
    return lo
def pos(l):
    c=l[118:136]
    try: return 15*(int(c[0:2])+int(c[2:4])/60+float(c[4:9])/3600),(int(c[10:12])+int(c[12:14])/60+float(c[14:18])/3600)*(-1 if c[9]=='-' else 1)
    except ValueError: return None
def wdss(ra,dec,rad=8):
    # lines are filed under the primary, so look around the companion and return components close to it
    s=key(ra); w=(rad/np.cos(np.radians(dec)))/15+.3; a=seek(max(0,s-w-1)); txt=get(max(0,a-400),min(SIZE-1,a+90000)); out=[]
    for l in txt.split('\n'):
        p=pos(l)
        if p and np.hypot((p[0]-ra)*np.cos(np.radians(dec)),p[1]-dec)*3600<rad: out.append(l[:16].strip()+'|'+l[34:43].strip()+'|'+l[46:56].strip()+'|'+l[91:135].strip())
    return out
W=pd.read_csv('wds_near.csv').drop_duplicates('line').reset_index(drop=True)
def wp(l):
    c=l[112:130]
    try: return 15*(int(c[0:2])+int(c[2:4])/60+float(c[4:9])/3600),(int(c[10:12])+int(c[12:14])/60+float(c[14:18])/3600)*(-1 if c[9]=='-' else 1)
    except ValueError: return 15*(int(l[0:2])+int(l[2:5])/600),(int(l[6:8])+int(l[8:10])/60)*(-1 if l[5]=='-' else 1)
WR,WD=map(np.array,zip(*[wp(l) for l in W.line]))
def wds(r):
    # the first star of a listed pair may be the target, the companion, or another member, so compare the place of the second star too
    Y=17.5/3.6e6; ra=r.ra-r.pmra*Y/np.cos(np.radians(r.dec)); de=r.dec-r.pmdec*Y; c=np.cos(np.radians(de)); dx=((WR-ra+180)%360-180)*c*3600; dy=(WD-de)*3600; o=[]
    bx,by=r.sep*np.sin(np.radians(r.pa)),r.sep*np.cos(np.radians(r.pa))
    for i in np.where(np.hypot(dx,dy)<450)[0]:
        l=W.line[i]
        try: sep=float(l[51:57]); pa=float(l[42:45])
        except ValueError: continue
        x,y=dx[i]+sep*np.sin(np.radians(pa)),dy[i]+sep*np.cos(np.radians(pa)); tol=max(2.5,.06*r.sep)
        hit=np.hypot(x-bx,y-by)<tol and np.hypot(dx[i],dy[i])<max(3,tol) or (np.hypot(dx[i]-bx,dy[i]-by)<tol and np.hypot(x,y)<tol) or (r.sep<3 and sep<3.5 and np.hypot(dx[i],dy[i])<4) or (np.hypot(x-bx,y-by)<1.5) or (np.hypot(dx[i]-bx,dy[i]-by)<1.5 and r.sep>3)
        if hit: o.append(l[:22].strip()+f' {sep:.1f} {pa:.0f} '+l[58:69].strip())
    return o
if __name__=='__main__':
    c=pd.read_csv(sys.argv[1],dtype={'source_id':str,'b_source_id':str}); c['wds']=[';'.join(wds(r)) for r in c.itertuples()]; print('pairs',len(c),'in WDS',(c.wds!='').sum())
    y=17.5; n=c[c.wds==''].copy(); ra=n.b_ra-n.b_pmra*y/3.6e6/np.cos(np.radians(n.b_dec)); de=n.b_dec-n.b_pmdec*y/3.6e6
    with ThreadPoolExecutor(24) as ex: n['wdss']=[';'.join(x) for x in ex.map(lambda p:wdss(*p),zip(ra,de))]
    print('of the rest, in WDSS',(n.wdss!='').sum(),'; in neither',(n.wdss=='').sum()); n.to_csv(sys.argv[1].replace('pass','rest'),index=False)
