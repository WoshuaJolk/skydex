import numpy as np
C=299792.458; GRID=3600.0+0.8*np.arange(7781)
# line: centre (vacuum A), half width of the profile kept, blue continuum window, red continuum window (offsets in A)
LINES={'Ha':(6564.61,32.,(-75.,-48.),(48.,75.)),'Hb':(4862.68,40.,(-70.,-50.),(50.,70.)),'Hg':(4341.68,34.,(-58.,-42.),(42.,58.)),'Hd':(4102.89,34.,(-48.,-37.),(37.,48.)),'CaK':(3934.78,9.6,(-16.,-9.6),(9.6,15.))}
STEP=0.8
def off(l): h=LINES[l][1]; return np.arange(-round(h/STEP),round(h/STEP)+1)*STEP
def profiles(flux,ivar,vrad):
    """normalised rest-frame profiles and their variances; flux, ivar (n,7781)"""
    out={}
    for l,(w0,h,bw,rw) in LINES.items():
        o=off(l); P=np.full((len(flux),len(o)),np.nan,'f4'); V=np.full_like(P,np.nan); K=np.full(len(flux),np.nan)
        for i in range(len(flux)):
            z=1+vrad[i]/C; r=GRID/z-w0; a=np.searchsorted(r,-90),np.searchsorted(r,90)
            r=r[a[0]:a[1]]; f=flux[i,a[0]:a[1]].astype('f8'); iv=ivar[i,a[0]:a[1]].astype('f8'); ok=(iv>0)&np.isfinite(f)
            if ok.sum()<100: continue
            cx=[];cy=[];cv=[]
            for w in (bw,rw):
                m=ok&(r>=w[0])&(r<=w[1])
                if m.sum()<4: break
                cx.append(r[m].mean()); cy.append(np.median(f[m])); cv.append(1.57/iv[m].sum())
            if len(cx)<2 or min(cy)<=0: continue
            sl=(cy[1]-cy[0])/(cx[1]-cx[0]); cont=cy[0]+sl*(r-cx[0]); K[i]=cy[0]-sl*cx[0]
            y=f/cont; v=np.where(ok,1/np.where(ok,iv,1)/cont**2,1e6); y=np.where(ok,y,1.0)
            j=np.searchsorted(r,o); j=np.clip(j,1,len(r)-1); t=(o-r[j-1])/(r[j]-r[j-1])
            P[i]=(1-t)*y[j-1]+t*y[j]; V[i]=np.where(t<.5,v[j-1],v[j])   # variance of the nearest pixel: interpolation makes noise correlated, not smaller in sum
            V[i][(v[j-1]>1e5)|(v[j]>1e5)]=1e6
        out[l]=P; out[l+'_v']=V; out[l+'_c']=K
    return out
