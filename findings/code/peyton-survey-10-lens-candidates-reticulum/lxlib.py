"""Peyton Survey X: takes the red light of a galaxy off its bluer picture and looks for bent arcs in what is left.
R: Roman F146, V: Euclid VIS, both on Roman's pixel grid (0.055 arcseconds)."""
import numpy as np, cv2
cv2.setNumThreads(1); PX=.055; H=72
yy,xx=np.mgrid[0:2*H,0:2*H].astype('f4')
ED=np.array([0,1.5,2.5,3.5,4.5,5.5,7,9,11,13.5,16.5,20,24,29,35,42,50,60,72],'f4'); RC=(ED[1:]+ED[:-1])/2
SR,SV=0.,0.        # extra blur (pixels) that brings the two telescopes to one sharpness; set from stars
def setblur(sr,sv):
    global SR,SV; SR,SV=sr,sv
def cen(a,x0,y0,w=5.5):
    for _ in range(3):
        d2=(xx-x0)**2+(yy-y0)**2; m=np.clip(a,0,None)*np.exp(-d2/(2*(w/2)**2)); s=m.sum()
        if not s>0: return x0,y0
        x1,y1=float((m*xx).sum()/s),float((m*yy).sum()/s); x0,y0=x0+1.5*(x1-x0),y0+1.5*(y1-y0)
    return x0,y0
def shape(a,x0,y0,w=11.):
    d2=(xx-x0)**2+(yy-y0)**2; q,pa=1.,0.
    for _ in range(3):
        c,s=np.cos(pa),np.sin(pa); u=(xx-x0)*c+(yy-y0)*s; v=-(xx-x0)*s+(yy-y0)*c; g=np.clip(a,0,None)*np.exp(-(u*u*q+v*v/q)/(2*(w)**2)); t=g.sum()
        if not t>0: return 1.,0.
        mx=((xx-x0)**2*g).sum()/t; my=((yy-y0)**2*g).sum()/t; mxy=((xx-x0)*(yy-y0)*g).sum()/t; pa=.5*np.arctan2(2*mxy,mx-my); r=np.sqrt(((mx-my)/2)**2+mxy**2); l1,l2=(mx+my)/2+r,(mx+my)/2-r; q=float(np.clip((l2/l1)**1.0,.25,1.))   # window makes the light rounder; one over-correction step
    return q,float(pa)
def rmap(x0,y0,q,pa):
    c,s=np.cos(pa),np.sin(pa); u=(xx-x0)*c+(yy-y0)*s; v=-(xx-x0)*s+(yy-y0)*c; return np.sqrt(u*u*q+v*v/q)
def prof(a,ok,ib,n):
    o=np.full(n,np.nan,'f4'); w=np.zeros(n,int)
    f=ok.ravel(); b=ib.ravel()[f]; v=a.ravel()[f]; s=np.argsort(b,kind='stable'); b=b[s]; v=v[s]; e=np.searchsorted(b,np.arange(n+1))
    for k in range(n):
        if e[k+1]>e[k]: o[k]=np.median(v[e[k]:e[k+1]]); w[k]=e[k+1]-e[k]
    return o,w
def model(p,r):
    g=np.isfinite(p); return np.interp(r,RC[g],p[g]).astype('f4') if g.sum()>1 else np.zeros_like(r)
def split(R,V,nR,nV,off=(0.,0.),c0=(72.,72.)):
    """returns dict with the aligned pictures, the difference D (what is bluer than the galaxy), noise and the fit, or None"""
    R=R.astype('f4'); V=V.astype('f4'); bad=~np.isfinite(R)|~np.isfinite(V)
    if bad[H-14:H+14,H-14:H+14].mean()>.02 or bad.mean()>.35: return None
    R=np.where(bad,0,R); V=np.where(bad,0,V)
    if SR>0: R=cv2.GaussianBlur(R,(0,0),SR)
    if SV>0: V=cv2.GaussianBlur(V,(0,0),SV)
    # off: how far (pixels) Euclid's picture is shifted against Roman's in this sky cell; c0: where the galaxy is in Roman's cutout
    cx,cy=int(round(c0[0])),int(round(c0[1])); b=cv2.GaussianBlur(R,(0,0),1.5)[cy-9:cy+9,cx-9:cx+9]; j=np.unravel_index(np.argmax(b),b.shape); x0,y0=cen(R,cx-9+j[1],cy-9+j[0]); xe,ye=x0+off[0],y0+off[1]; xv,yv=cen(V,xe,ye)
    if np.hypot(xv-xe,yv-ye)>3.5: xv,yv=xe,ye
    M=np.array([[1,0,x0-xv],[0,1,y0-yv]],'f4'); V=cv2.warpAffine(V,M,(2*H,2*H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if abs(x0-xv)+abs(y0-yv)>1: bad=bad|(cv2.warpAffine(np.ones((2*H,2*H),'f4'),M,(2*H,2*H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=0)<.5)
    q,pa=shape(R,x0,y0); r=rmap(x0,y0,q,pa); ib=np.digitize(r,ED)-1; n=len(RC); ok=~bad&(ib<n)
    mR,wR=prof(R,ok,ib,n); mo=model(mR,r); near=(R-mo>6*nR)&(r>18); near=cv2.dilate(near.astype('u1'),np.ones((5,5),'u1'))>0; ok2=ok&~near; mR,wR=prof(R,ok2,ib,n); mV,wV=prof(V,ok2,ib,n)
    use=np.isfinite(mR)&np.isfinite(mV)&(mR>4*nR/np.sqrt(np.maximum(wR,1))+.35*nR)&(RC>.7)&(RC<40)
    if use.sum()<4: return None
    t=np.log10(np.maximum(RC,1.5)/8.); ra=np.where(use,mV/np.where(use,mR,1),np.nan); w=np.where(use,1/np.sqrt((.02)**2+(nV/np.sqrt(np.maximum(wV,1))/np.where(use,mR,1)/np.nanmedian(ra))**2),0.); g=use.copy()
    for _ in range(4):
        A=np.c_[np.ones(g.sum()),t[g]]*w[g][:,None]; c,_,_,_=np.linalg.lstsq(np.r_[A,[[0,2.0/ max(abs(np.nanmedian(ra)),1e-6)]]],np.r_[ra[g]*w[g],0.],rcond=None); z=(ra-(c[0]+c[1]*t))/max(abs(c[0]),1e-6); k=use&(z<.05)|(use&(RC<4))
        if k.sum()<4 or (k==g).all(): break
        g=k
    al=np.clip(c[0]+c[1]*np.log10(np.maximum(r,1.5)/8.),0,None).astype('f4'); D=V-al*R
    mD,_=prof(D,ok2,ib,n); inner=np.where(RC<7,mD,0.); D=D-np.interp(r,RC,np.nan_to_num(inner)).astype('f4')*(r<8)      # the core: differences in sharpness
    Ds=cv2.GaussianBlur(D,(0,0),1.); out=ok&(r>45); e=Ds[out]; s0=1.4826*np.median(np.abs(e[e<np.median(e)]-np.median(e))) if out.sum()>300 else nV*.4
    neg=np.full(n,np.nan,'f4')
    for k in range(n):
        v=Ds[ok2&(ib==k)]
        if len(v)>5: v=v[v<0]; neg[k]=1.4826*np.median(-v)/1. if len(v)>3 else np.nan
    sg=np.sqrt(s0**2+(.03*np.nan_to_num(c[0]*mR))**2); sg=np.maximum(sg,np.nan_to_num(neg)); sg=np.interp(r,RC,sg).astype('f4'); mVm=model(mV,r)
    return dict(R=R,V=V,D=D,Ds=Ds,S=np.where(ok,Ds/sg,0).astype('f4'),sg=sg,bad=bad,x0=x0,y0=y0,q=q,pa=pa,r=r,a0=float(c[0]),a1=float(c[1]),mR=mR,mV=mV,s0=float(s0),Rres=R-model(mR,r),Vres=V-mVm,al=al,shift=(xv-x0,yv-y0))
NR,NP=62,72; RR=np.arange(NR)*1.+5.     # radii 5 to 66 pixels (0.28 to 3.6 arcseconds), 72 directions
PH=np.arange(NP)*2*np.pi/NP; MXr=np.cos(PH)[None]*RR[:,None]; MYr=np.sin(PH)[None]*RR[:,None]
def polar(a,x0,y0): return cv2.remap(a,(MXr+x0).astype('f4'),(MYr+y0).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def tang(P,L):
    """mean along the circle over L pixels of arc length, for every radius and direction"""
    o=np.empty_like(P); F=np.fft.rfft(P,axis=1); f=np.arange(F.shape[1])
    n=np.clip(L/(RR*2*np.pi/NP),1,NP*.9); 
    for i in range(NR):
        k=n[i]; a=np.pi*f*k/NP; w=np.where(f==0,1.,np.sin(a)/np.where(f==0,1,a)); o[i]=np.fft.irfft(F[i]*w,NP)
    return o
def pol(S,d,f,pre):
    P=polar(S,d['x0'],d['y0'])
    for L,nm in ((9,'s'),(18,'l')):
        T=tang(P,L); T3=cv2.blur(T,(1,3),borderType=cv2.BORDER_REPLICATE); lo=np.roll(T3,5,0); hi=np.roll(T3,-5,0); lo[:5]=0; hi[-5:]=0; A=T3-np.maximum(np.maximum(lo,hi),0)
        for a,b,z in ((0,8,'0'),(6,18,'1'),(16,34,'2'),(32,62,'3')):
            m=A[a:b]; j=np.unravel_index(np.argmax(m),m.shape); f[f'{pre}arc_{nm}{z}']=float(m[j]); f[f'{pre}top_{nm}{z}']=float(T3[a+j[0],j[1]])
        j=np.unravel_index(np.argmax(A),A.shape); f[f'{pre}rad_{nm}']=float(RR[j[0]]*PX); f[f'{pre}dir_{nm}']=float(PH[j[1]]); r0=j[0]; op=np.r_[np.arange(NP//2-10,NP//2+11)]; w=T3[max(0,r0-9):r0+10][:,(j[1]+op)%NP]; f[f'{pre}opp_{nm}']=float(w.max())
    P3=cv2.blur(P,(1,3),borderType=cv2.BORDER_REPLICATE); cov=(P3>1.8).mean(1); f[pre+'cov1']=float(cov[:14].max()); f[pre+'cov2']=float(cov[12:34].max()); f[pre+'cov3']=float(cov[32:].max()); f[pre+'covr']=float(RR[int(np.argmax(cov[:40]))]*PX)
    rad=cv2.blur(P,(1,9),borderType=cv2.BORDER_REPLICATE); f[pre+'spoke']=float(rad[:40].max()); f[pre+'spokeratio']=f[pre+'arc_s1']/max(f[pre+'spoke'],.5)
def feats(d):
    f={}; S0=np.clip(d['S'],-25,25); pol(np.clip(S0,-8,25),d,f,''); pol(np.clip(-S0,-8,25),d,f,'n_')
    q=cv2.GaussianBlur(d['Rres'],(0,0),1.); m=(d['r']>45)&~d['bad']; e=q[m]; s=1.4826*np.median(np.abs(e[e<np.median(e)]-np.median(e))) if m.sum()>300 else 1.; sr=np.sqrt(s*s+(.03*np.nan_to_num(np.interp(d['r'],RC,np.nan_to_num(d['mR']))))**2); pol(np.clip(q/sr,-8,25).astype('f4'),d,f,'R_')
    r=d['r']; S1=d['S']; 
    for a,b,z in ((5,14,'0'),(14,32,'1'),(32,66,'2')):
        m=(r>a)&(r<b)&~d['bad']; v=S1[m]; f['pos'+z]=float((v>2.5).mean()); f['neg'+z]=float((v<-2.5).mean()); f['sum'+z]=float(np.clip(v,-3,12).mean())
        q=d['Rres'][m]*d['a0']/d['sg'][m]; f['rrp'+z]=float((q>3).mean()); f['rrn'+z]=float((q<-3).mean())
    # how the bright blue spots sit: size and direction of the strongest one
    m=((d['S']>2.5)&(r>4.5)&(r<62)).astype('u1'); n,lab,st,ce=cv2.connectedComponentsWithStats(m,connectivity=8); best=(0,0,0,0,0,0)
    for k in range(1,n):
        if st[k,4]<9: continue
        g=lab==k; w=np.clip(d['Ds'][g],0,None); sn=float((w/d['sg'][g]).sum()/np.sqrt(st[k,4])); X=xx[g]-d['x0']; Y=yy[g]-d['y0']; W=w.sum(); cx,cy=(w*X).sum()/W,(w*Y).sum()/W; u=X-cx; v=Y-cy; a_=(w*u*u).sum()/W; b_=(w*v*v).sum()/W; c_=(w*u*v).sum()/W; th=.5*np.arctan2(2*c_,a_-b_); e=np.sqrt(((a_-b_)/2)**2+c_**2); l1=np.sqrt(max((a_+b_)/2+e,.1)); l2=np.sqrt(max((a_+b_)/2-e,.1)); ph=np.arctan2(cy,cx); ta=abs(np.sin(th-ph)); rc=np.hypot(cx,cy); sc=sn*(ta*l1/l2 if l1/l2>1.3 else .8)
        if sc>best[0]: best=(sc,sn,ta*(1-l2/l1),l1*PX,rc*PX,st[k,4])
    f.update(cbest=best[0],csn=best[1],ctan=best[2],clen=best[3],crad=best[4],carea=float(best[5]),ncomp=float(n-1))
    mR=d['mR']; g=np.isfinite(mR); ar=np.diff(np.pi*ED**2); cu=np.cumsum(np.where(g,np.clip(np.nan_to_num(mR),0,None),0)*ar); tot=cu[-2]; f['c80_20']=float(np.interp(.8*tot,cu,ED[1:])/max(np.interp(.2*tot,cu,ED[1:]),.5)); f['r50']=float(np.interp(.5*tot,cu,ED[1:])*PX); f['q']=d['q']; f['a0']=d['a0']; f['a1n']=d['a1']/max(d['a0'],1e-3); f['blue']=float(np.log10(max(np.clip(d['Ds'][(r>5)&(r<60)],0,None).sum(),1e-3))); f['rpk']=float(np.log10(max(np.nan_to_num(mR[0]),1e-4)))
    return f
