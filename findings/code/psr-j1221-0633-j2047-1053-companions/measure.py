"""Measures a pulsar companion in calibrated public DECam images (needs numpy, scipy, astropy).
usage: python measure.py NAME FOLDER [filters]     e.g. python measure.py J1712-1920 data r,i     -> phot_NAME.csv
FOLDER must hold  NAME/*.fits        one detector per file (HDU 0 and the detector that holds the pulsar), from astroarchive.noirlab.edu, proc_type instcal, prod_type image
                  gaia_NAME.tsv      VizieR I/355/gaiadr3 within 5 arcmin, tab-separated: Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag
                  ps1_NAME.tsv       VizieR II/349/ps1 within 5 arcmin: objID,RAJ2000,DEJ2000,gmag,rmag,imag,zmag   (J1712-1920: ps1mast_J1712.csv, the Pan-STARRS DR2 mean catalogue from MAST)
Positions: Gaia DR3 stars carried to the date of the image; a shift and a linear term tie them to the image. Star shape: elliptical Moffat plus the mean residual of isolated stars.
Brightness: least-squares fit of the target at a fixed position (J1712-1920: its Gaia DR4 position; the others: the radio position), of all Gaia stars near it, and a constant.
Zero point: Pan-STARRS mean magnitudes (r for the VR filter). Noise: the same measurement at places without a star (J1712-1920: at the same offset from other stars as bright as its neighbour).
Phase 0 = the pulsar passes its ascending node (ATNF catalogue 2.9.0)."""
import sys,os,glob,csv,json,warnings,numpy as np
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; import astropy.units as u
from astropy.coordinates import SkyCoord,EarthLocation; from scipy.optimize import least_squares; from scipy.ndimage import map_coordinates,gaussian_filter
warnings.filterwarnings('ignore'); B=(sys.argv[2].rstrip('/')+'/') if len(sys.argv)>2 else ''; LOC=EarthLocation.from_geodetic(-70.8065*u.deg,-30.1691*u.deg,2207*u.m); LB=1.550519768e-8; T0B=43144.0003725
tdb=lambda m: m-(m-T0B)*LB
EPH={'J1712-1920':(258.005990991,-19.340147286,1/6.309608043e-5/86400,60084.88545055),'J1221-0633':(185.35316336,-6.56435627,.3863495385*(1-LB),tdb(57906.1230476)),'J2047+1053':(311.7926917,10.8855,.1242894711*(1-LB),tdb(55582.4535832))}
MEAS={'J1712-1920':(258.00601432499127,-19.340109870080415)}   # Gaia DR4 position of source 4128363251170806272; the other two are measured at the radio position
def phase(n,mjd):
    ra,de,P,T=EPH[n]; t=Time(mjd,format='mjd',scale='utc',location=LOC); b=(t.tdb+t.light_travel_time(SkyCoord(ra*u.deg,de*u.deg))).tdb.mjd; return b,((b-T)/P)%1
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f,errors='replace') if l.strip() and l[0]!='#']; i=[k for k,l in enumerate(L) if set(''.join(l).strip())=={'-'}][0]; h=[x.strip() for x in L[i-2]]; D=[l for l in L[i+1:] if len(l)==len(h)]
    return {k:(np.array([l[j].strip() for l in D]) if k in('Source','objID') else np.array([float(l[j]) if l[j].strip() else np.nan for l in D])) for j,k in enumerate(h)}
def ps1(n):
    if n=='J1712-1920': a=np.genfromtxt(B+'ps1mast_J1712.csv',delimiter=',',names=True); return a['raMean'],a['decMean'],{b:np.where(a[b+'MeanPSFMag']>0,a[b+'MeanPSFMag'],np.nan) for b in 'griz'}
    p=tsv(B+f'ps1_{n}.tsv'); return p['RAJ2000'],p['DEJ2000'],{b:p[b+'mag'] for b in 'griz'}
class Psf:
    def __init__(s,p): s.p=p; s.R=None
    def __call__(s,dx,dy):
        a,q,th,be=s.p; c,k=np.cos(th),np.sin(th); X=dx*c+dy*k; Y=-dx*k+dy*c; v=(be-1)/(np.pi*a*a*q)*(1+(X/a)**2+(Y/a/q)**2)**(-be)
        if s.R is not None: v=v+map_coordinates(s.R,[np.ravel(dy)*2+40,np.ravel(dx)*2+40],order=1,cval=0).reshape(np.shape(dx))
        return v
    def fw(s): return 2*s.p[0]*np.sqrt(s.p[1])*np.sqrt(2**(1/s.p[3])-1)
def grid(x,y,r): xi,yi=int(round(x)),int(round(y)); X,Y=np.meshgrid(np.arange(xi-r,xi+r+1),np.arange(yi-r,yi+r+1)); return X,Y,(slice(yi-r,yi+r+1),slice(xi-r,xi+r+1))
def lsq(D,x,y,r,free=False,drop=None):
    """flux at x,y with neighbours; returns flux, error, offset px"""
    X,Y,s=grid(x,y,r); im=D['im'][s]; w=1/D['sig'][s]; ox=oy=0.; nb=[j for j in np.nonzero(np.hypot(D['x']-x,D['y']-y)<r+8)[0] if j!=drop]
    for it in range(12 if free else 1):
        A=[D['psf'](X-x-ox,Y-y-oy)]; 
        if free: e=.05; A+=[(D['psf'](X-x-ox-e,Y-y-oy)-D['psf'](X-x-ox+e,Y-y-oy))/2/e,(D['psf'](X-x-ox,Y-y-oy-e)-D['psf'](X-x-ox,Y-y-oy+e))/2/e]
        k=len(A); A+=[D['psf'](X-D['x'][j],Y-D['y'][j]) for j in nb]+[np.ones(X.shape)]; M=np.array([(a*w).ravel() for a in A]).T; C=np.linalg.pinv(M.T@M); c=C@(M.T@(im*w).ravel())
        if free: ox+=np.clip(c[1]/c[0],-.4,.4); oy+=np.clip(c[2]/c[0],-.4,.4)
    return c[0],np.sqrt(C[0,0]),ox,oy,(im-sum(a*b for a,b in zip(A,c)))/D['sig'][s]
def frame(n,f,H=420):
    H=900 if n=='J1221-0633' else H; lo=12 if n=='J1221-0633' else 25
    ra0,de0=MEAS.get(n,EPH[n][:2]); h=fits.open(f); h0,hd=h[0].header,h[1].header; w=WCS(hd); t=Time(h0['DATE-OBS'],scale='utc').mjd+h0['EXPTIME']/2/86400; x0,y0=map(float,w.all_world2pix(ra0,de0,0)); ny,nx=h[1].shape
    if not(25<x0<nx-25 and 25<y0<ny-25): return None
    xa,ya=max(0,int(x0)-H),max(0,int(y0)-H); im=h[1].data[ya:int(y0)+H,xa:int(x0)+H].astype(float); ny,nx=im.shape
    G=tsv(B+f'gaia_{n}.tsv'); yr=(t-57388.5)/365.25; ra=G['RA_ICRS']+np.nan_to_num(G['pmRA'])*yr/3.6e6/np.cos(np.radians(de0)); de=G['DE_ICRS']+np.nan_to_num(G['pmDE'])*yr/3.6e6; x,y=w.all_world2pix(ra,de,0); x-=xa; y-=ya
    k=(x>-9)&(x<nx+9)&(y>-9)&(y<ny+9); x,y,g,src=x[k],y[k],G['Gmag'][k],G['Source'][k]; x0-=xa; y0-=ya
    v=im[np.isfinite(im)]; 
    for _ in range(8): m=np.median(v); s0=1.4826*np.median(abs(v-m)); v=v[abs(v-m)<2.5*s0]
    im=np.nan_to_num(im)-m; sat=.7*(hd.get('SATURATE') or 40000); gain=4.; sig=np.sqrt(s0**2+np.clip(im,0,None)/gain+(.01*np.clip(im,0,None))**2)
    # isolated stars
    iso=[]
    for j in np.argsort(g):
        if not(24<x[j]<nx-25 and 24<y[j]<ny-25): continue
        d=np.hypot(x-x[j],y-y[j]); o=(d>0)&(d<16); X,Y,s=grid(x[j],y[j],3); pk=im[s].max()
        if pk>sat or pk<lo*s0: continue
        if (10**(-.4*(g[o]-g[j]))*np.exp(-d[o]/6)).sum()>.012: continue
        iso.append(j)
    iso=np.array(iso[:60])
    def cost(p,full=False):
        P=Psf(p[:4]); out=[]
        for i,j in enumerate(iso[:20]):
            dx,dy=p[4+2*i:6+2*i]; X,Y,s=grid(x[j],y[j],8); a=P(X-x[j]-dx,Y-y[j]-dy).ravel(); M=np.c_[a,np.ones(a.size)]/sig[s].ravel()[:,None]; b=im[s].ravel()/sig[s].ravel(); c=np.linalg.lstsq(M,b,rcond=None)[0]; out.append(b-M@c)
        return np.concatenate(out)
    m_=min(20,len(iso)); r=least_squares(cost,np.r_[3.5,1.,.1,3.,np.zeros(2*m_)],bounds=(np.r_[1,.6,-4,1.6,np.full(2*m_,-4)],np.r_[14,1.6,4,9,np.full(2*m_,4)]),loss='soft_l1',x_scale=np.r_[1,.2,.5,1,np.full(2*m_,.3)]); psf=Psf(r.x[:4])
    D=dict(im=im,sig=sig,psf=psf,x=x,y=y,s0=s0,g=g,src=src,J=None)
    # tie the catalogue to the frame and add the mean residual of the isolated stars, twice
    for it in range(3):
        O=[]; xs,ys,vs=[],[],[]
        for j in iso:
            F,e,ox,oy,res=lsq(D,x[j],y[j],8,True,drop=j); O.append((x[j],y[j],ox,oy,F))
        O=np.array(O); A=np.c_[np.ones(len(O)),(O[:,0]-x0)/400,(O[:,1]-y0)/400]; k=np.hypot(O[:,2]-np.median(O[:,2]),O[:,3]-np.median(O[:,3]))<.6
        if len(O)<8: A=A[:,:1]
        for _ in range(5): cf=np.linalg.lstsq(A[k],O[k,2:4],rcond=None)[0]; q=O[:,2:4]-A@cf; rms=1.4826*np.median(abs(q[k]),0)+1e-3; k=(abs(q)<3.5*rms).all(1)
        full=np.c_[np.ones(len(x)),(x-x0)/400,(y-y0)/400][:,:A.shape[1]]@cf; x=x+full[:,0]; y=y+full[:,1]; x0+=cf[0,0]; y0+=cf[0,1]; D['x'],D['y']=x,y
        if it==2: break
        for i,j in enumerate(iso):
            if not k[i]: continue
            X,Y,s=grid(x[j],y[j],19); nb=[l for l in np.nonzero(np.hypot(x-x[j],y-y[j])<27)[0]]; M=np.array([psf(X-x[l],Y-y[l]).ravel() for l in nb]+[np.ones(X.size)]).T; c=np.linalg.lstsq(M/sig[s].ravel()[:,None],im[s].ravel()/sig[s].ravel(),rcond=None)[0]; q=im[s].ravel()-M@c; xs.append((X-x[j]).ravel()); ys.append((Y-y[j]).ravel()); vs.append(q/c[nb.index(j)])
        xs,ys,vs=map(np.concatenate,(xs,ys,vs)); ix=np.round(xs*2+40).astype(int); iy=np.round(ys*2+40).astype(int); ok=(ix>=0)&(ix<81)&(iy>=0)&(iy<81); R=np.zeros((81,81)); idx=(iy*81+ix)[ok]; o=np.argsort(idx); ii=idx[o]; vv=vs[ok][o]; ed=np.searchsorted(ii,np.arange(81*81+1))
        for c in range(81*81):
            if ed[c+1]-ed[c]>=3: R[c//81,c%81]=np.median(vv[ed[c]:ed[c+1]])
        yy,xx=np.mgrid[:81,:81]; rr=np.hypot(xx-40,yy-40)/2; R=np.where(rr<5,gaussian_filter(R,.6),gaussian_filter(R,1.6))*np.clip((19-rr)/3,0,1); psf.R=R if psf.R is None else psf.R+R
    D.update(x0=x0,y0=y0,rms=rms,iso=iso,mjd=t,exp=h0['EXPTIME'],filt=h0['FILTER'].split()[0],w=w,xa=xa,ya=ya,shift=(x0-(float(w.all_world2pix(ra0,de0,0)[0])-xa),y0-(float(w.all_world2pix(ra0,de0,0)[1])-ya)),prop=h0.get('PROPID'),expnum=h0.get('EXPNUM'))
    return D
def zero(n,D):
    ra,de,m=ps1(n); b={'VR':'r'}.get(D['filt'],D['filt']); 
    if b not in m: return np.nan,np.nan,0,np.nan
    x,y=D['w'].all_world2pix(ra,de,0); x=x-D['xa']+D['shift'][0]; y=y-D['ya']+D['shift'][1]; Z=[]
    for j in D['iso']:
        d=np.hypot(x-D['x'][j],y-D['y'][j]); k=np.argmin(d)
        if d[k]>1.5 or not np.isfinite(m[b][k]) or not 15<m[b][k]<21: continue
        F,e,*_=lsq(D,D['x'][j],D['y'][j],8,drop=j); Z.append((m[b][k]+2.5*np.log10(F),m['g'][k]-m['i'][k]))
    if not Z: return np.nan,np.nan,0,np.nan
    Z=np.array(Z); k=np.isfinite(Z[:,0])
    for _ in range(6): md=np.median(Z[k,0]); s=1.4826*np.median(abs(Z[k,0]-md))+.005; k=np.isfinite(Z[:,0])&(abs(Z[:,0]-md)<3*s)
    return md,s,int(k.sum()),float(np.nanmedian(Z[k,1]))
if __name__=='__main__':
    n=sys.argv[1]; want=sys.argv[3].split(',') if len(sys.argv)>3 else None; out=[]; ra0,de0=MEAS.get(n,EPH[n][:2])
    for f in sorted(glob.glob(B+n+'/*.fits')):
        fl=os.path.basename(f).split('_')[4]
        if want and fl not in want: continue
        try: D=frame(n,f)
        except Exception as e: print('FAIL',f,repr(e)[:200],flush=True); continue
        if D is None: print('off detector',f); continue
        z,zs,zn,zc=zero(n,D); x0,y0=D['x0'],D['y0']; T=None
        d=np.hypot(D['x']-x0,D['y']-y0); drop=int(np.argmin(d)) if d.min()<1.2 else None   # the Gaia star itself is the thing measured
        F,e,_,_,res=lsq(D,x0,y0,9,drop=drop); fr=lsq(D,x0,y0,9,True,drop=drop)
        # noise: same measurement at empty places. J1712: same offset from stars as bright as the neighbour (|dG|<0.8)
        N=[]
        if n=='J1712-1920':
            jb=int(np.nonzero(D['src']=='4128363246848267776')[0][0]); vx,vy=x0-D['x'][jb],y0-D['y'][jb]; c=[(D['x'][j]+vx,D['y'][j]+vy) for j in np.nonzero(abs(D['g']-D['g'][jb])<.8)[0] if j!=jb]; mind=1.2/.263
            Fb=lsq(D,D['x'][jb],D['y'][jb],9,drop=jb)
        else: rng=np.random.default_rng(1); c=[(x0+rng.uniform(-300,300),y0+rng.uniform(-300,300)) for _ in range(400)]; mind=9
        for a,b in c:
            if not(25<a<D['im'].shape[1]-25 and 25<b<D['im'].shape[0]-25) or np.hypot(D['x']-a,D['y']-b).min()<mind or np.hypot(a-x0,b-y0)<8: continue
            if abs(D['im'][grid(a,b,9)[2]]).max()>40000: continue
            q=lsq(D,a,b,9); N.append((q[0],q[1]))
        N=np.array(N); md=np.median(N[:,0]); sc=1.4826*np.median(abs(N[:,0]-md)); u_=10**(-.4*(z-23.9)); b_,ph=phase(n,D['mjd'])
        ra,de=D['w'].all_pix2world([x0+D['xa']-D['shift'][0],x0+D['xa']-D['shift'][0]+fr[2]],[y0+D['ya']-D['shift'][1],y0+D['ya']-D['shift'][1]+fr[3]],0); dE,dN=(ra[1]-ra[0])*np.cos(np.radians(de0))*3600,(de[1]-de[0])*3600
        r=dict(psr=n,frame=os.path.basename(f)[:17],filter=D['filt'],exptime_s=D['exp'],mjd_utc_mid=round(D['mjd'],6),phase=round(float(ph),4),flux_uJy=round(F*u_,3),err_formal=round(e*u_,3),err_blank=round(sc*u_,3),blank_median=round(md*u_,3),n_blank=len(N),zp=round(z,3),zp_scatter=round(zs,3),zp_n=zn,fwhm_arcsec=round(D['psf'].fw()*.263,2),off_E=round(dE,3),off_N=round(dN,3),ast_rms_arcsec=round(float(max(D['rms']))*.263,3),chi=round(float(np.mean(res**2)),2),neighbour_uJy=round(Fb[0]*u_,1) if n=='J1712-1920' else '',proposal=D['prop'])
        out.append(r); print(' '.join(f'{k}={v}' for k,v in r.items() if k not in('psr',)),flush=True)
    with open(f'phot_{n}.csv','w',newline='') as g: w=csv.DictWriter(g,out[0].keys()); w.writeheader(); w.writerows(out)
