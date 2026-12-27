"""Same star, same TESS sector, same transits: transit depth in the raw SPOC pixel sum (SAP_FLUX, 2-minute) and in the TGLC aperture_flux. -> sectors.csv
Not needed to check the page: its output is attached. usage: python collect_tess.py SPOC_FOLDER TGLC_FOLDER HAN_FITS   (files named <TIC>_<sector>.fits; HAN_FITS = deviation_TGLC_2025_updated.dat of zenodo.15693253)"""
import sys,os,glob,numpy as np,pandas as pd; from astropy.io import fits; from transit import loss,separation
P=pd.read_csv('planets.csv'); P=P[P.group=='tess'].set_index('tic'); O=[]; why={}
def scale(x,n,y,m,T):
    """depth in units of the model: one straight line per transit, one common depth; returns scale, error, number of points"""
    k=np.isfinite(y)
    for _ in range(4):
        u=np.unique(n[k]); A=np.column_stack([(n==j)*1. for j in u]+[(n==j)*x for j in u]+[-m]); c,*_=np.linalg.lstsq(A[k],y[k],rcond=None); e=y-A@c; s=1.4826*np.nanmedian(abs(e[k]-np.median(e[k]))); b=k&(abs(e)>4.5*s)
        if not b.any(): break
        k=k&~b
    q=np.linalg.inv(A[k].T@A[k])[-1,-1]**.5*e[k].std(ddof=len(c)); z=np.floor(x[k]/(T/4))*1000+n[k]; r=pd.Series(e[k]).groupby(z).agg(['mean','size']); beta=max(1,np.sqrt((r['mean']**2*r['size']).mean())/e[k].std())      # correlated noise: scatter of quarter-transit averages
    return c[-1],q*beta,int(k.sum())
for f in sorted(glob.glob(sys.argv[1]+'/*.fits')):
    a=os.path.basename(f)[:-5]; tic,sec=map(int,a.split('_')); g=f'{sys.argv[2]}/{a}.fits'
    if tic not in P.index or not os.path.exists(g): why['no TGLC file']=why.get('no TGLC file',0)+1; continue
    r=P.loc[tic]; T=r.T14_h/24; h=fits.open(f); d=h[1].data; H=h[1].header; ok=(d['QUALITY']==0)&np.isfinite(d['SAP_FLUX'])&np.isfinite(d['TIME']); ts=d['TIME'][ok].astype(float); fs=d['SAP_FLUX'][ok].astype(float)
    q=fits.open(g); D=q[1].data; K=q[1].header; assert int(q[0].header['TICID'])==tic
    t=D['time'].astype(float); ex=np.median(np.diff(t)); ap=D['aperture_flux'].astype(float); ap[(D['TESS_flags']!=0)|(D['TGLC_flags']!=0)]=np.nan
    c=np.r_[0,np.cumsum(fs)]; i0=np.searchsorted(ts,t-ex/2); i1=np.searchsorted(ts,t+ex/2); nn=i1-i0; sap=np.where(nn>=.7*ex*720,(c[i1]-c[i0])/np.maximum(nn,1),np.nan)
    good=np.isfinite(sap)&np.isfinite(ap); phase=(t+2457000-r['T0']+r['P']/2)%r['P']-r['P']/2; ep=np.round((t+2457000-r['T0']-phase)/r['P']).astype(int); W=min(1.5*T+ex,.45*r['P'])
    def model(x): return np.mean([loss(separation(x+o*ex,r.b,T,r.rp_published),r.rp_published,r.u1_TESS,r.u2_TESS) for o in np.linspace(-.45,.45,10)],0)
    best=None
    for off in np.arange(-32,33,2)/1440:                                         # small shift of the listed transit time, found on the raw pixels
        x=phase-off; w=good&(abs(x)<W); use=[j for j in np.unique(ep[w]) if (w&(ep==j)&(abs(x)<T/2)).sum()>=max(2,.6*T/ex) and (w&(ep==j)&(x<-T/2)).sum()>=max(2,.3*T/ex) and (w&(ep==j)&(x>T/2)).sum()>=max(2,.3*T/ex)]
        if not use: continue
        w&=np.isin(ep,use); m=model(x[w]); y=sap[w]/np.median(sap[w])-1; A=np.column_stack([(ep[w]==j)*1. for j in use]+[(ep[w]==j)*x[w] for j in use]+[-m]); e=y-A@np.linalg.lstsq(A,y,rcond=None)[0]; v=np.median(abs(e))
        if best is None or v<best[0]*(1-1e-9): best=(v,off,w.copy(),m,x[w].copy())
    if best is None: why['no usable transit']=why.get('no usable transit',0)+1; continue
    _,off,w,m,x=best; n=ep[w]
    s1=scale(x,n,sap[w]/np.median(sap[w])-1,m,T); s2=scale(x,n,ap[w]/np.median(ap[w])-1,m,T); lev=15000*10**(-.4*(q[0].header['TESSMAG']-10))
    O.append(dict(tic=tic,planet=r['name'],sector=sec,exposure_s=round(ex*86400),at_cutout_edge=bool(K['NEAREDGE']),neighbour_light=r.neighbour_light,transits=len(np.unique(n)),shift_min=round(off*1440),raw=s1[0],raw_err=s1[1],tglc=s2[0],tglc_err=s2[1],tglc_level=np.nanmedian(ap)/lev,real_level=np.median(sap[good])*H['CROWDSAP']/H['FLFRCSAP']/lev,crowdsap=H['CROWDSAP']))
O=pd.DataFrame(O); h=pd.read_csv(sys.argv[3]); h[["tic","sector"]]=h.Star_sector.str.split("_",expand=True)[[1,2]].astype(int); h["han"]=(h.value/h.pl_ratror)**2; h["han_err"]=(h.err1.abs()+h.err2.abs())/h.value*h.han; O=O.merge(h.drop_duplicates(["tic","sector"])[["tic","sector","han","han_err"]],how="left").round(5); O.to_csv("sectors.csv",index=False); print(len(O),'star-sectors of',O.tic.nunique(),'stars;',why)
