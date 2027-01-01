import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# POST-HOC DIAGNOSTIC SUPPLEMENT (Amendment A2): relaxed rnn/fr25 sample.
# Cannot create a headline candidate. Purpose: document positive-control recovery.
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
try:
    import pyarrow as pa; pa.set_cpu_count(1); pa.set_io_thread_count(1)
except Exception: pass
from scipy.signal import fftconvolve
from scipy.spatial import cKDTree
ARC=3600.0; RA0,DEC0=290.7,44.5; CELL=30.0
def tan_project(ra,dec,ra0,dec0):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float)); a0=np.radians(ra0); d0=np.radians(dec0)
    c=np.sin(d0)*np.sin(dec)+np.cos(d0)*np.cos(dec)*np.cos(ra-a0)
    xi=np.cos(dec)*np.sin(ra-a0)/c; eta=(np.cos(d0)*np.sin(dec)-np.sin(d0)*np.cos(dec)*np.cos(ra-a0))/c
    return np.degrees(xi)*ARC, np.degrees(eta)*ARC
def tan_deproject(xi,eta,ra0,dec0):
    xi=np.radians(np.asarray(xi,float)/ARC); eta=np.radians(np.asarray(eta,float)/ARC); a0=np.radians(ra0); d0=np.radians(dec0)
    rho=np.hypot(xi,eta); c=np.arctan(rho)
    with np.errstate(invalid="ignore",divide="ignore"):
        dec=np.arcsin(np.cos(c)*np.sin(d0)+np.where(rho>0,eta*np.sin(c)*np.cos(d0)/rho,0))
        ra=a0+np.arctan2(xi*np.sin(c),rho*np.cos(d0)*np.cos(c)-eta*np.sin(d0)*np.sin(c))
    ra=np.where(rho>0,ra,a0); dec=np.where(rho>0,dec,d0)
    return np.degrees(ra)%360, np.degrees(dec)
loc=pd.read_csv("work/pm/kepler1087/loci.csv")
locd={float(r.mag_lo):(r.fwhm_lo,r.fwhm_hi,r.sharp_lo,r.sharp_hi) for _,r in loc.iterrows()}
cols=["rra","rdec","mag","snr","rnn","fr25","fwhm","sharp","gMeanPSFMag","iMeanPSFMag"]
D=pd.read_parquet("work/pm/kepler1087/obj.parquet",columns=cols)
mb=np.floor(D.mag.values*2)/2.0
lo=np.full(len(D),np.nan); hi=np.full(len(D),np.nan); slo=np.full(len(D),np.nan); shi=np.full(len(D),np.nan)
for k,(a,b_,c,d) in locd.items():
    m=mb==k; lo[m]=a; hi[m]=b_; slo[m]=c if np.isfinite(c) else -np.inf; shi[m]=d if np.isfinite(d) else np.inf
inloci=np.isfinite(lo)&(D.fwhm.values>=lo)&(D.fwhm.values<=hi)&(D.sharp.values>=slo)&(D.sharp.values<=shi)
pmask=(D.snr.values>=20)&(D.rnn.values>=0.8)&(D.fr25.values<=0.20)&(D.mag.values>=17.0)&(D.mag.values<=22.5)&inloci
print("relaxed point sample:",int(pmask.sum()),flush=True)
gi=np.where((D.gMeanPSFMag.values>0)&(D.iMeanPSFMag.values>0),D.gMeanPSFMag.values-D.iMeanPSFMag.values,np.nan)
S=D[pmask].copy(); x,y=tan_project(S.rra.values,S.rdec.values,RA0,DEC0)
inbox=np.isfinite(gi[pmask])&(gi[pmask]>=0)&(gi[pmask]<=1.5)
tree=cKDTree(np.c_[x,y])
tile=json.load(open("work/muse_kepgc/sample/tile.json")); cov=np.load("work/pm/kepler1087/coverage_1arcmin.npy")
gx0a=tile["gx0"]*3600.0; gy0a=tile["gy0"]*3600.0; margin=1800.0
X0=gx0a-margin; Y0=gy0a-margin; X1=gx0a+cov.shape[1]*60.0+margin; Y1=gy0a+cov.shape[0]*60.0+margin
NX=int(np.ceil((X1-X0)/CELL)); NY=int(np.ceil((Y1-Y0)/CELL))
cx=X0+(np.arange(NX)+0.5)*CELL; cy=Y0+(np.arange(NY)+0.5)*CELL
ri=np.floor((cx-gx0a+30.0)/60.0).astype(int); rj=np.floor((cy-gy0a+30.0)/60.0).astype(int)
cov01=np.zeros((NY,NX),np.float32); vi=(ri>=0)&(ri<cov.shape[1]); vj=(rj>=0)&(rj<cov.shape[0])
cov01[np.ix_(np.where(vj)[0],np.where(vi)[0])]=(cov>0).astype(np.float32)[np.ix_(rj[vj],ri[vi])]
def disk(r,ann=None):
    R=int(np.ceil(r/CELL)); yy,xx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(xx*CELL,yy*CELL)
    return ((d<=r) if ann is None else ((d>ann)&(d<=r))).astype(np.float32)
def hist(xx,yy):
    ix=np.floor((xx-X0)/CELL).astype(int); iy=np.floor((yy-Y0)/CELL).astype(int)
    ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY); H=np.zeros((NY,NX),np.float32); np.add.at(H,(iy[ok],ix[ok]),1.0); return H
H=hist(x,y); HC=hist(x[inbox],y[inbox])
kin=disk(180.0); kann=disk(720.0,ann=360.0)
ain=fftconvolve(cov01,kin,mode="same")*CELL*CELL; aank=fftconvolve(cov01,kann,mode="same")*CELL*CELL
def stats(Hx):
    nin=fftconvolve(Hx,kin,mode="same"); nann=fftconvolve(Hx,kann,mode="same"); return nin,nann
nin,nann=stats(H); nin_c,nann_c=stats(HC)
sc=ain/np.maximum(aank,1e-9); exc=nin-nann*sc; sig=exc/np.sqrt(np.maximum(nin+sc**2*nann,1e-9))
exc_c=nin_c-nann_c*sc; sig_c=exc_c/np.sqrt(np.maximum(nin_c+(sc**2)*nann_c,1e-9))
kept=(ain/(np.pi*180**2)>=0.8)&(aank/(np.pi*(720**2-360**2))>=0.5)
P=kept&(sig>=6)&(exc>=30)&(sig_c>=4)&(exc_c>=10)&(nin_c>=20)
print(f"relaxed: kept={int(kept.sum())} pass cells={int(P.sum())} sigma max={float(np.nanmax(sig[kept])):.2f}",flush=True)
# positive controls exact (corrected NGC6791 centre from SIMBAD members ~290.21,37.78 = KEPGC-01)
controls={"NGC6819":(295.3275,40.1867),"NGC6866":(301.160,44.157),"NGC6811":(294.280,46.388),"NGC6791_SMBADcentroid":(290.206,37.782)}
rows=[]
for name,(ra,dec) in controls.items():
    xx,yy=tan_project([ra],[dec],RA0,DEC0); xx,yy=float(xx[0]),float(yy[0])
    idx=np.array(tree.query_ball_point([xx,yy],720.0),int); dd=np.hypot(x[idx]-xx,y[idx]-yy)
    iin=idx[dd<180.0]; iann=idx[(dd>=360.0)&(dd<720.0)]
    ix=int(round((xx-X0)/CELL-0.5)); iy=int(round((yy-Y0)/CELL-0.5)); s=float(ain[iy,ix]/aank[iy,ix])
    e=len(iin)-len(iann)*s; sg=e/np.sqrt(len(iin)+s*s*len(iann))
    ec=int(inbox[iin].sum())-int(inbox[iann].sum())*s; sgc=ec/np.sqrt(int(inbox[iin].sum())+s*s*int(inbox[iann].sum()))
    rows.append(dict(control=name,ra=ra,dec=dec,nin=len(iin),excess=float(e),sigma=float(sg),excess_col=float(ec),sigma_col=float(sgc)))
    print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv("work/muse_kepgc/results/relaxed_positive_controls.csv",index=False)
json.dump(dict(sample=int(pmask.sum()),kept=int(kept.sum()),pass_cells=int(P.sum()),sigma_max=float(np.nanmax(sig[kept]))),open("work/muse_kepgc/results/relaxed_summary.json","w"),indent=1)
print("done (diagnostic supplement only)")
