#!/usr/bin/env python3
"""Where was the background star on 18 December 2022? Four public VLT/FORS2 exposures (ESO programme 110.23XV.001, R band, 245 s, polarimetry mode, so
every star appears twice) against the Gaia DR4 positions of the field stars, moved to that night.
All settings are chosen on field stars that are left out one at a time; the target takes no part. Result: good to 4.6 mas only, too coarse to help.
python3 fors2.py     needs numpy, scipy, pandas, astropy, sep, requests. Downloads 70 MB from ESO into ./eso; about 3 minutes."""
import glob, io, os, time
import numpy as np, pandas as pd, requests, sep
from concurrent.futures import ProcessPoolExecutor
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from scipy.ndimage import map_coordinates, shift as ndshift
from scipy.spatial import cKDTree
RA0, DEC0, YEAR = 132.58453, -58.79971, 2022.9636
STAR, DWARF = 5302618648591015808, 5302618648583292800
FRAMES = ['FORS2.2022-12-18T08:03:59.582', 'FORS2.2022-12-18T08:09:40.399', 'FORS2.2022-12-18T08:14:51.214', 'FORS2.2022-12-18T08:20:31.393']

def download():
    os.makedirs('eso',exist_ok=True)
    for f in FRAMES:
        p=f'eso/{f}.fits'
        if not os.path.exists(p):
            r=requests.get('https://dataportal.eso.org/dataPortal/file/'+f,timeout=600); r.raise_for_status(); b=r.content
            if b[:2]==b'\x1f\x8b' or b[:2]==b'\x1f\x9d': import subprocess; b=subprocess.run(['gzip','-dc'],input=b,capture_output=True,check=True).stdout
            open(p,'wb').write(b)
    gaia_table()
def gaia_table():
    if not os.path.exists('eso/gaia.csv'):
        q=f'select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,distance(point({RA0},{DEC0}),point(ra,dec)) as d from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle({RA0},{DEC0},0.12)) and phot_g_mean_mag<21'
        for k in range(12):
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=50000,QUERY=q),timeout=300)
            if r.status_code==200 and r.text.startswith('source_id'): break
            time.sleep(8)
        else: raise SystemExit('Gaia archive is busy: '+r.text[:300])
        open('eso/gaia.csv','w').write(r.text)
def gaia_at(year,ra0=RA0,dec0=DEC0):
    """sky offsets E, N (mas) of the Gaia stars at the date of the images, with motion and parallax"""
    d=pd.read_csv('eso/gaia.csv'); t=year-2017.5
    e=get_body_barycentric('earth',Time(year,format='jyear')).xyz.to('au').value; a,dd=np.radians(ra0),np.radians(dec0)
    pe=e[0]*np.sin(a)-e[1]*np.cos(a); pn=e[0]*np.cos(a)*np.sin(dd)+e[1]*np.sin(a)*np.sin(dd)-e[2]*np.cos(dd)
    ra,de=np.radians(d.ra),np.radians(d.dec); s=np.sin(dd)*np.sin(de)+np.cos(dd)*np.cos(de)*np.cos(ra-a); R=206264806.247
    pl=d.parallax.fillna(0)
    d['E']=np.cos(de)*np.sin(ra-a)/s*R+d.pmra.fillna(0)*t+pl*pe; d['N']=(np.cos(dd)*np.sin(de)-np.sin(dd)*np.cos(de)*np.cos(ra-a))/s*R+d.pmdec.fillna(0)*t+pl*pn
    d['good']=d.pmra.notna()&(d.ruwe<1.4); return d
def strips(img):
    """row ranges of the illuminated strips from the median profile"""
    p=np.median(img[:,500:3500],1); bg=np.median(p[p>600]); on=p>0.9*bg
    r=np.where(np.diff(np.r_[0,on.astype(int),0]))[0].reshape(-1,2); return [tuple(q) for q in r if q[1]-q[0]>50],bg
def detect(f):
    h=fits.open(f)[0]; d=h.data.astype(float); S,bg=strips(d); out=[]
    for k,(a,b) in enumerate(S[:10]):
        im=np.ascontiguousarray(d[a+4:b-4,385:3700]); B=sep.Background(im,bw=64,bh=32); o=sep.extract(im-B.back(),4,err=B.globalrms,minarea=9)
        for q in o: out.append((k,q['x']+385,q['y']+a+4,q['flux'],q['peak'],q['flag'],min(q['y'],b-a-8-q['y'])))
    return h.header,S,bg,np.array(out)
def pattern(P,Q,scale,rots,par,tol=8):
    """best rotation/shift matching pixel points P (bright) to sky Q (mas) ; returns the affine start"""
    best=(0,)
    for th in rots:
        c,s=np.cos(th),np.sin(th); X=np.c_[(P[:,0]*c-P[:,1]*s)*par,P[:,0]*s+P[:,1]*c]*scale
        D=(Q[:,None]-X[None]).reshape(-1,2); b=np.round(D/tol/scale).astype(int); u,n=np.unique(b,axis=0,return_counts=True); i=n.argmax()
        if n[i]>best[0]: best=(n[i],th,par,D[(b==u[i]).all(1)].mean(0),np.sort(n)[-3:])
    return best
def design(x,y,n):
    x,y=x/1000,y/1000; return np.array([x**i*y**j for i in range(n+1) for j in range(n+1-i)]).T
def match(o,beam,th=np.radians(120),par=-1):
    t=o[(o[:,0]%2==beam)&(o[:,3]>2e3)]; b=t[np.argsort(-t[:,3])][:120]; P=b[:,1:3]-[2048,1000]; g=G[(G.phot_g_mean_mag<17.2)&(abs(G.E)<3e5)&(abs(G.N)<3e5)]
    m=pattern(P,g[['E','N']].values,126.,th+np.radians(np.arange(-1.5,1.6,.1)),par,tol=6); 
    c,s=np.cos(m[1]),np.sin(m[1]); X0=np.c_[(P[:,0]*c-P[:,1]*s)*par,P[:,0]*s+P[:,1]*c]*126+m[3]
    T=cKDTree(g[['E','N']].values); A=None
    for it,(tol,n) in enumerate([(900,1),(500,1),(300,1),(200,2),(120,3),(80,3)]):
        if it: X0=design(P[:,0],P[:,1],n0)@A
        if it==3:   # all stars from here
            P=t[:,1:3]-[2048,1000]; X0=design(P[:,0],P[:,1],n0)@A; g=G[(G.phot_g_mean_mag<20.5)&(abs(G.E)<3e5)&(abs(G.N)<3e5)]; T=cKDTree(g[['E','N']].values); b=t
        d,i=T.query(X0); k=d<tol; A=np.linalg.lstsq(design(P[k,0],P[k,1],n),g[['E','N']].values[i[k]],rcond=None)[0]; n0=n
    return A,n,g.index.values[i[k]],b[k]
R=22
def run(f):
    H,S,bg,o=detect(f); d=fits.getdata(f).astype(float); W=np.zeros_like(d); D=np.zeros_like(d)
    for a,b in S[:10]:
        im=np.ascontiguousarray(d[a+3:b-3,380:3710]); B=sep.Background(im,mask=im>1.15*np.median(im),bw=80,bh=40); D[a+3:b-3,380:3710]=im-B.back(); W[a+3:b-3,380:3710]=1/(3.**2+np.clip(im-180,1,None)/1.25)
    ref=[]
    for beam in (0,1):
        A,n,ig,b=match(o,beam)
        for i,q in zip(ig,b): ref.append((i,beam,*q))
    ref=np.array(ref); allp=o[:,1:4].copy(); T=cKDTree(allp[:,:2]); out=[]; psfs=[]
    gy,gx=np.mgrid[-R:R+1,-R:R+1].astype(float)
    pos={}
    for beam in (0,1):
        # PSF from isolated stars, native pixels, iterated
        s=[(q[3],q[4],q[5]) for q in ref if q[1]==beam and 4e5<q[5]<2e7 and q[7]==0*q[7]+q[7] and q[8]>24 and 420<q[3]<3670]
        s=[q for q in s if D[int(q[1])-3:int(q[1])+4,int(q[0])-3:int(q[0])+4].max()<52000]
        iso=[q for q in s if all(allp[j,2]<0.004*q[2] or np.hypot(*(allp[j,:2]-q[:2]))<2 for j in T.query_ball_point(q[:2],48))]
        P=np.array([q[:2] for q in iso]); F=np.array([q[2] for q in iso]); psf=None
        for it in range(6):
            C=[]
            for (x,y),fl in zip(P,F):
                C.append(map_coordinates(D,[gy+y,gx+x],order=3)/fl)
            C=np.array(C); m=np.median(C,0); r=(gx**2+gy**2)<R*R; w=1/np.sqrt(np.median((C-m)**2,0)+1e-12)
            m=m/m[r].sum(); 
            # keep the centroid of the model fixed at the middle (Gaussian-weighted)
            g=np.exp(-(gx**2+gy**2)/2/5.5**2); 
            for _ in range(10):
                cx,cy=(m*g*gx).sum()/(m*g).sum(),(m*g*gy).sum()/(m*g).sum(); m=ndshift(m,(-cy,-cx),order=3,mode='nearest')
            psf=m; NP=[]; NF=[]
            for (x,y),fl in zip(P,F):
                p=fitstars(D,W,psf,[(x,y,fl)],9); NP.append(p[0][:2]); NF.append(p[0][2])
            P,F=np.array(NP),np.array(NF)
        psfs.append((psf,len(iso)))
        for q in ref[ref[:,1]==beam]:
            x,y,fl=q[3:6]
            if fl<3e4 or q[8]<9 or not(405<x<3690): continue
            nb=[(allp[j,0],allp[j,1],allp[j,2]) for j in T.query_ball_point((x,y),30) if np.hypot(allp[j,0]-x,allp[j,1]-y)>3 and allp[j,2]>.002*fl]
            p=fitstars(D,W,psf,[(x,y,fl)]+nb,11); a,b=[(a,b) for a,b in S if a<=y<=b][0]
            pk=D[int(y)-3:int(y)+4,int(x)-3:int(x)+4].max(); out.append((int(q[0]),beam,*p[0][:3],p[1],min(y-a,b-y),pk,len(nb),p[2]))
    return f,H['MJD-OBS'],np.array(out),psfs
def fitstars(D,W,psf,st,rad):
    """joint fit of stars with a common PSF and local background; returns first star (x,y,flux), chi2/dof, error"""
    st=[list(q) for q in st]; x0,y0=st[0][:2]; X,Y=int(round(x0)),int(round(y0)); r=rad; ys,xs=np.mgrid[Y-r:Y+r+1,X-r:X+r+1]; ok=((xs-x0)**2+(ys-y0)**2<=rad*rad)
    for q in st[1:]: ok|=(xs-q[0])**2+(ys-q[1])**2<16
    ys,xs=ys[ok],xs[ok]; y=D[ys,xs]; w=np.sqrt(W[ys,xs]); G=np.gradient(psf)
    for it in range(12):
        cols=[]; mod=0
        for q in st:
            c=[ys-q[1]+R,xs-q[0]+R]; m=map_coordinates(psf,c,order=3,cval=0); cols+=[m,-q[2]*map_coordinates(G[1],c,order=3,cval=0),-q[2]*map_coordinates(G[0],c,order=3,cval=0)]
        A=np.array(cols+[np.ones(len(y))]).T; N=len(st)
        res=y-sum(q[2]*cols[3*i] for i,q in enumerate(st)); Aw=A*w[:,None]; C=np.linalg.pinv(Aw.T@Aw); p=C@(Aw.T@(res*w))
        for i,q in enumerate(st):
            q[2]=max(q[2]+p[3*i],1); q[0]+=np.clip(p[3*i+1],-1,1); q[1]+=np.clip(p[3*i+2],-1,1)
        if np.abs(p[1:3]).max()<1e-4: break
    r=(res-A@p)*w; return st[0],(r@r)/max(len(y)-len(p),1),np.sqrt(C[1,1])
# one mean place per star: every image and beam is mapped on Gaia with a cubic polynomial, then averaged
def table(gmax=18.6,rad=1700):
    rows={}
    for im,(f,t,o,ps) in enumerate(Rr):
        for beam in (0,1):
            q=o[o[:,1]==beam]; i=q[:,0].astype(int); x,y=q[:,2]-2027.5,q[:,3]-(173.4 if beam==0 else 355.); k=(np.hypot(x,y)<rad)&(gm[i]<gmax)&(gm[i]>14)&(q[:,6]>10)&(q[:,7]<55000)
            q,i,x,y=q[k],i[k],x[k],y[k]; B=G[['E','N']].values[i]; A=design(x,y,3); u=G.good.values[i]&(gid[i]!=STAR)&(gid[i]!=DWARF); s=np.hypot(3,q[:,9]*240)
            for _ in range(6):
                p=np.linalg.lstsq(A[u]/s[u,None],B[u]/s[u,None],rcond=None)[0]; r=B-A@p; u=u&(np.abs(r).max(1)<25)
            for j in range(len(i)): rows.setdefault(i[j],[]).append((im,beam,*r[j],q[j,9]*126,x[j],y[j]))
    T=[]
    for i,v in rows.items():
        v=np.array(v)
        if len(v)>=6: T.append((i,*v[:,2:4].mean(0),*(v[:,2:4].std(0,ddof=1)/np.sqrt(len(v)/2)),v[:,5].mean()*.126,v[:,6].mean()*.126,len(v)))
    return np.array(T)
def gp(tr,te,amp,L,s0):
    """trend: constant, slopes, second order, colour; plus Gaussian process"""
    H=lambda k:np.c_[design(X[k,0]*8,X[k,1]*8,2),c[k]]
    D=lambda a,b:amp**2*np.exp(-((X[a][:,None]-X[b][None])**2).sum(2)/2/L**2)
    se=np.hypot(np.hypot(s0,ge[tr]),np.clip(T[tr,3:5].mean(1),.3,None)); K=D(tr,tr)+np.diag(se**2); Ki=np.linalg.inv(K); h=H(tr); C=np.linalg.inv(h.T@Ki@h+np.eye(h.shape[1])*1e-8); b=C@h.T@Ki@Y[tr]
    k=D(te,tr); R=H(te)-k@Ki@h; return H(te)@b+k@Ki@(Y[tr]-h@b), np.sqrt(amp**2-np.einsum('ij,jk,ik->i',k,Ki,k)+np.einsum('ij,jk,ik->i',R,C,R)+s0**2)
def loo(p):
    a,L,s=p; P=np.array([np.r_[gp(F[F!=k],[k],a,L,s)[0][0],gp(F[F!=k],[k],a,L,s)[1][0]] for k in test]); return Y[test]-P[:,:2],P[:,2]
if __name__=='__main__':
    download(); G=gaia_at(YEAR); gid=G.source_id.values; col=G.bp_rp.fillna(1.2).values; gm=G.phot_g_mean_mag.values; g0=G.parallax_error.fillna(2).values
    with ProcessPoolExecutor(4) as p: Rr=list(p.map(run,[f'eso/{f}.fits' for f in FRAMES]))
    T=table(); i=T[:,0].astype(int); X=T[:,5:7]; Y=T[:,1:3]; c=col[i]-1.
    ge=np.hypot(g0[i],5.46*np.interp(gm[i],[13,15,16,17,18,19],[.012,.014,.018,.028,.05,.1])); tgt=np.isin(gid[i],[STAR,DWARF])
    F=np.where(~tgt&G.good.values[i]&(np.abs(Y).max(1)<25))[0]; test=[k for k in F if 15<gm[i[k]]<17.8 and np.hypot(*X[k])<150]
    best=None
    for q in [(0,15,s) for s in (.7,1.5,2.5)]+[(a,L,s) for a in (2,4,8) for L in (15,25,40,70) for s in (.7,1.5,2.5)]:
        r,e=loo(q); lp=(-.5*(r/e[:,None])**2-np.log(e[:,None])).sum()
        if best is None or lp>best[0]: best=(lp,*q,r.std(0))
    print(f'{len(F)} reference stars; {len(test)} left out one at a time: scatter {best[4][0]:.1f} mas east, {best[4][1]:.1f} mas north (settings {best[1:4]})')
    for s,n in ((STAR,'background star'),(DWARF,'white dwarf')):
        k=np.where(gid[i]==s)[0]; m,e=gp(F,k,*best[1:4]); d=(Y[k]-m)[0]; print(f'{n}: measured minus Gaia path {d[0]:+.1f} east, {d[1]:+.1f} north, +- {e[0]:.1f} mas')
