# Measurement 3, Hubble visits. Cut-outs of 12 arcsec radius in images/<product>_50.52760_-15.41072_12.0.fits
# own Hubble photometry of the NGC 1309 star: PSF-weighted fit in F435W/F555W/F814W from 12" cut-outs, ties by star centroids, own zero points from headers, plus census of neighbours
import glob, numpy as np, warnings, json
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd, optimize as op; from scipy.spatial import cKDTree
warnings.filterwarnings('ignore'); RA,DEC=50.527596,-15.410719; I='images/'
def rd(o,r=12.0):
    h=fits.open(f'{I}{o}_50.52760_-15.41072_{r:.1f}.fits'); s=h['SCI'] if 'SCI' in h else h[1]; p=h[0].header; g=lambda k:s.header.get(k,p.get(k))
    zp=-2.5*np.log10(g('PHOTFLAM'))-5*np.log10(g('PHOTPLAM'))-2.408; wt=h['WHT'].data if 'WHT' in h else None
    return dict(o=o,s=np.array(s.data,float),w=WCS(s.header),zp=zp,wt=wt,date=p.get('DATE-OBS') or s.header.get('DATE-OBS'),mjd=g('EXPSTART'),exp=g('EXPTIME'),f=(p.get('FILTER1') or '')+'/'+(p.get('FILTER2') or p.get('FILTER') or ''),bu=s.header.get('BUNIT'),px=np.sqrt(abs(np.linalg.det(WCS(s.header).pixel_scale_matrix)))*3600)
def peaks(d,n=5):
    s=np.nan_to_num(d['s']); m=nd.gaussian_filter(s,1.0)-nd.gaussian_filter(s,5); sd=1.48*np.median(np.abs(m-np.median(m))); q=(m==nd.maximum_filter(m,7))&(m>n*sd); y,x=np.where(q); k=(x>12)&(y>12)&(x<s.shape[1]-13)&(y<s.shape[0]-13); y,x=y[k],x[k]; X=[];
    for i,j in zip(y,x):
        v=m[i-1:i+2,j-1:j+2]; dx=(v[1,2]-v[1,0])/(2*(2*v[1,1]-v[1,0]-v[1,2])); dy=(v[2,1]-v[0,1])/(2*(2*v[1,1]-v[0,1]-v[2,1])); X.append((j+dx,i+dy,m[i,j]))
    return np.array(X)
def sky(d,x,y): a,b=d['w'].wcs_pix2world(x,y,0); return (a-RA)*3600*np.cos(np.radians(DEC)),(b-DEC)*3600
def ap(d,x,y,r=0.15,a0=0.4,a1=0.8):
    px=d['px']; h=int(a1/px)+2; i,j=int(round(y)),int(round(x)); S=d['s']
    if min(i,j)<h or i>=S.shape[0]-h or j>=S.shape[1]-h: return np.nan
    v=S[i-h:i+h+1,j-h:j+h+1]; Y,X=np.mgrid[i-h:i+h+1,j-h:j+h+1]; q=np.hypot(X-x,Y-y)*px; bg=np.median(v[(q>a0)&(q<a1)]); w=np.clip((r-q)/px+.5,0,1); return ((v-bg)*w).sum()*10**(-0.4*(d['zp']-23.9))
V={'F435W':['hst_10711_01_acs_wfc_f435w_j9ee01','hst_10711_02_acs_wfc_f435w_j9ee02','hst_13757_02_acs_wfc_f435w_jcmu02','hst_13757_04_acs_wfc_f435w_jcmu04']+[f'hst_15205_0{k}_acs_wfc_f435w_jdjx0{k}' for k in (1,2,3,4)]+[f'hst_17907_0{k}_acs_wfc_f435w_jfjg0{k}' for k in (1,2,3,4)],
 'F555W':['hst_10497_01_acs_wfc_f555w_j9cb01','hst_10497_08_acs_wfc_f555w_j9cb08','hst_10497_12_acs_wfc_f555w_j9cb12','hst_13757_02_acs_wfc_f555w_jcmu02','hst_13757_04_acs_wfc_f555w_jcmu04','hst_15205_55_acs_wfc_f555w_jdjx55']+[f'hst_15205_0{k}_acs_wfc_f555w_jdjx0{k}' for k in (1,2,3,4)]+[f'hst_17907_0{k}_acs_wfc_f555w_jfjg0{k}' for k in (1,2,3,4,5)],
 'F814W':['hst_10497_01_acs_wfc_f814w_j9cb01','hst_10497_12_acs_wfc_f814w_j9cb12','hst_13757_02_acs_wfc_f814w_jcmu02','hst_13757_04_acs_wfc_f814w_jcmu04','hst_15205_05_acs_wfc_f814w_jdjx05']+[f'hst_15205_0{k}_acs_wfc_f814w_jdjx0{k}' for k in (1,2,3,4)]+[f'hst_17907_0{k}_acs_wfc_f814w_jfjg0{k}' for k in (1,2,3,4,5)]}
EE={'F435W':0.83,'F555W':0.84,'F814W':0.81}
B=rd('hst_15205_02_acs_wfc_f814w_jdjx02'); pb=peaks(B); bx=np.c_[sky(B,pb[:,0],pb[:,1])]; i=np.hypot(*bx.T).argmin(); star=bx[i]; print('star in reference frame at',star.round(3)); T=cKDTree(bx)
iso=np.array([len(z)==1 for z in T.query_ball_point(bx,0.45)]); R={}
for f,L in V.items():
    ref=None; print('\n',f)
    for o in L:
        d=rd(o); p=peaks(d); a=np.c_[sky(d,p[:,0],p[:,1])]
        best=None                                      # global offset by voting, then median of matched pairs
        D=(bx[pb[:,2].argsort()[::-1][:150]][:,None]-a[p[:,2].argsort()[::-1][:150]][None]).reshape(-1,2); D=D[(np.abs(D)<0.6).all(1)]; H,xe,ye=np.histogram2d(*D.T,bins=60,range=[[-.6,.6]]*2); H=nd.gaussian_filter(H,1); k=np.unravel_index(H.argmax(),H.shape); s=np.array([xe[k[0]]+.01,ye[k[1]]+.01])
        for rr in (0.08,0.04,0.04): q,n=T.query(a+s); g=q<rr; s=s+np.median(bx[n[g]]-(a[g]+s),0)
        rms=1.48*np.median(np.abs(bx[n[g]]-(a[g]+s)),0)
        def at(p0): return d['w'].wcs_world2pix(RA+(p0[0]-s[0])/3600/np.cos(np.radians(DEC)),DEC+(p0[1]-s[1])/3600,0)
        x,y=at(star); F=ap(d,float(x),float(y)); C=np.array([ap(d,*map(float,at(z))) for z in bx])
        k=int(round(float(y))),int(round(float(x))); v=d['s'][k[0]-2:k[0]+3,k[1]-2:k[1]+3]
        if ref is None or 'jdjx02' in o: pass
        R.setdefault(f,[]).append((o,d,F,C,s,int(g.sum()),rms))
    ref=[r for r in R[f] if 'jdjx02' in r[0]][0]; C0=ref[3]; others=np.hypot(*(bx-star).T)>0.3; okc=others&iso&(C0>0.1)
    for o,d,F,C,s,n,rms in R[f]:
        m=-2.5*np.log10(np.maximum(C,1e-5)/C0); g=okc&np.isfinite(m)&(C>0); md=np.median(m[g]); sd=1.48*np.median(np.abs(m[g]-md)); Fz=F*10**(0.4*md)
        br=others&(C0>0.25*ref[2]); mm=m[br]-md; mm=mm[np.isfinite(mm)]
        print(f"{o[4:12]} {o[-6:]} {d['date']} mjd {d['mjd']} {d['f']} exp {d['exp']} {d['bu']} zp {d['zp']:.3f} tie {n} ({rms[0]:.3f},{rms[1]:.3f}) star flux0.15 {F:.4f} -> total AB {23.9-2.5*np.log10(max(Fz,1e-4)/EE[f]):.2f}  zp-shift {md:+.3f} sd {sd:.3f} n {g.sum()} | neighbours brighter than 1/4 of star: {len(mm)}, faded>1 mag {int((mm>1).sum())}, max {mm.max():.2f}; star {(-2.5*np.log10(max(F,1e-5)/ref[2])-md):.2f}")
