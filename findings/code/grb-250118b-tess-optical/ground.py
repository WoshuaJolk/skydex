"""Test ZTF r-band exposures a day later at a fixed TESS coordinate.
Use nearest previous same filter/field/CCD and a symmetric PSF-matching convolution.
These are retrospective estimates in a crowded, low-altitude field.
"""
from photometry import *
import archive,io
out=base
from astropy.table import Table
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.signal import fftconvolve
import warnings
def matched(remote=True):
    q=load('ground.csv').to_dict('records')
    pos=pd.read_csv(out/'position.csv').iloc[0]
    sky=SkyCoord(pos.ra,pos.dec,unit='deg')
    n=121
    y,x=np.mgrid[-60:61,-60:61]
    dra=pos.ra-x/(3600.*np.cos(np.deg2rad(pos.dec)));dde=pos.dec+y/3600.
    samples=[]
    for i,r in enumerate(q):
        if r['filtercode']!='zr':continue
        saved=np.loadtxt(base/f'ztf-{i}.csv',delimiter=',')
        if remote:
            path=io.BytesIO(archive.by_name(f'250118B_ztf{i}_sci.fits'))
            with fits.open(path) as h:
                head=h[0].header
                w=WCS(head)
                im=h[0].data.astype(float)
                u,v=w.all_world2pix(dra,dde,0)
                grid=map_coordinates(im,[v,u],order=3)
                fwhm=head['SEEING'];zp=head['MAGZP'];ml=head['MAGLIM']
            same(grid,saved,.005,'ZTF grid')
        else:
            grid=saved
            fwhm,zp,ml=r['seeing'],r['zp'],r['depth']
        samples.append(dict(idx=i,fwhm=fwhm,zp=zp,ml=ml,dt=(r['obsjd']-Time(trigger).jd)*24.,image=grid,field=r['field']))
    frame={a['idx']:a for a in samples}
    rows=[]
    for a,b in [(2,4),(5,1)]:
        post,pre=frame[a],frame[b]
        mask=np.hypot(x,y)>=8.
        a0=post['image']-np.nanmedian(post['image']);b0=pre['image']-np.nanmedian(pre['image'])
        sa=post['fwhm']/2.3548;sb=pre['fwhm']/2.3548
        ai=gaussian_filter(a0,sb);bi=gaussian_filter(b0,sa)
        sig=np.hypot(sa,sb)
        gy,gx=np.gradient(bi)
        z=np.column_stack([np.ones(n*n),x.ravel(),y.ravel(),bi.ravel(),gx.ravel(),gy.ravel()])
        good=mask.ravel().copy()
        for j in range(4):
            fit=np.linalg.lstsq(z[good],ai.ravel()[good],rcond=1.e-7)[0]
            resid=ai.ravel()-z@fit
            keep=abs(resid)<4.*mad(resid[good])
            good=mask.ravel()&keep
        dif=resid.reshape(x.shape)
        p=np.exp(-.5*(x*x+y*y)/(sig*sig));p/=p.sum()
        w=p.copy()
        ann=(np.hypot(x,y)>=4.*sig)&(np.hypot(x,y)<5.5*sig)
        w-=ann/ann.sum();w/=np.sum(p*w)
        grid=fftconvolve(dif,w,mode='same')
        scores=grid[(np.hypot(x,y)>10.)&(np.hypot(x,y)<45.)]
        value=grid[60,60];median=np.median(scores);noise=mad(scores)
        rows.append(dict(field=post['field'],post=a,pre=b,post_hours=post['dt'],pre_hours=pre['dt'],zeropoint=post['zp'],fwhm=post['fwhm'],field_depth=post['ml'],dn=value,baseline=median,noise=noise,ratio=(value-median)/noise,
           scale=fit[3],scale_theory=10**(.4*(post['zp']-pre['zp'])),n=len(scores),nup=np.sum(scores>=value),limit5=post['zp']-2.5*np.log10(5.*noise)))
    r=pd.DataFrame(rows);same(r.ratio,load('ztf.csv').ratio,.001,'ZTF contrasts')
    print(r.round(3).to_string(index=False))
if __name__=='__main__':matched()

def check_limits():
    z=load('ztf.csv')
    same((z.dn-z.baseline)/z.noise,z.ratio,1.e-5,'Local forced contrast')
    same(z.zeropoint-2.5*np.log10(5.*z.noise),z.limit5,1.e-5,'Local five-scatter limit')
    print('ZTF r, hours, contrast, local limit',z[['post_hours','ratio','limit5']].round(3).values)
