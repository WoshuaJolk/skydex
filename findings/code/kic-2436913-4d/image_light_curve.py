"""Which star loses the light? For one signal: every Gaia star within 16 arcsec in turn is taken as the only source, with the same loss in all quarters; pixel noise and its correlations included. Also a free position.
image_light_curve.py 2436913"""
import sys; sys.path[:0]=["ngc6791/scripts"]; sys.path.append("ngc6819/scripts")
import glob,os,time,numpy as np,pandas as pd,warnings
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
from scipy.optimize import least_squares
warnings.filterwarnings("ignore"); DIR="ngc6791/pixels/"; F=pd.read_csv("ngc6791/data/iris_field.csv").drop_duplicates("kic").set_index("kic"); G=pd.read_csv("ngc6791/data/gaia_field.csv")
# strips that hold the star, with their place in one common frame (columns, rows)
CFG={2436913:(4.35908,131.368,.045,{100000939:(0,0),100000940:(0,20)})}
def psf(dx,dy,s1,s2,f): r=dx*dx+dy*dy; return (1-f)*np.exp(-r/2/s1**2)/(2*np.pi*s1**2)+f*np.exp(-r/2/s2**2)/(2*np.pi*s2**2)
def pix(dx,dy,s1,s2,f): return psf(dx,dy,s1,s2,f)  # same star shape as in the brightness fit (src91.py blurred it once more)
def wcs(H):
    n=[k for k in H if k.startswith("TTYPE") and H[k]=="FLUX"][0][5:]; w=WCS(naxis=2); w.wcs.crpix=[H[f"1CRPX{n}"],H[f"2CRPX{n}"]]; w.wcs.crval=[H[f"1CRVL{n}"],H[f"2CRVL{n}"]]; w.wcs.cdelt=[H[f"1CDLT{n}"],H[f"2CDLT{n}"]]; w.wcs.pc=[[H[f"11PC{n}"],H[f"12PC{n}"]],[H[f"21PC{n}"],H[f"22PC{n}"]]]; w.wcs.ctype=["RA---TAN","DEC--TAN"]; return w
def quarter(a):
    kic,s=a; P0,T0,HW,strips=CFG[kic]; x_=F.loc[kic]; RA,DEC,MAG=x_.gra,x_.gdec,x_.phot_g_mean_mag; cosd=np.cos(np.radians(DEC)); w=None; C=None
    for i,(ox,oy) in strips.items():
        f=DIR+f"kplr{i}-{s}_lpd-targ.fits.gz"
        if not os.path.exists(f): continue
        with fits.open(f) as h:
            if w is None:
                w=wcs(h[1].header); off=(ox,oy); Q=int(h[0].header["QUARTER"]); X=lambda r,d:(lambda v:(v[0]+off[0],v[1]+off[1]))(w.wcs_world2pix(r,d,0)); x0,y0=(float(v) for v in X(RA,DEC)); cx,cy=int(round(x0)),int(round(y0)); x1,y1=cx-6,cy-6; d=h[1].data; t=np.asarray(d["TIME"],float); q=np.asarray(d["QUALITY"]); C=np.full((len(t),13,13),np.nan)
            else: d=h[1].data
            u,v,l,m=max(x1-ox,0),min(x1+13-ox,100),max(y1-oy,0),min(y1+13-oy,20)
            if u<v and l<m: C[:,l+oy-y1:m+oy-y1,u+ox-x1:v+ox-x1]=np.asarray(d["FLUX"][:,l:m,u:v],float)
    if C is None: return None
    g0=np.isfinite(C).mean(0)>.5; ok=np.isfinite(t)&((q&~(128|8192))==0)&np.isfinite(C[:,g0]).all(1); t=t[ok]; C=C[ok]; yy,xx=np.mgrid[y1:y1+13,x1:x1+13]; r0=np.hypot(xx-x0,yy-y0)
    if not g0[6,6] or (g0&(r0<2)).sum()<.8*(r0<2).sum(): return None
    med=np.median(C,0); se=3600*np.hypot((G.ra-RA)*cosd,G.dec-DEC); g=G[se<36].assign(sep=se[se<36]).sort_values("sep"); gx,gy=X(g.ra.values,g.dec.values); FL=1.74e5*10**(-.4*(g.phot_g_mean_mag.values-12)); near=(r0<5)&g0; best=None
    for s1 in (.4,.48,.56,.64,.72):
        for s2 in (1.1,1.5,2.):
            for ff in (.08,.16,.28,.4):
                for sx in (-.3,-.15,0,.15,.3):
                    for sy in (-.3,-.15,0,.15,.3):
                        M=(psf(xx[near][:,None]-gx-sx,yy[near][:,None]-gy-sy,s1,s2,ff)*FL).sum(1); A=np.c_[M,np.ones(near.sum())]; v=np.maximum(med[near],50); c,*_=np.linalg.lstsq(A/v[:,None]**.5,med[near]/v**.5,rcond=None); r_=((med[near]-A@c)**2/v).sum()
                        if best is None or r_<best[0]: best=(r_,s1,s2,ff,sx,sy,c[0])
    _,s1,s2,ff,sx,sy,sc=best; vv=np.maximum(med[near],50)**.5; grp=g.sep.values<3
    def cols(p): return psf(xx[near][:,None]-gx-p[3],yy[near][:,None]-gy-p[4],p[0],p[1],p[2])*FL
    def lin(A): c,*_=np.linalg.lstsq(A/vv[:,None],med[near]/vv,rcond=None); return (med[near]-A@c)/vv,c
    one=np.ones(near.sum()); lo,hi=np.array([.3,.9,0,-.9,-.9]),np.array([.95,3.5,.6,.9,.9]); o_=least_squares(lambda p:lin(np.c_[cols(p).sum(1),one])[0],np.clip([s1,s2,ff,sx,sy],lo+1e-3,hi-1e-3),bounds=(lo,hi),x_scale=[.1,.5,.1,.1,.1]); s1,s2,ff,sx,sy=o_.x; K_=cols(o_.x); sc=lin(np.c_[K_.sum(1),one])[1][0]; tg=lin(np.c_[K_[:,grp].sum(1),K_[:,~grp].sum(1),one])[1][0]; use=(r0<5.2)&g0; PX=C[:,use]; B=np.empty_like(PX); e=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)]
    for a_,b_ in zip(e[:-1],e[1:]): k=max(1,min(73,(b_-a_)//2*2-1)); B[a_:b_]=median_filter(PX[a_:b_],size=(k,1),mode="nearest")
    D=PX-B; sd=1.4826*np.median(np.abs(D),0)+1e-3; ph=np.abs((t-T0+P0/2)%P0-P0/2); ok2=(np.abs(D/sd)<8).all(1); O=ok2&(ph>HW+.06); I=ok2&(ph<HW)
    if I.sum()<4: return None
    Z=D[O]-D[O].mean(0); S=Z.T@Z/len(Z); S+=np.eye(len(S))*np.trace(S)/len(S)*1e-4
    ev=((t[I]-T0)/P0).round(); n=len(np.unique(ev)); mb=np.stack([D[I][ev==u].mean(0) for u in np.unique(ev)]); per=I.sum()/n; IS=np.linalg.inv(S)*I.sum(); d_=D[O].mean(0)-D[I].mean(0); f0=1.74e5*10**(-.4*(MAG-12)); T=lambda r,c:pix(xx-X(r,c)[0]-sx,yy-X(r,c)[1]-sy,s1,s2,ff)[use]*f0
    near_=g[(g.sep<16)&(g.phot_g_mean_mag<20.5)]; st=[(int(i),round(float(p),1),round(float(m),2),*(lambda m_:(m_@IS@d_,m_@IS@m_))(T(r,c))) for i,p,m,r,c in zip(near_.source_id,near_.sep,near_.phot_g_mean_mag,near_.ra,near_.dec)]
    gr=np.arange(-8,8.01,.5); A=np.array([[(lambda m_:(m_@IS@d_,m_@IS@m_))(T(RA+da/3600/cosd,DEC+de/3600)) for da in gr] for de in gr]); m0=T(RA,DEC); u=np.linalg.solve(S,m0); u/=m0@u; y=D@u
    odd=[(lambda J:(1e6*(np.mean(y[O])-np.mean(y[J])),1e6*1.4826*np.median(np.abs(y))/max(J.sum(),1)**.5))(I&(((t-T0)/P0).round()%2==j)) for j in (1,0)]
    return Q,st,A,(d_@IS@d_),int(use.sum()),(round(x0,1),round(y0,1)),(round(s1,2),round(s2,2),round(ff,2),round(sx,2),round(sy,2),float(sc),float(tg)),odd,t,y
if __name__=="__main__":
    c0=time.time(); kic=int(sys.argv[1]); W=sorted({os.path.basename(f).split("-")[1].split("_")[0] for i in CFG[kic][3] for f in glob.glob(DIR+f"kplr{i}-*_lpd-targ.fits.gz")})
    with ProcessPoolExecutor(int(os.environ.get("NP","2"))) as p: R=sorted([r for r in p.map(quarter,[(kic,s) for s in W]) if r],key=lambda r:r[0])
    print("KIC",kic,"quarters used",[r[0] for r in R]); print("per quarter, loss on the target alone (ppm):"," ".join("%d:%.0f+-%.0f"%(r[0],1e6*r[1][0][3]/r[1][0][4],1e6*r[1][0][4]**-.5) for r in R)); tot={}
    L_=np.array([r[1][0][3]/r[1][0][4] for r in R])*1e6; E_=np.array([r[1][0][4]**-.5 for r in R])*1e6
    for nm,k_ in (("all stars together",5),("target group on its own",6)):
        c_=np.array([r[6][k_] for r in R]); d_=L_/c_; e_=E_/c_; w_=e_**-2; m_=(w_*d_).sum()/w_.sum(); print("TRUE DEPTH, brightness from",nm,": %.0f+-%.0f ppm, chi2 %.1f for %d | image/catalogue"%(m_,w_.sum()**-.5,(w_*(d_-m_)**2).sum(),len(R)-1)," ".join("%d:%.2f"%(r[0],v) for r,v in zip(R,c_)))
    print("star shapes:"," ".join("%d:%s"%(r[0],r[6][:5]) for r in R[:4]))
    for r in R:
        for i,p,m,a,b in r[1]: v=tot.setdefault(i,[p,m,0,0]); v[2]+=a; v[3]+=b
    L=sorted(((v[2]**2/v[3] if v[2]>0 else 0,i,v) for i,v in tot.items()),reverse=True); top=L[0][0]; print("each star as the only source (loss in ppm of the target's light; chi2 worse than the best):")
    for c,i,v in L: print("   %5.1f'' G %.2f  loss %6.0f+-%.0f  %.1f sigma  worse by %.1f  own dip %.2f%%%s"%(v[0],v[1],1e6*v[2]/v[3],1e6*v[3]**-.5,c**.5,top-c,100*v[2]/v[3]*10**(-.4*(tot[R[0][1][0][0]][1]-v[1])),"   <- target" if v[0]<.3 else ""))
    A=sum(r[2] for r in R); gr=np.arange(-8,8.01,.5); amp=A[...,0]/A[...,1]; c=np.where(amp>0,A[...,0]**2/A[...,1],0); i,j=np.unravel_index(c.argmax(),c.shape); print("free position: %.1f'' east %.1f'' north, %.1f sigma, better than the best star by chi2 %.1f"%(gr[j],gr[i],c[i,j]**.5,c[i,j]-top)); rng=np.random.default_rng(0); q=[]
    for _ in range(300): B=sum(R[n][2] for n in rng.integers(0,len(R),len(R))); a_=B[...,0]/B[...,1]; cc=np.where(a_>0,B[...,0]**2/B[...,1],0); y,x=np.unravel_index(cc.argmax(),cc.shape); q.append((gr[x],gr[y]))
    q=np.array(q); print("quarters drawn again: east %.2f+-%.2f north %.2f+-%.2f"%(q[:,0].mean(),q[:,0].std(),q[:,1].mean(),q[:,1].std())); o=np.array([r[7] for r in R]); print("odd / even dips:",[("%.0f+-%.0f"%(np.average(o[:,j,0],weights=o[:,j,1]**-2.),(o[:,j,1]**-2.).sum()**-.5)) for j in (0,1)]); np.savez(f"../data/src2_{kic}.npz",**{f"t{r[0]}":r[8] for r in R},**{f"y{r[0]}":r[9]/r[6][5] for r in R}); print(round(time.time()-c0),"s")
