#!/usr/bin/env python3
"""The pair in public Webb images: MIRI at 10 micron, 4 March 2024, programme 3964 (4 exposures of 56 s).
Place of the background star against Gaia DR4 (precision measured on field stars left out one at a time), its infrared light against field stars of the same
colour, and a search for a source next to it.
python3 webb.py    needs numpy, scipy, pandas, astropy, requests. Downloads 120 MB into ./webb and the star list that fors2.py uses; 1 minute."""
import glob,os,sys,warnings; warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,requests
from astropy.coordinates import get_body_barycentric; from astropy.io import fits; from astropy.time import Time; from astropy.wcs import WCS
from scipy.optimize import least_squares
os.makedirs('webb',exist_ok=True); os.makedirs('eso',exist_ok=True)
for n in range(1,5):
    p=f'webb/jw03964177001_02101_0000{n}_cal.fits'
    if not os.path.exists(p):
        r=requests.get(f'https://stpubdata.s3.us-east-1.amazonaws.com/jwst/public/jw03964/jw03964177001/jw03964177001_02101_0000{n}_mirimage_cal.fits',timeout=600); r.raise_for_status(); open(p,'wb').write(r.content)
if not os.path.exists('eso/gaia.csv'): import fors2; fors2.gaia_table()
RA0,DEC0,Y=132.58453,-58.79971,2024.1735; ST,DW=5302618648591015808,5302618648583292800
d=pd.read_csv('eso/gaia.csv'); t=Y-2017.5; e=get_body_barycentric('earth',Time(Y,format='jyear')).xyz.to('au').value; a,dd=np.radians(RA0),np.radians(DEC0)
pe=e[0]*np.sin(a)-e[1]*np.cos(a); pn=e[0]*np.cos(a)*np.sin(dd)+e[1]*np.sin(a)*np.sin(dd)-e[2]*np.cos(dd); pl=d.parallax.fillna(0)
d['E']=(d.ra-RA0)*np.cos(dd)*3.6e6; ra,de=np.radians(d.ra),np.radians(d.dec); s=np.sin(dd)*np.sin(de)+np.cos(dd)*np.cos(de)*np.cos(ra-a); R=206264806.247
d['E']=np.cos(de)*np.sin(ra-a)/s*R+d.pmra.fillna(0)*t+pl*pe; d['N']=(np.cos(dd)*np.sin(de)-np.sin(dd)*np.cos(de)*np.cos(ra-a))/s*R+d.pmdec.fillna(0)*t+pl*pn
T=fits.Header(dict(CTYPE1='RA---TAN',CTYPE2='DEC--TAN',CRVAL1=RA0,CRVAL2=DEC0,CRPIX1=0,CRPIX2=0,CDELT1=1e-3/3600,CDELT2=1e-3/3600,NAXIS=2)); T=WCS(T)
sr,sd=T.wcs_pix2world(d.E,d.N,0)
def psf(im,er,x,y,r=4):
    X,Y=int(round(x)),int(round(y)); yy,xx=np.mgrid[Y-r:Y+r+1,X-r:X+r+1]; c,s=im[Y-r:Y+r+1,X-r:X+r+1],er[Y-r:Y+r+1,X-r:X+r+1]; k=np.isfinite(c)&np.isfinite(s)&(s>0)&(np.hypot(xx-x,yy-y)<r+.5)
    if k.sum()<45 or not np.isfinite(im[Y-1:Y+2,X-1:X+2]).all(): return None
    b=np.median(c[k]); f=lambda p:((p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]-c)/s)[k]
    q=least_squares(f,[c[k].max()-b,x,y,1.3,b],loss='soft_l1'); J=q.jac; C=np.linalg.pinv(J.T@J); return (*q.x,np.sqrt(C[1,1]),np.sqrt(C[2,2]),np.sqrt(C[0,0]))
def frame(f):
    h=fits.open(f); H=h['SCI'].header; w=WCS(H); im=h['SCI'].data.astype(float); er=h['ERR'].data.astype(float); im[(h['DQ'].data&1)>0]=np.nan; x,y=w.all_world2pix(sr,sd,0,quiet=True); out=[]
    k=(x>365)&(x<1015)&(y>8)&(y<1015)&(d.phot_g_mean_mag<20.5)&d.pmra.notna(); idx=np.where(k)[0]
    # shift of the pointing from bright stars
    sh=np.zeros(2)
    for it in range(2):
        out=[]
        for i in idx:
            X,Y=x[i]+sh[0],y[i]+sh[1]
            if not(370<X<1010 and 12<Y<1010): continue
            q=psf(im,er,X,Y)
            if q is None or q[0]<=0 or np.hypot(q[1]-X,q[2]-Y)>(3 if it==0 else 1.) or not .9<q[3]<2.2 or q[0]/q[7]<8: continue
            r0,d0=w.all_pix2world(q[1],q[2],0); e_,n_=T.all_world2pix(r0,d0,0); out.append((i,q[1],q[2],e_-d.E[i],n_-d.N[i],np.hypot(q[5],q[6])/2**.5*110,q[0]*2*np.pi*q[3]**2*H['PIXAR_SR']*1e9,q[3],q[0]/q[7],q[1]-x[i],q[2]-y[i]))
        o=np.array(out); sh=np.median(o[o[:,8]>30][:,9:11],0)
    return o
def collect():
    rows=[]
    for n,f in enumerate(sorted(glob.glob('webb/*_cal.fits'))):
        o=frame(f)
        for q in o: rows.append((int(q[0]),n,q[1],q[2],q[3],q[4],q[5],q[6]*1e3,q[7],q[8]))
        i=np.where(d.source_id==ST)[0][0]
        if i not in o[:,0]:                 # bad pixel in the core: fit without it
            h=fits.open(f); w=WCS(h['SCI'].header); im=h['SCI'].data.astype(float); er=h['ERR'].data.astype(float); im[(h['DQ'].data&1)>0]=np.nan; X,Y=np.array(w.all_world2pix(sr[i],sd[i],0))+np.median(o[o[:,8]>30][:,9:11],0); g=globals()['psf']
            r=4; x0,y0=int(round(X)),int(round(Y)); yy,xx=np.mgrid[y0-r:y0+r+1,x0-r:x0+r+1]; c,s=im[y0-r:y0+r+1,x0-r:x0+r+1],er[y0-r:y0+r+1,x0-r:x0+r+1]; k=np.isfinite(c)&(np.hypot(xx-X,yy-Y)<4.5); b=np.median(c[k])
            q=least_squares(lambda p:((p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/1.236**2)+p[3]-c)/s)[k],[c[k].max()-b,X,Y,b],loss='soft_l1').x; e_,n_=T.all_world2pix(*w.all_pix2world(q[1],q[2],0),0); rows.append((i,n,q[1],q[2],e_-d.E[i],n_-d.N[i],2.,q[0]*2*np.pi*1.236**2*h['SCI'].header['PIXAR_SR']*1e12,1.236,60))
    return np.array(rows)
if __name__=='__main__':
    A=collect(); gi=A[:,0].astype(int); ids=d.source_id.values; tg=np.isin(ids[gi],[ST,DW]); G=d.phot_g_mean_mag.values
    pmerr=6.67*np.interp(G,[13,15,16,17,18,19,20],[.012,.014,.018,.028,.05,.1,.25])+np.interp(G,[13,17,20],[.03,.08,.6]); Xc=np.array([A[A[:,1]==n][np.isin(gi[A[:,1]==n],np.where(ids==ST)[0])][0,2:4] for n in range(4)])
    good=(d.ruwe.fillna(9).values<1.4)
    def solve(n_,sys_,rad,gmax=19.):
        """per frame: polynomial map of order n_ on reference stars; leave-one-out residuals of every star"""
        R={}
        for n in range(4):
            k=(A[:,1]==n)&(G[gi]<gmax)&(np.hypot(A[:,2]-Xc[n,0],A[:,3]-Xc[n,1])<rad); a=A[k]; i=gi[k]; u=(good[i]&~tg[k]&(a[:,9]>12)); x=(a[:,2:4]-Xc[n])/300; D=np.array([x[:,0]**p*x[:,1]**q for p in range(n_+1) for q in range(n_+1-p)]).T; w=1/(sys_**2+a[:,6]**2+pmerr[i]**2)
            for it in range(4):
                N=(D*(w*u)[:,None]).T@D; C=np.linalg.pinv(N); r=a[:,4:6]-D@(C@((D*(w*u)[:,None]).T@a[:,4:6])); h=np.einsum('ij,jk,ik->i',D,C,D)*w*u; v=r/np.clip(1-h,.1,1)[:,None]; m=1.48*np.median(np.abs(v[u])); u2=(good[i]&~tg[k]&(a[:,9]>12))&(np.abs(v).max(1)<5*max(m,2)); 
                if (u2==u).all(): break
                u=u2
            for j in range(len(i)): R.setdefault(i[j],[]).append((n,*v[j],a[j,6],u[j],np.hypot(*x[j])*300,u.sum()))
        return R
    R=solve(1,2.,800); S=np.array([np.mean([q[1:3] for q in v],0) for i,v in R.items() if len(v)==4 and ids[i] not in (ST,DW) and np.mean([q[4] for q in v])>.7 and np.mean([q[3] for q in v])<4]); print(f'{len(S)} field stars left out one at a time: scatter {S[:,0].std():.1f} mas east, {S[:,1].std():.1f} mas north')
    for s,n in ((ST,'background star'),(DW,'white dwarf')): v=np.array(R[np.where(ids==s)[0][0]],float)[:,1:3]; print(f'{n}: measured minus Gaia path {v[:,0].mean():+.1f} east, {v[:,1].mean():+.1f} north; exposure to exposure {v[:,0].std(ddof=1):.1f}, {v[:,1].std(ddof=1):.1f} mas')
    # infrared light against colour
    M={}
    for i in np.unique(gi): k=gi==i; M[i]=(np.median(A[k,7]),A[k,7].std()/np.sqrt(k.sum()),k.sum())
    c=d.bp_rp.values; L=[(i,c[i],G[i]+2.5*np.log10(m[0]),2.5/2.303*m[1]/m[0]) for i,m in M.items() if m[2]>=3 and np.isfinite(c[i]) and 13.3<G[i]<19]; L=np.array(sorted(L,key=lambda q:q[1])); f=~np.isin(ids[L[:,0].astype(int)],[ST,DW])&(L[:,1]>.6)&(L[:,1]<2.3); p=np.polyfit(L[f,1],L[f,2],2)
    for _ in range(4): r=L[:,2]-np.polyval(p,L[:,1]); s=1.48*np.median(abs(r[f])); f&=abs(r)<3*s; p=np.polyfit(L[f,1],L[f,2],2)
    r=L[:,2]-np.polyval(p,L[:,1]); print(f'10 micron light against colour: {f.sum()} field stars, scatter {r[f].std():.2f} mag')
    k=ids[L[:,0].astype(int)]==ST; print(f"background star: {-r[k][0]:+.2f} +- {np.hypot(L[k,3][0],r[f].std()):.2f} mag of extra light at 10 micron; {M[np.where(ids==ST)[0][0]][0]:.1f} microjansky")
    # stack of the four exposures on the sky (north up, east left, 0.05 arcsec per pixel, centred on the star) and the brightest thing 0.6 to 2 arcsec from it
    from scipy.ndimage import map_coordinates,gaussian_filter
    N=261; u=(np.arange(N)-N//2)*50.; i0=np.where(ids==ST)[0][0]; Z=[]
    for n,f in enumerate(sorted(glob.glob('webb/*_cal.fits'))):
        h=fits.open(f); im=h['SCI'].data.astype(float); im[(h['DQ'].data&1)>0]=np.nan; b=np.nanmedian(im); y,x=np.where(np.isnan(im)); im[y,x]=[np.nanmedian(im[max(q-1,0):q+2,max(p-1,0):p+2]) if np.isfinite(im[max(q-1,0):q+2,max(p-1,0):p+2]).any() else b for q,p in zip(y,x)]
        w=WCS(h['SCI'].header); a0=A[(A[:,1]==n)&(gi==i0)][0]; E,Nn=np.meshgrid(-u,-u); ra,de=T.wcs_pix2world((d.E[i0]+a0[4]+E).ravel(),(d.N[i0]+a0[5]+Nn).ravel(),0); X,Y=w.all_world2pix(ra,de,0); Z.append(map_coordinates(im,[Y,X],order=1).reshape(N,N)-b)
    z=np.median(Z,0); g=gaussian_filter(z,2.8); E,Nn=np.meshgrid(u,u); q=np.hypot(E,Nn)/1e3; prof=np.array([np.median(g[abs(q-v)<.05]) for v in np.arange(0,6,.05)]); g2=g-np.interp(q,np.arange(0,6,.05),prof); far=(q>2.5)&(q<3.4); k=(q>.6)&(q<2); print(f'0.6 to 2 arcsec from the star: brightest spot {g2[k].max()/g.max():.3f} of its light; 5 sigma would be {5*g2[far].std()/g.max():.3f}')
    np.save('webb/stack.npy',z)
