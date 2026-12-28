"""Blind search for star streams in Gaia DR4 alone, after 'Wayfinding' (Ferguson & Shipp 2026, arXiv 2612.11672), with one threshold for everything.
Pieces of sky (HEALPix 16) x nine distances -> peaks of motion (z>5, 8 or more extra stars) -> groups of neighboring pieces -> best strip on the sky -> strength S.
Motions are used in a turned frame whose poles lie in the Milky Way's band, because east and north turn quickly near the celestial pole.
usage: python search.py FOLDER [N]    FOLDER holds g<number>.csv, written by gaia_tile.py: about 40 neighboring pieces of sky, 25 degrees across
prints the tracks, their shape, and how many tracks turn up in N skies with shuffled motions (default 6). Needs numpy, scipy, astropy, astropy_healpix.
Two things to set first (environment): SFD_DIR, folder with SFD_dust_4096_ngp.fits and SFD_dust_4096_sgp.fits (dust maps of Schlegel, Finkbeiner & Davis 1998);
CUT_LIST, a CSV with the columns name, ra, dec, rhalf (arcminutes), least (degrees): star clusters and dwarf galaxies to cut out, for example from the Local Volume Database (Pace 2024).
Without them the program says so and goes on without that step. demo.py runs everything on an invented sky, without any data."""
import numpy as np,csv,glob,os,sys,time
from scipy.signal import fftconvolve
from scipy.stats import poisson,norm
from astropy_healpix import HEALPix
import astropy.units as u
HERE=os.path.dirname(os.path.abspath(__file__)); D2R=np.pi/180
H=HEALPix(16,order='nested'); DMS=np.arange(14.5,18.51,.5); THR=9.; AP=.35
SFD=os.environ.get('SFD_DIR',''); CUT=os.environ.get('CUT_LIST','')
MB=np.array([-2.5,-1.5,-.75,-.25,.25,.75,1.25,1.75,2.25,2.75,3.25,3.75,4.25,4.75,5.25,5.75,6.25])
CB=np.array([1.45,1.22,1.10,1.06,1.02,.967,.948,.924,.90,.851,.70,.633,.64,.67,.712,.80,.90])
def vec(l,b): l,b=np.asarray(l)*D2R,np.asarray(b)*D2R; return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
def lonlat(v): return np.degrees(np.arctan2(v[1],v[0]))%360,np.degrees(np.arcsin(np.clip(v[2],-1,1)))
GAL=np.array([[-0.0548755604162154,-0.8734370902348850,-0.4838350155487132],[0.4941094278755837,-0.4448296299600112,0.7469822444972189],[-0.8676661490190047,-0.1980763734312015,0.4559837761750669]])
_p=GAL.T@vec(30.,0.); _x=np.cross(_p,[0,0,1.]); _x/=np.linalg.norm(_x); PF=np.array([_x,np.cross(_p,_x),_p])   # the turned frame, rows = its axes
def basis(v):
    """east and north at the places v (celestial)"""
    r=np.hypot(v[0],v[1]); r=np.maximum(r,1e-9); e=np.array([-v[1]/r,v[0]/r,0*r]); return e,np.array([-v[2]*e[1],v[2]*e[0],v[0]*e[1]-v[1]*e[0]])
def turn(v,pa,pd,M):
    """motions (east, north) -> components east', north' in the frame with axes M"""
    e,n=basis(v); m=M@(pa*e+pd*n); w=M@v; e2,n2=basis(w); return (m*e2).sum(0),(m*n2).sum(0)
def back(v,p1,p2,M):
    w=M@v; e2,n2=basis(w); m=M.T@(p1*e2+p2*n2); e,n=basis(v); return (m*e).sum(0),(m*n).sum(0)
def dust(v):
    if not SFD: print('no SFD_DIR: colors are not corrected for dust',file=sys.stderr); return np.zeros(v.shape[1])
    from astropy.io import fits
    l,b=lonlat(GAL@v); out=np.zeros(len(l))
    for s,k in (('ngp',b>=0),('sgp',b<0)):
        if not k.any(): continue
        g=1 if s=='ngp' else -1; im=fits.open(f'{SFD}/SFD_dust_4096_{s}.fits',memmap=True)[0].data; q=2048*np.sqrt(1-g*np.sin(b[k]*D2R)); X=np.clip(np.round(q*np.cos(l[k]*D2R)+2047.5).astype(int),0,4095); Y=np.clip(np.round(-g*q*np.sin(l[k]*D2R)+2047.5).astype(int),0,4095); out[k]=im[Y,X]
    return out
def objects():
    """star clusters and dwarf galaxies to cut out: place, radius"""
    L=[]
    if not CUT: print('no CUT_LIST: star clusters and dwarf galaxies stay in',file=sys.stderr)
    for q in csv.DictReader(open(CUT)) if CUT else []:       # we used at least 0.6 degrees for the clusters of Harris and the dwarfs, 0.4 for clusters found later
        try: rh=float(q['rhalf'] or 1)
        except ValueError: rh=1.
        L.append((q['name'],float(q['ra']),float(q['dec']),min(max(float(q['least']),3*rh/60),3.)))
    L+=[('M31',10.68,41.27,2.8),('M33',23.46,30.66,.9)]
    return L
def load(d,cache=True):
    c=d.rstrip('/')+'.npz'
    if not(cache and os.path.exists(c)):
        A,T=[],[]
        for f in sorted(glob.glob(d+'/g[0-9]*.csv')):
            a=np.genfromtxt(f,delimiter=',',skip_header=1,dtype='f8',filling_values=np.nan); a=a[np.isfinite(a[:,8])&np.isfinite(a[:,2])]; A.append(a); T.append(np.full(len(a),int(os.path.basename(f)[1:-4])))
        A=np.concatenate(A); T=np.concatenate(T); v=vec(A[:,0],A[:,1]); E=dust(v); keep=E<.35
        for n,r,de,s in objects(): keep&=(vec(r,de)@v)<np.cos(s*D2R)
        p1,p2=turn(v,A[:,2],A[:,3],PF)
        np.savez(c,v=v[:,keep].astype('f4'),T=T[keep].astype('i4'),m=np.array([p1,p2])[:,keep].astype('f4'),G=(A[:,7]-2.6*E)[keep].astype('f4'),c=(A[:,8]-1.34*E)[keep].astype('f4'),g=A[keep,7].astype('f4'),e=np.maximum(A[:,4],A[:,5])[keep].astype('f4'))
    Z=np.load(c); return {k:Z[k] for k in Z.files}
def iso(G,c,dm,w=.1):
    e=np.where(G>18,.02*10**(.32*(np.minimum(G,21)-18)),.02); M=G-dm
    return ((abs(c-np.interp(M,MB,CB))<np.hypot(w,e))&(M>-2.5)&(M<6.2))|((c<.25)&(c>-.4)&(abs(M-.5)<.35))
# ---- maps of motion
B=.05; ED=np.linspace(-9.6,9.6,385); CT=(ED[1:]+ED[:-1])/2; IX=np.arange(32,353,2); GR=CT[IX]      # the grid of 0.1 over +-8
_q=np.arange(-34,35)*B; _R=np.hypot(*np.meshgrid(_q,_q)); DISK=(_R<=AP).astype('f4'); ANN=((_R>=.8)&(_R<=1.6)).astype('f4')
def two(p,q):
    """stars in the circle and in the ring around it, for every point of the grid"""
    h=np.histogram2d(p,q,bins=[ED,ED])[0].astype('f4'); return np.array([np.maximum(fftconvolve(h,k,mode='same')[np.ix_(IX,IX)],0) for k in (DISK,ANN)],'f4')
def zmap(on,ring):
    n,an=on; b,ab=ring; s=np.where(ab>0,an/np.maximum(ab,1e-6),0); e=n-s*b
    v=s*b+s*s*b+(s*b)**2*(1/np.maximum(an,1)+1/np.maximum(ab,1))+(.05*s*b)**2
    return e/np.sqrt(np.maximum(v,1.)),e
def peaks(z,e,lim=5.,mn=8.):
    z=np.where(e>=mn,z,0).copy(); L=[]
    while len(L)<60:
        i=int(np.argmax(z)); a,b=divmod(i,z.shape[1])
        if z[a,b]<=lim: break
        L.append((float(z[a,b]),float(GR[a]),float(GR[b]))); z[max(a-7,0):a+8,max(b-7,0):b+8]=0
    return L
class Field:
    def __init__(s,S,want=None):
        s.S=S; s.t=np.unique(S['T']); a,d=H.healpix_to_lonlat(s.t); s.c=vec(a.deg,d.deg); s.sel={d:iso(S['G'],S['c'],d) for d in DMS}
        sp=np.degrees(np.arccos(np.clip(s.c.T@s.c,-1,1))); s.sp=sp; s.ring=(sp>4.5)&(sp<12.5); s.want=np.ones(len(s.t),bool) if want is None else np.isin(s.t,want)
        o=np.argsort(S['T'],kind='stable'); assert (np.diff(S['T'][o])>=0).all(); s.o=o; s.lo=np.searchsorted(S['T'][o],s.t); s.hi=np.searchsorted(S['T'][o],s.t,side='right')
    def maps(s,m,dm):
        K=s.sel[dm]; out=np.zeros((len(s.t),2,len(IX),len(IX)),'f4')
        for i in range(len(s.t)):
            j=s.o[s.lo[i]:s.hi[i]]; j=j[K[j]]; out[i]=two(m[0,j],m[1,j])
        return out
    def detect(s,m,keep=None):
        L=[]
        for dm in DMS:
            C=s.maps(m,dm)
            if keep is not None: keep[dm]=C
            for i in np.flatnonzero(s.want):
                if s.ring[i].sum()<6: continue
                z,e=zmap(C[i],C[s.ring[i]].sum(0)); L+=[(i,dm)+p for p in peaks(z,e) if not(dm>=17 and np.hypot(p[1],p[2])<.4)]
        return L
    def groups(s,L,f=1.,lev=0):
        """joins neighboring tiles with like motion; very large groups are split again"""
        if not L: return []
        A=np.array([[x[0],x[1],x[3],x[4]] for x in L]); I=A[:,0].astype(int); n=len(L); lab=np.full(n,-1); G=[]
        for k in range(n):
            if lab[k]>=0: continue
            q=[k]; lab[k]=len(G); mem=[]
            while q:
                j=q.pop(); mem.append(j); d=s.sp[I[j],I]; r=np.hypot(A[:,2]-A[j,2],A[:,3]-A[j,3]); w=np.flatnonzero((lab<0)&(d<5.5)&(r<f*(.25+.04*d))&(abs(A[:,1]-A[j,1])<1.1)); lab[w]=lab[k]; q+=list(w)
            G.append([L[j] for j in mem])
        out=[]
        for g in G: out+=s.groups(g,f*.6,lev+1) if len({x[0] for x in g})>30 and lev<3 else [g]
        return out
def strength(n,b,al):
    """b = expected from beside; al = share of the areas"""
    S=(n-b)/np.sqrt(np.maximum(b+b*al+(.05*b)**2,1.)); 
    return np.where(n<60,np.minimum(S,norm.isf(np.clip(poisson.sf(n-1,np.maximum(b,.05)),1e-300,1))),S)
WID=np.array([.25,.5,.75,1.]); ANG=np.arange(0,180,15.)*D2R; OFF=np.arange(-1.6,1.61,.4); GRID=[(p,q) for p in np.arange(-4,5)*.05 for q in np.arange(-2,3)*.04]; SH=np.array([(1.1*np.cos(a),1.1*np.sin(a)) for a in np.arange(6)*np.pi/3])
class Tracker:
    def __init__(s,F,seed=1): s.F=F; s.S=F.S; s.rng=np.random.default_rng(seed)
    def near(s,c,dm):
        k=np.flatnonzero(s.F.sel[dm]&((c@s.S['v'])>np.cos(16*D2R))); return k
    def go(s,m,c,dm,p,cache={}):
        """best strip near the place c with the motion p (turned frame); returns None or the track"""
        v=s.S['v']; k=s.near(c,dm); v=v[:,k]
        # motions carried to the frame of c: turn by the angle between the frames along the great circle to c
        w=PF@v; w0=PF@c; e,n=basis(w); e0,n0=basis(w0); g=np.cross(w0,w.T).T; g/=np.maximum(np.linalg.norm(g,axis=0),1e-9)   # normal of the great circle c -> star
        f1=np.cross(g.T,w0).T; f2=np.cross(g.T,w.T).T                                                                     # tangents along it at c and at the star
        A0=np.arctan2(n0@f1,e0@f1); A1=np.arctan2((n*f2).sum(0),(e*f2).sum(0)); t=A0-A1; co,si=np.cos(t),np.sin(t)
        M=np.array([co*m[0,k]-si*m[1,k],si*m[0,k]+co*m[1,k]])-np.array(p)[:,None]
        x,y,zc=e0@w,n0@w,w0@w; r=np.hypot(M[0],M[1]); on=np.flatnonzero(r<AP); sub=s.rng.random(len(k))<min(1,15000/len(k)); fr=sub.mean()
        best=(-9,); is_=np.flatnonzero(sub); xo,yo,zo,xs,ys,zs=x[on],y[on],zc[on],x[is_],y[is_],zc[is_]
        for a in ANG:
            ca,sa=np.cos(a),np.sin(a); Xs=np.degrees(np.arctan2(ca*xs+sa*ys,zs)); Ys=np.degrees(np.arcsin(np.clip(-sa*xs+ca*ys,-1,1))); Xo=np.degrees(np.arctan2(ca*xo+sa*yo,zo)); Yo=np.degrees(np.arcsin(np.clip(-sa*xo+ca*yo,-1,1)))
            for L in (5.,9.):
                hs=np.histogram(Ys[abs(Xs)<L],280,(-7,7))[0]/fr; ho=np.histogram(Yo[abs(Xo)<L],280,(-7,7))[0]
                cs,co_=np.r_[0,np.cumsum(hs)],np.r_[0,np.cumsum(ho)]; at=lambda c_,q:c_[np.clip(np.round((q+7)/.05).astype(int),0,280)]
                o,ww=OFF[:,None],WID[None]; g_=np.maximum(2,2*ww+.5); O=lambda c_:at(c_,o+ww)-at(c_,o-ww); Q=lambda c_:(at(c_,o-g_)-at(c_,o-5))+(at(c_,o+5)-at(c_,o+g_))
                al=O(cs)/np.maximum(Q(cs),1); n_,b_=O(co_),(Q(co_)+1)*al; q=strength(n_,b_,al); i,j=np.unravel_index(np.argmax(q),q.shape)
                if q[i,j]>best[0]: best=(float(q[i,j]),a,L,float(OFF[i]),float(WID[j]))
        if best[0]<4.5: return None
        # second round: turn a little, bend the motion, change the length, then slide
        S0,a,L,o,w_=best; b2=(-9,); WL=[(-L,L),(-1.6*L,L),(-L,1.6*L),(-1.6*L,1.6*L)]; wd=np.flatnonzero(r<2.6); wd=wd[abs(np.degrees(np.arcsin(np.clip(-np.sin(a)*x[wd]+np.cos(a)*y[wd],-1,1)))-o)<7.5]
        rf=np.flatnonzero(sub); rf=rf[abs(np.degrees(np.arcsin(np.clip(-np.sin(a)*x[rf]+np.cos(a)*y[rf],-1,1)))-o)<7.5]
        def grid(k,b,o):
            ca,sa=np.cos(b),np.sin(b); X=np.degrees(np.arctan2(ca*x[k]+sa*y[k],zc[k])); Y=abs(np.degrees(np.arcsin(np.clip(-sa*x[k]+ca*y[k],-1,1)))-o)[:,None]
            return X,np.array([(X>q[0])&(X<q[1]) for q in WL],'f4'),(Y<WID).astype('f4'),((Y>np.maximum(2,2*WID+.5))&(Y<5)).astype('f4')
        def scan(b,o,GG):
            nonlocal b2
            _,W,I,J=grid(rf,b,o); A_=(W@I)/np.maximum(W@J,1); X,W,I,J=grid(wd,b,o); ca,sa=np.cos(b),np.sin(b); Ma,Mb=ca*M[0,wd]+sa*M[1,wd],-sa*M[0,wd]+ca*M[1,wd]      # along and across; near streams change by up to 0.2 mas/yr a degree along themselves
            for g1,g2 in GG:
                h=(Ma-g1*X)**2+(Mb-g2*X)**2<AP*AP; n_=W[:,h]@I[h]; f_=W[:,h]@J[h]; q=strength(n_,(f_+1)*A_,A_); u_=int(np.argmax(q)); e_,j=divmod(u_,4)
                if q[e_,j]>b2[0]: b2=(float(q[e_,j]),b,o,float(WID[j]),WL[e_],g1,g2,float(n_[e_,j]-f_[e_,j]*A_[e_,j]),float(A_[e_,j]))
        for da in (-7.5,0,7.5): scan(a+da*D2R,o,GRID)
        for d in (-.2,.2): scan(b2[1],b2[2]+d,[(b2[5],b2[6])])
        S1,a,o,w_,q_,g1,g2,ex,A_=b2; g1,g2=float(g1),float(g2); ca,sa=np.cos(a),np.sin(a); X=np.degrees(np.arctan2(ca*x+sa*y,zc)); Y=np.degrees(np.arcsin(np.clip(-sa*x+ca*y,-1,1)))-o; X_=(X>q_[0])&(X<q_[1]); I=(abs(Y)<w_)&X_; J=(abs(Y)>max(2,2*w_+.5))&(abs(Y)<5)&X_
        # the same strip without the tile in which the clump was noticed: this part had no say in the choice of the place
        yo=np.degrees(np.arcsin(np.clip(-sa*x+ca*y,-1,1)))-o; far=abs(X)>2.2; h=np.hypot(ca*M[0]+sa*M[1]-g1*X,-sa*M[0]+ca*M[1]-g2*X)<AP
        Af=(I&far&sub).sum()/max((J&far&sub).sum(),1); So=float(strength(np.array([(h&I&far).sum()]),np.array([((h&J&far).sum()+1)*Af]),Af)[0])
        nul=[]; Pa,Pb=ca*M[0]+sa*M[1],-sa*M[0]+ca*M[1]
        for q in SH: t=np.hypot(Pa-g1*X-q[0],Pb-g2*X-q[1])<AP; f_=(t&J).sum()*A_; nul.append(float(strength(np.array([(t&I).sum()]),np.array([f_+A_]),A_)[0]))
        nl,nr_=(J&(Y<0)).sum(),(J&(Y>0)).sum(); asy=abs(nl-nr_)/max(nl+nr_,1)
        ph=np.linspace(q_[0],q_[1],21); X3=np.cos(o*D2R)*np.cos(ph*D2R)*w0[:,None]+np.cos(o*D2R)*np.sin(ph*D2R)*(ca*e0+sa*n0)[:,None]+np.sin(o*D2R)*(-sa*e0+ca*n0)[:,None]
        return dict(S=S1,So=So,S0=max(nul),ex=ex,asy=float(asy),w=w_,len=q_[1]-q_[0],dm=float(dm),p=(float(p[0]),float(p[1])),grad=(g1,g2),c=c,track=PF.T@X3,on=k[I&(h)],off=k[J&(h)],al=A_)
OUT=5.      # THR: strength of the whole strip; OUT: strength of the part outside the tile where the clump was noticed
def good(t,thr): return t is not None and t['S']>=thr and t['So']>=OUT and t['S']-t['S0']>=2 and t['S0']<5 and t['ex']>=10 and t['asy']<.6
def tracks(F,m,G,tr=None,thr=5.):
    tr=tr or Tracker(F); out=[]
    for g in G:
        g=sorted(g,key=lambda x:-x[2]); use=[]
        for x in g:
            if all(F.sp[x[0],y[0]]>7 for y in use): use.append(x)
            if len(use)==3: break
        b=None
        for x in use:
            t=tr.go(m,F.c[:,x[0]],x[1],(x[3],x[4]))
            if t is not None and (b is None or t['S']>b['S']): b=t
        if b is not None and b['S']>=thr: b['tiles']=len({x[0] for x in g}); b['z']=g[0][2]; out.append(b)
    out.sort(key=lambda t:-t['S']); K=[]
    for t in out:      # the same strip found twice
        if not any(np.hypot(t['p'][0]-q['p'][0],t['p'][1]-q['p'][1])<.7 and ((t['track'].T@q['track']).max(1)>np.cos(1.5*D2R)).mean()>.3 for q in K): K.append(t)
    return K
def exchange(S,rng,ns):
    """motions (with their errors) swapped among stars of the same half magnitude in the same large pixel (29 degrees: ns=2, 7 degrees: ns=8)"""
    q=S['T']//((16//ns)**2); k=q.astype('i8')*1000+np.floor(S['g']*2).astype(int); o=np.lexsort((rng.random(len(k)),k)); o0=np.argsort(k,kind='stable'); m=S['m'].copy(); m[:,o0]=S['m'][:,o]; return m
# ---- shape: a thin strip, or a piece of a wide cloud or a clump?
ED2=np.array([0,.5,1,2,3,5,8,12.]); THIN,WIDE,SHORT=.08,.15,.70
def frame(S,F,t,reach=16.):
    v=S['v']; c=t['c']; k=np.flatnonzero(F.sel[t['dm']]&((c@v)>np.cos(reach*D2R))); v=v[:,k]; w=PF@v; w0=PF@c; e,n=basis(w); e0,n0=basis(w0); g=np.cross(w0,w.T).T; g/=np.maximum(np.linalg.norm(g,axis=0),1e-9)
    f1=np.cross(g.T,w0).T; f2=np.cross(g.T,w.T).T; A=np.arctan2(n0@f1,e0@f1)-np.arctan2((n*f2).sum(0),(e*f2).sum(0)); co,si=np.cos(A),np.sin(A); m=S['m'][:,k]; M=np.array([co*m[0]-si*m[1],si*m[0]+co*m[1]])-np.array(t['p'])[:,None]
    q=PF@t['track']; qx,qy,qz=e0@q,n0@q,w0@q; d=np.array([qx[-1]-qx[0],qy[-1]-qy[0]]); ca,sa=d/np.hypot(*d); f=lambda a,b,z:(np.degrees(np.arctan2(ca*a+sa*b,z)),np.degrees(np.arcsin(np.clip(-sa*a+ca*b,-1,1))))
    X,Y=f(e0@w,n0@w,w0@w); Xq,Yq=f(qx,qy,qz); o=Yq.mean(); u,z=ca*M[0]+sa*M[1],-sa*M[0]+ca*M[1]; h=np.hypot(u-t['grad'][0]*X,z-t['grad'][1]*X)<AP; I=(X>Xq.min())&(X<Xq.max()); return X[I],Y[I]-o,h[I],abs(Yq-o).max()
def profile(S,F,t):
    X,Y,h,_=frame(S,F,t); a=np.histogram(abs(Y[h]),ED2)[0].astype(float); b=np.histogram(abs(Y),ED2)[0].astype(float); return a,b
def width(S,F,t):
    """excess per degree at 2 to 5 degrees from the middle, divided by the excess per degree in the innermost degree; beside = 5 to 12 degrees"""
    a,b=profile(S,F,t); far=a[-2:].sum()/max(b[-2:].sum(),1); ex=a-b*far; return float(ex[(ED2[:-1]>=2)&(ED2[:-1]<5)].sum()/3/max(ex[0]/.5,1e-9))
def share(S,F,t):
    """largest part of the extra stars that lies in one piece of 4 degrees of the strip"""
    X,Y,h,_=frame(S,F,t); lo,hi=X.min(),X.max(); e=np.arange(0,hi-lo+.25,.25); w=max(t['w'],.5); I=abs(Y)<w; J=(abs(Y)>max(2,2*t['w']+.5))&(abs(Y)<5); al=I.sum()/max(J.sum(),1); a=np.histogram(X[h&I]-lo,e)[0]-np.full(len(e)-1,(h&J).sum()*al/(len(e)-1)); c=np.r_[0,np.cumsum(a)]
    return float((c[16:]-c[:-16]).max()/max(c[-1],1e-9)) if len(c)>16 else 1.
def loaded(F,t):
    """part of the sky 5 to 12 degrees beside the strip that is on our disk"""
    v=t['track']; w=np.linalg.svd(v@v.T)[0][:,2]; q=[]
    for d in np.r_[-np.arange(5.5,12),np.arange(5.5,12)]*D2R: q.append(np.cos(d)*v+np.sin(d)*w[:,None])
    return float(np.isin(np.asarray(H.lonlat_to_healpix(*(z*u.deg for z in lonlat(np.concatenate(q,1))))),F.t).mean())
def form(S,F,t):
    if loaded(F,t)<.5: return None,None,'cannot be judged'
    w,l=width(S,F,t),share(S,F,t); return w,l,'wide' if w>WIDE else 'middle' if w>THIN else 'short' if l>SHORT else 'thin'
# ---- all together
def search(S,m=None):
    """all tracks that pass, strongest first; m = other motions, for example shuffled ones"""
    F=Field(S); m=S['m'] if m is None else m; return F,[t for t in tracks(F,m,F.groups(F.detect(m))) if good(t,THR)]
def show(S,F,t):
    a,d=lonlat(t['track'][:,[0,10,20]]); pa,pd=back(t['c'][:,None],np.array([t['p'][0]]),np.array([t['p'][1]]),PF); w,l,f=form(S,F,t)
    print(f"strength {t['S']:5.1f} | {t['ex']:4.0f} extra stars | middle {a[1]:6.1f} {d[1]:+5.1f}, ends {a[0]:6.1f} {d[0]:+5.1f} and {a[2]:6.1f} {d[2]:+5.1f} | motion {pa[0]:+.2f} {pd[0]:+.2f} mas/yr | {10**(t['dm']/5-2):4.1f} kpc | shape: {f}"+(f" (beside/middle {w:.2f}, in 4 degrees {l:.2f})" if w is not None else ''))
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    S=load(sys.argv[1]); print(len(S['T']),'stars in',len(np.unique(S['T'])),'pieces of sky'); F,X=search(S); print(len(X),'tracks'); [show(S,F,t) for t in X]
    n=int(sys.argv[2]) if len(sys.argv)>2 else 6; c=[len(search(S,exchange(S,np.random.default_rng(i),8))[1]) for i in range(n)]; print('tracks in shuffled skies:',c)
