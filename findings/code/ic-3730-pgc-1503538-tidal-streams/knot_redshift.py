"""Independent redshift of the PGC 1503538 knot from its LAMOST spectrum (obsid 505804007)."""
import sys,gzip,io,urllib.request,numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter,gaussian_filter1d
from scipy.optimize import curve_fit
URL='https://www.lamost.org/dr9/v2.0/spectrum/fits/505804007'
raw=open(sys.argv[1],'rb').read() if len(sys.argv)>1 else urllib.request.urlopen(URL,timeout=60).read()
if raw[:2]==b'\x1f\x8b': raw=gzip.decompress(raw)
h=fits.open(io.BytesIO(raw)); H=h[0].header
print({k:H.get(k) for k in('OBSID','DESIG','DATE-OBS','RA','DEC','CLASS','SUBCLASS','Z','Z_ERR','HELIO','HELIO_RV','VACUUM','SNRG','SNRR','SNRI','OFFSET')})
if h[0].data is not None and h[0].data.ndim==2:
    d=h[0].data; f,iv,w=d[0].astype(float),d[1].astype(float),d[2].astype(float); mask=d[4] if len(d)>4 else d[3]*0
else:
    t=h[1].data; f,iv,w=(np.ravel(t[c]).astype(float) for c in('FLUX','IVAR','WAVELENGTH')); mask=np.ravel(t['ORMASK'])
ok=(iv>0)&(f>0); c=median_filter(np.where(ok,f,np.nanmedian(f)),301); n=f/c-1; e=np.where(ok,1/np.sqrt(np.where(iv>0,iv,1))/c,9)
# vacuum rest wavelengths; sign +1 emission, -1 absorption
L=dict(OII=(3728.8,1),CaK=(3934.78,-1),CaH=(3969.59,-1),Hdel=(4102.9,-1),Gband=(4305.6,-1),Hbeta=(4862.68,-1),OIIIa=(4960.30,1),OIIIb=(5008.24,1),Mgb=(5176.6,-1),Fe5270=(5270.9,-1),Fe5335=(5335.2,-1),NaD=(5895.6,-1),NIIa=(6549.86,1),Ha=(6564.61,-1),NIIb=(6585.27,1),SIIa=(6718.29,1),SIIb=(6732.67,1))
def score(z,names):
    s=0
    for k in names:
        l,g=L[k]; m=(abs(w-l*(1+z))<6)&ok
        if m.sum()>3: s+=g*np.sum(n[m]/e[m]**2)/np.sqrt(np.sum(1/e[m]**2))
    return s/np.sqrt(len(names))
zz=np.arange(0,0.35,0.0001)
for lab,ns in(('emission',[k for k in L if L[k][1]>0]),('absorption',[k for k in L if L[k][1]<0]),('all',list(L))):
    s=np.array([score(z,ns) for z in zz]); i=s.argmax(); far=abs(zz-zz[i])>0.004
    print('blind %-10s best z %.4f score %.1f; next best %.4f score %.1f'%(lab,zz[i],s[i],zz[far][s[far].argmax()],s[far].max()))
zs=[]
# No emission lines are detected (blind emission score is noise), so the start value comes from absorption lines only.
z0=zz[np.array([score(z,[k for k in L if L[k][1]<0]) for z in zz]).argmax()]
G=lambda x,a,m,sg,b:a*np.exp(-(x-m)**2/2/sg**2)+b
for k,(l,g) in L.items():
    x0=l*(1+z0); m=(abs(w-x0)<(9 if k in('Ha','NIIa','NIIb','SIIa','SIIb') else 22))&ok
    if m.sum()<8: continue
    try:
        p,cv=curve_fit(G,w[m],n[m],p0=(g*.1,x0,3,0),sigma=e[m],absolute_sigma=True,bounds=([-2,x0-8,1,-1],[20,x0+8,15,1])); se=np.sqrt(np.diag(cv))
        a=p[0]/se[0]; z=p[1]/l-1; good=abs(a)>4 and np.sign(a)==g and se[1]<2
        print('%-6s %7.1f A  amp %+.3f (%.1f sig)  z %.5f +- %.5f  bad pixels %d %s'%(k,p[1],p[0],a,z,se[1]/l,int((mask[m]>0).sum()),'USED' if good else ''))
        if good: zs.append((z,se[1]/l))
    except Exception as x: print(k,'fit failed',x)
z,s=np.array(zs).T; wt=1/s**2; zm=(z*wt).sum()/wt.sum(); ch=((z-zm)**2*wt).sum()/max(len(z)-1,1); es=np.sqrt(max(ch,1)/wt.sum())
print('mean z %.5f +- %.5f from %d lines (reduced chi2 %.1f), median %.5f'%(zm,es,len(z),ch,np.median(z)))
