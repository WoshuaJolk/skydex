import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'): os.environ[v]='1'
import numpy as np
from scipy import ndimage
PARAMS=dict(sig_neigh=12.0,sig_block=12.0,neigh_max_ratio=0.35,sum3_ratio=1.90,sum5_ratio=2.40,max_cluster_pix=6,border=2,invalid_dq=0,block=128)
def _pad(a):
    p=np.empty((a.shape[0]+2,a.shape[1]+2),dtype=a.dtype); p[1:-1,1:-1]=a; p[0,:]=p[1,:]; p[-1,:]=p[-2,:]; p[:,0]=p[:,1]; p[:,-1]=p[:,-2]; return p
def block_median(a,bs=128):
    h,w=a.shape; ph=((h+bs-1)//bs)*bs; pw=((w+bs-1)//bs)*bs
    ap=np.pad(a,((0,ph-h),(0,pw-w)),mode='edge')
    r=ap.reshape(ph//bs,bs,pw//bs,bs)
    med=np.nanmedian(r,axis=(1,3))
    out=np.repeat(np.repeat(med,bs,axis=0),bs,axis=1)[:h,:w]
    return out
def detect(sci,err,dq,params=PARAMS,sign=+1):
    a=(sign*sci).astype(np.float32); e=err.astype(np.float32)
    valid=np.isfinite(a)&np.isfinite(e)&(e>0)&((dq.astype(np.uint64)&params['invalid_dq'])==0)
    bg=block_median(a,params['block'])
    af=np.where(np.isfinite(a),a,bg).astype(np.float64)
    bg64=bg.astype(np.float64)
    p=_pad(af)
    neigh=[p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]]
    neigh_med=np.median(np.stack(neigh),axis=0)
    neigh_max=np.maximum.reduce(neigh)
    mx3=np.maximum(neigh_max,af)
    excN=af-neigh_med; excB=af-bg64; e64=e.astype(np.float64)
    with np.errstate(invalid='ignore',divide='ignore'):
        sigN=excN/e64; sigB=excB/e64; nmr=(neigh_max-neigh_med)/excN
    # box sums via integral image
    ii=np.zeros((af.shape[0]+1,af.shape[1]+1)); ii[1:,1:]=np.cumsum(np.cumsum(af,axis=0),axis=1)
    def box(k):
        r=k//2; h,w=af.shape
        y0=np.clip(np.arange(h)-r,0,h); y1=np.clip(np.arange(h)+r+1,0,h); x0=np.clip(np.arange(w)-r,0,w); x1=np.clip(np.arange(w)+r+1,0,w)
        return ii[np.ix_(y1,x1)]-ii[np.ix_(y0,x1)]-ii[np.ix_(y1,x0)]+ii[np.ix_(y0,x0)]
    sum3=box(3); sum5=box(5)
    with np.errstate(invalid='ignore',divide='ignore'):
        s3r=(sum3-9*bg64)/excB; s5r=(sum5-25*bg64)/excB
    localmax=(af>=mx3-1e-9)
    cand=(valid&localmax&(sigN>=params['sig_neigh'])&(sigB>=params['sig_block'])&(nmr<=params['neigh_max_ratio'])&(s3r<=params['sum3_ratio'])&(s5r<=params['sum5_ratio']))
    b=params['border']; cand[:b,:]=False; cand[-b:,:]=False; cand[:,:b]=False; cand[:,-b:]=False
    lab,n=ndimage.label(cand,structure=np.ones((3,3),int))
    clusters=[]
    if n:
        objs=ndimage.find_objects(lab)
        for ci,sl in enumerate(objs,1):
            m=(lab[sl]==ci); ys,xs=np.nonzero(m); ys=ys+sl[0].start; xs=xs+sl[1].start
            if len(ys)>params['max_cluster_pix']: continue
            pk=int(np.argmax(excB[ys,xs])); py,px=int(ys[pk]),int(xs[pk])
            clusters.append(dict(y=py,x=px,npix=int(len(ys)),sigN=float(sigN[py,px]),sigB=float(sigB[py,px]),neigh_max_ratio=float(nmr[py,px]),sum3_ratio=float(s3r[py,px]),sum5_ratio=float(s5r[py,px]),peak_exc=float(excB[py,px]),dq_peak=int(dq[py,px]),dq_any_jump=int(any((int(dq[yy,xx])&4)!=0 for yy,xx in zip(ys,xs))),ys=ys.tolist(),xs=xs.tolist()))
    seed=(valid&localmax&(sigN>=10.0)); seed[:b,:]=False; seed[-b:,:]=False; seed[:,:b]=False; seed[:,-b:]=False
    sy,sx=np.nonzero(seed)
    return dict(valid_count=int(valid.sum()),clusters=clusters,seed_y=sy.astype(np.int32),seed_x=sx.astype(np.int32),cand_pix=int(cand.sum()))

def inverted_clusters(sci,err,dq,params=PARAMS):
    # Inverted-control clusters from the same maps as detect(sign=-1), validated on pilots.
    a=sci.astype(np.float32); e=err.astype(np.float32)
    valid=np.isfinite(a)&np.isfinite(e)&(e>0)
    bg=block_median(a,params["block"]); af=np.where(np.isfinite(a),a,bg).astype(np.float64); bg64=bg.astype(np.float64)
    p=_pad(af); neigh=[p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]]
    neigh_med=np.median(np.stack(neigh),axis=0); neigh_min=np.minimum.reduce(neigh); mn3=np.minimum(neigh_min,af)
    excN=af-neigh_med; excB=af-bg64; e64=e.astype(np.float64)
    with np.errstate(invalid="ignore",divide="ignore"):
        sigN=excN/e64; sigB=excB/e64; nmr_inv=(neigh_med-neigh_min)/(-excN)
    ii=np.zeros((af.shape[0]+1,af.shape[1]+1)); ii[1:,1:]=np.cumsum(np.cumsum(af,axis=0),axis=1)
    def box(k):
        r=k//2; h,w=af.shape; y0=np.clip(np.arange(h)-r,0,h); y1=np.clip(np.arange(h)+r+1,0,h); x0=np.clip(np.arange(w)-r,0,w); x1=np.clip(np.arange(w)+r+1,0,w)
        return ii[np.ix_(y1,x1)]-ii[np.ix_(y0,x1)]-ii[np.ix_(y1,x0)]+ii[np.ix_(y0,x0)]
    with np.errstate(invalid="ignore",divide="ignore"):
        s3r=(box(3)-9*bg64)/excB; s5r=(box(5)-25*bg64)/excB
    localmin=(af<=mn3+1e-9)
    cand=(valid&localmin&(sigN<=-params["sig_neigh"])&(sigB<=-params["sig_block"])&(nmr_inv<=params["neigh_max_ratio"])&(s3r<=params["sum3_ratio"])&(s5r<=params["sum5_ratio"]))
    b=params["border"]; cand[:b,:]=False; cand[-b:,:]=False; cand[:,:b]=False; cand[:,-b:]=False
    lab,n=ndimage.label(cand,structure=np.ones((3,3),int)); clusters=[]
    if n:
        for ci,sl in enumerate(ndimage.find_objects(lab),1):
            m=(lab[sl]==ci); ys,xs=np.nonzero(m); ys=ys+sl[0].start; xs=xs+sl[1].start
            if len(ys)>params["max_cluster_pix"]: continue
            pk=int(np.argmin(excB[ys,xs])); py,px=int(ys[pk]),int(xs[pk])
            clusters.append(dict(y=py,x=px,npix=int(len(ys)),sigN=float(-sigN[py,px]),sigB=float(-sigB[py,px]),neigh_max_ratio=float(nmr_inv[py,px]),sum3_ratio=float(s3r[py,px]),sum5_ratio=float(s5r[py,px]),peak_exc=float(-excB[py,px]),dq_peak=int(dq[py,px]),dq_any_jump=int(any((int(dq[yy,xx])&4)!=0 for yy,xx in zip(ys,xs))),ys=ys.tolist(),xs=xs.tolist()))
    return clusters

def detect_both(sci,err,dq,params=PARAMS):
    a=sci.astype(np.float32); e=err.astype(np.float32)
    valid=np.isfinite(a)&np.isfinite(e)&(e>0)
    bg=block_median(a,params["block"]); af=np.where(np.isfinite(a),a,bg).astype(np.float64); bg64=bg.astype(np.float64)
    p=_pad(af); neigh=[p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]]
    neigh_med=np.median(np.stack(neigh),axis=0); neigh_max=np.maximum.reduce(neigh); neigh_min=np.minimum.reduce(neigh)
    e64=e.astype(np.float64); excN=af-neigh_med; excB=af-bg64
    with np.errstate(invalid="ignore",divide="ignore"):
        sigN=excN/e64; sigB=excB/e64; nmr=(neigh_max-neigh_med)/excN; nmr_inv=(neigh_med-neigh_min)/(-excN)
    ii=np.zeros((af.shape[0]+1,af.shape[1]+1)); ii[1:,1:]=np.cumsum(np.cumsum(af,axis=0),axis=1)
    def box(k):
        r=k//2; h,w=af.shape; y0=np.clip(np.arange(h)-r,0,h); y1=np.clip(np.arange(h)+r+1,0,h); x0=np.clip(np.arange(w)-r,0,w); x1=np.clip(np.arange(w)+r+1,0,w)
        return ii[np.ix_(y1,x1)]-ii[np.ix_(y0,x1)]-ii[np.ix_(y1,x0)]+ii[np.ix_(y0,x0)]
    with np.errstate(invalid="ignore",divide="ignore"):
        s3r=(box(3)-9*bg64)/excB; s5r=(box(5)-25*bg64)/excB
    b=params["border"]
    def build(cand,peak_sign):
        cand=cand.copy(); cand[:b,:]=False; cand[-b:,:]=False; cand[:,:b]=False; cand[:,-b:]=False
        lab,n=ndimage.label(cand,structure=np.ones((3,3),int)); out=[]
        if n:
            for ci,sl in enumerate(ndimage.find_objects(lab),1):
                m=(lab[sl]==ci); ys,xs=np.nonzero(m); ys=ys+sl[0].start; xs=xs+sl[1].start
                if len(ys)>params["max_cluster_pix"]: continue
                pk = int(np.argmax(excB[ys,xs])) if peak_sign>0 else int(np.argmin(excB[ys,xs]))
                py,px=int(ys[pk]),int(xs[pk]); sgn=1 if peak_sign>0 else -1
                out.append(dict(y=py,x=px,npix=int(len(ys)),sigN=float(sgn*sigN[py,px]),sigB=float(sgn*sigB[py,px]),
                  neigh_max_ratio=float(nmr[py,px] if peak_sign>0 else nmr_inv[py,px]),sum3_ratio=float(s3r[py,px]),sum5_ratio=float(s5r[py,px]),
                  peak_exc=float(sgn*excB[py,px]),dq_peak=int(dq[py,px]),
                  dq_any_jump=int(any((int(dq[yy,xx])&4)!=0 for yy,xx in zip(ys,xs))),ys=ys.tolist(),xs=xs.tolist()))
        return out
    mx3=np.maximum(neigh_max,af); mn3=np.minimum(neigh_min,af)
    candR=(valid&(af>=mx3-1e-9)&(sigN>=params["sig_neigh"])&(sigB>=params["sig_block"])&(nmr<=params["neigh_max_ratio"])&(s3r<=params["sum3_ratio"])&(s5r<=params["sum5_ratio"]))
    candI=(valid&(af<=mn3+1e-9)&(sigN<=-params["sig_neigh"])&(sigB<=-params["sig_block"])&(nmr_inv<=params["neigh_max_ratio"])&(s3r<=params["sum3_ratio"])&(s5r<=params["sum5_ratio"]))
    seed=(valid&(af>=mx3-1e-9)&(sigN>=10.0)); seed[:b,:]=False; seed[-b:,:]=False; seed[:,:b]=False; seed[:,-b:]=False
    sy,sx=np.nonzero(seed)
    # muse_bulgehotpixels addition (frozen in RULES.md): SHARP-SEED pixels.
    # Same morphology cuts as the sharp cluster, at the seed significance
    # (>=10 instead of >=12). Inverted arm mirrors it on the negative maps.
    ss=(valid&(af>=mx3-1e-9)&(sigN>=10.0)&(sigB>=10.0)&(nmr<=params["neigh_max_ratio"])&(s3r<=params["sum3_ratio"])&(s5r<=params["sum5_ratio"]))
    ss[:b,:]=False; ss[-b:,:]=False; ss[:,:b]=False; ss[:,-b:]=False
    ssy,ssx=np.nonzero(ss)
    iss=(valid&(af<=mn3+1e-9)&(sigN<=-10.0)&(sigB<=-10.0)&(nmr_inv<=params["neigh_max_ratio"])&(s3r<=params["sum3_ratio"])&(s5r<=params["sum5_ratio"]))
    iss[:b,:]=False; iss[-b:,:]=False; iss[:,:b]=False; iss[:,-b:]=False
    isy,isx=np.nonzero(iss)
    return dict(valid_count=int(valid.sum()),real=build(candR,+1),inv=build(candI,-1),seed_y=sy.astype(np.int32),seed_x=sx.astype(np.int32),
                sharpseed_y=ssy.astype(np.int32),sharpseed_x=ssx.astype(np.int32),invsharpseed_y=isy.astype(np.int32),invsharpseed_x=isx.astype(np.int32))
