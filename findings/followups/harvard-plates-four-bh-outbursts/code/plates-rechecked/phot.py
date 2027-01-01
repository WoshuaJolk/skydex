"""Own photometry and astrometry of one DASCH cutout.
1. Gaia stars -> local plate positions (affine refit on well-exposed stars).
2. Matched filter with an empirical (stacked-star) PSF; S/N from blank positions.
3. Curve of growth: filter amplitude against Gaia-derived B of isolated stars -> equivalent B.
4. Free centroid of the target and of isolated stars of like amplitude -> offset and its scatter."""
import numpy as np, warnings, sys; warnings.filterwarnings('ignore')
from astropy.wcs import WCS
from scipy.ndimage import median_filter, gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
from scipy.optimize import minimize
import near
SC=1.44
_g={}
def cat(k,yr):
    if k not in _g: _g[k]=near.load(k)
    g=_g[k]; r,d=near.POS[k]; dt=yr-2016.
    return (g.ra+np.nan_to_num(g.pmra)*dt/3.6e6/np.cos(np.radians(d))).values,(g.dec+np.nan_to_num(g.pmdec)*dt/3.6e6).values,g.B.values,g.r.values
def cen(D,x,y,rad):
    """peak within rad px then flux-weighted centroid of the smoothed map around it"""
    gx,gy=np.meshgrid(np.arange(-rad,rad+.1,.5),np.arange(-rad,rad+.1,.5)); m=np.hypot(gx,gy)<=rad
    v=map_coordinates(D,[y+gy[m],x+gx[m]],order=1); j=v.argmax(); px,py=x+gx[m][j],y+gy[m][j]
    for _ in range(4):
        g=np.arange(-2.5,2.6,.5); X,Y=np.meshgrid(g,g); v=np.clip(map_coordinates(D,[py+Y,px+X],order=1),0,None)*np.exp(-(X**2+Y**2)/4.5)
        if v.sum()<=0: break
        px+=1.5*(v*X).sum()/v.sum(); py+=1.5*(v*Y).sum()/v.sum()
    return px,py,float(map_coordinates(D,[[py],[px]],order=1)[0])
def run(k,h,yr,full=False):
    z=h.data.astype(float); bad=~np.isfinite(z)|(z==0); med=np.median(z[~bad]); z=np.where(bad,med,z)
    bg=gaussian_filter(median_filter(z[::4,::4],15),2); yy,xx=np.mgrid[:z.shape[0],:z.shape[1]]; z=z-map_coordinates(bg,[yy/4,xx/4],order=1,mode='nearest')
    ra,de,B,r=cat(k,yr); w=WCS(h.header); X0,Y0=w.all_world2pix(ra,de,0); N=z.shape[0]
    tx,ty=w.all_world2pix(*[[a] for a in near.POS[k]],0); tx,ty=tx[0],ty[0]
    o=dict(); inn=(X0>15)&(X0<N-15)&(Y0>15)&(Y0<N-15); T=cKDTree(np.c_[X0[B<19],Y0[B<19]]); iB=np.where(B<19)[0]
    def iso(i,rad,dm): return all(B[j]>B[i]+dm or j==i for j in iB[T.query_ball_point((X0[i],Y0[i]),rad)])
    s=1.5; D=gaussian_filter(z,s)
    ix=np.where(inn&(B<18)&(r>6))[0]; isol=np.array([i for i in ix if iso(i,12,2.0)])
    od=isol[np.argsort(B[isol])]; br=od[3:80]
    X,Y=X0.copy(),Y0.copy(); ax=np.zeros(3);ay=np.zeros(3); rms=np.nan
    for rad in (6,4,3):
        P=np.array([(*cen(D,X[i],Y[i],rad),) for i in br]); dx,dy=P[:,0]-X0[br],P[:,1]-Y0[br]; G=np.c_[np.ones(len(br)),(X0[br]-417)/400,(Y0[br]-417)/400]; ww=np.ones(len(br))
        for _ in range(15):
            ax=np.linalg.lstsq(G*ww[:,None],dx*ww,rcond=None)[0]; ay=np.linalg.lstsq(G*ww[:,None],dy*ww,rcond=None)[0]; e=np.hypot(dx-G@ax,dy-G@ay); ww=1/(1+(e/.7)**2)
        f=lambda x,y:(x+ax[0]+ax[1]*(x-417)/400+ax[2]*(y-417)/400,y+ay[0]+ay[1]*(x-417)/400+ay[2]*(y-417)/400); X,Y=f(X0,Y0)
    rms=np.median(e)*SC; o['reg_med_as']=rms; TX,TY=f(tx,ty)
    o['shift_as']=float(np.hypot(TX-tx,TY-ty)*SC)
    # empirical PSF from stars 15-60 in brightness order
    R=9; st=[]
    for i in od[8:60]:
        if not(R+2<X[i]<N-R-3 and R+2<Y[i]<N-R-3): continue
        px,py,_=cen(D,X[i],Y[i],3); g=np.arange(-R,R+1); a=map_coordinates(z,[py+g[:,None]+0*g,px+g+0*g[:,None]],order=1); q=a[R-3:R+4,R-3:R+4].sum()
        if q>0: st.append(a/q)
    psf=np.median(st,0); ring=np.hypot(*np.mgrid[-R:R+1,-R:R+1]); psf-=np.median(psf[ring>7]); psf[ring>7]=0; psf=gaussian_filter(psf,.5); psf/=psf.sum()
    o['fwhm_as']=float(2*np.sqrt((psf>psf.max()/2).sum()/np.pi)*SC)
    K=(psf-psf[ring<=R].mean())*(ring<=R); K/=(K*psf).sum()
    from scipy.signal import fftconvolve
    F=fftconvolve(z,K[::-1,::-1],mode='same')
    # blank positions: no B<18 star within 9 px (or target's own isolation), not the target
    rng=np.random.default_rng(7); Tb=cKDTree(np.c_[X[B<17.5],Y[B<17.5]]); Tc=cKDTree(np.c_[X[B<14],Y[B<14]]) if (B<14).any() else None
    C=rng.uniform(25,N-25,(6000,2)); ok=(Tb.query(C)[0]>8)&(np.hypot(C[:,0]-TX,C[:,1]-TY)>14)&((Tc.query(C)[0]>22) if Tc else True); C=C[ok][:1500]
    val=lambda x,y:map_coordinates(F,[np.atleast_1d(y),np.atleast_1d(x)],order=1)
    c0=val(*C.T); m=np.median(c0); sg=1.4826*np.median(abs(c0-m)); 
    # search version: max within 2 px (3 arcsec)
    gx,gy=np.meshgrid([-2,-1,0,1,2],[-2,-1,0,1,2]); sm=np.hypot(gx,gy)<=2.3; gx,gy=gx[sm],gy[sm]
    mx=lambda x,y:np.max([val(x+a,y+b) for a,b in zip(gx,gy)],0)
    cs=mx(*C.T); f0=val(TX,TY)[0]; fm=mx(np.array([TX]),np.array([TY]))[0]
    o.update(n_blank=len(C),snr=float((f0-m)/sg),snr_peak=float((fm-m)/sg),blank_ge=int((cs>=fm).sum()),blank_max=float((cs.max()-m)/sg))
    st=od[(B[od]>8)]; sf=(mx(X[st],Y[st])-m)/sg; o['stars_B']=B[st]; o['stars_s']=sf
    # depth: B where half of the isolated stars exceed 4 sigma (running)
    det=sf>4; bb=B[st]; g=np.arange(10,18,.05); ll=[np.sum(np.where(det,np.log(np.clip(1/(1+np.exp((bb-q)/.25)),1e-3,1-1e-3)),np.log(np.clip(1-1/(1+np.exp((bb-q)/.25)),1e-3,1)))) for q in g]; o['B50']=float(g[int(np.argmax(ll))])
    # equivalent B: isolated stars with amplitude within 25% of the target
    t=(fm-m)/sg; o['t']=float(t)
    if t>4:
        lo=(sf>t/1.35)&(sf<t*1.35); o['n_like']=int(lo.sum()); o['Beq']=float(np.median(bb[lo])) if lo.sum()>2 else np.nan; o['Bsd']=float(1.4826*np.median(abs(bb[lo]-np.median(bb[lo])))) if lo.sum()>2 else np.nan
        # astrometry: same centroid for target and like stars
        px,py,_=cen(gaussian_filter(z,max(1.2,o['fwhm_as']/SC/2.35)),TX,TY,4); o['dE']=float(-(px-TX)*SC); o['dN']=float((py-TY)*SC)
        S=gaussian_filter(z,max(1.2,o['fwhm_as']/SC/2.35)); off=[]
        for i in st[lo]: q=cen(S,X[i],Y[i],4); off.append((-(q[0]-X[i])*SC,(q[1]-Y[i])*SC))
        off=np.array(off); 
        if len(off)>4: o['like_sd_as']=float(1.4826*np.median(abs(off-np.median(off,0)))); o['rank_off']=float((np.hypot(*off.T)>=np.hypot(o['dE'],o['dN'])).mean())
    o['neg']=float((-((-F)[int(TY)-2:int(TY)+3,int(TX)-2:int(TX)+3].min())-m)/sg) if 0 else None
    if full: o.update(z=z,F=F,TX=TX,TY=TY,psf=psf,X=X,Y=Y,B=B)
    return o
def yrof(p,e): s=e.loc[p].expdate; s=s if isinstance(s,str) else s.iloc[0]; return float(s[:4])+(float(s[5:7])-.5)/12,s
if __name__=='__main__':
    import look,pandas as pd,os
    k=sys.argv[1]; want=sys.argv[2].split(','); have={n.split('_')[0]:n for n in look.names(k)}
    e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.set_index('p')
    for p in want:
        if p not in have: print(p,'missing'); continue
        y,s=yrof(p,e)
        try: o=run(k,look.load(k,have[p]),y)
        except Exception as x: print(p,repr(x)[:100]); continue
        print(p,s[:16],' '.join(f'{a}={o[a]:.2f}' if isinstance(o.get(a),float) else f'{a}={o.get(a)}' for a in('B50','fwhm_as','reg_med_as','shift_as','snr','snr_peak','blank_ge','blank_max','Beq','Bsd','n_like','dE','dN','like_sd_as','rank_off')))
