"""CFHT/MegaCam single-exposure pipeline: Gaia astrometry per CCD, synthetic-mover injection, matched-filter detection.
usage: cfx.py exposures.csv synth.npz nproc [--rm]   -> data/cfht/cat/<id>.parquet"""
import sys,os,time,warnings; sys.path.insert(0,'src'); warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,sep; from astropy.io import fits; from scipy.spatial import cKDTree
from cfetch import gkey,IMG
CAT='data/cfht/cat/'; sep.set_extract_pixstack(3000000); sep.set_sub_object_limit(4096)
def tan(ra,de,ra0,de0):
    r,d,r0,d0=map(np.radians,(ra,de,ra0,de0)); c=np.sin(d0)*np.sin(d)+np.cos(d0)*np.cos(d)*np.cos(r-r0)
    return np.degrees(np.cos(d)*np.sin(r-r0)/c)*3600,np.degrees((np.cos(d0)*np.sin(d)-np.sin(d0)*np.cos(d)*np.cos(r-r0))/c)*3600
def itan(x,y,ra0,de0):
    x,y=np.radians(x/3600),np.radians(y/3600); d0=np.radians(de0); den=np.cos(d0)-y*np.sin(d0)
    return (ra0+np.degrees(np.arctan2(x,den)))%360,np.degrees(np.arctan((np.sin(d0)+y*np.cos(d0))/np.hypot(x,den)))
def poly(u,v,o): return np.stack([u**i*v**j for i in range(o+1) for j in range(o+1-i)],1)
class WCS:
    def __init__(s,ra0,de0): s.ra0,s.de0=ra0,de0
    def fit(s,x,y,X,Y,o):
        s.o=o; A=poly((x-1024)/1024,(y-2306)/2306,o); s.cx=np.linalg.lstsq(A,X,rcond=None)[0]; s.cy=np.linalg.lstsq(A,Y,rcond=None)[0]; s.X0,s.Y0=X.mean(),Y.mean()
        gx,gy=[q.ravel() for q in np.meshgrid(np.linspace(0,2047,12),np.linspace(0,4611,20))]; PX,PY=s.plane(gx,gy); B=poly((PX-s.X0)/200,(PY-s.Y0)/430,3); s.ix=np.linalg.lstsq(B,gx,rcond=None)[0]; s.iy=np.linalg.lstsq(B,gy,rcond=None)[0]; return s
    def plane(s,x,y): A=poly((x-1024)/1024,(y-2306)/2306,s.o); return A@s.cx,A@s.cy
    def sky(s,x,y): return itan(*s.plane(x,y),s.ra0,s.de0)
    def pix(s,ra,de): X,Y=tan(ra,de,s.ra0,s.de0); B=poly((X-s.X0)/200,(Y-s.Y0)/430,3); return B@s.ix,B@s.iy
def solve(ob,h,G,ra0,de0,guess):
    """match bright sources to Gaia: offset voting, then affine, then quadratic with clipping"""
    x,y=ob['x'],ob['y']; dx,dy=x+32-(h['CRPIX1']-1),y-(h['CRPIX2']-1)
    X=(h['CD1_1']*dx+h.get('CD1_2',0)*dy)*3600; Y=(h.get('CD2_1',0)*dx+h['CD2_2']*dy)*3600
    m=(abs(G[:,0]-np.median(X))<330)&(abs(G[:,1]-np.median(Y))<560); g=G[m]
    if len(g)<12 or len(x)<12: return None
    s=np.argsort(-ob['flux'])[:250]; gb=g[np.argsort(g[:,2])[:300]]; ddx=(gb[:,0][:,None]-X[s]).ravel(); ddy=(gb[:,1][:,None]-Y[s]).ravel(); k=(abs(ddx-guess[0])<guess[2])&(abs(ddy-guess[1])<guess[2])
    H,ex,ey=np.histogram2d(ddx[k],ddy[k],bins=[np.arange(guess[0]-guess[2],guess[0]+guess[2]+1,1.5),np.arange(guess[1]-guess[2],guess[1]+guess[2]+1,1.5)]); 
    H=H[:-1,:-1]+H[1:,:-1]+H[:-1,1:]+H[1:,1:]; p=np.unravel_index(H.argmax(),H.shape); ox,oy=ex[p[0]+1],ey[p[1]+1]
    T=cKDTree(g[:,:2]); PX,PY=X+ox,Y+oy; w=WCS(ra0,de0); rms=9
    for tol,o in ((4.,1),(2.,1),(1.,2),(.5,2),(.3,3)):
        d,j=T.query(np.c_[PX,PY]); k=d<tol
        if k.sum()<(8 if o==1 else 14 if o==2 else 40): 
            if o==3: break
            return None
        for _ in range(3):
            w.fit(x[k],y[k],g[j[k],0],g[j[k],1],o); PX,PY=w.plane(x,y); r=np.hypot(PX-g[j,0],PY-g[j,1]); rms=np.sqrt(np.median(r[k]**2)/1.386); k=(d<tol*2)&(r<max(4*rms,.03))
            if k.sum()<(8 if o==1 else 14 if o==2 else 40): return None
    return w,rms,k,g[j],(ox,oy)
CC={'g':(-.13518,-.46245,-.25171,.021349),'r':(-.12879,.24662,-.027464,-.049465),'i':(-.29676,.64728,-.10141,0)}
def moffat(n,cx,cy,fw,b=3.):
    al=fw/2/np.sqrt(2**(1/b)-1); yy,xx=np.mgrid[:n,:n]; p=(1+((xx-cx)**2+(yy-cy)**2)/al**2)**-b; return p*(b-1)/(np.pi*al**2)
def run(a):
    row,syn=a; i=row['observationID']; out=f'{CAT}{i}.parquet'
    if os.path.exists(out): return i,'have',0,0,0,0
    t0=time.time(); rng=np.random.default_rng(int(i)); band=row['band']
    try: H=fits.open(f'{IMG}{i}p.fits.fz',memmap=False)
    except Exception as e: return i,'BAD '+str(e)[:60],0,0,0,0
    G=pd.read_parquet(gkey(row['s_ra'],row['s_dec'])); yr=(row['tm']-57388.5)/365.25; cd=np.cos(np.radians(G.dec.values)); gr=G.ra.values+np.nan_to_num(G.pmra.values)*yr/3.6e6/cd; gd=G.dec.values+np.nan_to_num(G.pmdec.values)*yr/3.6e6
    ra0,de0=None,None; R=[]; Q=[]; inj=[]; guess=(0,0,60.); todo=list(range(1,len(H))); todo.sort(key=lambda c:abs(c-14)); tried=set(); err=''
    while todo:
        c=todo.pop(0)
        try:
            h=H[c].header; d=H[c].data
            if d is None or d.shape[0]<4600: continue
            d=np.ascontiguousarray(d[:4612,32:2080],np.float32); m=~(d>0)
            if m.mean()>.5: continue
            b=sep.Background(d,mask=m,bw=64,bh=64,fw=3,fh=3); sky=b.globalback; d=d-b.back(dtype=np.float32); rms=b.rms(dtype=np.float32)
            if ra0 is None: ra0,de0=h['CRVAL1'],h['CRVAL2']; gx,gy=tan(gr,gd,ra0,de0); Gm=np.c_[gx,gy,G.g.values,G.bp_rp.fillna(1.).values]
            elif abs(h['CRVAL1']-ra0)>1e-6: ra0,de0=h['CRVAL1'],h['CRVAL2']; gx,gy=tan(gr,gd,ra0,de0); Gm=np.c_[gx,gy,G.g.values,G.bp_rp.fillna(1.).values]
            o=sep.extract(d,8.,err=rms,mask=m,minarea=6,deblend_cont=.01); o=o[(o['flag']<4)&(o['a']<6*1.5)&(o['a']/o['b']<1.6)]
            s=solve(o,h,Gm,ra0,de0,guess)
            if s is None:
                if c not in tried: tried.add(c); todo.append(c)
                else: Q.append((c,0,9.,9.,0,0))
                continue
            w,ar,k,gg,off=s; 
            st=k&(o['flag']==0)&(gg[:,2]>17.2)&(gg[:,2]<20.3)&(o['peak']<30000-sky)
            if st.sum()<8: Q.append((c,k.sum(),ar,9.,0,0)); continue
            fw=np.median(2*sep.flux_radius(d,o['x'][st],o['y'][st],np.full(st.sum(),14.),.5,normflux=sep.sum_circle(d,o['x'][st],o['y'][st],14.)[0])[0]); fw=float(np.clip(fw,2.2,12))
            rap=max(.75*fw,1.6); f1=sep.sum_circle(d,o['x'][st],o['y'][st],rap)[0]; f2=sep.sum_circle(d,o['x'][st],o['y'][st],3*fw)[0]; ac=np.median(f2/f1); q=CC[band]; bp=gg[st,3]; ref=gg[st,2]-(q[0]+q[1]*bp+q[2]*bp**2+q[3]*bp**3); ok=(bp>.4)&(bp<2.2)&(f1>0); zp=np.median((ref+2.5*np.log10(np.abs(f1*ac)))[ok]) if ok.sum()>4 else np.median(ref+2.5*np.log10(np.abs(f1*ac)))
            guess=(off[0],off[1],25.)
            # injection
            if len(syn['id']):
                px,py=w.pix(syn['ra'],syn['dec']); z=np.where((px>4)&(px<2043)&(py>4)&(py<4607))[0]
                for q_ in z:
                    mg=syn['r'][q_]+{'g':.65,'r':0,'i':-.25}[band]; F=10**(-.4*(mg-zp)); n=int(6*fw)|1; ix,iy=int(px[q_])-n//2,int(py[q_])-n//2; pt=np.zeros((n,n)); T=row['t_exptime']/3600
                    ex,ey=w.pix(np.array([syn['ra'][q_]+syn['vx'][q_]*T/2/3600/np.cos(np.radians(syn['dec'][q_])),syn['ra'][q_]-syn['vx'][q_]*T/2/3600/np.cos(np.radians(syn['dec'][q_]))]),np.array([syn['dec'][q_]+syn['vy'][q_]*T/2/3600,syn['dec'][q_]-syn['vy'][q_]*T/2/3600]))
                    for u in np.linspace(0,1,5): pt+=moffat(n,ex[1]+(ex[0]-ex[1])*u-ix,ey[1]+(ey[0]-ey[1])*u-iy,fw)/5
                    pt=rng.poisson(np.clip(F*pt*1.6,0,None))/1.6; y0,y1,x0,x1=max(iy,0),min(iy+n,4612),max(ix,0),min(ix+n,2048)
                    good=not m[int(py[q_]),int(px[q_])]; d[y0:y1,x0:x1]+=pt[y0-iy:y1-iy,x0-ix:x1-ix].astype(np.float32); inj.append((i,syn['id'][q_],c,px[q_],py[q_],mg,good))
            d[m]=0; n=int(2*fw)|1; K=np.exp(-((np.mgrid[:n,:n]-n//2)**2).sum(0)/2/(fw/2.355)**2)
            e=sep.extract(d,4.,err=rms,mask=m,filter_kernel=K,filter_type='matched',minarea=2,deblend_cont=.003,deblend_nthresh=32,clean=False)
            e=e[(e['npix']<20000)]; x,y,_=sep.winpos(d,e['x'],e['y'],np.full(len(e),fw/2.355)); bad=np.hypot(x-e['x'],y-e['y'])>fw*.7; x[bad],y[bad]=e['x'][bad],e['y'][bad]
            f,fe,fl=sep.sum_circle(d,x,y,rap,err=rms,mask=m,gain=1.6); f0=sep.sum_circle(d,x,y,rap*.5)[0]; ra,de=w.sky(x,y); sn=f/fe
            near=np.zeros(len(e),np.int32)-1
            if inj:
                L=[(a_[3],a_[4],a_[1]) for a_ in inj if a_[2]==c]
                if L: dd,jj=cKDTree([l[:2] for l in L]).query(np.c_[x,y]); near=np.where(dd<.5*fw+1,np.array([l[2] for l in L])[jj],-1)
            k=(sn>3.8)&(f>0); R.append(pd.DataFrame(dict(ccd=np.int8(c),x=x[k].astype(np.float32),y=y[k].astype(np.float32),ra=ra[k],dec=de[k],mag=(zp-2.5*np.log10(f[k]*ac)).astype(np.float32),snr=sn[k].astype(np.float32),conc=(f0[k]/f[k]).astype(np.float32),el=(e['a'][k]/np.maximum(e['b'][k],.1)).astype(np.float32),fl=(e['flag'][k]|fl[k]).astype(np.int16),bad=bad[k],syn=near[k].astype(np.int32))))
            sg=np.median(rms); Q.append((c,k.sum(),ar,fw*.187,zp,zp-2.5*np.log10(5*sg*np.sqrt(np.pi)*rap*ac)))
        except Exception as ex_: Q.append((c,-1,9.,9.,0,0)); err=repr(ex_)[:100]
    H.close(); q=pd.DataFrame(Q,columns='ccd n arms fwhm zp m5'.split())
    if not R: return i,'EMPTY '+err,0,0,0,0
    D=pd.concat(R,ignore_index=True); D.to_parquet(out); q.assign(id=i).to_csv(f'{CAT}{i}.q',index=False); pd.DataFrame(inj,columns='obs syn ccd x y mag good'.split()).to_csv(f'{CAT}{i}.inj',index=False)
    if '--rm' in sys.argv: os.remove(f'{IMG}{i}p.fits.fz')
    g=q[q.arms<1]; return i,f'ok ccd {len(g)}/{len(q)} arms {g.arms.median()*1000:.0f}mas fwhm {g.fwhm.median():.2f} m5 {g.m5.median():.2f} err={err} off={guess[0]:.0f},{guess[1]:.0f}',len(D),len(inj),round(time.time()-t0,1),0
def synth_for(E,z):
    """positions/rates of every synthetic at each exposure mid-time"""
    from orbits import ephem,observer_bary,GMB; import orbits; orbits.SITES['cfht']=(-155.468876,19.825252,4204.)
    t=E.tm.values; O=observer_bary(np.r_[t,t+1/24],'cfht'); ra,de,D,RB=ephem(z['X'],z['V'],z['t0'],np.r_[t,t+1/24]+.0008,O,GMB); ra,de=np.degrees(ra),np.degrees(de); n=len(t); out=[]
    for j in range(n):
        k=(abs((ra[:,j]-E.s_ra.values[j]+180)%360-180)*np.cos(np.radians(E.s_dec.values[j]))<.56)&(abs(de[:,j]-E.s_dec.values[j])<.56)
        out.append(dict(id=np.where(k)[0],ra=ra[k,j],dec=de[k,j],vx=((ra[k,n+j]-ra[k,j]+180)%360-180)*3600*np.cos(np.radians(de[k,j])),vy=(de[k,n+j]-de[k,j])*3600,r=z['H'][k]+5*np.log10(D[k,j]*RB[k,j])))
    return out
if __name__=='__main__':
    import multiprocessing as mp; E=pd.read_csv(sys.argv[1]); z=np.load(sys.argv[2]); S=synth_for(E,z); J=[(E.iloc[k].to_dict(),S[k]) for k in range(len(E)) if os.path.exists(f'{IMG}{E.observationID.values[k]}p.fits.fz')]
    with mp.get_context('spawn').Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(run,J): print(*r,flush=True)
