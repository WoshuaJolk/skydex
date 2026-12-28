import sys; from detail import *
def eph(o,X,A,t):
    e=body(5,t)[:3]; s_=sun(t)[:3]; H=float(o.o['H']); d=X[:,:3]-e; D0=np.linalg.norm(d,axis=1); d=d-X[:,3:]*(D0/(299792.458*86400))[:,None]; D=np.linalg.norm(d,axis=1)/AU; r=np.linalg.norm(X[:,:3]-s_,axis=1)/AU; R=np.linalg.norm(e-s_)/AU; ph=np.arccos(np.clip((r*r+D*D-R*R)/(2*r*D),-1,1)); el=np.degrees(np.arccos(np.clip((R*R+D*D-r*r)/(2*R*D),-1,1))); tn=np.tan(ph/2); V=H+5*np.log10(r*D)-2.5*np.log10(np.maximum(.85*np.exp(-3.33*tn**.63)+.15*np.exp(-1.87*tn**1.22),1e-9)); return np.degrees(np.arctan2(d[:,1],d[:,0]))%360,np.degrees(np.arcsin(d[:,2]/np.linalg.norm(d,axis=1))),V,el,D
if __name__=='__main__':
    des,Tm,Te=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); o,qm,SM,AM,mm=hitters(des,Tm,500,4); o,qe,SE,AE,me=hitters(des,Te,250,5); print('Moon paths',len(mm),'c=%.4f'%qm['c'],'Earth paths',len(me),'c=%.4f'%qe['c'],cal(np.median(me['t'])))
    SM,AM,SE,AE=SM[:60],AM[:60],SE[:60],AE[:60]; np.savez('jl3_paths.npz',SM=SM,SE=SE,t0=o.t0)
    print('date  | V  sun-angle | Moon-path RA Dec, length" x width" | Earth-path offset "')
    rows=[]; t=jd(2008,6,1)
    ts=list(np.arange(jd(2008,6,1),jd(2026,12,1),6.))+[jd(2026,12,15),jd(2026,12,28),jd(2027,1,5),jd(2027,1,10),jd(2027,1,20),jd(2027,2,1),jd(2027,2,15),jd(2027,3,1),jd(2027,3,15),jd(2027,4,1),jd(2027,4,15)]
    XM,XE,tp=SM.copy(),SE.copy(),o.t0
    for t in ts:
        XM=goto(XM,tp,AM,t); XE=goto(XE,tp,AE,t); tp=t
        a,d,V,el,D=eph(o,XM,AM,t); b,f,_,_,_=eph(o,XE,AE,t); c=np.cos(np.radians(d.mean())); ra0,de0=np.median(a),np.median(d); x=np.r_[(a-ra0)*c,(b-ra0)*c]*3600; y=np.r_[d-de0,f-de0]*3600; w=np.linalg.svd(np.c_[x-x.mean(),y-y.mean()],compute_uv=0); 
        if np.median(V)<25.2 and np.median(el)>50 or t>jd(2026,12,2): print('%s V %.1f sun %3.0f  RA %.4f Dec %+.4f  Moon paths %.1f x %.1f  Earth paths centre %+.1f %+.1f size %.1f x %.1f  dist %.3f'%(cal(t)[:10],np.median(V),np.median(el),ra0,de0,np.ptp(x[:60]),np.ptp(y[:60]),np.median(x[60:]),np.median(y[60:]),np.ptp(x[60:]),np.ptp(y[60:]),np.median(D)))
