"""Measures a spectrum of X-shooter against pattern stars. usage: measure.py test | star
Load the spectra first (load.sh). Numbers: tests.json, star.json"""
import sys,os,json,numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
C=299792.458; D=os.path.dirname(os.path.abspath(__file__))+'/data/'; DV=5.0
VPAT={'hd':-54.2,'tau2':-16.6,'hd13':-12.5,'hd15':51.4,'hd21':-37.7}
MAIN=[n for n in VPAT if n!='tau2']   # metals near the Sun's
BANDS=[(3340,3390),(3550,3600),(3820,3890)]   # CN and NH: left out
def read(n,arm):
    h=fits.open(D+'%s-%s.fits'%(n,arm)); d=h[1].data[0]; H=h[0].header
    w=d['WAVE']*10.; f=d['FLUX'].astype(float); q=d['QUAL']; s=d['SNR'].astype(float)
    ok=(q==0)&np.isfinite(f)&(f>0)
    return dict(w=w[ok],f=f[ok],s=np.interp(w,w[ok],s[ok])[ok],R=H['SPEC_RES'],b=H['HIERARCH ESO QC VRAD BARYCOR'])
def grid(lo,hi): return np.arange(np.log(lo),np.log(hi),DV/C)
def on(s,x,v=0.):
    """flux on the log grid x, shifted so that a source moving at v (as recorded) is at rest; nan in gaps"""
    lw=np.log(s['w'])-np.log1p(v/C); y=np.interp(x,lw,s['f']); i=np.clip(np.searchsorted(lw,x),1,len(lw)-1)
    y[(lw[i]-lw[i-1])>1.2e-4]=np.nan; return y
def fill(y):
    b=~np.isfinite(y); y=y.copy(); k=np.arange(len(y)); y[b]=np.interp(k[b],k[~b],y[~b]); return y,b
def rotk(v):
    n=int(v/DV)+1; k=np.arange(-n,n+1)*DV; u=np.clip(1-(k/max(v,1e-3))**2,0,None); e=.6
    # average over each step so that slow turns behave
    fine=np.linspace(-.5,.5,11)[:,None]*DV+k; u=np.clip(1-(fine/max(v,1e-3))**2,0,None)
    g=(2*(1-e)*np.sqrt(u)+.5*np.pi*e*u).mean(0); return g/g.sum() if g.sum()>0 else np.array([1.])
def broad(y,v,R0,R1):
    y=np.convolve(np.pad(y,60,mode='edge'),rotk(v),'same')[60:-60] if v>1 else y
    if R1 and R1<R0: y=gaussian_filter1d(y,C/2.3548*np.sqrt(1/R1**2-1/R0**2)/DV)
    return y
def fitpiece(F,T,bad,w=None,n=2,clip=True):
    """F = P*T + Q with straight lines P and Q; gives the share of smooth extra light and the scatter"""
    T=T/np.median(T); u0=np.median(F); F=F/u0; x=np.linspace(-1,1,len(F)); A=np.array([T*x**i for i in range(n)]+[x**i for i in range(n)]).T
    g=~bad; 
    for _ in range(4 if clip else 1):
        c,*_r=np.linalg.lstsq(A[g],F[g],rcond=None); r=F-A@c; s=1.4826*np.median(np.abs(r[g])); g=(~bad)&(np.abs(r)<5*s) if clip else g
    q=(A[:,n:]@c[n:])[g].mean(); return q/F[g].mean(),r[g].std()/F[g].mean(),A@c*u0
AIR=[(5880,5990),(6275,6330),(6460,6600),(6860,6960)]
def air(x,b):
    """grid is at the star's rest: mark the bands of our air (recorded wavelengths) for shift b km/s"""
    l=np.exp(x)*(1+b/C); m=np.zeros(len(x),bool)
    for a in AIR: m|=(l>a[0])&(l<a[1])
    return m
def shift(S,P,lo,hi,vs=0.,span=500,Rs=None):
    """recorded speed difference star minus pattern, by least squares on the lines of one piece"""
    x=grid(lo*.99,hi*1.01); T,bt=fill(on(P,x)); T=broad(T,vs,P['R'],Rs or S['R']); best=[]
    m=(np.exp(x)>lo)&(np.exp(x)<hi); V=np.arange(-span,span+1,10.)
    def cost(v):
        F,b=fill(on(S,x,v)); a=b|bt|air(x,v)|air(x,0) if lo<6800 else b|bt
        return fitpiece(F[m],T[m],a[m],clip=False)[1]
    c=np.array([cost(v) for v in V]); i=int(np.clip(c.argmin(),1,len(V)-2)); V2=np.arange(V[i]-12,V[i]+13,2.); c2=np.array([cost(v) for v in V2]); j=int(np.clip(c2.argmin(),1,len(V2)-2))
    d=c2[j-1]-2*c2[j]+c2[j+1]; return V2[j]+(c2[j-1]-c2[j+1])/2/d if d>0 else V2[j]
PIECES=[(6005,6270),(6335,6455),(6605,6720),(6720,6855)]
def zero(S,P): return shift(S,P,6865,6950,span=60)          # the air's own lines: clock of the wavelengths
def width(S,P,v,lo,hi):
    x=grid(lo*.99,hi*1.01); m=(np.exp(x)>lo)&(np.exp(x)<hi); T,bt=fill(on(P,x)); F,b=fill(on(S,x,v)); a=(b|bt|air(x,v)|air(x,0))[m]
    W=np.arange(0,181,5.); c=np.array([fitpiece(F[m],broad(T,u,P['R'],S['R'])[m],a,clip=False)[1] for u in W]); i=c.argmin()
    if 0<i<len(W)-1:
        d=c[i-1]-2*c[i]+c[i+1]; return W[i]+5*(c[i-1]-c[i+1])/2/d
    return W[i]
def speed(S,name,P):
    z=zero(S,P); v=[shift(S,P,*p,vs=60 if S.get('fast') else 0) for p in PIECES]
    return np.median(v),z,np.median(v)-z+S['b']+VPAT[name]-P['b'],np.std(v)
def rotation(S,P,v): return [width(S,P,v,*p) for p in PIECES]
def glow(S,P,v,vs,line=6562.8,half=1500):
    """what is left at a line after the broadened pattern is taken away: area in angstroms, full width, center in km/s at the star's rest"""
    l=grid(line*(1-4500/C),line*(1+4500/C)); u=(l-np.log(line))*C
    T,bt=fill(on(P,l,VP(P))); F,b=fill(on(S,l,v)); T=broad(T,vs,P['R'],S['R']); bad=bt|b|(np.abs(u)<half)
    q,s,M=fitpiece(F,T,bad); r=F/np.median(F)-M/np.median(F); r[b]=0; k=np.abs(u)<half; dl=line*DV/C
    ew=r[k].sum()*dl; o=[r[(u>c)&(u<c+2*half)].sum()*dl for c in range(-4500,1501,500) if c+2*half<-half+1 or c>half-1]
    # error: noise of the left-over light beside the line, in steps as wide as the line's window
    red=np.std([r[(u>c)&(u<c+500)].sum()*dl for c in range(-4500,4500,500) if c+500<=-half or c>=half])*np.sqrt(2*half/500)
    y=gaussian_filter1d(r,3); yk=np.where(k,y,0); p=yk.argmax(); hm=yk[p]/2; i=p
    while i>0 and y[i]>hm: i-=1
    j=p
    while j<len(y)-1 and y[j]>hm: j+=1
    w=(r*k*(np.abs(u-u[p])<max(300,u[j]-u[i]))); w=np.clip(w,0,None); cen=(w*u).sum()/w.sum() if w.sum()>0 else np.nan
    core=np.abs(u-u[p])<=1.3*(u[j]-u[i]); return dict(ew=ew,err=red,core=r[core].sum()*dl,fwhm=u[j]-u[i],cen=cen,peak=u[p],top=yk[p]/max(s,1e-9))
def VP(P): return P.get('rest',0.)
BLUE=[(3300,3400),(3400,3500),(3500,3600),(3600,3700),(3700,3800),(3800,3900)]
RED_U=[(5000,5110),(5110,5220),(5220,5330),(5330,5440)]; RED_V=[(5650,5760),(5760,5870),(6005,6130),(6130,6265),(6340,6450)]
def dil(S,P,v,vs,pieces):
    o=[]
    for lo,hi in pieces:
        x=grid(lo*.99,hi*1.01); m=(np.exp(x)>lo)&(np.exp(x)<hi); T,bt=fill(on(P,x)); F,b=fill(on(S,x,v)); T=broad(T,vs,P['R'],S['R'])
        l=np.exp(x); k=np.zeros(len(x),bool)
        for c in BANDS: k|=(l>c[0])&(l<c[1])
        a=(b|bt|k|((air(x,v)|air(x,0)) if lo>5600 else False))[m]
        if (~a).sum()<.35*len(a): continue
        o.append(fitpiece(F[m],T[m],a)[0])
    return np.array(o)
def white(SU,SV,PU,PV,vu,vv,vs):
    b=dil(SU,PU,vu,vs,BLUE); r=np.r_[dil(SU,PU,vu,vs,RED_U),dil(SV,PV,vv,vs,RED_V)]
    e=np.hypot(1.2533*b.std(ddof=1)/np.sqrt(len(b)),1.2533*r.std(ddof=1)/np.sqrt(len(r))); return np.median(b)-np.median(r),e,b,r
def sharp(S,P):
    """own sharpness of S from the air's lines, against the sharper pattern P"""
    x=grid(6800,7000); l=np.exp(x); m=(l>6865)&(l<6950); T,bt=fill(on(P,x)); F,b=fill(on(S,x,zero(S,P))); R=np.arange(4000,P['R']+1,250.)
    return float(R[np.argmin([fitpiece(F[m],broad(T,0,P['R'],r)[m],(b|bt)[m],clip=False)[1] for r in R])])
def reds(SU,SV,PU,PV,vu,vv,vs): return float(np.median(np.r_[dil(SU,PU,vu,vs,RED_U),dil(SV,PV,vv,vs,RED_V)]))
def second(S,P,v,vs,vstar):
    """share of a second, slowly turning copy of the pattern at speed V2; vstar = the star's own speed"""
    V2=np.arange(-330,701,10.); amp=np.zeros(len(V2)); wt=np.zeros(len(V2))
    for lo,hi in PIECES:
        x=grid(lo*.985,hi*1.015); m=(np.exp(x)>lo)&(np.exp(x)<hi); T0,bt=fill(on(P,x)); T0=T0/np.median(T0); F,b=fill(on(S,x,v)); a=(b|bt|air(x,v)|air(x,0))[m]; F=F[m]/np.median(F[m]); g=~a; X=np.linspace(-1,1,m.sum())
        T=broad(T0,vs,P['R'],S['R'])[m]; T2=broad(T0,30,P['R'],S['R'])
        for k,u in enumerate(V2):
            t2=np.interp(x[m]-(u-vstar)/C,x,T2)-1; A=np.array([T*X**i for i in range(2)]+[X**i for i in range(4)]+[t2]).T; Q=A[g]; c=np.linalg.lstsq(Q,F[g],rcond=None)[0]; r=F[g]-Q@c; e=r.std()*np.sqrt(np.linalg.pinv(Q.T@Q)[-1,-1]); amp[k]+=c[-1]/e**2; wt[k]+=1/e**2
    s=amp/wt; side=(V2<=-25); far=(V2>=380); return dict(best=float(s[side].max()),at=float(V2[side][s[side].argmax()]),far=float(s[far].max()),at88=float(np.interp(-88,V2,s)))
# --- made-up cases from the comparison star
rng=np.random.default_rng(910)
def planck(l,T): l=l*1e-8; return 1.1910e-5/l**5/np.expm1(1.43878/l/T)*np.pi*1e-8   # erg/s/cm2/A at the surface
def surface(l,f): # HD 192310: V 5.73, 0.80 Suns, 8.80 pc; slit losses out by V
    m=(l>5400)&(l<5550); g=3.63e-9*10**(-.4*5.73)/np.median(f[m]); return f*g*(8.80*3.0857e18/(0.80*6.957e10))**2
def fake(src,arm,v,vs,R,snr,glow_=None,wd=None,cal=None,two=0):
    """the comparison star src turned at vs, moved by v more, at resolution R, with noise; glow_=(EW,fwhm,velocity); wd=temperature"""
    s=read(src,arm); x=grid(s['w'][0]+5,s['w'][-1]-5); y,b=fill(on(s,x)); y=broad(y,vs,s['R'],R); l=np.exp(x)
    if glow_:
        ew,fw,c=glow_; rv=VPAT[src]-s['b']; l0=6562.8*(1+(rv+c)/C); sg=fw/2.3548/C*l0; k=np.argmin(abs(l-l0)); cont=np.median(y[k-600:k+600])
        y=y+cont*ew*np.exp(-.5*((l-l0)/sg)**2)/sg/np.sqrt(2*np.pi)
    if two: y0_,_=fill(on(s,x-(-88-95.8)/C)); y=(1-two)*y+two*broad(y0_,30,s['R'],R)
    if wd: y=y+(0.0118/0.52)**2*planck(l,wd)/cal(l)*y0(src,arm,l)
    y=y*(1+rng.normal(0,1,len(y))/snr(l)*np.sqrt(0.2/(l*DV/C))); g=~b
    return dict(w=(l*(1+v/C))[g],f=y[g],s=snr(l)[g],R=R,b=s['b'],fast=vs>30)
def y0(src,arm,l):
    s=read(src,arm); return np.interp(l,s['w'],gaussian_filter1d(s['f'],60))
def word(r):
    m=[r[n][0] for n in r]
    if len(m)<2: return "can't tell (patterns)"
    if max(m)-min(m)>.10: return "can't tell (they differ)"
    return 'SEEN' if all(r[n][0]>.08 and r[n][0]>5*r[n][1] for n in r) else 'not seen'
def test():
    P={n:{a:read(n,a) for a in ('uvb','vis')} for n in VPAT}; out={}
    for n in P:
        for a in P[n]: P[n][a]['rest']=VPAT[n]-P[n][a]['b']
    print('1 SPEED against HD 192310 (mark for tau Ceti: within 8 km/s)')
    for n in P:
        if n!='hd': v,z,V,e=speed(P[n]['vis'],'hd',P['hd']['vis']); print('  ',n,'%.1f, true %.1f; spread of the pieces %.1f, clock %.1f'%(V,VPAT[n],e,z)); out['speed '+n]=(float(V),VPAT[n])
    sv=lambda l:170+0*l; print('2 WIDTH of HD 192310 broadened, by pattern (mark for tau Ceti: within 12 km/s)')
    for u in (40,75,110):
        S=fake('hd','vis',150,u,11000,sv); r={n:float(np.median(rotation(S,P[n]['vis'],speed(S,n,P[n]['vis'])[0]))) for n in P}; print('  ',u,{n:round(x) for n,x in r.items()}); out['width %d'%u]=r
    print('3 HYDROGEN in the broadened HD 192310, by pattern: area in angstroms, width, center')
    for k,g in {'nothing':None,'narrow 0.3':(0.3,150,0),'narrow 0.6':(0.6,150,0),'wide 1.5':(1.5,800,0),'at partner 0.6':(0.6,150,-255)}.items():
        S=fake('hd','vis',150,75,11000,sv,glow_=g)
        for n in P:
            q=glow(S,P[n]['vis'],speed(S,n,P[n]['vis'])[0]+P[n]['vis']['rest'],75); out['glow '+k+' '+n]={a:float(b) for a,b in q.items()}
        print('  ',k,{n:(round(out['glow '+k+' '+n]['core'],2),round(out['glow '+k+' '+n]['fwhm']),round(out['glow '+k+' '+n]['cen'])) for n in P})
    e=[out['glow nothing '+n]['core'] for n in P]; print('   largest difference two patterns make between themselves: %.2f'%(max(e)-min(e))); out['glow floor']=float(max(e)-min(e))
    print('sharpness from the air against the header:',{n:(round(sharp(P[n]['vis'],P['hd']['vis'])),P[n]['vis']['R']) for n in P if n!='hd'})
    print('5 SECOND STAR planted in the broadened HD 192310 at -88 km/s when the star moves at +96')
    for q in (0,.03,.05,.10):
        S=fake('hd','vis',150,75,11000,sv,two=q)
        r={n:second(S,P[n]['vis'],speed(S,n,P[n]['vis'])[0],75,95.8) for n in P}; print('  ',q,{n:(round(a['best'],3),round(a['at']),'impossible speeds %.3f'%a['far'],'FOUND' if a['best']>a['far'] and abs(a['at']+88)<40 else 'no') for n,a in r.items()}); out['second %s'%q]=r
    print('4 BLUE LIGHT: each star in turn; only patterns whose red lines fit within 0.20 speak'); su=lambda l:np.interp(l,[3300,3600,3900,4500,5500],[25,50,70,130,170])
    s=read('hd','uvb'); f=surface(s['w'],s['f']); sv_=read('hd','vis'); cu=lambda l:np.interp(l,s['w'],gaussian_filter1d(f,60)); g=cu(5500.)/np.interp(5500,sv_['w'],gaussian_filter1d(sv_['f'],60)); cv=lambda l:np.interp(l,sv_['w'],gaussian_filter1d(sv_['f'],60)*g)
    for src in P:
        for T in (None,10000,12000,15000,18500):
            SU=fake(src,'uvb',150,75,5400,su,wd=T,cal=cu); SV=fake(src,'vis',150,75,11000,sv,wd=T,cal=cv); r={}; fit={}
            for n in P:
                if n==src: continue
                vu,vv=shift(SU,P[n]['uvb'],5000,5440,vs=60),speed(SV,n,P[n]['vis'])[0]; q=reds(SU,SV,P[n]['uvb'],P[n]['vis'],vu,vv,75); fit[n]=round(q,2)
                if abs(q)>.20: continue
                d,e,b,rr=white(SU,SV,P[n]['uvb'],P[n]['vis'],vu,vv,75); r[n]=(round(float(d),3),round(float(e),3))
            w=word(r); print('  ',src,T,'red lines',fit,r,'->',w); out['blue %s %s'%(src,T)]=dict(r=r,fit=fit,word=w)
    json.dump(out,open(D+'../tests.json','w'),indent=1)
def star():
    """the one look: both series, every pattern; marks as in marks.md"""
    P={n:{a:read(n,a) for a in ('uvb','vis')} for n in VPAT}; out={}
    for n in P:
        for a in P[n]: P[n][a]['rest']=VPAT[n]-P[n][a]['b']
    for k,pred in ((1,165.),(2,157.)):
        SU,SV=read('star%d'%k,'uvb'),read('star%d'%k,'vis'); SU['fast']=SV['fast']=True; o=out['series %d'%k]={}
        R=sharp(SV,P['hd']['vis']); o['sharp']=dict(header=(float(SU['R']),float(SV['R'])),air=R)
        if abs(R/SV['R']-1)>.10: SU['R']*=R/SV['R']; SV['R']=R
        print('SERIES',k,'sharpness',o['sharp'],'used %.0f %.0f'%(SU['R'],SV['R']))
        q={n:speed(SV,n,P[n]['vis']) for n in P}; w={n:rotation(SV,P[n]['vis'],q[n][0]) for n in P}
        u={n:shift(SU,P[n]['uvb'],5000,5440,vs=60) for n in P}; W=float(np.median([np.median(w[n]) for n in P]))
        fit={n:reds(SU,SV,P[n]['uvb'],P[n]['vis'],u[n],q[n][0],W) for n in P}; use=[n for n in P if abs(fit[n])<=.20]
        for n in P: print('  ',n,'speed %.1f (spread %.1f, clock %.1f)'%(q[n][2],q[n][3],q[n][1]),'width',np.round(w[n]),'red lines %.2f'%fit[n],'SPEAKS' if n in use else '-')
        V=float(np.median([q[n][2] for n in P])); print('   speed %.1f, predicted %.0f; width %.1f; patterns that speak'%(V,pred,W),use)
        o.update(speed={n:list(map(float,q[n])) for n in P},width={n:list(map(float,w[n])) for n in P},fit=fit,use=use,V=V,W=W)
        for name,line in (('H alpha',6562.8),('He II',4685.7),('He I',5875.6),('H beta',4861.3)):
            S,a=(SU,'uvb') if line<5500 else (SV,'vis'); r={}
            for n in P: r[n]=glow(S,P[n][a],(u[n] if a=='uvb' else q[n][0])+P[n][a]['rest'],W,line=line)
            o[name]={n:{c:float(d) for c,d in r[n].items()} for n in P}
            print('  ',name,{n:(round(r[n]['core'],2),'+-%.2f'%r[n]['err'],'width %.0f'%r[n]['fwhm'],'at %.0f'%r[n]['cen']) for n in P})
        r={n:white(SU,SV,P[n]['uvb'],P[n]['vis'],u[n],q[n][0],W) for n in P}
        o['blue']={n:(float(r[n][0]),float(r[n][1]),r[n][2].tolist(),r[n][3].tolist()) for n in P}
        print('   blue light',{n:(round(float(r[n][0]),3),round(float(r[n][1]),3)) for n in P},'->',word({n:r[n][:2] for n in use}))
        r={n:second(SV,P[n]['vis'],q[n][0],W,V) for n in P}; o['second']=r
        print('   second star',{n:(round(a['best'],3),round(a['at']),'impossible %.3f'%a['far']) for n,a in r.items()})
    json.dump(out,open(D+'../star.json','w'),indent=1)
if __name__=='__main__':
    if sys.argv[1]=='test': test()
    elif sys.argv[1]=='star': star()
