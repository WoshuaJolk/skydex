# Third look at the cut-outs around CHIME bursts: one-picture flashes at the burst picture and at four wrong moments, with real star images planted to measure what would be found.
# usage: recount.py <folder with cut-outs> <folder(s) with CHIME maps, comma separated> <calibration json> <match.csv> <out prefix> [n of m]
import sys,os,glob,json,re,warnings; import numpy as np,pandas as pd,h5py,healpy as hp
from scipy.ndimage import maximum_filter,convolve,uniform_filter,binary_dilation
from astropy.io import fits; from astropy.wcs import WCS; warnings.filterwarnings('ignore')
CUT,MAPS,CAL,MATCH,OUT=sys.argv[1:6]; NM=[int(v) for v in sys.argv[6].split('/')] if len(sys.argv)>6 else [0,1]
BADQ=1|2|4|8|16|32|128                      # picture quality flags that spoil a picture
Y,X=np.mgrid[-2:3,-2:3]; G=np.exp(-(X**2+Y**2)/2/.85**2); G[np.hypot(X,Y)>2.3]=0; G*=G.sum()/(G**2).sum()          # star-shaped filter; gives the total light
MAG=np.array([10.,12,14,15.5,16,16.5,17,17.5,18]); NP=60; LEV=[0,1e-4,.25,.5,.68,.9,.95,.99,1.]
flux=lambda m:10**(-.4*(m-20.44))
def mass(share,n):
    "share of true places per level interval; where a map has no cells in an interval, its share goes to the next one that has some"
    o=np.zeros(len(n)); c=0.
    for i,q in enumerate(np.diff(np.r_[0,share])):
        c+=q
        if n[i]: o[i]=c; c=0.
    return o/np.maximum(n,1)
cal=json.load(open(CAL))                    # share of true places below each level LEV, for each group of bursts
def back(D,b=14):
    "smooth sky: medians of cells, interpolated"
    from scipy.ndimage import map_coordinates,distance_transform_edt as edt
    ny,nx=D.shape; gy,gx=max(1,ny//b),max(1,nx//b); g=np.full((gy,gx),np.nan)
    for i,a in enumerate(np.array_split(np.arange(ny),gy)):
        for j,c in enumerate(np.array_split(np.arange(nx),gx)):
            q=D[a[0]:a[-1]+1,c[0]:c[-1]+1]; q=q[np.isfinite(q)]
            if len(q)>50: g[i,j]=np.median(q)
    if not np.isfinite(g).any(): return np.zeros_like(D)
    i=edt(~np.isfinite(g),return_distances=False,return_indices=True); g=g[tuple(i)]
    return map_coordinates(g,np.meshgrid((np.arange(ny)+.5)*gy/ny-.5,(np.arange(nx)+.5)*gx/nx-.5,indexing='ij'),order=1,mode='nearest')
def filt(D):
    m=~np.isfinite(D); F=convolve(np.where(m,0,D),G,mode='constant'); F[binary_dilation(m,np.ones((5,5)))]=np.nan; return F
T=[]                                        # star templates: Gaussian of three widths at 25 sub-pixel places, 7 x 7 pixels
y7,x7=np.mgrid[-3:4,-3:4]
for w in (.7,.85,1.):
    for u in np.arange(-.5,.51,.25):
        for v in np.arange(-.5,.51,.25): q=np.exp(-((x7-u)**2+(y7-v)**2)/2/w**2)[np.hypot(x7,y7)<2.7]; q=q-q.mean(); T.append(q/np.sqrt((q**2).sum()))
T=np.array(T); DISC=np.hypot(x7,y7)<2.7
def shape(D,y,x):
    c=D[max(y-3,0):y+4,max(x-3,0):x+4]
    if c.shape!=(7,7) or not np.isfinite(c[DISC]).all(): return 0.
    c=c[DISC]-c[DISC].mean(); n=np.sqrt((c**2).sum()); return float((T@c).max()/n) if n>0 else 0.
def refs(I,good,t,dt,j,k):
    s=[i for i in range(len(I)) if i not in (j,k) and good[i] and abs(t[i]-t[j])<3.6*dt]; lo=sorted([i for i in s if i<j],reverse=True)[:2]; hi=sorted(i for i in s if i>j)[:2]
    return (lo,hi) if lo and hi and good[j] else None
def levelmap(name,w,shp,x0,y0):
    "level of the CHIME map at every pixel, and how many HEALPix cells the map has in each level interval"
    f=next(p for p in [d+'/'+name+e for d in MAPS.split(',') for e in ('_localization.h5','.h5')] if os.path.exists(p)); h=h5py.File(f); ns=int(h['healpix'].attrs['nside'])
    ip,i=np.unique(h['healpix/ipix'][()],return_index=True); cl=h['healpix/CL'][()].astype(float)[i]; yy,xx=np.mgrid[0:shp[0],0:shp[1]]; ra,de=w.all_pix2world(xx.ravel()+x0,yy.ravel()+y0,0)
    q=hp.ang2pix(ns,ra%360,de,nest=True,lonlat=True); j=np.clip(np.searchsorted(ip,q),0,len(ip)-1); c=np.where(ip[j]==q,cl[j],9.).reshape(shp); n=np.histogram(cl,[-1]+LEV[1:])[0]
    v=np.array(hp.ang2vec(ra,de,lonlat=True)).reshape(shp+(3,)); a=np.sqrt((np.cross(np.gradient(v,axis=0),np.gradient(v,axis=1))**2).sum(-1))/hp.nside2pixarea(ns); return c,n,a
def stamps(M):
    "images of isolated, bright, unsaturated stars in the median picture, total light in 7 x 7 pixels = 1"
    F=np.where(np.isfinite(filt(M)),filt(M),-1); o=[]
    for y,x in zip(*np.nonzero((F==maximum_filter(F,15))&(F>300)&(F<6e4))):
        c=M[y-6:y+7,x-6:x+7]
        if c.shape!=(13,13) or not np.isfinite(c).all(): continue
        r=np.r_[c[0],c[-1],c[:,0],c[:,-1]]; c=c-np.median(r); s=c[3:10,3:10].copy(); q=c.copy(); q[3:10,3:10]=0
        if np.abs(q).max()<.02*s.max() and s.sum()>0: o.append(s/s.sum())
    return o
def one(f,lib,first=False):
    z=np.load(f); nm,sec=os.path.basename(f)[:-4].rsplit('_',1); r=M.loc[(nm,int(sec))]; rng=np.random.default_rng(int(re.sub(r'\D','',nm))); P=[]
    for g in z['parts']:
        g=str(g); I=z[g+'cube']; k=int(z[g+'k']); t=z[g+'T']; dt=float(z[g+'dt']); cov=np.isfinite(I).mean((1,2)); good=((z[g+'q'].astype(int)&BADQ)==0)&(cov>.5*cov.max()); med=np.nanmedian(I[[i for i in range(len(I)) if i!=k and good[i]] or [k]],0)
        if first: lib+=stamps(med-back(med)); continue
        P.append((I,k,t,dt,good,med,WCS(fits.Header.fromstring(str(z[g+'hdr']))),int(z[g+'x0']),int(z[g+'y0'])))
    if first: return
    k,t,dt=P[0][1:4]; res=dict(name=nm,sector=int(sec),rep=r.rep if isinstance(r.rep,str) else '',src=r.src.split(':')[0],snr=r.snr,cad=int(round(dt*86400/200)*200),off_start=round((r.t-t[k])*86400,1)); ev=[]; J={}
    for off in (0,-2,-1,1,2):
        S=[]
        for I,k,t,dt,good,med,w,x0,y0 in P:
            j=k+off; q=refs(I,good,t,dt,j,k) if 0<=j<len(I) else None
            if q is None: S=None; break
            lo,hi=q; D=I[j]-.5*(I[lo].mean(0)+I[hi].mean(0)); D=D-back(D); S.append((D,filt(D),np.sqrt(1+.25/len(lo)+.25/len(hi))))
        if S: J[off]=S
    if 0 not in J or len(J)<2: return dict(res,ok=0),[],None
    N=[]                                    # noise of the filtered flux per pixel
    for a,(I,k,t,dt,good,med,w,x0,y0) in enumerate(P):
        star=uniform_filter(np.where(np.isfinite(med),med-back(med,18),0),3)*9; nn={}; Q={i:filt(I[i]-back(I[i]-med)-med) for i in range(len(I)) if good[i]}
        for off in J:                       # five pictures that are neither j nor k; for j = k the last one is left out, so that every moment is treated alike
            use=[i for i in sorted(Q) if i not in (k,k+off)]; use=use[:-1] if off==0 else use; use=use[:5] if off>=0 else use[-5:]
            if len(use)<4: use=[i for i in sorted(Q) if i!=k+off][:4]
            u=np.array(use,float); u-=u.mean(); V=np.array([Q[i] for i in use]); V=V-V.mean(0); sl=(V*u[:,None,None]).sum(0)/(u**2).sum(); v=((V-sl*u[:,None,None])**2).sum(0)/(len(use)-2)
            m=np.isfinite(v); x=star[m]; e=np.quantile(x,np.r_[np.linspace(0,.9,10),.95,.98,.99,1]); b=np.clip(np.searchsorted(e,star)-1,0,len(e)-2); mod=np.zeros(len(e)-1)
            for i in range(len(mod)):
                q=v[m&(b==i)]; mod[i]=np.median(q) if len(q)>20 else (mod[i-1] if i else np.nan)
            mod=np.maximum.accumulate(np.nan_to_num(mod/(.789 if len(use)>4 else .693),nan=1e6)); nn[off]=np.sqrt(np.maximum(v,mod[b]))*J[off][a][2]      # median of chi-square/dof for 3 or 2 degrees of freedom
        if r.src=='chime': c,n,ar=levelmap(nm,w,I.shape[1:],x0,y0)
        else:
            yy,xx=np.mgrid[0:I.shape[1],0:I.shape[2]]; sx,sy=w.all_world2pix(r.ra,r.dec,0); s=max(r.err/21,.4); g=np.exp(-((xx+x0-sx)**2+(yy+y0-sy)**2)/2/s**2); c=np.where(g>g.max()*np.exp(-3) if g.max()>0 else False,0.,9.); n=None; ar=g/(2*np.pi*s*s)
        ins=maximum_filter(c<=.95,3); N.append((star,nn,c,n,ar,ins))
    for off in J:
        for a,(D,F,h) in enumerate(J[off]):
            star,nn,c,n,ar,ins=N[a]; q=np.where(ins&np.isfinite(F)&(star<400),F/nn[off],-9); pk=(q==maximum_filter(q,5))&(q>=6)
            for y,x in zip(*np.nonzero(pk)):
                sh=shape(D,y,x)
                if sh>=.80: I,k,t,dt,good,med,w,x0,y0=P[a]; ra,de=w.all_pix2world(x+x0,y+y0,0); ev.append(dict(name=nm,sector=int(sec),cad=res['cad'],moment=off,ra=round(float(ra),4),dec=round(float(de),4),flux=round(float(F[y,x]),2),snr=round(float(q[y,x]),1),shape=round(sh,3),star=round(float(star[y,x]),1),level=round(float(c[y,x]),3)))
    # planted flashes, in the first wrong picture at hand
    off=next(o for o in (1,-1,2,-2) if o in J); W={g:[] for g in cal}; places=[]
    for a in range(len(P)):
        star,nn,c,n,ar,ins=N[a]; ok=c<=.95; yy,xx=np.nonzero(ok)
        if n is None: pr={g:ar[ok] for g in cal}
        else: i=np.clip(np.searchsorted(LEV[1:],c[ok]),0,len(LEV)-2); pr={g:mass(v['share'],n)[i]*ar[ok] for g,v in cal.items()}
        places.append((yy,xx,pr))
    for g in cal: res['P_'+g]=float(sum(p[2][g].sum() for p in places))
    base='all'; tot=[p[2][base].sum() for p in places]; hit=np.zeros((len(MAG),)); den=0.; out={g:np.zeros(len(MAG)) for g in cal}
    if sum(tot)>0:
        for _ in range(NP):
            a=rng.choice(len(P),p=np.array(tot)/sum(tot)); yy,xx,pr=places[a]; i=rng.choice(len(yy),p=pr[base]/tot[a]); y,x=yy[i],xx[i]; D=J[off][a][0]; star,nn,c,n,ar,ins=N[a]; st=lib[rng.integers(len(lib))]
            if not(9<=y<D.shape[0]-9 and 9<=x<D.shape[1]-9): sub=None
            else: sub=D[y-8:y+9,x-8:x+9]
            for im,m in enumerate(MAG):
                if sub is None: continue
                d=sub.copy(); d[5:12,5:12]+=flux(m)*st; F=filt(d)[5:12,5:12]; q=np.where(np.isfinite(F)&(star[y-3:y+4,x-3:x+4]<400)&ins[y-3:y+4,x-3:x+4],F/nn[off][y-3:y+4,x-3:x+4],-9); p=np.unravel_index(q[1:6,1:6].argmax(),(5,5)); u=(p[0]+1,p[1]+1)
                if q[u]>=6 and F[u]>=.75*flux(m) and shape(d,u[0]+5,u[1]+5)>=.90:
                    for g in cal: out[g][im]+=pr[g][i]/pr[base][i]*sum(tot)/NP
    for g in cal:
        for m,v in zip(MAG,out[g]): res[f'E_{g}_{m:g}']=round(float(v),4)
    return dict(res,ok=1,nwrong=len(J)-1),ev,None
if __name__=='__main__':
    M=pd.read_csv(MATCH); M=M[~M.src.isin(['dsa','askap'])].drop_duplicates(['name','sector']).set_index(['name','sector']); L=sorted(glob.glob(CUT+'/*.npz')); lib=[]
    lf=OUT+'_stamps.npy'
    if not os.path.exists(lf):
        for f in L[::4]: one(f,lib,True)
        np.save(lf,np.array(lib)); print('star images',len(lib),flush=True)
    lib=np.load(lf); R=[]; E=[]
    for f in L[NM[0]::NM[1]]:
        try: a,e,_=one(f,lib); R.append(a); E+=e
        except Exception as x: import traceback; traceback.print_exc(); R.append(dict(name=os.path.basename(f),ok=-1))
        if len(R)%20==0: print(len(R),flush=True)
    pd.DataFrame(R).to_csv(f'{OUT}_bursts_{NM[0]}.csv',index=False); pd.DataFrame(E).to_csv(f'{OUT}_events_{NM[0]}.csv',index=False); print('done',len(R),len(E))
