"""TIC 432012467: size of every dip, straight from public TESS pictures.
Needs numpy, scipy, astropy, requests. Run: python measure_dips.py [folder]   (downloads about 90 MB from TESScut the first time)
Each dip gets its own size, solved together with the star's slow changes, so smoothing cannot eat or invent dips.
Errors come from the same measurement at 18 times of the orbit where no dip is expected."""
import os,sys,io,zipfile,csv
import numpy as np,requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import BSpline
from scipy.stats import chi2
P,T0,RA,DE=.434618,2241.6370,129.3649,4.97646      # days; mid-dip in BJD-2457000; degrees
EXP={7:1/48,34:1/144,61:1/432,88:1/432}            # picture length, days
HERE=os.path.dirname(os.path.abspath(__file__)); DIR=sys.argv[1] if len(sys.argv)>1 else HERE
def raw(s):
    f=os.path.join(DIR,'432012467_%d_raw.zip'%s)
    if not os.path.exists(f):
        r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=RA,dec=DE,x=13,y=13,units='px',sector=s),timeout=600); r.raise_for_status(); open(f,'wb').write(r.content)
    z=zipfile.ZipFile(f); return fits.open(io.BytesIO(z.read(z.namelist()[0])))
def light(s):
    h=raw(s); d=h[1].data; t,F,q=np.array(d['TIME'],float),np.array(d['FLUX'],float),np.array(d['QUALITY'],int); x,y=WCS(h[2].header).all_world2pix(RA,DE,0)
    g=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2)); t,F=t[g],F[g]; Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; r=np.hypot(X-x,Y-y); m=np.median(F,0)
    k=r>3.5; k&=m<np.percentile(m[k],35); A=np.c_[np.ones(k.sum()),X[k]-x,Y[k]-y]; c=np.linalg.lstsq(A,F[:,k].T,rcond=None)[0]      # sky: a tilted plane
    G=F-(c[0][:,None,None]+c[1][:,None,None]*(X-x)+c[2][:,None,None]*(Y-y)); f=(G*np.clip(1.8-r,0,1)).sum((1,2)); g=c[0]<np.median(c[0])+80; t,f=t[g],f[g]
    if EXP[s]<1/200:                                # 200-second pictures averaged to 10 minutes
        u,i,n=np.unique(np.floor(t*144).astype(int),return_inverse=True,return_counts=True); e=n>=1.5; t,f=(np.bincount(i,t)/n)[e],(np.bincount(i,f)/n)[e]
    return t,f/np.median(f)
def shape(u,ex): return np.clip((.8/48+.15/24-abs(u[:,None]+(np.arange(9)-4)/9*ex))/(.3/24),0,1).mean(1)
def dips(t,f,ex,off=0):
    out=[]; R=np.full(len(t),np.nan)
    for i in np.split(np.arange(len(t)),np.where(np.diff(t)>.2)[0]+1):
        if len(i)*ex<1: continue
        x,y=t[i],f[i]; n=max(2,int(round((x[-1]-x[0])/.35))); kn=np.r_[[x[0]]*3,np.linspace(x[0],x[-1]+1e-9,n+1),[x[-1]+1e-9]*3]; B=BSpline.design_matrix(x,kn,3).toarray(); k=np.round((x-T0-off)/P); M=[];K=[]
        for j in np.unique(k):
            u=x-T0-off-j*P; m=np.where(k==j,shape(u,ex),0.)
            if m.sum()==0: continue
            M.append(-m); K.append(j if m.sum()*ex>.6*.8/24 and (abs(u)<2.2/24).sum()*ex>.6*4.4/24 else None)
        A=np.c_[B,np.array(M).T]; g=np.ones(len(x),bool)
        for _ in range(4):
            c=np.linalg.lstsq(A[g],y[g],rcond=None)[0]; r=y-A@c; g=abs(r)<4.5*1.48*np.median(abs(r[g]))
        R[i]=y/(B@c[:B.shape[1]]); out+=[(int(j),1e6*c[B.shape[1]+q]) for q,j in enumerate(K) if j is not None]
    return np.array(out),R
if __name__=='__main__':
    rows=[];fold=[];M=[];E=[];ODD=[];SH=[];FE=[]; OFF=np.arange(3.0,7.45,.25)/24
    for s in EXP:
        t,f=light(s); ex=max(EXP[s],1/144); d,R=dips(t,f,ex); C=[dips(t,f,ex,o)[0][:,1] for o in OFF]; cs=np.array([c.std(ddof=1) for c in C]); e=max(np.std([c.mean() for c in C],ddof=1),((cs**2).mean()/len(d))**.5); M.append(d[:,1].mean());E.append(e)
        print('sector %d: %d dips, mean %.0f +- %.0f ppm; dip-to-dip scatter %.0f, same at other times %.0f (largest %.0f)'%(s,len(d),M[-1],e,d[:,1].std(ddof=1),np.median(cs),cs.max()))
        rows+=[(s,int(k),'%.4f'%(T0+k*P+2457000),'%.0f'%v,'%.0f'%np.median(cs)) for k,v in d]
        if s==34:
            v=dict(d); q=[v[k] for k in range(5,12)]; b=max(v,key=v.get); print('  seven in a row (5 to 11): mean %.0f +- %.0f ppm; deepest %.0f ppm, dip %d, %.1f days after the last missing one; dips over 4000 ppm: %d'%(np.mean(q),np.median(cs)/7**.5,v[b],b,(b-11)*P,sum(x>4000 for x in v.values())))
        # error on the average including the real dip-to-dip change; odd against even dips
        v=d[:,1]; se=v.std(ddof=1)/len(v)**.5; FE.append(max(e,se)); o=d[:,0]%2==1; A,B=v[o],v[~o]; de=(A.var(ddof=1)/len(A)+B.var(ddof=1)/len(B))**.5; ODD.append((A.mean()-B.mean(),de)); print('  average with dip-to-dip change in the error: +- %.0f; odd dips %.0f, even dips %.0f, difference %.0f +- %.0f'%(se,A.mean(),B.mean(),A.mean()-B.mean(),de))
        # shape: second half minus first half of the dip, and just after minus just before (a tail makes "after" darker). Errors: resampling whole dips
        k=np.round((t-T0)/P); h=(t-T0-k*P)*24; Q=[]
        for j in np.unique(k):
            m=(k==j)&np.isfinite(R); w=[m&(h>0)&(h<.55),m&(h<0)&(h>-.55),m&(h>.6)&(h<1.8),m&(h<-.6)&(h>-1.8)]
            if min(x.sum() for x in w)>0: Q.append([1e6*(1-R[x].mean()) for x in w])
        Q=np.array(Q); q1,q2=Q[:,0]-Q[:,1],Q[:,2]-Q[:,3]; SH.append((q1.mean(),q1.std(ddof=1)/len(Q)**.5,q2.mean(),q2.std(ddof=1)/len(Q)**.5)); print('  shape (%d dips): second half minus first %.0f +- %.0f; after minus before %.0f +- %.0f ppm'%((len(Q),)+SH[-1]))
        u=((t-T0)/P+.5)%1-.5; fold+=[(s,'%.4f'%(a*P*24),'%.6f'%b) for a,b in zip(u,R) if np.isfinite(b)]
    wm=lambda x,e:((np.array(x)/np.array(e)**2).sum()/(1/np.array(e)**2).sum(),(1/np.array(e)**2).sum()**-.5)
    print('all sectors: odd minus even %.0f +- %.0f; second half minus first %.0f +- %.0f; after minus before %.0f +- %.0f ppm'%(wm(*zip(*ODD))+wm([x[0] for x in SH],[x[1] for x in SH])+wm([x[2] for x in SH],[x[3] for x in SH])))
    M,E=np.array(M),np.array(FE); print('one constant depth, larger errors: chi-square %.0f for 3, chance %.0e'%(lambda c:(c,chi2.sf(c,3)))((((M-(M/E**2).sum()/(1/E**2).sum())/E)**2).sum()))
    csv.writer(open(os.path.join(HERE,'dips.csv'),'w',newline='')).writerows([('sector','dip_number','mid_time_BJD_TDB','depth_ppm','error_ppm')]+rows)
    csv.writer(open(os.path.join(HERE,'folded_light.csv'),'w',newline='')).writerows([('sector','hours_from_mid_dip','relative_light')]+fold)
