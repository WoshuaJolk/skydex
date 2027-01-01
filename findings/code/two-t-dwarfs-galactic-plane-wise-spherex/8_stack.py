import pandas as pd,numpy as np,warnings,sys
warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates,gaussian_filter
T={'J1351':(207.827,-55.051,.146,-.136),'J2320':(350.052,65.963,.180,.028)}
D=pd.read_csv('work/frames.csv'); N=180; S=1.0 # arcsec/pix
out={};ALL={}
for n,(a,d,pa,pd_) in T.items():
    w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[a,d]; w.wcs.crpix=[N/2+.5]*2; w.wcs.cdelt=[-S/3600,S/3600]
    yy,xx=np.mgrid[:N,:N]; ra,de=w.all_pix2world(xx,yy,0)
    for y in(2010,2024):
        g=D[(D.n==n)&(D.y==y)]
        for b in('w2',):
            st=[]
            for r in g.itertuples():
                f='work/f/'+r.u.split('/')[-1].replace('-w2-',f'-{b}-')
                h=fits.open(f)[0]; W=WCS(h.header); x,z=W.all_world2pix(ra,de,0)
                im=h.data.astype(float)
                if x.min()<2 or z.min()<2 or x.max()>im.shape[1]-3 or z.max()>im.shape[0]-3: continue
                bad=~np.isfinite(im); im[bad]=np.nanmedian(im)
                v=map_coordinates(im,[z,x],order=3); m=map_coordinates(bad.astype(float),[z,x],order=1)>.05
                v=v*10**(-.4*(h.header['MAGZP']-22.5)); v-=np.median(v); v[m]=np.nan; st.append(v)
            st=np.array(st); s=np.nanmedian(st,0); out[f'{n}_{y}_{b}']=s; ALL[f'{n}_{y}_{b}']=st.astype('f4'); print(n,y,b,len(st),'mjd',round(g.mjd.mean(),0), 'noise',round(np.nanstd(st,0).mean()/len(st)**.5,1),'peak',np.nanpercentile(s,[5,50,99]).round(1))
np.savez('work/all.npz',**ALL)
