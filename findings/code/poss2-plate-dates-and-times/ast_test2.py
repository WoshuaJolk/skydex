import json,re,os,time,sys,urllib.request,urllib.parse,numpy as np,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from scipy.ndimage import map_coordinates,median_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=json.load(open('fresh_hits.json'))
def get(u,n=3):
    for k in range(n):
        try: return urllib.request.urlopen(u,timeout=40).read()
        except Exception as e: err=e; time.sleep(2+2*k)
    raise err
def one(o):
    m=re.match(r'(\d{4}-\d\d-\d\d)T(\d\d):(\d\d)',o['ut']); j0=Time(m[1]).jd; dec=(int(m[2])+int(m[3])/100)/24; clk=(int(m[2])+int(m[3])/60)/24
    try:
        q=dict(format='text',COMMAND=f"'{o['ast']};'",EPHEM_TYPE='OBSERVER',CENTER="'675@399'",START_TIME=f"'JD{j0-1.2}'",STOP_TIME=f"'JD{j0+2.8}'",STEP_SIZE="'30m'",QUANTITIES="'1'",ANG_FORMAT='DEG',CSV_FORMAT='YES',CAL_FORMAT='JD',EXTRA_PREC='YES')
        t=get('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q)).decode().split('$$SOE')[1].split('$$EOE')[0]
        t='\n'.join(l for l in t.split('\n') if l.count(',')>=5 and l.split(',')[3].strip())
        if not t: raise ValueError('empty ephemeris')
        E=np.array([[float(l.split(',')[i]) for i in(0,3,4)] for l in t.strip().split('\n')]); E[:,1]=np.unwrap(E[:,1],period=360)
        P=lambda j:(np.interp(j,E[:,0],E[:,1]),np.interp(j,E[:,0],E[:,2])); res=[]
        for d in(-1,0,1):
            ra,de=P(j0+d+dec+.6/24); f=f"cut/{o['sv'][-1]}{o['ast']}_{o['plate']}_{d}.fits"
            if not os.path.exists(f):
                b=get('https://archive.stsci.edu/cgi-bin/dss_search?'+urllib.parse.urlencode(dict(v=dict(F='poss2ukstu_red',J='poss2ukstu_blue',N='poss2ukstu_ir')[o['sv'][-1]],r='%.6f'%(ra%360),d='%.6f'%de,e='J2000',h=5,w=5,f='fits',c='none')))
                if b[:6]!=b'SIMPLE': res.append(None); continue
                open(f,'wb').write(b)
            h=fits.open(f)[0]; hd=h.header; pl=hd['PLATEID'].strip(); ex=float(hd['EXPOSURE']); a=h.data.astype(float); w=WCS(hd,naxis=2) if hd.get('CTYPE1') else None
            r=dict(d=d,plate=pl,exp=ex,img=a)
            if pl==o['plate'] and w is not None:
                z=a-np.median(a); s=1.48*np.median(abs(z)); tt=np.linspace(0,ex/1440,25)
                def sc(off,dx=0,dy=0):  # low quantile of brightness along the predicted trail starting off days after 0h of that date
                    x,y=w.all_world2pix(*P(j0+d+off+tt),0); return np.percentile(map_coordinates(z,[y+dy,x+dx],order=1,mode='constant',cval=0),20)/s
                G=np.arange(-60,61,2)/1440; J=[(dx,dy) for dx in(-1,0,1) for dy in(-1,0,1)]; q=np.array([max(sc(dec+g,*k) for k in J) for g in G]); i=q.argmax()
                rng=np.random.default_rng(1); bg=np.array([sc(dec,*rng.uniform(-100,100,2)) for _ in range(300)])
                r.update(score=q[i],off=G[i]*1440,at_dec=max(sc(dec,*k) for k in J),at_clk=max(sc(clk,*k) for k in J),fap=float((bg>=q[i]).mean()),xy=w.all_world2pix(*P(j0+d+dec+tt),0))
            res.append(r)
        return o,res,(clk-dec)*1440
    except Exception as e: return o,repr(e)[:120],0
with ThreadPoolExecutor(4) as ex: R=list(ex.map(one,H))
json.dump([dict(o,clkdec=cd,res=[None if r is None else {k:float(r[k]) if k!='plate' else r[k] for k in('d','plate','exp','score','off','at_dec','at_clk','fap') if k in r} for r in res]) if isinstance(res,list) else dict(o,err=res) for o,res,cd in R],open('fresh_result.json','w')); sys.exit()
print('asteroid plate listed-UT | day: best trail score (chance), start offset from decimal time in min | clock-minus-decimal')
for k,(o,res,cd) in enumerate(R):
    if isinstance(res,str): print(o['ast'],o['plate'],'FAILED',res); continue
    s=''
    for c,r in enumerate(res):
        A=ax[k,c]; A.axis('off')
        if r is None: s+=' | no image'; continue
        lo,hi=np.percentile(r['img'],(5,99.5)); A.imshow(r['img'],origin='lower',cmap='gray_r',vmin=lo,vmax=hi); A.set_title(f"{o['ast']} {r['plate']} day{r['d']:+d}",fontsize=7)
        if 'score' in r: s+=f" | {r['d']:+d}: {r['score']:.1f} ({r['fap']:.3f}) {r['off']:+.0f}m"; A.plot(r['xy'][0][[0,-1]],r['xy'][1][[0,-1]]+8,'r-',lw=.7)
        else: s+=f" | {r['d']:+d}: plate {r['plate']}"
    print(o['ast'],o['plate'],o['ut'][:16],'exp',next((r['exp'] for r in res if r),None),s,f'| {cd:+.0f}')
plt.tight_layout(); plt.savefig('sheet.png',dpi=70)
