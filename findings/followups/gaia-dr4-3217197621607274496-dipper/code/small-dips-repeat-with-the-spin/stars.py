"""TESS sector 98 from the images: the star and its neighbours with the same steps (difference from the median image, one star image + sloping sky), then the same repeat test"""
import zipfile,io,os,contextlib,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
with contextlib.redirect_stdout(io.StringIO()):
    from robust import grid,hpf,cc,st,near,PP
if not os.path.exists('hour.npz'):
    z=zipfile.ZipFile('tc/98.zip');n=[x for x in z.namelist() if x.endswith('fits')][0];h=fits.open(io.BytesIO(z.read(n)));D=h[1].data;q=D['QUALITY']==0;t=D['TIME'][q].astype(float)+56999.5;x=D['FLUX'][q].astype('f4');k=np.isfinite(t)&np.isfinite(x.sum((1,2)));t,x=t[k],x[k];b=np.floor(t*24);u,i=np.unique(b,return_index=True);I=np.add.reduceat(x.astype(float),i)/np.diff(np.r_[i,len(t)])[:,None,None];T=np.add.reduceat(t,i)/np.diff(np.r_[i,len(t)]);np.savez('hour.npz',I=I,T=T,w=h[2].header.tostring())
Z=np.load('hour.npz');I,T=Z['I'],Z['T'];w=WCS(fits.Header.fromstring(str(Z['w'])));g=pd.read_csv('g6_f.csv');TID=3217197621607274496;px,py=w.all_world2pix(g.ra.values,g.dec.values,0);n=I.shape[1];yy,xx=np.mgrid[:n,:n];sky=np.median(I,(1,2));ok=sky<np.median(sky)*2.5;I,T,sky=I[ok],T[ok],sky[ok];ref=np.median(I,0);gy,gx=np.gradient(ref);print('hours',len(T),T.min(),T.max(),'median sky',np.median(sky).round(0))
R=[];C={}
for i in g.index:
    if g.phot_rp_mean_mag[i]>15.7 or g.phot_rp_mean_mag[i]<10:continue
    a,b=px[i],py[i]
    if not(3.5<a<n-4.5 and 3.5<b<n-4.5):continue
    X,Y=int(round(a)),int(round(b));S=(slice(Y-3,Y+4),slice(X-3,X+4));p=np.exp(-((xx-a)**2+(yy-b)**2)/2/.85**2)/(2*np.pi*.85**2);A=np.c_[p[S].ravel(),np.ones(49),xx[S].ravel()-X,yy[S].ravel()-Y,gx[S].ravel(),gy[S].ravel()];f=np.linalg.lstsq(A,(I-ref)[:,S[0],S[1]].reshape(len(I),49).T,rcond=None)[0][0]
    F=15000*10**(-.4*(g.phot_rp_mean_mag[i]-10));_,v=grid(T,f/F);q=hpf(v,2,-.1,.05);SS=np.array([st(q,p) for p in PP]);R.append((g.source_id[i],round(g.phot_rp_mean_mag[i],1),round(np.hypot((g.ra[i]-82.795155),(g.dec[i]+1.903428))*3600),round(np.nanstd(q)*100,2),round(cc(q,57),2),round(cc(q,114),2),round(near(q),2),round(PP[np.nanargmax(SS)],2)));C[g.source_id[i]]=q
R=pd.DataFrame(R,columns='source_id rp arcsec scatter_percent one_turn two_turns sum best_period'.split()).sort_values('sum',ascending=False);print(R.to_string(index=False));R.to_csv('neighbours.csv',index=False)
c=np.array([v for k,v in C.items() if k!=TID]);m=np.nanmedian(c,0);q=C[TID];k=np.isfinite(q)&np.isfinite(m);b=np.polyfit(m[k],q[k],1);q2=q-np.polyval(b,m);print('star after removing what the neighbours share: %.2f + %.2f, best period %.2f'%(cc(q2,57),cc(q2,114),PP[np.nanargmax([st(q2,p) for p in PP])]))
