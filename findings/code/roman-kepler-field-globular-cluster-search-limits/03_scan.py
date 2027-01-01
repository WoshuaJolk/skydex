import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
try:
    import pyarrow as pa; pa.set_cpu_count(1); pa.set_io_thread_count(1)
except Exception: pass
from scipy.signal import fftconvolve
from scipy.spatial import cKDTree
ARC=3600.0; RA0,DEC0=290.7,44.5; CELL=30.0  # arcsec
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
tile=json.load(open("work/muse_kepgc/sample/tile.json"))
cov=np.load("work/pm/kepler1087/coverage_1arcmin.npy")  # [row=dec(gy), col=ra(gx)], 1arcmin cells centred gx0+i*60 as
gx0a=tile["gx0"]*3600.0; gy0a=tile["gy0"]*3600.0
margin=1800.0
X0=gx0a-margin; Y0=gy0a-margin
X1=gx0a+cov.shape[1]*60.0+margin; Y1=gy0a+cov.shape[0]*60.0+margin
NX=int(np.ceil((X1-X0)/CELL)); NY=int(np.ceil((Y1-Y0)/CELL))
print(f"grid NX={NX} NY={NY} X0={X0:.0f} Y0={Y0:.0f}",flush=True)
# coverage on 0.5arcmin grid: cell centre -> raster cell (centred gx0+i*60, width 60)
cx=X0+(np.arange(NX)+0.5)*CELL; cy=Y0+(np.arange(NY)+0.5)*CELL
ri=np.floor((cx-gx0a+30.0)/60.0).astype(int); rj=np.floor((cy-gy0a+30.0)/60.0).astype(int)
cov01=np.zeros((NY,NX),np.float32)
valid_i=(ri>=0)&(ri<cov.shape[1]); valid_j=(rj>=0)&(rj<cov.shape[0])
sub=(cov>0).astype(np.float32)
cov01[np.ix_(np.where(valid_j)[0],np.where(valid_i)[0])]=sub[np.ix_(rj[valid_j],ri[valid_i])]
def disk(r_arcsec, ann=None):
    R=int(np.ceil(r_arcsec/CELL)); yy,xx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(xx*CELL,yy*CELL)
    if ann is None: return (d<=r_arcsec).astype(np.float32)
    return ((d>ann)&(d<=r_arcsec)).astype(np.float32)
def hist(x,y):
    ix=np.floor((x-X0)/CELL).astype(int); iy=np.floor((y-Y0)/CELL).astype(int)
    ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY)
    H=np.zeros((NY,NX),np.float32); np.add.at(H,(iy[ok],ix[ok]),1.0); return H
def scan_maps(H,HC,r_in,r_out):
    kin=disk(r_in); kann=disk(r_out,ann=r_in*2)
    nin=fftconvolve(H,kin,mode="same"); nann=fftconvolve(H,kann,mode="same")
    nin_c=fftconvolve(HC,kin,mode="same"); nann_c=fftconvolve(HC,kann,mode="same")
    ain=fftconvolve(cov01,kin,mode="same")*CELL*CELL; aank=fftconvolve(cov01,kann,mode="same")*CELL*CELL
    gap=np.pi*r_in**2; gann=np.pi*(r_out**2-(2*r_in)**2)
    with np.errstate(divide="ignore",invalid="ignore"):
        sc=ain/np.maximum(aank,1e-9)
        exc=nin-nann*sc; sig=exc/np.sqrt(np.maximum(nin+(sc**2)*nann,1e-9))
        exc_c=nin_c-nann_c*sc; sig_c=exc_c/np.sqrt(np.maximum(nin_c+(sc**2)*nann_c,1e-9))
    return dict(nin=nin,nann=nann,exc=exc,sig=sig,nin_c=nin_c,exc_c=exc_c,sig_c=sig_c,
                covfrac_in=ain/gap,covfrac_ann=aank/gann,ain=ain,aann=aank)
def extract(maps,label):
    ok=(maps["covfrac_in"]>=0.8)&(maps["covfrac_ann"]>=0.5)&(maps["sig"]>=6)&(maps["exc"]>=30)&(maps["sig_c"]>=4)&(maps["exc_c"]>=10)&(maps["nin_c"]>=20)
    js,is_=np.where(ok)
    rows=[]
    for j,i in zip(js,is_):
        rows.append(dict(ix=int(i),iy=int(j),x=X0+(i+0.5)*CELL,y=Y0+(j+0.5)*CELL,
            sigma=float(maps["sig"][j,i]),excess=float(maps["exc"][j,i]),nin=float(maps["nin"][j,i]),
            sigma_col=float(maps["sig_c"][j,i]),excess_col=float(maps["exc_c"][j,i]),nin_col=float(maps["nin_c"][j,i]),
            covfrac_in=float(maps["covfrac_in"][j,i]),covfrac_ann=float(maps["covfrac_ann"][j,i])))
    R=pd.DataFrame(rows)
    # greedy merge within 6 arcmin = 12 cells
    if len(R):
        R=R.sort_values("sigma",ascending=False).reset_index(drop=True); keep=[]; taken=np.zeros(len(R),bool)
        xs=R.x.values; ys=R.y.values
        for k in range(len(R)):
            if taken[k]: continue
            keep.append(k); taken|=((xs-xs[k])**2+(ys-ys[k])**2)<(360.0**2)
        R=R.iloc[keep].reset_index(drop=True)
    ra,dec=tan_deproject(R.x.values,R.y.values,RA0,DEC0) if len(R) else (np.array([]),np.array([]))
    if len(R): R["ra"]=ra; R["dec"]=dec; R["kind"]=label
    print(f"{label}: raw cells pass={int(ok.sum())} merged={len(R)}",flush=True)
    return R
S=pd.read_parquet("work/muse_kepgc/sample/point.parquet")
print("point sample",len(S),flush=True)
H=hist(S.x.values,S.y.values); HC=hist(S.x.values[S.inbox.values],S.y.values[S.inbox.values])
maps=scan_maps(H,HC,180.0,720.0)
real=extract(maps,"real")
real.to_csv("work/muse_kepgc/results/scan_real_hist.csv",index=False)
# controls: shifted and rotated histograms
Hs=hist(S.x.values+660.0,S.y.values-660.0); HCs=hist(S.x.values[S.inbox.values]+660.0,S.y.values[S.inbox.values]-660.0)
shift=extract(scan_maps(Hs,HCs,180.0,720.0),"shifted+11,-11arcmin")
shift.to_csv("work/muse_kepgc/results/scan_shifted_hist.csv",index=False)
Hr=hist(-S.x.values,-S.y.values); HCr=hist(-S.x.values[S.inbox.values],-S.y.values[S.inbox.values])
rot=extract(scan_maps(Hr,HCr,180.0,720.0),"rotated180")
rot.to_csv("work/muse_kepgc/results/scan_rotated_hist.csv",index=False)
# ---- exact recomputation at merged candidate centres + positive controls
tree=cKDTree(np.c_[S.x.values,S.y.values])
E=pd.read_parquet("work/muse_kepgc/sample/extended.parquet"); etree=cKDTree(np.c_[E.x.values,E.y.values]) if len(E) else None
def exact(x,y,r_in=180.0):
    ann_in=2*r_in; ann_out=ann_in*2
    idx_in=tree.query_ball_point([x,y],r_in); idx_ann=tree.query_ball_point([x,y],ann_out)
    idx_ann=[i for i in idx_ann if i not in set(idx_in)]  # annulus 2r-4r: recompute by distance below
    # distances for annulus members
    def subset(idxs):
        if not len(idxs): return np.array([],int)
        dd=np.hypot(S.x.values[idxs]-x,S.y.values[idxs]-y); return np.array(idxs)[dd>=ann_in] if idxs is idx_ann else np.array(idxs)
    # simpler: full ball to ann_out, split by distance
    idx_all=np.array(tree.query_ball_point([x,y],ann_out),int)
    if len(idx_all):
        dd=np.hypot(S.x.values[idx_all]-x,S.y.values[idx_all]-y)
    else: dd=np.array([])
    iin=idx_all[dd<r_in] if len(dd) else idx_all; iann=idx_all[(dd>=ann_in)&(dd<ann_out)] if len(dd) else idx_all
    # but sources between r_in and 2r_in are buffer (excluded) -- correct above
    nin=len(iin); nann=len(iann)
    # covered areas: use histogram maps at nearest cell (primary r=3 only here; other radii approx by geometry*coverage of primary centre cell handled by caller for r=180)
    ix=int(round((x-X0)/CELL-0.5)); iy=int(round((y-Y0)/CELL-0.5))
    ain=float(maps["ain"][iy,ix]); aank=float(maps["aann"][iy,ix]); sc=ain/aank if aank>0 else np.nan
    exc=nin-nann*sc; sig=exc/np.sqrt(nin+sc*sc*nann) if nin+sc*sc*nann>0 else np.nan
    cin=S.inbox.values[iin]; cann=S.inbox.values[iann]
    nin_c=int(cin.sum()); nann_c=int(cann.sum()); exc_c=nin_c-nann_c*sc
    sig_c=exc_c/np.sqrt(nin_c+sc*sc*nann_c) if nin_c+sc*sc*nann_c>0 else np.nan
    gi=S.gi.values[iin]; giv=gi[np.isfinite(gi)]
    mags=S.mag.values[iin]
    bestwin=np.nan
    if len(mags)>=10:
        # fraction of excess in best 2-mag window: approximate with member fraction in best window minus annulus fraction scaled -- report member fraction only
        wins=[(a,a+2.0) for a in np.arange(17.0,21.6,0.5)]
        fr=[float(((mags>=a)&(mags<b)).mean()) for a,b in wins]; bestwin=max(fr) if fr else np.nan
    nxt=0; ext_bright=np.nan; ext_sep=np.nan
    if etree is not None and len(E):
        ie=etree.query_ball_point([x,y],r_in); nxt=len(ie)
        if nxt:
            sub=E.iloc[ie]; k=int(np.argmin(sub.mag.values)); ext_bright=float(sub.mag.values[k])
            ext_sep=float(np.hypot(sub.x.values[k]-x,sub.y.values[k]-y)/60.0)
    ra,dec=tan_deproject([x],[y],RA0,DEC0)
    return dict(ra=float(ra[0]),dec=float(dec[0]),x=x,y=y,r_arcmin=r_in/60.0,nin=int(nin),nann=int(nann),
        ain_cov=ain,aann_cov=aank,scale=sc,excess=float(exc),sigma=float(sig),nin_col=nin_c,nann_col=nann_c,
        excess_col=float(exc_c),sigma_col=float(sig_c),gi_median=float(np.median(giv)) if len(giv) else np.nan,
        gi_mad=float(np.median(np.abs(giv-np.median(giv)))) if len(giv) else np.nan, n_gi_valid=int(len(giv)),
        mag_median=float(np.median(mags)) if len(mags) else np.nan, best2mag_memberfrac=float(bestwin) if np.isfinite(bestwin) else np.nan,
        n_ext_in=int(nxt),ext_bright_mag=ext_bright,ext_bright_sep_arcmin=ext_sep,
        covfrac_in=float(maps["covfrac_in"][iy,ix]),covfrac_ann=float(maps["covfrac_ann"][iy,ix]))
rows=[]
for _,r in real.iterrows():
    d=exact(float(r.x),float(r.y)); d["sigma_hist"]=float(r.sigma); rows.append(d)
Cand=pd.DataFrame(rows)
if len(Cand):
    # apply frozen cuts on exact values
    ok=(Cand.sigma>=6)&(Cand.excess>=30)&(Cand.sigma_col>=4)&(Cand.excess_col>=10)&(Cand.nin_col>=20)&(Cand.covfrac_in>=0.8)&(Cand.covfrac_ann>=0.5)
    Cand["pass_exact"]=ok
    Cand=Cand.sort_values("sigma",ascending=False).reset_index(drop=True)
    Cand.insert(0,"cand_id",[f"KEPGC-{i+1:02d}" for i in range(len(Cand))])
Cand.to_csv("work/muse_kepgc/results/candidates_exact.csv",index=False)
print("EXACT candidates (hist centres):"); 
if len(Cand): print(Cand.to_string(index=False))
else: print(" none")
# positive controls (diagnostic): exact at 3arcmin and secondary radii via direct counts with geometric areas scaled by coverage maps are only for r=180; report r=180 exact + counts at other radii with annulus-scaled geometric approx flagged
controls={"NGC6819":(295.3275,40.1867),"NGC6866":(301.160,44.157),"NGC6811":(294.280,46.388),"NGC6791":(290.600,37.772)}
crows=[]
for name,(ra,dec) in controls.items():
    x,y=tan_project([ra],[dec],RA0,DEC0); d=exact(float(x[0]),float(y[0])); d["control"]=name; crows.append(d)
    print(name,d,flush=True)
pd.DataFrame(crows).to_csv("work/muse_kepgc/results/positive_controls.csv",index=False)
# secondary radii at candidates + controls via exact counts with geometric annulus scaling using raster coverage convolution for those radii
for r_in in (90.0,360.0):
    m2=scan_maps(H,HC,r_in,4*r_in)
    rr=[]
    cents=[(float(r.x),float(r.y),getattr(r,"cand_id","")) for r in Cand.itertuples()] if len(Cand) else []
    for name,(ra_,dec_) in controls.items():
        xx,yy=tan_project([ra_],[dec_],RA0,DEC0); cents.append((float(xx[0]),float(yy[0]),name))
    for (x,y,lab) in cents:
        ix=int(round((x-X0)/CELL-0.5)); iy=int(round((y-Y0)/CELL-0.5))
        if 0<=ix<NX and 0<=iy<NY:
            rr.append(dict(centre=lab,x=x,y=y,r_arcmin=r_in/60.0,sigma=float(m2["sig"][iy,ix]),excess=float(m2["exc"][iy,ix]),
                           sigma_col=float(m2["sig_c"][iy,ix]),excess_col=float(m2["exc_c"][iy,ix]),covfrac_in=float(m2["covfrac_in"][iy,ix])))
    pd.DataFrame(rr).to_csv(f"work/muse_kepgc/results/secondary_r{int(r_in/60)}arcmin.csv",index=False)
    print(f"secondary r={r_in/60}arcmin done",flush=True)
# summary of scan maxima (for limits): distribution of sigma over kept centres
kept=(maps["covfrac_in"]>=0.8)&(maps["covfrac_ann"]>=0.5)
sg=maps["sig"][kept]
summ=dict(n_centres_kept=int(kept.sum()),sigma_max=float(np.nanmax(sg)),sigma_p999=float(np.nanpercentile(sg,99.9)),
          n_cells_sigma_ge_6=int((sg>=6).sum()),n_cells_sigma_ge_5=int((sg>=5).sum()),
          real_merged=int(len(real)),shifted_merged=int(len(shift)),rotated_merged=int(len(rot)),
          real_raw=int((maps["sig"][kept]>=6).sum()))
json.dump(summ,open("work/muse_kepgc/results/scan_summary.json","w"),indent=1)
print(json.dumps(summ,indent=1))
print("done")
