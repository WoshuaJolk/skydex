"""Where on the detector does the light go missing? Difference images (out of transit minus in transit) for both signals of KIC 5111964, one per quarter.
The centre of the missing light is fitted with the shape of the star image itself (scanned over the neighbourhood) and compared with Gaia positions."""
import glob,sys,warnings,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings("ignore")
S={"known 4.89 d":(4.88685,.962,.040,10.10355,6.316),"new 10.10 d":(10.10355,6.316,.055,4.88685,.962)}; RA,DEC=295.2123127,40.2881483
G=pd.read_csv("../data/iris_field.csv"); A=pd.read_csv("data/gaia_field.csv")
def one(f):
    h=fits.open(f); d=h[1].data; q=h[0].header["QUARTER"]; t=np.asarray(d["TIME"],float); C=np.asarray(d["FLUX"],float); ok=np.isfinite(t)&(np.asarray(d["QUALITY"])&(1|2|4|8|16|32|2048|32768)==0); w=WCS(h[1].header,keysel=["binary"],colsel=[5]) if False else None
    H=h[1].header; wc=WCS(naxis=2); n=[k for k in H if k.startswith("TTYPE") and H[k]=="FLUX"][0][5:]
    wc.wcs.crpix=[H[f"1CRPX{n}"],H[f"2CRPX{n}"]]; wc.wcs.crval=[H[f"1CRVL{n}"],H[f"2CRVL{n}"]]; wc.wcs.cdelt=[H[f"1CDLT{n}"],H[f"2CDLT{n}"]]; wc.wcs.pc=[[H[f"11PC{n}"],H[f"12PC{n}"]],[H[f"21PC{n}"],H[f"22PC{n}"]]]; wc.wcs.ctype=["RA---TAN","DEC--TAN"]
    x0,y0=(float(v) for v in wc.wcs_world2pix(RA,DEC,0)); ny,nx=C.shape[1:]; xa,xb=max(0,int(round(x0))-6),min(nx,int(round(x0))+7); ya,yb=max(0,int(round(y0))-6),min(ny,int(round(y0))+7)
    if not(0<=x0<nx and 0<=y0<ny): return q,None,f"star off the stamp ({x0:.1f},{y0:.1f} in {nx}x{ny})"
    c=C[ok][:,ya:yb,xa:xb]; t=t[ok]; fin=np.isfinite(c).reshape(len(c),-1).all(1); c=c[fin]; t=t[fin]; M=np.nanmedian(c,axis=0); out={}
    for nm,(P,T0,hw,P2,T2) in S.items():
        k=np.round((t-T0)/P); dt=t-T0-k*P; clean=np.abs((t-T2+P2/2)%P2-P2/2)>.09; D=[];V=[]
        for e in np.unique(k):
            i=(k==e)&(np.abs(dt)<hw)&clean; o=(k==e)&(np.abs(dt)>hw+.05)&(np.abs(dt)<hw+.30)&clean; l,r=o&(dt<0),o&(dt>0)
            if i.sum()<2 or l.sum()<5 or r.sum()<5: continue
            X=np.c_[np.ones(o.sum()),dt[o]]; b,_,_,_=np.linalg.lstsq(X,c[o].reshape(o.sum(),-1),rcond=None); res=c[o].reshape(o.sum(),-1)-X@b; m=(b[0]+b[1]*dt[i].mean())-c[i].reshape(i.sum(),-1).mean(0); D.append(m); V.append(res.var(0)*(1/i.sum()+1/o.sum()))
        if len(D)<2: continue
        D,V=np.array(D),np.array(V); W=1/np.median(V,axis=1); W/=W.sum(); out[nm]=((W[:,None]*D).sum(0).reshape(M.shape),np.sqrt((W[:,None]**2*V).sum(0)).reshape(M.shape),len(D))
    return q,(x0-xa,y0-ya,M,out,wc,xa,ya),""
def psf(shape,x,y,s=.62):   # Kepler image, about 1.5 pixels wide, with broad wings, averaged over each pixel
    yy,xx=np.mgrid[:shape[0],:shape[1]]; z=0
    for a in (-.33,0,.33):
        for b in (-.33,0,.33): r2=(xx+a-x)**2+(yy+b-y)**2; z=z+.8*np.exp(-r2/2/s**2)/s**2+.2*np.exp(-r2/2/(2.4*s)**2)/(2.4*s)**2
    return z/9/2/np.pi
def fit(D,E,x,y):
    p=psf(D.shape,x,y); g=np.isfinite(D)&(E>0); w=E[g]**-2; X=np.c_[p[g],np.ones(g.sum())]; N=X.T@(w[:,None]*X); b=np.linalg.solve(N,X.T@(w*D[g])); return b[0],np.linalg.inv(N)[0,0]**.5,(w*(D[g]-X@b)**2).sum()
if __name__=="__main__":
    fs=sorted(glob.glob("../pixels/*.fits.gz"))
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(one,fs))
    g=np.arange(-4,4.01,.125); tot={n:np.zeros((len(g),len(g))) for n in S}; amp={n:[] for n in S}; cand=A.assign(sep=np.hypot((A.ra-RA)*.763,A.dec-DEC)*3600).query("sep<30"); cand=pd.concat([cand,pd.DataFrame([dict(source_id=2076489144267924096,ra=295.215570669792,dec=40.2872305660712,phot_g_mean_mag=20.35,sep=9.5)])]).sort_values("sep"); CH={n:{} for n in S}
    for q,r,msg in sorted(R,key=lambda x:x[0]):
        if r is None: print("quarter",q,msg); continue
        x0,y0,M,out,wc,xa,ya=r
        print("quarter",q,"star at %.1f, %.1f in a window of %dx%d pixels; its brightest pixel %.0f e/s; share of its light inside %.2f"%(x0,y0,M.shape[1],M.shape[0],np.nanmax(M[max(0,int(round(y0))-1):int(round(y0))+2,max(0,int(round(x0))-1):int(round(x0))+2]),psf(M.shape,x0,y0).sum()),{k:(v[2],int((np.isfinite(v[0])&(v[1]>0)).sum())) for k,v in out.items()},flush=True)
        if min(M.shape)<6: continue
        for n,(D,E,ne) in out.items():
            if (np.isfinite(D)&(E>0)).sum()<40: continue
            a,s,c0=fit(D,E,x0,y0); amp[n].append((q,ne,round(float(a),2),round(float(s),2),round(float(c0/(np.isfinite(D).sum()-2)),2)))
            for j,de in enumerate(g):
                for i,dr in enumerate(g):
                    x,y=wc.wcs_world2pix(RA+dr*4/3600/.763,DEC+de*4/3600,0); a,s,c=fit(D,E,x-xa,y-ya); tot[n][j,i]+=c0-c if a>0 else c0-1e3 if False else (c0-c if a>0 else -(a/s)**2-(c-c0))
            for z in cand.itertuples(): x,y=wc.wcs_world2pix(z.ra,z.dec,0); a,s,c=fit(D,E,x-xa,y-ya); CH[n].setdefault(z.source_id,[]).append((c-c0,a,s))
    for n in S:
        Z=tot[n]; j,i=np.unravel_index(Z.argmax(),Z.shape); ok=np.argwhere(Z>Z.max()-2.3); print("\n==",n,"| per quarter (q, events, lost light, error, fit quality)",amp[n]); v=np.array([(a[2],a[3]) for a in amp[n]],float); print("  lost light at the star %.2f +- %.2f e/s (%.1f sigma)"%((v[:,0]/v[:,1]**2).sum()/(v[:,1]**-2).sum(),(v[:,1]**-2).sum()**-.5,(v[:,0]/v[:,1]**2).sum()/(v[:,1]**-2).sum()**.5)); print("  best position: %+.1f arcsec east, %+.1f north of the star; 68%% range east %.1f..%.1f north %.1f..%.1f; better than the star itself by chi2 %.1f"%(4*g[i],4*g[j],4*g[ok[:,1].min()],4*g[ok[:,1].max()],4*g[ok[:,0].min()],4*g[ok[:,0].max()],Z.max()))
        for z in cand.itertuples(): u=CH[n].get(z.source_id,[]); print("   Gaia ...%s G %.1f at %.0f arcsec: chi2 worse than the star by %+.0f"%(str(z.source_id)[-6:],z.phot_g_mean_mag,z.sep,sum(k[0] for k in u)))
