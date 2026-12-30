"""Cuts 1000 x 1000 pixels (4 arcmin) around the star out of every single Pan-STARRS image (warp) in g, r, i, z"""
import csv,sys,os,numpy as np,warnings,time
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore');RA,DE=81.543403,59.579252
R=[l.split() for l in open('warps.txt')];h=R[0];R=[dict(zip(h,r)) for r in R[1:]];R=[r for r in R if r['filter'] in 'griz'];os.makedirs('w',exist_ok=True)
def one(r):
    o='w/'+r['shortname'].replace('.fits','.npz')
    if os.path.exists(o):return 1
    for _ in range(2):
        try:
            with fits.open('https://ps1images.stsci.edu'+r['filename'],use_fsspec=True,fsspec_kwargs={'block_size':1_000_000,'cache_type':'bytes'}) as H:
                k=[x for x in range(len(H)) if H[x].header.get('NAXIS',0)==2 or 'ZNAXIS1' in H[x].header][0];q=H[k].header;x,y=WCS(q).all_world2pix(RA,DE,0);x,y=int(round(float(x))),int(round(float(y)));x0,y0=max(0,x-500),max(0,y-500);d=np.array(H[k].section[y0:y+500,x0:x+500],np.float32)
                if 'BSOFTEN' in q:d=q['BOFFSET']+q['BSOFTEN']*2*np.sinh(d*np.log(10)/2.5)
                np.savez_compressed(o,d=d.astype(np.float32),x0=x0,y0=y0,mjd=float(q['MJD-OBS']),exp=float(q['EXPTIME']),filt=r['filter'],hdr=q.tostring());return 1
        except Exception as e:er=e
    return str(er)[:120]
if __name__=='__main__':
    t=time.time()
    with ThreadPoolExecutor(8) as p:o=list(p.map(one,R[:int(sys.argv[1])]))
    print(sum(x==1 for x in o),len(o),[x for x in o if x!=1][:3],'%.0f s'%(time.time()-t))
