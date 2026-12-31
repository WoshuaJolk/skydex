"""F322W2 strips round each first-tile candidate, by byte range, from the public S3 copy."""
import sys,json,time,warnings,urllib.request,numpy as np; warnings.filterwarnings("ignore"); sys.path.insert(0,"t2")
from pathlib import Path; from scipy.optimize import minimize_scalar; from astropy.io import fits; from astropy.wcs import WCS; from orbit import Orbit,observer,AS,frame,unit
L=Path("lw"); U="https://stpubdata.s3.amazonaws.com/jwst/public/jw07700/"; m=json.load(open("t2/nrca1_meta.json")); mj=np.array(m["mjd"]); obs=observer("t2/jwst_ephem.json"); O=json.load(open("t2/results.json"))["objects"]
def get(n,a,b):
    for k in range(3):
        try: r=urllib.request.urlopen(urllib.request.Request(U+n.split("_")[0]+"/"+n,headers={"User-Agent":"skydex-analysis","Range":f"bytes={a}-{b}"}),timeout=120); assert r.status==206; return r.read()
        except Exception as e: print("retry",e); time.sleep(20*(k+1))
    raise SystemExit("failed "+n)
def head(n):
    f=L/(n+".hdr")
    if not f.exists(): f.write_bytes(get(n,0,99999)); time.sleep(.3)
    b=f.read_bytes(); p=0; H=[]
    while len(H)<2:
        e=p
        while True:
            c=b[e:e+2880]; assert len(c)==2880; e+=2880
            if any(c[i:i+8]==b"END     " for i in range(0,2880,80)): break
        H.append(fits.Header.fromstring(b[p:e].decode("ascii","replace"))); p=e
    assert H[1]["EXTNAME"]=="SCI" and H[1]["BITPIX"]==-32 and H[0]["FILTER"]=="F322W2" and H[1]["NAXIS1"]==2048; return H[0],H[1],p
for i,o in enumerate(O):
    t=np.array(o["mjd"]); tm=t.mean(); ra0,de0=np.mean(o["ra"]),np.mean(o["dec"]); orb=Orbit(obs,t,tm,ra0,de0); s=np.array([unit(a,d) for a,d in zip(o["ra"],o["dec"])]); X=(s@orb.e)/(s@orb.n)*AS; Y=(s@orb.q)/(s@orb.n)*AS
    def f(g,full=False):
        dz,px,py=orb.design(g); A=np.c_[np.ones(3),orb.t]; ca=np.linalg.lstsq(A,X*dz-px,rcond=None)[0]; cb=np.linalg.lstsq(A,Y*dz-py,rcond=None)[0]; r=np.r_[A@ca-X*dz+px,A@cb-Y*dz+py]; return (ca,cb,r) if full else (r**2).sum()
    q=minimize_scalar(f,bounds=(1/90,1/25),method="bounded",options=dict(xatol=1e-9)); ca,cb,r=f(q.x,True); print("object",o["id"],"dist %.2f (page %.2f) rms %.4f arcsec"%(1/q.x,o["dist"],np.sqrt((r**2).mean())),flush=True)
    ra,de=Orbit(obs,mj,tm,ra0,de0).radec(ca,cb,q.x); mod="nrcalong" if o["detector"].startswith("nrca") else "nrcblong"; N=[x.replace("nrca1",mod) for x in m["files"]]
    H=[head(n) for n in N]; xy=np.array([WCS(h[1],naxis=2).all_world2pix(a,d,0,quiet=True) for h,a,d in zip(H,ra,de)],float); y0,y1=int(max(0,xy[:,1].min()-45)),int(min(2048,xy[:,1].max()+46))
    for k,(n,h) in enumerate(zip(N,H)):
        g=L/f"{i}_{k}.npy"
        if not g.exists(): b=get(n,h[2]+y0*8192,h[2]+y1*8192-1); assert len(b)==(y1-y0)*8192; np.save(g,np.frombuffer(b,">f4").reshape(-1,2048).astype("f4")); time.sleep(.2)
    json.dump(dict(module=mod,y0=y0,x=xy[:,0].tolist(),y=(xy[:,1]-y0).tolist(),zp=-2.5*np.log10(float(H[0][1]["PIXAR_SR"])*1e6)+8.90,mjd=mj.tolist(),files=N),open(L/f"{i}.json","w")); print(i+1,mod,"rows",y0,y1,"x",xy[:,0].min().round(),xy[:,0].max().round(),flush=True)
