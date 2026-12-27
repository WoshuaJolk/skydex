"""Names the lines in the finished spectra of one galaxy: distance of the galaxy, and a search for a second galaxy in the same slit.
All spectra of a galaxy are filtered with the width of the instrument; the noise is measured in the filtered spectrum itself."""
import sys,math,numpy as np
from scipy.ndimage import median_filter,percentile_filter
sys.path.insert(0,__file__.rsplit('/',1)[0]); from read import spec
RANGE={('G140M','F070LP'):(.70,1.40),('G140M','F100LP'):(.97,1.94),('G235M','F170LP'):(1.66,3.35),('G395M','F290LP'):(2.87,5.45),('G235H','F170LP'):(1.66,3.35),('G395H','F290LP'):(2.87,5.25),('PRISM','CLEAR'):(.70,5.30)}  # beyond: light of the second order
FWHM={'G140M':.00135,'G235M':.0023,'G395M':.0039,'G235H':.00087,'G395H':.00146}   # micrometers
STRONG=[('[O II]',3728.8),('[Ne III]',3869.9),('H gamma',4341.7),('H beta',4862.7),('[O III]a',4960.3),('[O III]',5008.2),('He I',5877.2),('H alpha',6564.6),('[S II]',6725.),('[S III]a',9071.1),('[S III]',9533.2),('He I 10833',10833.2),('Pa beta',12821.6),('Pa alpha',18756.)]
MASK=[1215.7,1549.5,1640.4,1660.8,1666.1,1882.7,1892.,1908.7,2326,2471,2799.1,3728.8,3869.9,3889.7,3968.6,4027.3,4070,4102.9,4287,4341.7,4364.4,4472.7,4659,4687.0,4712.7,4741.5,4862.7,4923,4960.3,5008.2,5017,5200.5,5756,5877.2,6302.0,6313.8,6365.5,6549.9,6564.6,6585.3,6679.9,6718.3,6732.7,7067.1,7137.8,7322,7332,7753.2,8448.6,8580,8617,8865,9017,9071.1,9231.5,9533.2,9548.6,9853,10052.1,10289,10323,10340,10833.2,10941.1,11290,12570.2,12821.6,16440,18179,18756.1,19451,20587,21218,21661,26259]
def prism_fwhm(w): return np.interp(w,[.6,1.,1.25,1.5,2,3,4,5.3],[.012,.030,.036,.038,.034,.026,.021,.018])*1.0
def filtered(fn,add=None,strike=True):
    w,f,e,H=spec(fn); g=H['GRATING']; lo,hi=RANGE.get((g,H['FILTER']),(0,0)); k=(w>=lo)&(w<=hi)
    if k.sum()<60: return None
    if g!='PRISM': k[np.flatnonzero(k)[:4]]=False; k[np.flatnonzero(k)[-4:]]=False      # false lines like the ends of a range
    w,f,e=w[k],f[k],e[k]
    if add is not None: f=f+add(w,g)
    good=np.isfinite(e)&(e>0); f=np.where(good,f,np.nan)
    if good.sum()<60: return None
    spike=[]; dw=np.gradient(w); fw=prism_fwhm(w) if g=='PRISM' else np.full(len(w),FWHM[g])
    n=int(np.clip(round((14 if g=='PRISM' else 24)*np.median(fw/dw)),25,601))|1
    F=np.interp(w,w[good],f[good]); c=median_filter(F,n,mode='nearest'); r=F-c; r[~good]=0
    ee=np.where(good,e,np.nan); lim=np.nanmedian(ee)*6; bad=~good|(np.nan_to_num(ee,nan=9e9)>lim); r[bad]=0
    s=fw/2.3548/dw; m=int(4*s.max())+1; x=np.arange(-m,m+1); out=np.zeros(len(w)); cov=np.zeros(len(w))
    P=np.exp(-.5*(x[None]/s[:,None])**2); idx=np.clip(np.arange(len(w))[:,None]+x[None],0,len(w)-1); iv=np.where(bad,0,1/np.where(bad,1,e)**2)
    A=(P*r[idx]*iv[idx]).sum(1); B=(P*P*iv[idx]).sum(1); full=(P*P).sum(1); part=(P*P*(iv[idx]>0)).sum(1)/full
    with np.errstate(all='ignore'): amp=np.where((B>0)&(part>.75),A/B,np.nan); sig=np.where((B>0)&(part>.75),1/np.sqrt(B),np.nan)
    # a spike of the camera: a real line is at least as wide as the instrument and fills 2 to 3 points; without its strongest point it keeps 2/3 of its strength (0.4 if it is only 0.65 as wide), a spike keeps nothing
    q=amp/sig
    for i in np.flatnonzero(np.nan_to_num(q)>4) if strike else ():
        j=idx[i]; c=P[i]*np.sqrt(iv[j])*np.nan_to_num(r[j]*np.sqrt(iv[j])); b=int(np.argmax(c)); k=np.arange(len(j))!=b; B2=(P[i][k]**2*iv[j][k]).sum()
        if B2>0 and (P[i][k]*r[j][k]*iv[j][k]).sum()/B2**.5<.2*q[i]: spike.append(i)
    q[spike]=np.nan; t=np.where(np.isfinite(q),q,0); W=int(np.clip(40*np.median(fw/dw),101,1201))|1   # real noise: middle half of the filtered spectrum around
    scale=np.maximum((percentile_filter(t,75,W,mode='nearest')-percentile_filter(t,25,W,mode='nearest'))/1.349,1.)
    return dict(g=g,w=w,sn=q/scale,amp=amp,sig=sig*scale,fw=fw,dw=dw,fn=fn.rsplit('/',1)[-1])
def load(files,add=None,strike=True):
    """all spectra of a galaxy; a line of a grating that PRISM should show at 5 times its noise or more, and doesn't show at a quarter of that, is blanked: spike or ghost of the camera"""
    S=[s for s in (filtered(f,add[f] if isinstance(add,dict) else add,strike) for f in files) if s]; Q=[s for s in S if s['g']=='PRISM']
    for s in S:
        if s['g']=='PRISM' or not Q or not strike: continue
        hit=np.zeros(len(s['w']),bool)
        for i in np.flatnonzero(np.nan_to_num(s['sn'])>4):
            x=s['w'][i]; best=None
            for p in Q:
                if not p['w'][0]<x<p['w'][-1]: continue
                j=int(np.argmin(abs(p['w']-x))); e=s['amp'][i]*s['fw'][i]/p['fw'][j]/p['sig'][j]; v=p['sn'][max(0,j-2):j+3]
                if np.isfinite(e) and np.isfinite(v).any() and (best is None or e>best[0]): best=(e,np.nanmax(v))
            if best and best[0]>=5 and best[1]<best[0]/4: hit|=abs(s['w']-x)<s['fw'][i]
        s['sn']=np.where(hit,np.nan,s['sn']); s['struck']=int(hit.sum())
    return S
def blank(S,z,vel=700.):
    """the same spectra without all places where the galaxy at z can have a line"""
    out=[]
    for s in S:
        sn=s['sn'].copy()
        for l in MASK:
            x=l*1e-4*(1+z); 
            if s['w'][0]<x<s['w'][-1]:
                i=np.searchsorted(s['w'],x); big=np.nanmax(np.nan_to_num(s['sn'][max(0,i-4):i+5]),initial=0); sn[abs(s['w']-x)<np.interp(x,s['w'],s['fw'])*(1.6 if big<30 else 3)+x*vel*(1 if big<30 else 2)/3e5]=np.nan
        out.append(dict(s,sn=sn))
    return out
def at(S,z,tol=1.):
    """for every strong line the best value within the width of the instrument: name -> (S/N, amplitude, error, grating, wavelength found)"""
    r={}
    for n,l in STRONG:
        x=l*1e-4*(1+z)
        for s in S:
            if not s['w'][0]<x<s['w'][-1]: continue
            i=np.searchsorted(s['w'],x); h=max(1,int(round(tol*.5*np.interp(x,s['w'],s['fw'])/s['dw'][min(i,len(s['dw'])-1)]))); a,b=max(0,i-h),min(len(s['w']),i+h+1); q=s['sn'][a:b]
            if not np.isfinite(q).any(): continue
            j=a+int(np.nanargmax(q))
            if n not in r or s['sn'][j]>r[n][0]: r[n]=(float(s['sn'][j]),float(s['amp'][j]),float(s['sig'][j]),s['g'],float(s['w'][j]))
    return r
CAP=12.; CLEAR=80.      # score that a clear distance needs
PARTNER={'[Ne III]':('[O II]','[O III]'),'H gamma':('H beta',),'H beta':('H alpha',),'He I':('H alpha',),'[S II]':('H alpha',),'[S III]a':('[S III]',),'Pa beta':('Pa alpha','H alpha')}   # a weaker line doesn't count where its stronger companion could be seen and isn't there
def grid(S,z0=.05,z1=9.):
    """score for all distances at once; only spectra with gratings if there are any, and PRISM"""
    lz=np.arange(math.log(1+z0),math.log(1+z1),1.5e-4); T=np.zeros(len(lz)); N=np.zeros(len(lz),int); SN={}
    for n,l in STRONG:
        best=np.full(len(lz),-9.)
        for s in S:
            x=l*1e-4*np.exp(lz); q=np.nan_to_num(s['sn'],nan=-9.); h=max(1,int(round(.35*np.median(s['fw']/s['dw'])))); q=np.max([np.roll(q,k) for k in range(-h,h+1)],0); v=np.interp(x,s['w'],q,left=-9,right=-9); best=np.maximum(best,v)
        SN[n]=best
    a,b=SN['[O III]a'],SN['[O III]']; bad=(a>5)&(b<1.3*a)&(b>-9); a=np.where(bad,0,a); SN['[O III]a']=a
    for n,p in PARTNER.items(): SN[n]=np.where(np.all([(SN[q]>-9)&(SN[q]<3) for q in p],0),0,SN[n])
    for n in SN: v=SN[n]; T+=np.where(v>3,np.minimum(v,CAP)**2,0); N+=v>=5
    a,b=SN['[O III]a'],SN['[O III]']; N+=(b>=8)&(a>=3)&(a<5)&(b/np.where(a>0,a,1)>1.8)&(b/np.where(a>0,a,1)<5)   # the oxygen pair 3 to 1 counts as two lines
    return lz,T,N
def best(S,away=None,dz=.02,**k):
    lz,T,N=grid(S,**k); z=np.exp(lz)-1; T=np.where(N>=2,T,0)
    if away is not None: T=np.where(abs(z-away)<dz*(1+away),0,T)
    i=int(np.argmax(T))
    if T[i]<=0: return None
    j=T.copy(); j[abs(z-z[i])<.01*(1+z[i])]=0
    zz=z[i]; L=at(S,zz)
    # distance from the lines themselves
    p=[(v[4]*1e4/dict(STRONG)[n]-1,min(v[0],30)**2) for n,v in L.items() if v[0]>=5 and (v[3]!='PRISM' or all(u[3]=='PRISM' for u in L.values() if u[0]>=5))]
    if p: q=np.array(p); m=np.median(q[:,0]); q=q[abs(q[:,0]-m)<.004*(1+m)]; zz=float((q[:,0]*q[:,1]).sum()/q[:,1].sum()) if len(q) else zz
    return dict(z=zz,score=float(T[i]),next=float(j.max()),n5=int(N[i]),lines={n:(round(v[0],1),v[3]) for n,v in L.items() if v[0]>=3})
COARSE=[('[O II]',3728.8),('H beta',4862.7),('[O III] pair',4996.2),('H alpha',6564.6),('[S III]',9533.2),('He I 10833',10833.2),('Pa beta',12821.6),('Pa alpha',18756.)]
def best_prism(S,z0=.05,z1=9.):
    """distance from the coarse PRISM spectrum alone: blended lines count once, and hydrogen has to be there where oxygen is"""
    S=[s for s in S if s['g']=='PRISM']
    if not S: return None
    lz=np.arange(math.log(1+z0),math.log(1+z1),5e-4); T=np.zeros(len(lz)); N=np.zeros(len(lz),int); V={}; A={}
    for n,l in COARSE:
        x=l*1e-4*np.exp(lz); b=np.full(len(lz),-9.); a=np.zeros(len(lz))
        for s in S:
            v=np.interp(x,s['w'],np.nan_to_num(s['sn'],nan=-9.),left=-9,right=-9); f=np.interp(x,s['w'],np.nan_to_num(s['amp']*s['fw']/s['w']**2)); a=np.where(v>b,f,a); b=np.maximum(b,v)
        V[n]=b; A[n]=a; T+=np.where(b>3,np.minimum(b,CAP)**2,0); N+=b>=5
    seen=V['H alpha']>-9; wrong=seen&(V['[O III] pair']>5)&(A['H alpha']<.2*A['[O III] pair']); wrong|=seen&(V['H beta']>5)&(A['H alpha']<1.5*A['H beta']); wrong|=(V['[O II]']>8)&(V['[O III] pair']>-9)&(V['[O III] pair']<3)&(V['H alpha']<3)
    T=np.where(wrong|(N<2),0,T); i=int(np.argmax(T))
    if T[i]<=0: return None
    z=np.exp(lz)-1; j=T.copy(); j[abs(z-z[i])<.04*(1+z[i])]=0
    return dict(z=float(z[i]),score=float(T[i]),next=float(j.max()),n5=int(N[i]),lines={n:round(float(V[n][i]),1) for n,_ in COARSE if V[n][i]>=3})
def galaxy(files,add=None):
    S=load(files,add); G=[s for s in S if s['g']!='PRISM']; r=dict(gratings=sorted(s['g'] for s in S))
    a=best(G) if G else None
    if a is None or a['score']<CLEAR: a=best_prism(S)     # PRISM only where the gratings don't show two lines: its wavelengths are coarse
    r['first']=a
    if a: 
        r['second']=best(blank(G,a['z']),away=a['z']) if G else None; r['second_prism']=best(blank([s for s in S if s['g']=='PRISM'],a['z'],1500),away=a['z'],dz=.05)
    return r
