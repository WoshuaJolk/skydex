"""Compare the unsmoothed June DECam pair on a local stellar reference frame.
Run python motion.py after measure.py. Uses the same cache and --offline option.
The comparison exposure is DESI Transients Survey 1475454 (April 15).
"""
import argparse
from measure import input_file, VISITS
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter, map_coordinates, spline_filter
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

def mad(x):
    return 1.4826*np.nanmedian(np.abs(x-np.nanmedian(x)))


def empirical(im,pix,width):
    # Isolated bright stars close to the predicted source in the detector frame.
    x0,y0=np.maximum(0,np.floor(pix).astype(int)-850)
    sub=im[y0:y0+1700,x0:x0+1700]
    sd=mad(sub)
    peaks=(maximum_filter(sub,19)==sub)&(sub>np.nanmedian(sub)+22*sd)&(sub<25000)
    y,x=np.nonzero(peaks)
    x=x+x0
    y=y+y0
    stack=[]
    coords=[]
    Y,X=np.mgrid[-12:13,-12:13]
    for k in np.argsort(np.hypot(x-pix[0],y-pix[1])):
        a,b=x[k],y[k]
        stamp=im[b-12:b+13,a-12:a+13].astype(float)
        if stamp.shape!=(25,25) or not np.isfinite(stamp).all():
            continue
        stamp-=np.median(stamp[np.hypot(X,Y)>10])
        if np.max(stamp[np.hypot(X,Y)>9])>stamp[12,12]*.3:
            continue
        u=v=0.
        for _ in range(6):
            w=stamp*np.exp(-((X-u)**2+(Y-v)**2)/(2*(width*.63)**2))
            u=(w*X).sum()/w.sum()
            v=(w*Y).sum()/w.sum()
        if np.hypot(u,v)>.95:
            continue
        interp=map_coordinates(stamp,[Y+12+v,X+12+u])
        area=interp[np.hypot(X,Y)<8.5].sum()/interp[12,12]
        if not .55<area/(width**2)<2.2:
            continue
        stack.append(interp/interp[12,12])
        coords.append([a+u,b+v])
        if len(stack)>=90:
            break
    if len(stack)<4:
        raise ValueError('no suitable comparison stars')
    P=np.median(stack[:45],axis=0)
    P/=P.sum()
    return spline_filter(P), min(len(stack),45), np.array(coords)


def inspect(im,w,pix,kernel):
    x,y=pix
    i,j=np.round(pix).astype(int)
    a=im[j-12:j+13,i-12:i+13].astype(float)
    if a.shape!=(25,25) or not np.isfinite(a).all():
        return None
    Y,X=np.mgrid[-12:13,-12:13]
    X=X+(i-x)
    Y=Y+(j-y)
    radius=np.hypot(X,Y)
    sd=mad(a[radius>=8])
    good=radius<8
    v=a[good]
    grid=[np.ones_like(v),X[good],Y[good]]

    def profile(q):
        x0,y0=q[:2]
        sx,sy=q[2:] if len(q)==4 else (1.,1.)
        m=map_coordinates(kernel,[(Y[good]-y0)/sy+12,(X[good]-x0)/sx+12],prefilter=False)
        A=np.stack([m,*grid]).T
        cov=np.linalg.inv(A.T@A)
        coef=cov@A.T@v
        return (v-A@coef)/sd,coef[0]/np.sqrt(cov[0,0])/sd,coef[0]
    res,sn,flux=profile([0.,0.])
    result=dict(local_sn=sn,flux=flux)
    if sn>=2.5:
        sol=least_squares(lambda p:profile(p)[0],[0.,0.],bounds=(-3.,3.))
        shp=least_squares(lambda p:profile(p)[0],[*sol.x,1.,1.],bounds=([-3,-3,.55,.55],[3,3,1.9,1.9]))
        ra,de=w.pixel_to_world_values(x,y)
        r,d=w.pixel_to_world_values(x+sol.x[0],y+sol.x[1])
        east,north=(r-ra)*3600*np.cos(np.radians(de)),(d-de)*3600
        J=w.pixel_scale_matrix*3600
        cov=J@np.linalg.inv(sol.jac.T@sol.jac)@J.T
        result.update(east=east,north=north,shift=np.hypot(east,north),
                      formal_cov=cov.tolist(),width_x=shp.x[2],width_y=shp.x[3],
                      chi2_shape=sol.fun@sol.fun-shp.fun@shp.fun,chi2red=sol.fun@sol.fun/(len(v)-6),
                      centroid_gain=res@res-sol.fun@sol.fun)
    return result



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--cache", type=Path, action="append")
    args=parser.parse_args()
    args.cache=args.cache or [Path("lp2-inputs")]
    pair=VISITS[-2:]
    control=("c4d_260415_094707_ooi_r_dts","1bf345aebecee19681d150b42b25f937",
             25,"S1",321.7228605701989,-11.098877084863174)
    positions=np.array([v[4:6] for v in pair])
    stars, result=[],[]
    for v in [*pair,control]:
        name,md5,idx,chip=v[:4]
        path=input_file(args,[f"{name}_{idx}.fits",f"{name}.fits"],
                        f"https://astroarchive.noirlab.edu/api/retrieve/{md5}/?hdus=0,{idx}")
        with fits.open(path) as hd:
            c=hd[chip]
            w=WCS(c.header)
            pix=w.all_world2pix(positions,0)
            img=c.data
            kern,num,xy=empirical(img,w.all_world2pix([v[4:6]],0)[0],c.header["FWHM"])
            stars.append(w.all_pix2world(xy,0))
            result.append([inspect(img,w,pt,kern) for pt in pix])
            print(name,"S/N at first and second positions",*[round(i["local_sn"],3) for i in result[-1]])
    first,second=result[0][0],result[1][1]
    factor=3600*np.array([np.cos(np.radians(positions[0,1])),1.])
    ref,other=[(s-positions[0])*factor for s in stars[:2]]
    dist,idx=cKDTree(other).query(ref)
    reg=(other[idx]-ref)[dist<.5]
    bias=np.median(reg,axis=0)
    predicted=(positions[1]-positions[0])*factor
    measured=predicted+np.array([second[k]-first[k] for k in ("east","north")])-bias
    cov=np.array(first["formal_cov"])+np.array(second["formal_cov"])
    u=predicted/np.linalg.norm(predicted)
    print("Registration stars",len(reg),"Median east, north shift",bias)
    print("Expected and measured displacement (east,north in arcsec)",predicted,measured)
    print("Path lengths",np.linalg.norm(predicted),np.linalg.norm(measured))
    print("Vector discrepancy",np.linalg.norm(measured-predicted))
    print("Formal centroid error along predicted direction (arcsec)",np.sqrt(u@cov@u))
    print("Formal errors exclude systematics, orbit uncertainty and the selection process.")

if __name__=="__main__":
    main()
