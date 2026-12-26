"""V344 Cen in TESS full-frame images: all Gaia neighbours fitted at once. Writes v344_cen_tess.csv.
usage: python tess_extract.py NEIGHBOURS.csv CUTOUT_s011.npz CUTOUT_s064.npz CUTOUT_s100.npz
NEIGHBOURS.csv: Gaia DR4 stars around the target (ra, dec, g, rp). CUTOUT: 11 x 11 pixels cut from the public full-frame images (pix, t, q = quality flag, x, y, cam, ccd). Neither is attached.
Every star is a round Gaussian spot at its predicted place; a common shift and width are fitted to the median image. Then the brightness of the target, of the neighbours within 4 pixels that
have over 10% of its light, of all other stars together and of the sky is fitted in every image. flux = the target's light, in units of what Gaia predicts for it, minus its median."""
import sys,numpy as np,pandas as pd; from scipy.optimize import minimize; from tess_stars2px import tess_stars2px_function_entry as px
RA,DE=170.8455996,-60.8606452; c=pd.read_csv(sys.argv[1]); c['rp']=c.rp.fillna(c.g-.5); OUT=[]
for f in sys.argv[2:]:
    z=np.load(f); sec=int(f[-7:-4]); pix=z['pix'].astype(float); q=z['q']; t=z['t']; x0,y0=float(z['x']),float(z['y']); med=np.nanmedian(pix[:,:,q==0],axis=2); H=5
    k=c[c.rp<16.5].reset_index(drop=True); r=px(np.arange(len(k)),k.ra.values,k.dec.values,trySector=sec); d=pd.DataFrame(dict(i=r[0],x=r[6],y=r[7],cam=r[4],ccd=r[5])); d=d[(d.cam==int(z['cam']))&(d.ccd==int(z['ccd']))].drop_duplicates('i').set_index('i')
    k=k.join(d,how='inner'); k['dx']=k.x-x0; k['dy']=k.y-y0; k=k[(k.dx.abs()<8)&(k.dy.abs()<8)]; k['F']=15000*10**(-.4*(k.rp-10)); k=k.reset_index(drop=True); yy,xx=np.mgrid[-H:H+1,-H:H+1]
    M=lambda p:np.array([np.exp(-((xx-a-p[0])**2+(yy-b-p[1])**2)/2/p[2]**2)/(2*np.pi*p[2]**2) for a,b in zip(k.dx,k.dy)])
    def cost(p):
        if not .45<p[2]<1.4: return 1e18
        S=np.tensordot(k.F.values,M(p),1).ravel(); A=np.c_[S,np.ones(S.size)]; co=np.linalg.lstsq(A,med.ravel(),rcond=None)[0]; return ((A@co-med.ravel())**2).sum()
    p=min((minimize(cost,(a,b,.8),method='Nelder-Mead') for a in (-1,0,1) for b in (-1,0,1)),key=lambda o:o.fun).x; m=M(p); tg=(((k.ra-RA)*np.cos(np.radians(DE)))**2+(k.dec-DE)**2).idxmin()
    S=np.tensordot(k.F.values,m,1); sc=np.linalg.lstsq(np.c_[S.ravel(),np.ones(S.size)],med.ravel(),rcond=None)[0][0]
    near=[i for i in k.index if i!=tg and np.hypot(k.dx[i]-k.dx[tg],k.dy[i]-k.dy[tg])<4 and k.F[i]>.1*k.F[tg]][:6]; own=[tg]+near; oth=[i for i in k.index if i not in own]
    B=np.c_[np.array([m[i].ravel() for i in own]).T,np.tensordot(k.F.values[oth],m[oth],1).ravel(),np.ones(xx.size)]; g=(q==0)&np.isfinite(pix.sum((0,1)))&np.isfinite(t)&(t>2457001)
    C=np.linalg.lstsq(B,pix[:,:,g].reshape(-1,g.sum()),rcond=None)[0]; tt=t[g]; y=C[0]/(k.F[tg]*sc); bg=C[-1]; ok=np.abs(bg-np.median(bg))<6*1.48*np.median(np.abs(bg-np.median(bg))); tt,y=tt[ok],y[ok]
    b=np.floor((tt-tt[0])*48+.5); u=pd.DataFrame(dict(t=tt,y=y-np.median(y),b=b)).groupby('b').agg(t=('t','mean'),y=('y','mean')); u['sector']=sec; OUT.append(u); print('sector',sec,'images',len(tt),'half-hour bins',len(u),'fitted / predicted light of the target %.2f'%np.median(y))
o=pd.concat(OUT); pd.DataFrame(dict(sector=o.sector,bjd=o.t.round(5),flux=o.y.round(5))).to_csv('v344_cen_tess.csv',index=False)
