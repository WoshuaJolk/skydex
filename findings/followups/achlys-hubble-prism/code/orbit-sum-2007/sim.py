"""Simulated WFPC2 data set with a telescope the analysis does not know exactly; power with planted moons. No real image is read."""
import numpy as np, psf, sys, time, json
import search as S
from geom import sample, orbits
def truth_cam(fl,rng):
    lam,w=S.LAM[fl]; return psf.Cam(.0455,lam,np.array(w)*np.linspace(.85,1.15,5)[::rng.choice([1,-1])],S.n,N=96,obsc=.37,spid=.05,diff=.72)
def screen(cam,rng,rms,slope=2.5,N=96):
    k=np.hypot(*np.meshgrid(np.fft.fftfreq(2*N)*2*N,np.fft.fftfreq(2*N)*2*N)); k[0,0]=1e9; a=np.fft.ifft2(np.fft.fft2(rng.normal(size=(2*N,2*N)))*k**(-slope/2)).real[:N,:N]
    p=cam.P>.5; Q=np.array([np.ones(p.sum()),cam.xy[0][p],cam.xy[1][p]]); a-=np.tensordot(np.linalg.lstsq(Q.T,a[p],rcond=None)[0],np.array([np.ones((N,N)),*cam.xy]),1); return a*rms/a[p].std()
def make(rng,wfe=35.,foc=12.,bg=.045,flux=(60.,42.),jitter=(.004,.009)):
    fr=[];filt=[];vis=[];CD=[];mk=[]; cams={f:truth_cam(f,rng) for f in S.CAMS}; c0=cams["F606W"]; base=screen(c0,rng,wfe); ext={f:screen(c0,rng,8) for f in cams}; flat=rng.normal(1,.01,(S.n,S.n))
    for v in range(5):
        th=np.radians(-35+[0,.9,1.6,2.3,3.2][v]); cd=.0455*np.array([[-np.cos(th),np.sin(th)],[np.sin(th),np.cos(th)]])  # same form and size as the headers
        fv=rng.normal(0,foc); tilt=rng.normal(0,3,len(c0.Z[:6])); xy=rng.uniform(-.5,.5,2)
        for k in range(4):
            f=("F606W","F814W")[k%2]; cam=cams[f]; t={"F606W":400,"F814W":500}[f]; opd=base+ext[f]+(fv+rng.normal(0,5))*cam.Z[1]+np.tensordot(tilt,cam.Z[:6],1)
            d=xy+(k//2)*np.array([.5,.5])+rng.normal(0,.05,2); I=cam.image(opd,*d,jit=rng.uniform(*jitter)); ker=np.exp(-np.arange(12)/3.); ker*=.02/ker.sum()
            I=I*.98+np.array([np.convolve(I[:,j],ker)[:S.n] for j in range(S.n)]).T      # charge-transfer tail 2 %
            F=dict(zip(S.CAMS,flux))[f]*t*rng.normal(1,.03); mu=F*I+bg*t+1.5; e=rng.poisson(mu)+rng.normal(0,5.3,I.shape); e=e*flat
            h=rng.uniform(size=I.shape)<.009*t/400; e+=h*rng.lognormal(6.3,1.3,I.shape)   # cosmic-ray pixels
            fr.append(e); filt.append(f); vis.append(v); CD.append(cd); mk.append(np.ones_like(I,bool))
    return S.Data(np.array(fr),bg*450+1.5+5.3**2,np.array(mk),filt,vis,CD)
def plant(dt,off,ratio,rng,loss=.85):
    """off [5,2]. Charge-transfer loss of a faint source 15 %. Poisson noise of the moon itself added."""
    x=np.array([ratio*loss*dt.moon(f,*off[dt.vis[f]]) for f in range(len(dt.fr))]); return x+rng.normal(size=x.shape)*np.sqrt(np.clip(x,0,None))
if __name__=="__main__":
    seed=int(sys.argv[1]); nsets=int(sys.argv[2]); npl=int(sys.argv[3]); nn=int(sys.argv[4]); opt=dict(a.split("=") for a in sys.argv[5:]); rng=np.random.default_rng(seed); N=1000000
    orb=orbits(N,rng); out=dict(opt=opt,null=[],pl=[])
    for s in range(nsets):
        t=time.time(); dt=make(rng,**{k:float(v) for k,v in opt.items()}); MA,MD=dt.maps(); t1=time.time()
        out["null"]+=S.nullboth(MA,MD,orb,nn,rng); i=np.argmin(np.hypot(S.g-.22,0)); j=S.ng//2
        print(seed,s,"chi2",np.round(dt.chi,2),"ring scale",np.round(dt.scale[1],1),"sigma(ratio)/visit at .16/.22/.4:",[round(float(np.median(1/np.sqrt(MD[:,np.abs(np.hypot(S.GE,S.GN)-r)<.02]))),5) for r in(.16,.22,.4)],"null max",np.round(np.max(out["null"],0),2),"s",round(t1-t),round(time.time()-t),flush=True)
        pool=sample(4000,rng); eq=rng.permutation(pool[3].shape[1])[:npl]
        for c_,q in enumerate(eq):
            o=pool[3][:5,q]
            for mag in((5.6,) if c_%3<2 else (5.0,)):                # two planted moons at 5.6 mag for each one at 5.0
                MA1,MD1=dt.maps(plant(dt,o,10**(-.4*mag),rng)); r=S.both(MA1,MD1,orb); good=lambda i:int((np.hypot(*(orb[:,i]-o).T)<.06).sum()); B=r["B"] or (0,0,0,r["bA"]); vb=B[1]
                out["pl"].append([mag,r["SA"],r["nA"],good(r["bA"]),B[0],B[2],good(B[3]),int(np.hypot(*(orb[vb,B[3]]-o[vb]))<.06),float(pool[2][q]),*map(float,np.hypot(*o.T))])
        json.dump(out,open("sim_%d.json"%seed,"w"))
