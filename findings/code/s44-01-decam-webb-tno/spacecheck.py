"""Differential registration in two independent NIRCam channels."""
from pathlib import Path
from astropy.wcs import WCS
from astropy.io import fits
import numpy as np,pandas as pd,sys,time
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from scipy.interpolate import RectBivariateSpline
from scipy.signal import fftconvolve
from scipy.optimize import least_squares
import warnings
warnings.filterwarnings('ignore')
S=Path(__file__).resolve().parent;assert (S/'first-webb-plan.txt').exists()
folder=S/'webbcache'
from astropy.time import Time
from PIL import Image,ImageDraw,ImageFont
def mad(x):
    return 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def tab(b):
    d=pd.read_csv(S/'webb.csv')
    return d[(d.margin>0)&d.tag.str.endswith('a4' if b=='sw' else 'along')].reset_index(drop=True)
def get(r):
    with fits.open(folder/(r.tag+'_cal.fits')) as h:
        w=WCS(h[1].header)
        assert abs(h[0].header['EXPMID']-r.obs)<.05/86400
        factor=float(h[1].header['PIXAR_SR'])*1e15
        a=h[1].data.astype('f4')*factor
    return w,a
def stars(im,w,c,f):
    m=np.nanmedian(im);s=mad(im);good=np.isfinite(im)
    v=ndi.gaussian_filter(np.where(good,im-m,0.),.95)
    L=v-ndi.gaussian_filter(v,5.)
    y,x=np.nonzero((L==ndi.maximum_filter(L,size=7))&(L>4*s)&(L<1000*s)&(ndi.minimum_filter(good.astype('u1'),size=7)>0))
    ok=(x>10)&(y>10)&(x<2037)&(y<2037);x=x[ok];y=y[ok]
    u=np.argsort(-L[y,x])[:9000];x=x[u];y=y[u]
    gy,gx=np.mgrid[-3:4,-3:4].reshape(2,-1)
    stamp=L[y[:,None]+gy,x[:,None]+gx]
    v=np.maximum(stamp-np.median(stamp[:,gx*gx+gy*gy>=8],axis=1)[:,None],0.)
    xy=np.column_stack([x+(v@gx)/v.sum(1),y+(v@gy)/v.sum(1)])
    pos=(w.all_pix2world(xy,0)-c)/f
    return pos,L[y,x],m,s
def poly(p):
    x,y=p.T/20.
    return np.c_[np.ones(len(p)),x,y,x*y,x*x,y*y]
def align(ref,curr,lim=.15):
    a,A=ref[:2];b,B=curr[:2]
    t=cKDTree(b)
    r,i=t.query(a)
    ok=(r<lim)&(abs(np.log(B[i]/A))<.8)
    w=b[i]-a
    center=np.nanmedian(w[ok],axis=0)
    keep=ok&(np.linalg.norm(w-center,axis=1)<lim*.5)
    assert keep.sum()>10,(keep.sum(),len(a),len(b))
    P=poly(a)
    for bound in [.055,.032,.019,.015]:
        coef=np.linalg.lstsq(P[keep],w[keep],rcond=None)[0]
        dist=np.linalg.norm(P@coef-w,axis=1)
        keep=ok&(dist<max(bound,3*np.median(dist[keep])))
    assert keep.sum()>10,keep.sum()
    return coef,np.median(A[keep]/B[i[keep]]),keep.sum(),np.median(dist[keep])
def warp(im,w,c,f,coef,u):
    grid=np.linspace(u[0],u[-1],67)
    x,y=np.meshgrid(grid,grid);xy=np.column_stack([x.ravel(),y.ravel()])
    t=w.all_world2pix((xy+poly(xy)@coef)*f+c,0)
    loc=np.stack([RectBivariateSpline(grid,grid,j.reshape(x.shape))(u,u) for j in t.T[::-1]])
    good=np.isfinite(im);z=ndi.map_coordinates(np.where(good,im,0.),loc,order=3)
    mask=ndi.map_coordinates(ndi.minimum_filter(good.astype('u1'),size=5),loc,order=0)
    z[mask==0]=np.nan
    return z
def maps(b='sw'):
    tb=tab(b);c=tb[['ra','de']].mean().values;f=1/(3600*np.array([np.cos(np.deg2rad(c[1])),1]))
    scale=.03 if b=='sw' else .06
    u=np.arange(-int(36./scale),int(36./scale)+1)*scale
    rows=[];frames=[]
    for i,r in enumerate(tb.itertuples()):
        w,im=get(r);curr=stars(im,w,c,f)
        if i==0:ref=curr
        co,gain,count,err=align(ref,curr)
        print(r.tag,len(curr[1]),'med,rms',np.round(curr[2:],1),'tie',count,np.round(err,5),'shift',co[0].round(4),'gain',round(gain,3),flush=True)
        prop=warp((im-curr[2])*gain,w,c,f,co,u)
        rows.append([r.tag,curr[2],curr[3],count,err,gain,*co.ravel()]);frames.append(prop)
    data=np.stack(frames);J=(tb[['ra','de']].values-c)/f
    pd.DataFrame(rows,columns=['tag','med','sd','count','err','gain']+['c'+str(k) for k in range(12)]).to_csv(S/(b+'-tie.csv'),index=False)
    return data,J,scale,c
def filters(data,J,scale,flip):
    z=data.astype('f4');dy=J/scale*flip
    y,x=np.mgrid[-13:14,-13:14]
    sig=1.08
    p=np.stack([np.mean([np.exp(-((x-i-.51*f)**2+(y-j-1.15*f)**2)/(2*sig**2)) for f in np.arange(-.5,.51,.25)],axis=0) for i,j in dy])
    p/=p.sum((1,2))[:,None,None];p*=scale**2/.0311**2
    med=np.nanmedian(z,axis=0)
    wt=np.isfinite(z).astype('f4')/np.maximum(1.,(med/1800.)**2)[None]
    wt=np.nan_to_num(wt);wt[:,np.sum(wt>0,0)<2]=0
    tot=wt.sum(0);tot[tot==0]=1.
    z=np.nan_to_num(z)
    for _ in range(2):
        r=z-(wt*z).sum(0)/tot
        for i in range(len(r)):z[i]-=np.median(r[i][wt[i]>.95])
    r=z-(wt*z).sum(0)/tot
    def cc(a,p):return fftconvolve(a,p[::-1,::-1].astype('f4'),mode='same')
    hits=np.stack([cc(w*v,k) for w,v,k in zip(wt,r,p)])
    k=np.zeros_like(tot)
    for i in range(len(p)):
        k+=cc(wt[i],p[i]**2)
        for j in range(i+1):k-=(2 if i!=j else 1)*cc(wt[i]*wt[j]/tot,p[i]*p[j])
    k0=np.sum((p-p.mean(0))**2)
    valid=k>.60*k0
    score=np.where(valid,hits.sum(0)/np.sqrt(np.maximum(.0001,k)),np.nan)
    noise=mad(score[valid]);score/=noise
    flux=hits.sum(0)/np.maximum(.0001,k)
    return score,hits/np.sqrt(np.maximum(.0001,k))[None]/noise,k/k0,flux,noise
def compare(data,J,scale,flip):
    score,H,K,F,N=filters(data,J,scale,flip)
    a=score.shape[0]//2
    rows=[]
    for ix in range(-3,4):
        for iy in range(-12,13):
            x,y=a+ix*287,a+iy*91
            sl=np.s_[y-42:y+43,x-140:x+141]
            v=score[sl];cover=np.isfinite(v).mean()
            if cover<.01:continue
            i,j=np.unravel_index(np.nanargmax(v),v.shape)
            i+=y-42;j+=x-140
            rows.append([ix,iy,cover,(j-a)*scale,(i-a)*scale,score[i,j],np.nanmin(v),F[i,j],K[i,j],*H[:,i,j]])
    d=pd.DataFrame(rows,columns='ix iy coverage east north peak low flux info j1 j2 j3 j6'.split())
    d.to_csv(S/('psfgrid'+str(flip)+'.csv'),index=False)
    central=d[(d.ix==0)&(d.iy==0)]
    p=central.peak.iat[0]
    print('sign',flip,'noise',round(N,2),'coverage',round(np.isfinite(score).mean(),3),'test',central.round(3).to_string(index=False),flush=True)
    for f in [0,.5,.75]:
        peers=d[(d.coverage>=f)&((d.ix!=0)|(d.iy!=0))]
        print(f,len(peers),sum(peers.peak>=p),peers.peak.max(),sum(peers.low<=-p),peers.low.min(),flush=True)
    print(d.nlargest(4,'peak').round(3).to_string(index=False),flush=True)
def initial(b,dx=[1.02,.99],prt=True):
    rows=tab(b)
    C=rows[['ra','de']].mean().values
    f=1./np.array([3600.*np.cos(np.deg2rad(C[1])),3600.])
    coef=pd.read_csv(S/(b+'-tie.csv')).set_index('tag')
    data=[]
    for r in rows.itertuples():
        tag=r.tag
        z=coef.loc[tag];K=z.values[-12:].reshape(6,2)
        q=np.array([r.ra,r.de])+np.array(dx)*f
        pred=q+(poly(((q-C)/f)[None])@K)[0]*f
        w,im=get(r)
        xy=w.all_world2pix([pred],0)[0]
        x,y=xy.round().astype(int)
        sl=np.s_[y-5:y+6,x-5:x+6]
        with fits.open(folder/(tag+'_cal.fits')) as h:
            a=h[0].header
            e=None
            mask=None
            im0=im[sl]-z.med
            data.append((tag,xy,im0,e,mask,w,K))
    return data
def solve(tag,stars1,gpos,gid):
    a,p=stars1[:2]
    tree=cKDTree(a)
    ij=tree.query_ball_point(gpos,2.8)
    i,j=np.array([(i,j) for i,e in enumerate(ij) for j in e]).T
    off=a[j]-gpos[i]
    H=cKDTree(off);counts=np.array(H.query_ball_point(off,.048,return_length=True))
    start=off[counts.argmax()]
    use=np.linalg.norm(off-start,axis=1)<.062
    for clip in [.054,.038,.030]:
        med=np.median(off[use],axis=0)
        use=np.linalg.norm(off-med,axis=1)<clip
    print(tag,counts.max(),use.sum(),'webb-gaia',med.round(5),'spread',np.std(off[use],axis=0).round(4),'target',(np.array([1.02,.99])-med).round(4))
    return pd.DataFrame(dict(tag=tag,gid=gid[i[use]],east=off[use,0],north=off[use,1],star_e=gpos[i[use],0],star_n=gpos[i[use],1]))
def gaia():
    tab0=tab('sw');C=tab0[['ra','de']].mean().values
    f=1./np.array([3600.*np.cos(np.deg2rad(C[1])),3600.])
    t=Time(tab0.obs.mean(),format='mjd',scale='utc').tdb.jyear
    a=pd.read_csv(S/'gaia44.csv');a=a[a.ruwe<1.5]
    gpos=(a[['ra','dec']].values-C)/f+(t-2016.)*a[['pmra','pmdec']].values/1000.
    rows=[]
    for r in tab0.itertuples():
        w,img=get(r);stars1=stars(img,w,C,f)
        v=solve(r.tag,stars1,gpos,a.source_id.values)
        rows.append(v)
    pd.concat(rows).to_csv(S/'absolute44.csv',index=False)
def fitsingle(item,tie,r,sd=.99,wid=3.8):
    tag,xy,im,_,_,w,K=item
    y,x=np.indices(im.shape)
    dx=x+np.rint(xy[0])-5-xy[0];dy=y+np.rint(xy[1])-5-xy[1]
    good=np.isfinite(im)&(np.hypot(dx,dy)<wid)
    x=dx[good];y=dy[good];z=im[good]
    def objective(v,only=False):
        u=x-v[0];h=y-v[1]
        psf=np.mean([np.exp(-.5*((u-k*.56)**2+(h-k*1.21)**2)/sd**2) for k in np.arange(-.5,.51,.25)],axis=0)
        psf/=2*np.pi*sd**2
        B=np.c_[np.ones(len(x)),x,y,psf]
        t=np.linalg.lstsq(B,z,rcond=None)[0]
        if only:return t,np.sqrt(np.linalg.inv(B.T@B)[3,3])
        return z-B@t
    fit=least_squares(objective,[0.,0.],bounds=(-1.6,1.6))
    g=tie[tie.tag.eq(tag)];dd=g[['east','north']].median().values
    pix=xy+fit.x;f=np.array([3600.*np.cos(np.deg2rad(r.de)),3600.])
    ra,de=w.all_pix2world([pix],0)[0]-dd/f
    se=np.std(fit.fun)*np.sqrt(np.diag(np.linalg.inv(fit.jac.T@fit.jac)))
    beta,s0=objective(fit.x,True)
    return dict(tag=tag,mjd=r.obs,ra=ra,de=de,star_count=len(g),tie_e=dd[0],tie_n=dd[1],east=(ra-r.ra)*f[0],north=(de-r.de)*3600.,x=pix[0],y=pix[1],offx=fit.x[0],offy=fit.x[1],sem=se.max()*.0311,flux=beta[-1],flux_unc=s0*np.std(fit.fun),snr=beta[-1]/(s0*np.std(fit.fun)),pixels=len(x),rms=np.std(fit.fun),sd=sd,wid=wid)
def native():
    raw=initial('sw',prt=False);g=pd.read_csv(S/'absolute44.csv');rows=[]
    for sd,wid in [(.99,3.8),(.89,3.25),(1.10,4.25),(.99,3.0),(.99,4.7)]:
        d=pd.DataFrame([fitsingle(a,g,r,sd,wid) for a,r in zip(raw,tab('sw').itertuples())])
        xy=d[['ra','de']].values;u=(xy-xy[0])*[3600*np.cos(np.deg2rad(xy[0,1])),3600.]
        if not rows:print(d[['tag','east','north','sem','flux','snr','offx','offy']].round(4).to_string(index=False))
        v=d[['east','north']].values
        print(sd,wid,'median',np.median(v,axis=0).round(4),'scatter',v.std(0).round(4),'motion',u[-1].round(4),'first three forecast error',np.linalg.norm(v[-1]-v[:3].mean(0)).round(4))
        rows.append(d)
    pd.concat(rows).to_csv(S/'native44.csv',index=False)
def locations(score,flip):
    a=score.shape[0]//2
    j,i=np.where((score==ndi.maximum_filter(np.nan_to_num(score),size=5))&(score>=3.))
    east=(i-a)*.03;north=(j-a)*.03
    d=pd.DataFrame(dict(e=east,n=north,score=score[j,i],source_id=np.arange(len(j))))
    d['ix']=np.rint(d.e/.03/287).astype(int);d['iy']=np.rint(d.n/.03/91).astype(int)
    d=d[(abs(d.ix)<=3)&(abs(d.iy)<=12)&(abs(d.e-d.ix*287*.03)<4.201)&(abs(d.n-d.iy*91*.03)<1.261)].copy()
    return d
def single(q,flip):
    t=tab('sw');p=t[['ra','de']].mean().values
    f=1./(np.array([np.cos(np.deg2rad(p[1])),1.])*3600)
    coef=pd.read_csv(S/'sw-tie.csv').set_index('tag');g=pd.read_csv(S/'absolute44.csv')
    out=[]
    for rr in t.itertuples():
        z=coef.loc[rr.tag];K=z.values[-12:].reshape(6,2)
        d=q[['e','n']].values+flip*(np.array([rr.ra,rr.de])-p)/f
        center=p+d*f
        w,im=get(rr)
        pixels=w.all_world2pix(center+(poly(d)@K)*f,0)
        rows=[]
        for i,(uv,item) in enumerate(zip(pixels,q.itertuples())):
            x,y=uv.round().astype(int)
            if min(x,y,2047-x,2047-y)<7:continue
            sl=im[y-5:y+6,x-5:x+6]-z.med
            if np.isfinite(sl).sum()<60:continue
            try:
                r=rr._replace(ra=center[i,0],de=center[i,1])
                k=fitsingle((rr.tag,uv,sl,None,None,w,K),g,r)
                rows.append(dict(source_id=item.source_id,tag=rr.tag,snr=k['snr'],flux=k['flux'],pixels=k['pixels'],dx=k['offx'],dy=k['offy'],east=k['east'],north=k['north']))
            except (ValueError,np.linalg.LinAlgError,IndexError):continue
        print(rr.tag,len(q),len(rows),flush=True)
        out.extend(rows)
    d=pd.DataFrame(out);d['offset']=np.maximum(abs(d.dx),abs(d.dy))
    t=d.groupby('source_id').agg(nfit=('flux','size'),peak=('snr','min'),hi=('snr','max'),flo=('flux','min'),fhi=('flux','max'),mx=('offset','max'),er=('east','std'),nr=('north','std'),pixels=('pixels','min'))
    u=q.join(t,on='source_id')
    u['scatter']=np.hypot(u.er,u.nr)
    u['pass']=(u.nfit==4)&(u.mx<1.59)&(u.pixels>=27)&(u.peak>=4.)&(u.flo>=.33*u.fhi)&(u.scatter<.025)
    u.to_csv(S/f'gridnative{flip}.csv',index=False,float_format='%.6g')
    print('hits',len(u),u['pass'].sum(),flush=True)
    print(u[u['pass']].nlargest(6,'peak').round(4).to_string(index=False),flush=True)
    print('center',u[(abs(u.e-1.02)<.005)&(abs(u.n-.99)<.005)].round(4).to_string(index=False))
def split():
    a=pd.read_csv(S/'native44.csv').iloc[:4]
    t=tab('sw');f=np.array([3600.*np.cos(np.deg2rad(t.de.mean())),3600.])
    rate=(t[['ra','de']].values[-1]-t[['ra','de']].values[0])/(t.obs.iat[-1]-t.obs.iat[0])/86400.
    g=pd.read_csv(S/'absolute44.csv');rows=[]
    for r,h in zip(t.itertuples(),a.itertuples()):
        tag=r.tag
        with fits.open(folder/(tag+'_rateints.fits')) as file:
            v=file[1].data
            w=WCS(fits.getheader(folder/(tag+'_cal.fits'),1))
            ee=1900*np.ones((2,11,11))
            for i in [0,1]:
                dt=(2*i-1)*(file[0].header['EFFINTTM']+file[0].header['TFRAME']*file[0].header['NRESETS'])*.5
                q=w.all_pix2world([[h.x,h.y]],0)[0]+rate*dt
                pix=w.all_world2pix([q],0)[0]
                x,y=pix.round().astype(int)
                z=v[i,y-5:y+6,x-5:x+6].astype(float)
                z-=np.nanmedian(z)
                m=fitsingle((tag,pix,z,None,None,w,None),g,r)
                m['integration']=i; m['dt']=dt
                rows.append(m)
    d=pd.DataFrame(rows)
    d.to_csv(S/'split44.csv',index=False)
    print(d[['tag','dt','east','north','snr','offx','offy','flux']].round(4).to_string(index=False))
    diff=d.groupby('tag')[['east','north']].diff().dropna()
    print('median observed shift',diff.median(),'predicted',rate*f*dt*2)
def movie(d,stars,output):
    t=tab('sw');pos=d[['ra','de']].mean().values
    f=np.array([1./np.cos(np.deg2rad(pos[1])),1.])/3600.
    for size,fov in [(500,1.6),(500,2.6),(500,1.12)]:
        pix=np.arange(size)
        nt=np.linspace(0,size,17)
        yy,xx=np.meshgrid(nt,nt,indexing='ij')
        xy=np.c_[xx.ravel(),yy.ravel()]
        frames=[]
        for r,k in zip(t.itertuples(),d.itertuples()):
            w,img=get(r)
            offset=stars[stars.tag.eq(r.tag)][['east','north']].median().values
            sky=pos+f*(offset-((xy-(size-1)/2.)/size)*fov)
            raw=w.all_world2pix(sky,0)
            loc=np.stack([RectBivariateSpline(nt,nt,h.reshape(xx.shape))(pix,pix) for h in raw.T[::-1]])
            a,b=np.floor(loc.min(axis=(1,2))).astype(int)-12
            u,v=np.ceil(loc.max(axis=(1,2))).astype(int)+12
            stamp=img[a:u,b:v].copy()
            valid=np.isfinite(stamp)
            med=np.nanmedian(stamp)
            z=np.where(valid,stamp-med,0.)
            wt=ndi.gaussian_filter(valid.astype('f4'),.61)
            z=ndi.gaussian_filter(z,.61)/np.maximum(.4,wt)
            im=ndi.map_coordinates(z,loc-np.array([a,b])[:,None,None],order=3)
            pal=np.array([[3,6,16],[9,20,34],[25,46,69],[80,129,160],[183,214,225],[255,241,219],[255,219,151],[255,252,226]])
            rgb=np.uint8(np.stack([np.interp(im,[-90,-30,12,75,150,280,700,3000],v) for v in pal.T],axis=2))
            out=Image.fromarray(rgb)
            lab=ImageDraw.Draw(out)
            x,y=(size-1)/2-(np.array([k.ra,k.de])-pos)/f/fov*size
            rad=.105*size/fov
            for side in [-1,1]:
                lab.line((x+side*rad,y,x+side*(rad+20),y),fill='#ffb659',width=3)
            text=Time(k.mjd,format='mjd').iso[11:19]+' UTC'
            lab.text((15,14),text,font=ImageFont.truetype('DejaVuSans.ttf',16),fill='#f8f4e4',stroke_width=2,stroke_fill='#090f1e')
            frames.append(out)
        frames[0].save(output/('webb'+str(fov)+'.webp'),save_all=True,append_images=frames[1:],loop=0,duration=[670,670,670,1150],quality=84,method=6)
def fetch():
    import hashlib,requests
    folder.mkdir(exist_ok=True)
    for r in pd.read_csv(S/'webbfiles.csv').itertuples():
        p=folder/r.filename
        if not p.exists():
            with requests.get(r.url,headers={'Range':'bytes=0-'+str(r.n-1)},stream=True,timeout=120) as result:
                result.raise_for_status()
                data=result.raw.read(r.n)
                if hashlib.sha256(data).hexdigest()!=r.sha:raise ValueError(r.filename)
                p.write_bytes(data)
        assert hashlib.sha256(p.read_bytes()).hexdigest()==r.sha
if __name__=='__main__':
    fetch()
    data,j,s,c=maps('sw')
    gaia()
    native()
    split()
    movie(pd.read_csv(S/'native44.csv').iloc[:4],pd.read_csv(S/'absolute44.csv'),S)
    if '--controls' in sys.argv:
        for sign in [1,-1]:
            compare(data,j,s,sign)
            score,*_=filters(data,j,s,sign)
            single(locations(score,sign),sign)
