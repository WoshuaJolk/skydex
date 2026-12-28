"""Adjacent-sector background checks with a Gaussian estimator."""
from photometry import *
import archive

def evaluate(n,download=archive.mast):
    rec=json.loads((base/f'230309A_visit{n}.json').read_text())
    f,q,_,t=download(rec)
    x0=rec['x'];y0=rec['y']
    f=f.reshape(len(f),-1).astype(float)
    valid=(q==0)&np.isfinite(f).all(1)&(np.nanmin(f,axis=1)>-500.)
    de=(t-t[0])*24.
    yy,xx=np.indices([13,13])
    x=xx.ravel()-x0;y=yy.ravel()-y0
    r=np.hypot(x,y)
    # Gaussian widths and reference position set before the final PRF reduction.
    p=gaussian(x,y,.53173364,.50489360)
    keep=(np.abs(x)<=4.5)&(np.abs(y)<=4.5)
    plane=np.column_stack([p,np.ones_like(x),x,y,x*x,y*y,x*y])
    op=np.zeros_like(x)
    op[keep]=np.linalg.pinv(plane[keep])[0]
    ap=(r<=2.25).astype(float)
    off=(r>=3.5)&(r<=5.25)
    ap-=off*ap.sum()/off.sum()
    ap/=ap@p
    b=np.where(valid&(de>=48.)&(de<96.))[0]
    ref=np.nanmedian(f[b],axis=0)
    gy,gx=np.gradient(ref.reshape(13,13))
    template=np.column_stack([plane,ref-np.median(ref),gy.ravel(),gx.ravel()])
    op2=np.linalg.pinv(template)[0]
    ops={'psf':op,'aperture':ap,'registered':op2}
    saved=load('visits.csv')
    for row in saved[saved.sector==n].itertuples(index=False):
        sub=np.where(valid&(de>=row.lower)&(de<row.upper))[0]
        check(len(sub)==row.nsig and len(b)==row.nref,'Epoch counts')
        signal=f[sub].mean(0)-f[b].mean(0)
        operator=ops[row.method]
        rate=signal@operator
        idx=np.arange(0,len(f),4)
        vec=f@operator
        def compare(left,right):
            i=np.searchsorted(de,de[idx]+left-.02)
            j=np.searchsorted(de,de[idx]+right-.02)
            s=np.r_[0.,np.cumsum(np.where(valid,vec,0.))]
            count=np.r_[0.,np.cumsum(valid)];nn=count[j]-count[i]
            return np.divide(s[j]-s[i],nn,out=np.full_like(nn,np.nan,dtype=float),where=nn>=.8*(right-left)*18.)
        z=compare(row.lower,row.upper)-compare(48.,96.)
        z=z[np.isfinite(z)]
        same([rate,len(z),int((z>=rate).sum()),mad(z)],[row.diff,row.controls,row.higher,row.scatter],.00005,'Adjacent sector')
        if row.lower==0:print(f'Sector {n} {row.method} rate {rate:.3f}, shifted scatter {mad(z):.3f}')
def run():
    for n in (61,63):evaluate(n)
if __name__=='__main__':run()
