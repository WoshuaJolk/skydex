import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import numpy as np
C=260
RADII=[3,5,10,20,40,70,100,160]
_yy,_xx=np.mgrid[0:521,0:521]
RR2=(_xx-C)**2+(_yy-C)**2
def aperture(stamp,mask):
    fin=np.isfinite(stamp)
    vals=np.where(fin&(~mask),stamp,0.0)
    out={}
    for R in RADII:
        disc=RR2<=R*R
        out[f"F{R}"]=float(vals[disc].sum())
        out[f"maskfrac{R}"]=float(mask[disc].mean())
        out[f"nanfrac{R}"]=float((~fin[disc]).mean())
        out[f"n{R}"]=int((disc&fin&(~mask)).sum())
    # shifted control centre (+41,+41)
    RR2s=(_xx-(C+41))**2+(_yy-(C+41))**2
    disc=RR2s<=40*40
    out["Fshift40"]=float(vals[disc].sum()) if disc.any() else np.nan
    return out
def corridor_beyond(stamp,mask,direction,r0=101,r1=260):
    # 5px wide strip, offsets r0..r1 along direction, |across|<=2
    if direction=="yp": sel=(_yy-C>=r0)&(_yy-C<=r1)&(np.abs(_xx-C)<=2)
    elif direction=="ym": sel=(C-_yy>=r0)&(C-_yy<=r1)&(np.abs(_xx-C)<=2)
    elif direction=="xp": sel=(_xx-C>=r0)&(_xx-C<=r1)&(np.abs(_yy-C)<=2)
    elif direction=="xm": sel=(C-_xx>=r0)&(C-_xx<=r1)&(np.abs(_yy-C)<=2)
    else: raise ValueError(direction)
    fin=np.isfinite(stamp)
    s=float(np.where(sel&fin&(~mask),stamp,0.0).sum())
    mf=float(mask[sel].mean()) if sel.any() else 1.0
    return s,mf
def totals(stamp,mask):
    a=aperture(stamp,mask); out=dict(a)
    # local residual sky from annulus 180..260 px (finite unmasked median)
    _rr=np.sqrt(RR2); _ann=(_rr>=180)&(_rr<=260)&np.isfinite(stamp)&(~mask)
    lsky=float(np.median(stamp[_ann])) if _ann.sum()>100 else 0.0
    out["local_sky"]=lsky
    stamp_l=stamp-lsky
    a_l=aperture(stamp_l,mask)
    for R in RADII: out[f"F{R}_l"]=a_l[f"F{R}"]
    b100=0.0; b160=0.0; b20=0.0; b40=0.0
    for d in ("yp","ym","xp","xm"):
        s,mf=corridor_beyond(stamp,mask,d,101,260); out[f"corr100_{d}"]=s; out[f"corr100mask_{d}"]=mf; b100+=s
        s2,mf2=corridor_beyond(stamp,mask,d,161,260); out[f"corr160_{d}"]=s2
        s20,mf20=corridor_beyond(stamp_l,mask,d,21,260); out[f"corr20_{d}"]=s20; out[f"corr20mask_{d}"]=mf20; b20+=s20
        s40,mf40=corridor_beyond(stamp_l,mask,d,41,260); out[f"corr40_{d}"]=s40; b40+=s40
    out["F_tot"]=out["F100"]+b100
    out["F_rec"]=out["F20_l"]+b20
    out["F_rec40"]=out["F40_l"]+b40
    out["F_tot160"]=out["F160"]+sum(out[f"corr160_{d}"] for d in ("yp","ym","xp","xm"))
    out["maskfrac_beyond100_max"]=max(out[f"corr100mask_{d}"] for d in ("yp","ym","xp","xm"))
    out["maskfrac_beyond20_max"]=max(out[f"corr20mask_{d}"] for d in ("yp","ym","xp","xm"))
    core=stamp[C-5:C+6,C-5:C+6]
    out["nanfrac_core11"]=float((~np.isfinite(core)).mean())
    out["peak_core11"]=float(np.nanmax(core)) if np.isfinite(core).any() else np.nan
    return out
