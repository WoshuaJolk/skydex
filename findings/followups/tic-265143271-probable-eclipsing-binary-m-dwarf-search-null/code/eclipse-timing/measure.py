"""Eclipse times of TIC 265143271 and seven comparison binaries, from 13 x 13 pixel TESScut cutouts.
Downloads the cutouts (about 2 GB) to the folder given, then writes times.csv there.
Times are BTJD (TDB) at the Solar System's centre, for each star's own position: the file's correction is taken off and a new one is put on.
usage: python measure.py FOLDER"""
import sys,os,io,glob,time,zipfile,urllib.request,concurrent.futures as cf,numpy as np
from astropy.io import fits; from astropy.time import Time; from astropy.coordinates import SkyCoord,get_body_barycentric; import astropy.units as u
from scipy.optimize import least_squares
RAW=sys.argv[1] if len(sys.argv)>1 else "cutouts"; SECTORS=(13,27,39,66,67,93,94,101,102)
STARS={"TIC 265143271":(297.56182145510405,-81.07130704449384,1.578662),
 "J2008-8411":(302.1853795154796,-84.18378601795588,2.085635616496279),
 "J2110-8225":(317.58126614014964,-82.42425757860518,1.1674563756492677),
 "J1915-7623":(288.93624148015925,-76.38942040434264,0.6121989318519253),
 "J1913-7645":(288.3417301012855,-76.7558249811477,1.1074177291929561),
 "J1919-8158":(289.98820592233335,-81.97465426464157,2.0734853405601714),
 "J1918-7932":(289.6458309850639,-79.54363853845891,1.1537349406251494),
 "J2040-7925":(310.12469,-79.42867,2.3195)}
def download(a):
    name,s=a; ra,dec,_=STARS[name]; d=f"{RAW}/{name}"; os.makedirs(d,exist_ok=True)
    if glob.glob(f"{d}/tess-s{s:04d}*.fits"): return
    for k in range(3):
        try:
            z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra}&dec={dec}&x=13&y=13&units=px&sector={s}",timeout=100).read()))
            for f in z.namelist():
                if f.endswith(".fits"): open(f"{d}/{os.path.basename(f)}","wb").write(z.read(f))
            return
        except Exception as e: err=e; time.sleep(3)
    print("not downloaded:",name,s,err)
def bary(t_sc,ra,dec):
    """Light time (d) between the Earth's centre and the barycentre. t_sc = BTJD of the spacecraft clock (TDB)."""
    n=np.array(SkyCoord(ra*u.deg,dec*u.deg).cartesian.xyz); g=np.arange(t_sc.min()-.5,t_sc.max()+1,.25)
    p=get_body_barycentric("earth",Time(g+2457000,format="jd",scale="tdb"),ephemeris="builtin").xyz.to_value("km").T@n/299792.458/86400
    from scipy.interpolate import CubicSpline
    return CubicSpline(g,p)(t_sc)
def load(f,ra,dec,h):
    with fits.open(f) as q:
        d=q[1].data; t=np.array(d["TIME"],float); c=np.array(d["TIMECORR"],float); fl=np.array(d["FLUX"],float); ql=np.array(d["QUALITY"]); sec=q[0].header["SECTOR"]; cen=(q[0].header["CAMERA"],q[0].header["CCD"])
    ok=np.isfinite(t)&(ql==0)&np.isfinite(fl).all((1,2)); t,c,fl=t[ok],c[ok],fl[ok]
    if len(t)<200 or not np.nanmax(np.nanmedian(fl,0))>0: return None
    m=np.nanmedian(fl,0); yy,xx=np.mgrid[:13,:13]; r=np.maximum(abs(yy-6),abs(xx-6)); ap=r<=h; ring=(r>=4)
    dark=ring&(m<=np.percentile(m[ring],35)); bg=np.median(fl[:,dark],1); y=fl[:,ap].sum(1)-bg*ap.sum()
    sc=t-c; b=bary(sc,ra,dec); tt=sc+b; ex=np.median(np.diff(t))
    good=bg<np.median(bg)+6*1.4826*np.median(abs(bg-np.median(bg)))+.15*np.median(y)/ap.sum()
    good&=np.isfinite(y); return dict(sec=int(sec),cam=cen,t=tt[good],y=y[good]/np.median(y[good]),ex=ex,dcorr=float(np.median(b-c)*86400))
def shape(x,w,g,ex):
    """Smooth symmetric dip of depth 1, averaged over the exposure. w = width, g = flatness of the floor."""
    o=(np.arange(9)-4)/9*ex; z=(x[:,None]+o)/w; p=1-np.exp(1-np.cosh(np.clip(z,-25,25))); return (1-np.abs(p)**g).mean(1)
def windows(S,T0,P,half):
    n=np.round((S["t"]-T0)/P); x=S["t"]-T0-n*P; k=abs(x)<half; return n[k].astype(int),x[k],S["y"][k]
def clean(n,x,wid,half,ex):
    good=[]
    for e in np.unique(n):
        q=x[n==e]; step=max(ex,.0023)
        if ((q<-wid*.35).sum()>=.65*(half-.35*wid)/step) and ((q>wid*.35).sum()>=.65*(half-.35*wid)/step) and (abs(q)<wid*.5).sum()>=.7*wid/step: good.append(e)
    return np.array(good,int)
def fit(S,T0,P,half,w,g,ev,kind=1):
    """Shift of all eclipses in ev against T0 + nP, one depth, own polynomial (order kind) for each eclipse."""
    n,x,y=windows(S,T0,P,half); k=np.isin(n,ev); n,x,y=n[k],x[k],y[k]; idx=[np.where(n==e)[0] for e in ev]
    B=[np.vander(x[i]/half,kind+1) for i in idx]; Pj=[np.eye(len(i))-b@np.linalg.pinv(b) for i,b in zip(idx,B)]
    Y=[p@y[i] for p,i in zip(Pj,idx)]
    def per(s,wt=None):
        """sums for each eclipse: model.model, model.data, data.data"""
        m=shape(x-s,w,g,S["ex"]); q=[p@m[i] for p,i in zip(Pj,idx)]; return np.array([[a@a,a@b,b@b] for a,b in zip(q,Y)])
    grid=np.arange(-30,30.01,.5)/1440; T=np.array([per(s) for s in grid])     # grid x eclipse x 3
    def best(wt):
        c=(T*wt[None,:,None]).sum(1); chi=c[:,2]-c[:,1]**2/c[:,0]; j=int(np.argmin(np.where(c[:,1]<0,chi,np.inf)));
        if j in (0,len(grid)-1): return np.nan,np.nan
        a=np.polyfit(grid[j-1:j+2]-grid[j],chi[j-1:j+2],2); s=grid[j]-a[1]/2/a[0]; return s,-np.interp(s,grid,c[:,1]/c[:,0])
    s,d=best(np.ones(len(ev))); bs=np.array([best(np.bincount(RNG.integers(0,len(ev),len(ev)),minlength=len(ev)).astype(float))[0] for _ in range(300)]) if len(ev)>2 else np.array([np.nan])
    each=np.array([best((np.arange(len(ev))==j).astype(float))[0] for j in range(len(ev))]); m=shape(x-s,w,g,S["ex"]); res=np.concatenate([Y[j]+d*(Pj[j]@m[i]) for j,i in enumerate(idx)])
    return s,d,float(np.nanstd(bs)),each,float(res.std())
def run(name,ra,dec,P,h=1,kind=1,wide=1.,SS=None):
    global RNG; RNG=np.random.default_rng(20261228)
    SS=SS or sorted([q for q in (load(f,ra,dec,h) for f in glob.glob(f"{RAW}/{name}/*.fits")) if q],key=lambda s:(s["sec"],s["cam"]))
    ref=[s for s in SS if s["sec"] in (66,67)]; t=np.concatenate([s["t"] for s in ref]); y=np.concatenate([s["y"]/np.median(s["y"]) for s in ref])
    # find the two eclipses by folding sectors 66 and 67, with a small search of the period
    def fold(p,nb=100):
        ph=((t-3100)/p)%1; b=(ph*nb).astype(int); c=np.bincount(b,minlength=nb); m=np.bincount(b,y,nb)/np.maximum(c,1); return m,((y-m[b])**2).sum()
    ps=P*(1+np.arange(-120,121)*2.5e-5); P=ps[np.argmin([fold(p)[1] for p in ps])]; m,_=fold(P,200); i=int(np.argmin(m)); T1=3100+(i+.5)/200*P
    ph=(np.arange(200)-i)%200; far=(ph>60)&(ph<140); k=np.where(far,m,9).argmin(); T2=3100+(k+.5)/200*P
    out=dict(name=name,P_local=P,rows=[]); par={}
    for lab,T0 in (("deep",T1),("shallow",T2)):
        def cost(v,full=False):
            r=[]
            for S in ref:
                n,x,yy=windows(S,T0,P,.13*P)
                for e in np.unique(n):
                    q=n==e
                    if q.sum()<30: continue
                    A=np.column_stack([np.ones(q.sum()),x[q],-shape(x[q]-v[0],np.exp(v[1]),np.exp(v[2]),S["ex"])]); r.append(yy[q]-A@np.linalg.lstsq(A,yy[q],rcond=None)[0])
            return np.concatenate(r)
        b=min((least_squares(cost,[0,np.log(w0*P),0.],x_scale=[.003,.2,.5],bounds=([-.03*P,np.log(.004*P),-2.5],[.03*P,np.log(.12*P),4]),loss="soft_l1",f_scale=.002) for w0 in (.015,.04)),key=lambda q:q.cost); T0+=b.x[0]; w,g=np.exp(b.x[1:])
        xx=np.linspace(0,.13*P,3000); pr=shape(xx,w,g,1e-6); W=2*xx[pr>.03].max(); half=min(max(W*1.25,.11)*wide,.24*P); par[lab]=(T0,w,g,W,half)
    def coarse(S):
        """Shift of the sector against the local period, within a quarter of an orbit, from both kinds together."""
        best=(np.inf,0.)
        for c in np.arange(-.25*P,.25*P,min(.0035,.1*par["deep"][3])):
            A=[np.ones(len(S["t"])),S["t"]-S["t"].mean()]
            for T0,w,g,W,half in par.values(): x=(S["t"]-T0-c+P/2)%P-P/2; A.append(-shape(x,w,g,S["ex"]))
            A=np.column_stack(A); v,r,*_=np.linalg.lstsq(A,S["y"],rcond=None); q=((S["y"]-A@v)**2).sum()
            if v[2]>0 and v[3]>0 and q<best[0]: best=(q,c)
        return best[1]
    for S in SS:
        c0=coarse(S)
        for lab,(T0,w,g,W,half) in par.items():
            T0=T0+c0
            n,x,_=windows(S,T0,P,half); ev=clean(n,x,W,half,S["ex"])
            if len(ev)<2: out["rows"].append(dict(sec=S["sec"],kind=lab,n=len(ev))); continue
            s,d,e,each,sc=fit(S,T0,P,half,w,g,ev,kind); mid=int(np.round(np.mean(ev))); tm=T0+mid*P+s
            out["rows"].append(dict(sec=S["sec"],kind=lab,n=len(ev),E=mid,t=float(tm),err=float(e),depth=float(d),each=[float(v) for v in each],scatter=sc))
    out["shape"]={k:[float(v) for v in x] for k,x in par.items()}; out["clock"]={f"{s['sec']}-{s['cam']}":[s["dcorr"],s["ex"]*1440,len(s["t"])] for s in SS}
    return out,SS
def one(name):
    o=run(name,*STARS[name]); return [(name,r["sec"],r["kind"],r["n"],f"{r['t']:.6f}",f"{r['err']*1440:.3f}",f"{r['depth']:.5f}") for r in o[0]["rows"] if "t" in r and np.isfinite(r["t"]+r["err"])]
if __name__=="__main__":
    with cf.ThreadPoolExecutor(6) as p: list(p.map(download,[(n,s) for n in STARS for s in SECTORS]))
    with cf.ProcessPoolExecutor(min(9,os.cpu_count())) as p: R=[r for x in p.map(one,STARS) for r in x]
    with open(f"{RAW}/times.csv","w") as f: f.write("star,sector,eclipse,number_of_eclipses,btjd_tdb,error_min,depth\n"+"".join(",".join(map(str,r))+"\n" for r in R))
    print(len(R),"times written")
