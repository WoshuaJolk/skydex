"""second_object.py FOLDER: is there a second object in the light of Fresh_283? FOLDER holds the four Legacy DR10 pictures 283-g.fits, 283-r.fits, 283-i.fits and 283-z.fits (addresses in the README). Pictures (0.262 arcsec a pixel), star shape = middle of Gaia's lone stars in the same picture, fits with one and with two objects per band; each lone star goes through the same two fits, with the shape made from the others. Needs numpy, scipy, astropy. second-object-283.csv holds the answer"""
import sys,os
import numpy as np,csv; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import shift,map_coordinates; from scipy.optimize import least_squares
ra,de=197.591683,-17.40143; G=[r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gaia-stars-283.csv'))) if r['ruwe'] and float(r['ruwe'])<1.15 and 16<float(r['phot_g_mean_mag'])<19.9 and abs(float(r['ra'])-ra)>.0005]; s=.262; m=np.hypot(*np.mgrid[-11:12,-11:12]); ap=m<9; YY,XX=np.mgrid[-11:12,-11:12]
def at(M,x,y): return map_coordinates(M,[YY+15-y,XX+15-x],order=3)
for b in 'griz':
    h=fits.open(f'{sys.argv[1]}/283-{b}.fits')[0]; im=np.squeeze(h.data).astype(float); w=WCS(h.header).celestial; med=np.median(im); sd=1.4826*np.median(abs(im-med)); im-=med; X,Y=map(float,w.wcs_world2pix(ra,de,0)); T=[]
    for r in G:
        x,y=map(float,w.wcs_world2pix(float(r['ra']),float(r['dec']),0)); i,j=int(round(x)),int(round(y))
        if not(17<i<482 and 17<j<482): continue
        c=im[j-15:j+16,i-15:i+16]; q=np.clip(c,0,None)*(np.hypot(*np.mgrid[-15:16,-15:16])<4); g=np.mgrid[-15:16,-15:16]; cy,cx=(g[0]*q).sum()/q.sum(),(g[1]*q).sum()/q.sum(); R=np.hypot(g[0]-cy,g[1]-cx)
        if c.max()>40*sd and (c*(R>8)).max()<.03*c.max()+6*sd: T.append((shift(c,(-cy,-cx),order=3)/c[R<5].sum(),im[j-11:j+12,i-11:i+12],cx,cy))
    M0=np.median([t[0] for t in T],0)
    def fit(c,M,x0,two):
        er=np.sqrt(sd**2+(.01*np.clip(c,0,None))**2); a=np.clip(c,0,None)[m<5].sum()
        def amp(p):
            A=[at(M,p[0],p[1])[ap]/er[ap],1/er[ap]]+([at(M,p[2],p[3])[ap]/er[ap]] if two else []); A=np.array(A).T; k=np.linalg.lstsq(A,c[ap]/er[ap],rcond=None)[0]; return A@k-c[ap]/er[ap],k
        Q=[least_squares(lambda p:amp(p)[0],[*x0]+([x0[0]+4.5*np.cos(t),x0[1]+4.5*np.sin(t)] if two else [])) for t in ((.8,2.4,3.9,5.5) if two else (0,))]; q=min(Q,key=lambda q:q.cost); k=amp(q.x)[1]; return 2*q.cost/ap.sum(),q.x,k
    xi,yi=int(round(X)),int(round(Y)); c=im[yi-11:yi+12,xi-11:xi+12]; z1,_,_=fit(c,M0,(X-xi,Y-yi),0); z2,p,k=fit(c,M0,(X-xi,Y-yi),1)
    if k[2]>k[0]: p=np.r_[p[2:],p[:2]]; k=k[[2,1,0]]
    e=lambda x,y:(-(x+xi-X)*s,(y+yi-Y)*s); C=[]
    for n,t in enumerate(T):
        M=np.median([u[0] for j,u in enumerate(T) if j!=n],0); a,_,_=fit(t[1],M,t[2:],0); d,pp,kk=fit(t[1],M,t[2:],1); C.append((a,d,min(kk[0],kk[2])/max(kk[0],kk[2])))
    C=np.array(C); mag=lambda f:22.5-2.5*np.log10(f) if f>0 else np.nan
    print('%s, %d lone stars | misfit: one object %.1f, two %.1f | star E %.2f N %.2f mag %.2f, second object E %.2f N %.2f mag %.2f (%.3f of the star), %.2f arcsec from the star | lone stars: misfit one %.1f (largest %.1f), two %.1f, largest false second %.3f'%(b,len(T),z1,z2,*e(*p[:2]),mag(k[0]),*e(*p[2:]),mag(k[2]),k[2]/k[0],np.hypot(p[0]-p[2],p[1]-p[3])*s,np.median(C[:,0]),C[:,0].max(),np.median(C[:,1]),abs(C[:,2]).max()),flush=True)
