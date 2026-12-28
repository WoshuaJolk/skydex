"""Second eclipse: none expected. Look at the predicted crossing in seven TESS sectors and put false eclipses in"""
import glob,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
P,T0=139.93723,1341.10318;EV={11:1,31:5,62:11,67:12,88:16,93:17,97:18};out=[]
A=.88158*P;B=.90055*P
for s,n in EV.items():
    f=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(86.084751,-75.268621,0);t=np.array(h['TIME'],float);F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3.5)&(m<np.percentile(m[r>3.5],35));b=np.median(F[:,k],1);l=((F-b[:,None,None])*np.clip(2.8-r,0,1)).sum((1,2));c=t0=T0+n*P
    # hourly means, straight line taken over the two hours to twelve hours each side; test 5-hour box
    u,i=np.unique(np.floor(t*24),return_inverse=True);tt=np.bincount(i,t)/np.bincount(i);ff=np.array([np.median(l[i==j]) for j in range(len(u))]);ff/=np.median(ff);d=tt-t0
    def dep(c,W=2.0,O=14):
        q=(abs(d-c)<O/24);a=q&(abs(d-c)>4/24);z=q&(abs(d-c)<W/24)
        if (a&(d<c)).sum()<5 or (a&(d>c)).sum()<5 or z.sum()<3:return np.nan
        p=np.polyfit(d[a]-c,ff[a],1);return 1e6*(1-(ff[z]/np.polyval(p,d[z]-c)).mean())
    C=np.arange(A,B,1/24);D=np.array([dep(c) for c in C]);o=np.array([dep(c) for c in np.arange(d[0]+.6,d[-1]-.6,1/24) if abs(c-round(c/P)*P)>.5 and not A-.3<c<B+.3]);out.append((s,D,o))
    print('S%d: %d of %d hours of the window covered; largest dip %.0f ppm; elsewhere in the sector scatter %.0f, 99%% %.0f ppm (%d)'%(s,np.isfinite(D).sum(),len(C),np.nanmax(D) if np.isfinite(D).any() else np.nan,np.nanstd(o),np.nanpercentile(o,99),np.isfinite(o).sum()))
M=np.array([a[1] for a in out]);n=np.isfinite(M).sum(0);S=np.nanmedian(M,0);print('median over sectors, sectors per hour min %d; largest dip %.0f ppm at day %.2f; scatter %.0f'%(n.min(),np.nanmax(S),np.arange(A,B,1/24)[np.nanargmax(S)],np.nanstd(S)))
