"""Light added at the star on every half-year visit of WISE and NEOWISE, from single exposures (reduction "a" of infrared_visits.csv).
usage: python infrared_visits.py CUTOUT_FOLDER      (numpy, pandas, scipy, astropy; CUTOUT_FOLDER is filled by fetch_exposures.py; writes visits_a.csv)
Every exposure is fitted (brightness scale, shift, background) to the 2014-2016 stack of the same season, outside 10 arcsec of the star, and subtracted.
May visits are compared with May visits only and October/November visits with October/November visits only, because the halo of the bright neighbour turns with the season.
The flux scale comes from the steady neighbour of W1 8.72, 20 arcsec away. Errors: scatter of 300 empty places and of the single exposures.
In the output, added light = dF - ctl_med and error = hypot(ctl_sc, frame_err). Written by an AI agent that was asked about the star without being given our numbers."""
import sys,numpy as np,pandas as pd,os,warnings; warnings.simplefilter("ignore")
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
RA,DE=300.98256,36.39419; FOLDER=sys.argv[1]; st=1.375; g=np.arange(-68,68.1,st); GX,GY=np.meshgrid(g,g)
f=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),"exposures.csv")); f["id"]=f.key.str.split("/").str[-1]
s2=(6.5/2.355)**2
def est(img,x,y,rad=9.):   # least-squares amplitude of a round Gaussian (FWHM 6.5") plus constant, inside rad; returns flux
    d2=(GX-x)**2+(GY-y)**2; m=(d2<rad*rad)&np.isfinite(img); p=np.exp(-d2[m]/2/s2)/(2*np.pi*s2); v=img[m]
    A=np.c_[p,np.ones(m.sum())]; return np.linalg.lstsq(A,v,rcond=None)[0][0]
rng=np.random.default_rng(1); ctl=[]
while len(ctl)<300:
    x,y=rng.uniform(-52,52,2)
    if np.hypot(x,y)>13 and np.hypot(x-10.2,y+17.4)>12 and np.hypot(x-17.15,y-23.4)>12: ctl.append((x,y))
res=[]; out={}
for b in(1,2):
    for s,nm in((0.0,"May"),(0.5,"Nov")):
        q=f[np.isclose(f.vis%1,s)].copy(); I=[];K=[]
        for r in q.itertuples():
            p=f"{FOLDER}/{r.id}{b}.npz"
            if not os.path.exists(p): continue
            z=np.load(p); hd=fits.Header.fromstring(z["hdr"].item()); w=WCS(hd)
            ra=RA+GX/3600/np.cos(np.radians(DE)); px,py=w.all_world2pix(ra,DE+GY/3600,0); im=z["img"].astype(float); bad=~np.isfinite(im); im[bad]=np.nanmedian(im)
            c=[py-z["y0"],px-z["x0"]]; v=map_coordinates(im,c,order=3,mode="constant",cval=np.nan); 
            if bad.any(): v[map_coordinates(bad.astype(float),c,order=1,mode="constant",cval=1)>0.05]=np.nan
            if np.isfinite(v).mean()<0.55: continue
            v=(v-np.nanmedian(v))*10**(-0.4*(hd["MAGZP"]-20.5)); I.append(v); K.append((r.vis,r.yr,r.id))
        I=np.array(I); K=pd.DataFrame(K,columns=["vis","yr","id"]); isr=((K.vis>2013)&(K.vis<2016.9)).values
        R=np.nanmedian(I[isr],0); far=np.hypot(GX,GY)>10
        def fit(v,R):
            Ry,Rx=np.gradient(np.nan_to_num(R),st); M=np.c_[R.ravel(),Rx.ravel(),Ry.ravel(),np.ones(R.size)]; m=far.ravel()&np.isfinite(v.ravel())&np.isfinite(R.ravel()); 
            for _ in range(4):
                c=np.linalg.lstsq(M[m],v.ravel()[m],rcond=None)[0]; e=v.ravel()-M@c; sg=1.4826*np.nanmedian(abs(e[m])); m&=abs(e)<(6*sg+0.03*abs(R.ravel()*c[0]))
            return c,(e/c[0]).reshape(R.shape),sg
        for it in range(3):   # re-align and re-stack the reference
            A=[]
            for v in I[isr]:
                c,e,sg=fit(v,R); A.append(e+R)
            R=np.nanmedian(A,0)
        D=[];C=[];
        for v in I: c,e,sg=fit(v,R); D.append(e); C.append([c[0],-c[1]/c[0],-c[2]/c[0],sg])
        D=np.array(D); C=np.array(C); K[["a","sx","sy","sg"]]=C; good=(K.sg<2.0*K.sg.median())&(abs(K.a/K.a.median()-1)<0.1); 
        cal=est(R,10.2,-17.36); m0=(8.716,8.851)[b-1]; zp=m0+2.5*np.log10(cal)   # steady neighbour as flux standard
        toN=lambda F:F*10**(0.4*(22.5-zp)); print(f"W{b} {nm}: frames {len(K)} good {good.sum()} zp {zp:.3f} | reference flux at the star (blended) {toN(est(R,0,0)):.0f} nMgy")
        for vis,i in K[good].groupby("vis").groups.items():
            S=np.nanmean(np.sort(D[i],0)[2:-2],0) if len(i)>8 else np.nanmedian(D[i],0); out[(b,nm,vis)]=S*10**(0.4*(22.5-zp))
            pf=np.array([toN(est(d,0,0)) for d in D[i]]); fl=toN(est(S,0,0)); cc=np.array([toN(est(S,x,y)) for x,y in ctl]); cs=1.4826*np.median(abs(cc-np.median(cc)))
            res.append(dict(band=b,season=nm,vis=vis,yr=K.yr[i].median(),n=len(i),dF=fl,frame_med=np.median(pf),frame_err=1.2533*1.4826*np.median(abs(pf-np.median(pf)))/np.sqrt(len(i)),ctl_med=np.median(cc),ctl_sc=cs,rank=1+int((cc>=fl).sum())))
r=pd.DataFrame(res); r["sig"]=(r.dF-r.ctl_med)/np.hypot(r.ctl_sc,r.frame_err); pd.set_option("display.width",200); print(r.round(3).to_string()); r.to_csv("visits_a.csv",index=False)
from scipy.optimize import least_squares
for b in(1,2):
    for nm in("May","Nov"):
        for lab,(lo,hi) in {"2018-2020":(2017.9,2020.9),"2021-2024":(2020.9,2025)}.items():
            S=np.mean([v for k,v in out.items() if k[0]==b and k[1]==nm and lo<k[2]<hi],0); m=np.hypot(GX,GY)<9
            fn=lambda p:(p[0]*np.exp(-((GX-p[1])**2+(GY-p[2])**2)/2/p[3]**2)+p[4]-S)[m]; o=least_squares(fn,[S[m].max(),0,0,2.8,0]).x
            print(f"W{b} {nm} {lab}: centre of extra light dx {o[1]:+.2f} dy {o[2]:+.2f} FWHM {2.355*abs(o[3]):.1f} flux {o[0]*2*np.pi*o[3]**2:.0f}")
print("\ncombined by season pair: weighted mean of dF, error = control scatter and frame scatter in quadrature")
r["e"]=np.hypot(r.ctl_sc,r.frame_err); r["y"]=np.floor(r.yr)
for b in(1,2):
    for y,k in r[r.band==b].groupby("y"):
        w=1/k.e**2; print(f"W{b} {int(y)} dF {((k.dF-k.ctl_med)*w).sum()/w.sum():+7.0f} +- {w.sum()**-.5:4.0f} nMgy")
