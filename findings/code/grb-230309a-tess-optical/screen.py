"""Reconstruct the original and later direct FFI screen from byte ranges.

The search regions are supplied as the actual detector masks in row-run
form. x and y are zero-indexed. These coarse masks were frozen before
inspecting the difference images. Use the published map for astrometry.
"""
from photometry import *
from scipy.ndimage import convolve,maximum_filter,uniform_filter,binary_dilation
import warnings
def register(a,ref,roi):
    # First-order subpixel shift plus a multiplicative source term and a
    # quadratic sky polynomial. The mask excludes the candidate localization.
    ny,nx=ref.shape
    y,x=np.mgrid[-1:1:ny*1j,-1:1:nx*1j].astype('f4')
    sky=np.nanmedian(ref)
    t=np.where(np.isfinite(ref),ref-sky,0.)
    dy,dx=np.gradient(t)
    b=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y,t,dx,dy],axis=-1)
    moderate=(ref>5.)&(ref<4000.)&np.isfinite(ref)&(np.abs(dx)+np.abs(dy)<2000.)
    valid=moderate&~roi
    if valid.sum()<500:valid=moderate
    rr=np.flatnonzero(valid)[::max(1,valid.sum()//12000)]
    B=b.reshape(-1,9)
    X=B[rr].astype(float);norm0=np.sqrt(np.mean(X*X,axis=0));X/=norm0
    sig=np.sqrt(1.+np.maximum(ref.ravel()[rr],0.)/158.4)
    out=[];fit=[]
    for z in a:
        Y=(z-ref).ravel()[rr].astype(float)
        good=np.isfinite(Y)
        for _ in range(4):
            V=X[good]/sig[good,None];yy=Y[good]/sig[good]
            m=np.linalg.lstsq(V,yy,rcond=1.e-8)[0]
            r=(Y-X@m)/sig
            q=max(.5,mad(r[good]))
            good=np.isfinite(Y)&(abs(r)<4*q)
        model=(B@(m/norm0).astype('f4')).reshape(ref.shape)
        out.append(z-ref-model)
        fit.append([q,good.sum(),*(m/norm0)])
    return np.stack(out),np.array(fit)

def kernel(sigma=.72,n=7):
    d=np.arange(n)-n//2
    z=ndtr((d+.5)/sigma)-ndtr((d-.5)/sigma)
    k=np.outer(z,z);k=k-k.mean()
    return k/np.sqrt((k*k).sum())
def screen(tag,roi,kk,a):
    valid=np.isfinite(a)&(a> -5.)&(a<1.e5)
    bad=binary_dilation(np.mean(valid,axis=0)<.95,iterations=3)
    a[~valid]=np.nan
    ref=np.nanmedian(a,axis=0)
    residual,coef=register(a,ref,roi)
    # The matched signal is the locally sky-subtracted flux in a 7 x 7 patch.
    k=kernel();n=k.shape[0];surface=np.stack([convolve(np.nan_to_num(z,nan=0.),k,mode='constant') for z in residual])
    shot=np.sqrt(np.maximum(ref,0.)/158.4+.54)
    poisson=np.sqrt(convolve(np.nan_to_num(shot**2),k*k))
    valid=~bad&np.isfinite(poisson)&(poisson>0.)
    valid[:4,:]=False;valid[-4:,:]=False;valid[:,:4]=False;valid[:,-4:]=False
    ratio=surface[:,valid]/poisson[valid]
    scale=np.maximum(mad(ratio,axis=1),.8)
    var=np.maximum(poisson**2,mad(surface/scale[:,None,None],axis=0)**2)
    weights={'prompt':(0,0),'stack':(0,2),'afterglow':(1,6)}
    rows=[]
    for kind,(lo,hi) in weights.items():
        shifts=[0]+[int(n) for n in kk if n!=0 and (n+hi<0 or n+lo>=7)]
        for shift in shifts:
            use=(kk>=lo+shift)&(kk<=hi+shift)
            if use.sum()<max(1,np.ceil((hi-lo+1)*2./3)):continue
            baseline=(kk<lo+shift)&(kk>=lo+shift-14)
            if baseline.sum()<4:baseline=~use
            den=np.mean(scale[use]**2)/use.sum()+np.mean(scale[baseline]**2)/baseline.sum()
            diff=np.nan_to_num(np.mean(residual[use],axis=0)-np.mean(residual[baseline],axis=0))
            score=(np.mean(surface[use],axis=0)-np.mean(surface[baseline],axis=0))/np.sqrt(den*var)
            score[~valid]=-1.e6
            peaks=(score==maximum_filter(score,size=5))&valid
            norm=np.maximum(uniform_filter(diff**2,size=n)-uniform_filter(diff,size=n)**2,1.e-9)
            corr=convolve(diff,k,mode='constant')/(n*np.sqrt(norm))
            for name,mask in [('roi',roi),('near',~roi)]:
                sel=mask&peaks;nx=(valid&mask).sum()
                if not np.any(sel):continue
                passed=sel&(score>=7.)&(corr>=.7)
                loose=sel&(score>=7.)
                yy,xx=np.nonzero(sel)
                order=np.argsort(-score[yy,xx])
                rows.append(dict(tag=tag,kind=kind,shift=shift,zone=name,pixels=nx,cadences=int(use.sum()),reference=int(baseline.sum()),
                    maxscore=np.max(score[sel]),max_shape=np.max(score[sel&(corr>=.7)],initial=0.),gt7=loose.sum(),keep=passed.sum()))
    return pd.DataFrame(rows)
def build(a,roi):
    good=np.isfinite(a)&(a>0.)&(a<1.e5);a[~good]=np.nan
    bad=binary_dilation(good.mean(0)<.98,iterations=3)
    ref=np.nanmedian(a,axis=0)
    res,coef=register(a,ref,roi)
    # Compute the initial detection kernel and retain frequency-independent
    # normalization. A physical calibration is handled in the source analysis.
    k=kernel();n=k.shape[0]
    surf=np.stack([convolve(np.nan_to_num(z),k,mode='constant') for z in res])
    shot=np.sqrt(convolve(np.nan_to_num(np.maximum(ref,0.)/158.4+.54),k*k))
    valid=~bad&np.isfinite(shot)&(shot>0.)
    valid[:4,:]=False;valid[-4:,:]=False;valid[:,:4]=False;valid[:,-4:]=False
    scale=np.maximum(.8,mad(surf[:,valid]/shot[valid],axis=1))
    noise=np.maximum(shot,mad(surf/scale[:,None,None],axis=0))
    # The local shot floor gives a less conservative version, useful because
    # estimating a pixel's variance from the transient can mask the tail.
    return np.nan_to_num(res),surf,ref,valid,noise,shot,scale,k

def score_patch(surf,res,one,two,scale,den):
    z=surf[one].mean(0)-surf[two].mean(0)
    d=res[one].mean(0)-res[two].mean(0)
    a=np.sum(scale[one]**2)/one.sum()**2+np.sum(scale[two]**2)/two.sum()**2
    score=z/(np.sqrt(a)*den)
    var=np.maximum(uniform_filter(d*d,size=7)-uniform_filter(d,size=7)**2,1.e-8)
    corr=z/(7*np.sqrt(var))
    return score,corr,z

def fields(tag,roi,x0,y0,kk,a,science):
    res,surf,ref,valid,noise,shot,scale,k=build(a,roi)
    # A five-pixel buffer between the reported sky localization and the control.
    far=~binary_dilation(roi,iterations=5)
    rows=[];details=[]
    y,x=np.indices(roi.shape)
    target=tag.split('_')[0]
    for shift in kk:
        u=kk-shift
        first=(u==0)
        later=(u>0)&(u<=4)
        left=(u>=-10)&(u<0)&(u%2!=0)
        right=(u>=-10)&(u<0)&(u%2==0)
        if later.sum()<3 or left.sum()<2 or right.sum()<2:continue
        if not first.any():continue
        for scheme in [0,1]:
            p,q=(left,right) if scheme==0 else (right,left)
            init,corr,amp=score_patch(surf,res,first,p,scale,shot)
            post,rho,tail=score_patch(surf,res,later,q,scale,shot)
            trigger_variation=np.maximum(noise/shot,1.)
            peak=(init==maximum_filter(init,size=5))&valid
            psf=(corr>=.7)
            detect=peak&(init>=7.)&psf
            sustain=(post>=3.)&(rho>=.4)
            stable=detect&sustain
            # Avoid a single high next frame dominating the follow-up.
            ref_mean=surf[q].mean(0)
            single=(surf[later]-ref_mean[None,:,:])/(shot[None,:,:]*np.sqrt(
                scale[later,None,None]**2+(scale[q]**2).sum()/q.sum()**2))
            positive=(single>=1.5).sum(0)
            hold=stable&(positive>=2)
            for label,mask in [('in',roi),('out',far)]:
                zone=mask&valid
                if not zone.any():continue
                r=dict(tag=tag,search=science,zone=label,k=shift,scheme=scheme,npix=int(zone.sum()),nref0=p.sum(),nref1=q.sum(),npost=later.sum(),
                    tested=int((zone&peak).sum()),above=int((zone&peak&(init>=7.)).sum()),psf=int((zone&detect).sum()),
                    later=int((zone&stable).sum()),retained=int((zone&hold).sum()),
                    robust=int((zone&hold&(init/trigger_variation>=7.)).sum()))
                rows.append(r)
                use=zone&detect
                if shift==0 and science and target in targets:
                    tx,ty=targets[target][-2:];use|=zone&(x+x0==tx)&(y+y0==ty)
                for i,j in zip(*np.nonzero(use)):
                    details.append(dict(tag=tag,zone=label,k=shift,scheme=scheme,x=j+x0,y=i+y0,init=init[i,j],post=post[i,j],
                        corr=corr[i,j],rho=rho[i,j],npositive=positive[i,j],amp=amp[i,j],tail=tail[i,j],
                        variation=trigger_variation[i,j],reference=ref[i,j],retained=hold[i,j],robust=hold[i,j] and init[i,j]>=7.*trigger_variation[i,j]))
    return pd.DataFrame(rows),pd.DataFrame(details)
def inspect(tag,entry,cube):
    start=entry.iloc[0]
    x0=int(start.x0);y0=int(start.y0)
    region=np.zeros(cube.shape[1:],bool)
    masks=load('regions.csv')
    for r in masks[masks.tag==tag].itertuples(index=False):
        region[r.y-y0,r.x_low-x0:r.x_high-x0+1]=True
    catalog=load('search.csv')
    more=load('extra-field-tests.csv')
    k=entry.offset.to_numpy()
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='All-NaN slice encountered')
        for stage in ['selection','expanded']:
            use=entry.initial.to_numpy() if stage=='selection' else np.ones(len(k),bool)
            if not use.any():continue
            measured=screen(tag,region,k[use],cube[use].copy())
            expected=catalog[(catalog.tag==tag)&(catalog.stage==stage)]
            for col in ['pixels','cadences','reference','gt7','keep']:
                same(measured[col],expected[col],0,'Blind count '+col)
            # Platform differences in floating point linear algebra can affect
            # the last few digits of the screening statistic.
            same(measured.maxscore,expected.maxscore,.03,'Field maximum')
            peak=measured[(measured.zone=='roi')&(measured['shift']==0)&(measured.kind=='prompt')].iloc[0]
            print(f'{tag} {stage} tested {int(peak.pixels)} pixels, initial peak {peak.maxscore:.3f}')
        tally,peaks=fields(tag,region,x0,y0,k,cube.copy(),True)
        expected=more[more.tag==tag]
        for col in ['npix','nref0','nref1','retained','robust']:
            same(tally[col],expected[col],0,'Supplementary controls '+col)
def download(all_fields=False):
    from archive import get
    ranges=load('ffi.csv')
    for tag,entry in ranges.groupby('tag'):
        if not tag.startswith('230309A_') and not all_fields:continue
        spectra=[]
        for r in entry.itertuples(index=False):
            raw=get(r.source,limit=r.stop-r.start,brange=(r.start,r.stop),sha=r.sha256)
            q=np.frombuffer(raw,dtype='>f4').reshape(r.height,r.naxis1)
            spectra.append(q[:,r.x0:r.x0+r.width].astype('f4'))
        cube=np.stack(spectra)
        if tag.startswith('230309A_'):
            k,f=frame_data()
            # All 25 available S3 frames cross-checked against a separately
            # delivered tile from TESScut. These are the same exposures.
            y=meta['y0']-entry.y0.iloc[0];x=meta['x0']-entry.x0.iloc[0];n=meta['w']
            for i,offset in enumerate(entry.offset):
                check(np.array_equal(f[k==offset][0],cube[i,y:y+n,x:x+n],equal_nan=True),'TESS FFI and tile comparison')
        inspect(tag,entry,cube)
def overview():
    d=load('search.csv')
    m=d[(d.stage=='selection')&(d.tag.str.startswith('230309A_'))&(d.zone=='roi')&(d['shift']==0)]
    p=m[m.kind=='prompt'].iloc[0]
    check(p.keep==1 and p.pixels==6652,'Original screen')
    print(f'Initial field screen {int(p.pixels):,} usable pixel centers, peak score {p.maxscore:.3f}')
    keep=load('peaks.csv')
    print(keep[(keep.stage=='expanded')&keep.keep&(keep.zone=='roi')][['tag','kind','x','y','kpeak']].to_string(index=False))
if __name__=='__main__':overview()
