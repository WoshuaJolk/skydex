"""Three-body fit of TIC 134100174. usage: fit3.py blind|full"""
import sys,json,time;from tri import *;from scipy.optimize import least_squares
NS=int(sys.argv[2]) if len(sys.argv)>2 else 12;mode=sys.argv[1] if len(sys.argv)>1 else 'full'
# TESS mid-times (BTJD) and |b| (solar radii) of the entry; then windows where TESS saw no eclipse
TT=np.array([1559.51227,2287.2872,3037.0603])+B0;TB=np.array([.0631,1.0182,1.6216]);SB=np.array([.015,.02,.02])
NO=np.array([3014.9068,3724.2394,3742.5676,3764.6504,4047.6357,4065.9869,4349.0724])+B0
d=asn();P=40.43194;x=((d.bjd-2458559.51227)/P)%1;near=(np.minimum(x,1-x)*P<1.2)|(abs(x-.5441)*P<1.6);d=d[near].copy()
d['s']=d.camera.map({'bg':.012,'bG':.014,'bo':.022,'bk':.028})*np.where(d.quality==0,1,1.8);d['iv']=d.band.eq('V');t=d.t.values
def unpack(q):return MU+q[:15]*SD,1.015+.012*q[15],.779+.012*q[16],.31+.03*q[17],.27+.03*q[18]
def line(o,t):
    """straight-line pass: time and signed distance of the closest approach"""
    v=np.hypot(o[:,3],o[:,4]);return t-(o[:,0]*o[:,3]+o[:,1]*o[:,4])/v**2,(o[:,0]*o[:,4]-o[:,1]*o[:,3])/v*215.032*np.where(o[:,2]<0,1,-1)
def res(q,use=mode=='full',parts=False):
    p,R1,R2,lv,lg=unpack(q)
    if min(p[:3])<.2 or not 0<p[4]<.6:return np.full(len(q)+3+3+7+len(d)*use,1e3)
    o=traj(p,np.r_[TT,NO,t] if use else np.r_[TT,NO]);tc,b=line(o[:10],np.r_[TT,NO]);r=[q,np.clip((tc[:3]-TT)/.003,-3e3,3e3),(np.abs(b[:3])-TB)/SB,np.clip((R1+R2+.01-np.abs(b[3:]))/.02,0,None)]
    if use:
        f=flux(o[10:],R1,R2,np.where(d.iv,lv,lg));e=(d.r.values+2.5*np.log10(f))/d.s.values;r.append(np.sign(e)*np.minimum(abs(e),12)**1*1.0)
    return r if parts else np.concatenate(r)
def model(q):
    p,R1,R2,lv,lg=unpack(q);return -2.5*np.log10(flux(traj(p,t),R1,R2,np.where(d.iv,lv,lg)))
def solve(seed,use):
    g=np.random.default_rng(seed);q=np.zeros(19);q[5]=g.uniform(-1,3);q[7]=g.normal();q[6]=g.normal()*.5
    # get the period and phase right first
    from scipy.optimize import minimize
    for _ in range(8):
        p=unpack(q)[0];tc,b,pr=conj(p,TT[:2],6);dt=TT[:2]-tc;q[8]+=(dt[0]-(dt[1]-dt[0])/(TT[1]-TT[0])*TT[0])/SD[8]*.9;q[3]+=(dt[1]-dt[0])/18/SD[3]*.9
    loss=dict(loss='soft_l1',f_scale=3) if use else {}
    r=least_squares(lambda q:res(q,False),q,x_scale='jac',max_nfev=30)
    if use:r=least_squares(lambda q:res(q,True),r.x,x_scale='jac',max_nfev=30,**loss)
    return r
if __name__=='__main__':
    import multiprocessing as mp;t0=time.time()
    with mp.Pool(5) as po:R=po.starmap(solve,[(i,mode=='full') for i in range(NS)])
    R=sorted(R,key=lambda r:r.cost);print(mode,'time',round(time.time()-t0));seen=[]
    for r in R[:36]:
        p=unpack(r.x)[0];tc,b,pr=conj(p,TT,4);k=tuple(np.sign(b[:3]))
        if k in seen and len(seen)>0:continue
        seen.append(k);a=res(r.x,True,True);print('cost*2 %.1f'%(2*r.cost),'Gaia %.1f timing %.1f b %.1f none %.1f ASAS-SN %.0f (no eclipse %.0f, n %d)'%(*[(v**2).sum() for v in a],(np.minimum(abs(d.r/d.s),12)**2).sum(),len(d)),'b',b.round(3),'pulls',r.x.round(1).tolist())
        np.save(f'best_{mode}_{len(seen)}.npy',r.x)
        d['mod']=model(r.x);j=d[(d['mod']>.02)|(d.r>.05)&(d.quality==0)];print(j.groupby(j.bjd.round(1)).agg(yr=('yr','mean'),r=('r','median'),mod=('mod','median'),q=('quality','max'),cam=('camera','first')).round(3).to_string())
        if len(seen)>=3:break
