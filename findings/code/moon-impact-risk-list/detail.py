import sys; from deep import *
def hitters(des,T,n=6000,b=4,wide=1.):
    o=Obj(load()[des]); o.split(max(T,o.t0+400)); keep=[k for k in range(o.res.shape[1]) if np.abs(o.res[:,k]).max()>0]; o.B=np.c_[o.dir,o.res[:,keep]]; z=np.linspace(-4.5,4.5,400); s,A=o.states(z); r=run(s,o.t0,A,tstart=T-32,t1=T+32,nth=1); best=None
    for g in sorted(segments(r,z,b,1e-8),key=lambda g:g[1])[:6]:
        q=home(o,b,g)
        if q and (best is None or q['d0']<best['d0']): best=q
    q=best; K=o.B.shape[1]; hw=3*reff(b,q['v'])/q['s1']; Q=np.linalg.qr(np.c_[q['e'],np.eye(K)])[0][:,:K]; Q[:,0]=q['e']; rng=np.random.default_rng(9); y=np.c_[q['c']+rng.uniform(-hw,hw,n),rng.standard_normal((n,K-1))]; s,A=par2state(o,o.x0+(y@Q.T)@o.B.T)
    r=run(s,o.t0,A,tstart=q['t']-3,t1=q['t']+3,nth=2,thr=1e6); m=r[(r['body']==b)&(r['dmin']<RAD[b])]; return o,q,s[m['clone']],A[m['clone']],m
if __name__=='__main__':
    des,T=sys.argv[1],float(sys.argv[2]); o,q,S,A,m=hitters(des,T,int(sys.argv[3]) if len(sys.argv)>3 else 3000); print(des,'strike paths',len(m),'line offset c=%.2f sigma'%q['c'],'time',cal(m['t'].min()),'to',cal(m['t'].max()),'UT approx (TDB-69s)')
    # impact point: straight-line entry through the lunar sphere from the closest-approach geometry (good to a few degrees)
    tm=np.median(m['t']); M=body(4,tm); E=body(5,tm)[:3]-M[:3]; Sn=sun(tm)[:3]-M[:3]; E/=np.linalg.norm(E); Sn/=np.linalg.norm(Sn); vh=m['v']/np.linalg.norm(m['v'],axis=1)[:,None]; back=np.sqrt(RM**2-m['dmin']**2); P=m['r']-vh*back[:,None]; P/=np.linalg.norm(P,axis=1)[:,None]
    near=P@E>0; dark=P@Sn<0; print('Moon phase: %.0f%% lit'%(50*(1+E@Sn)),'| faces Earth %.0f%% | in the dark %.0f%% | both %.0f%%'%(100*near.mean(),100*dark.mean(),100*(near&dark).mean()),'| speed %.1f km/s'%(np.median(np.sqrt((m['v']**2).sum(1)))/86400))
    H=float(o.o['H']); 
    def track(t):
        X=goto(S[:40],o.t0,A[:40],t); e=body(5,t)[:3]; s_=sun(t)[:3]; d=X[:,:3]-e; D=np.linalg.norm(d,axis=1)/AU; r=np.linalg.norm(X[:,:3]-s_,axis=1)/AU; R=np.linalg.norm(e-s_)/AU; ph=np.arccos(np.clip((r*r+D*D-R*R)/(2*r*D),-1,1)); al=np.degrees(ph); el=np.degrees(np.arccos(np.clip((R*R+D*D-r*r)/(2*R*D),-1,1))); tn=np.tan(ph/2); p1=np.exp(-3.33*tn**.63);p2=np.exp(-1.87*tn**1.22); V=H+5*np.log10(r*D)-2.5*np.log10(np.maximum(.85*p1+.15*p2,1e-9)); ra=np.degrees(np.arctan2(d[:,1],d[:,0]))%360; de=np.degrees(np.arcsin(d[:,2]/np.linalg.norm(d,axis=1))); return np.median(ra),np.median(de),np.median(V),np.median(el),np.median(D),np.ptp(((ra-ra[0]+180)%360-180))*60,np.ptp(de)*60
    print('before the strike: days, date, RA, Dec, V, Sun angle, distance au, spread arcmin')
    for k in (120,90,60,45,30,21,14,10,7,5,3,2,1):
        t=q['t']-k
        if t>o.t0: x=track(t); print('  -%3d %s RA %.1f Dec %+.1f V %.1f sun %.0f d %.4f spread %.1f x %.1f'%(k,cal(t)[:10],*x))
    # earlier chances to have been seen since discovery
    br=[]; t=o.t0+30
    while t<min(q['t']-150,jd(2026,12,27)):
        x=track(t)
        if x[2]<21.5 and x[3]>60: br.append((round(x[2],1),cal(t)[:10],round(x[3]),round(x[5])))
        t+=4
    br.sort(); print('best earlier views on a strike path (V, date, Sun angle, spread arcmin):',br[:8])
