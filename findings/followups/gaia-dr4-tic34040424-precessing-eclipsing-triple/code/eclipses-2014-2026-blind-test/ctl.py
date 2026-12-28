"""Controls and rivals."""
from fore import *
D=pd.read_pickle('D.pkl');G=D[(D.quality==0)&(D.set=='SN')].copy();t,V,r,s=G.t.values,(G.band=='V').values,G.r.values,G.s.values;x0=np.loadtxt('best.txt')
def m_(x,tt=t,l=0.):
    o=traj(x,tt,.08);R=x[15];return np.where(V,-2.5*np.log10(flux(o,R,K*R,l,u=(.47,.23))),-2.5*np.log10(flux(o,R,K*R,l,u=(.60,.17))))
c0=(r**2/s**2).sum();gain=lambda m:c0-((r-m)**2/s**2).sum()
def sh(dt):return gain(m_(x0,t+dt))
def night(y):return y.assign(k=np.floor(y.bjd-.1)).groupby('k')
if __name__=='__main__':
    m=m_(x0);j=m>.01;out=~(m>0);pr=print;pr('n',len(G),'in eclipse',j.sum(),'gain',round(gain(m)));pr('chi2 per reading outside eclipse %.3f'%np.mean(r[out]**2/s[out]**2),' median-based',1.4826*np.median(abs(r[out]/s[out])))
    a=G[j].assign(m=m[j]);N=[y for _,y in night(a)];w=[((y.r*y.m/y.s**2).sum(),(y.m**2/y.s**2).sum()) for y in N];w=np.array(w);g=np.random.default_rng(2);bs=[(lambda z:z[:,0].sum()/z[:,1].sum())(w[g.integers(0,len(w),len(w))]) for _ in range(4000)];pr('scale %.3f, night bootstrap error %.3f, nights %d'%(w[:,0].sum()/w[:,1].sum(),np.std(bs),len(w)))
    for b in('V','g'):
        q=a[a.band==b];pr(b,len(q),'scale',round((q.r*q.m/q.s**2).sum()/(q.m**2/q.s**2).sum(),3),'+-',round((q.m**2/q.s**2).sum()**-.5,3))
    q=night(a[a.m>.04]).agg(bjd=('bjd','mean'),yr=('yr','mean'),n=('r','size'),r=('r','mean'),m=('m','mean'),s=('s',lambda v:(1/v**2).sum()**-.5));pr(q.round(4).to_string());q.to_csv('nights.csv',index=False)
    with mp.Pool(10) as po:
        S=np.sort(g.uniform(-10.4,10.4,1200));S=S[abs(S)>.6];Z=np.array(po.map(sh,S));pr('shift control: real %.0f; %d wrong shifts: best %.0f, median %.0f'%(gain(m),len(S),Z.max(),np.median(Z)))
        F=np.arange(-.12,.1201,.005);f=np.array(po.map(sh,F));k=f.argmax();c=np.polyfit(F[k-4:k+5],f[k-4:k+5],2);pr('best time shift %.1f min +- %.1f (scaled errors x1.15)'%(-c[1]/2/c[0]*1440,(-1/c[0])**.5*1440*1.15))
    # rivals
    A=np.array([1.0576719861536328,.34307825438093226,.1597235411166142,20.833612785768413,.34995,88.89845,233.0201,271.351,-2.3556732895605696,304.8681,.15195,104.9611,233.382,286.872,-116.02,1.1309])
    from polish import po as pol
    R2=pol((np.loadtxt('best_2.txt'),.05));pr('gain, entry vector %.0f; my fit %.0f; rival that never crosses the centre (Gaia+TESS chi2 %.0f) %.0f'%(gain(m_(A)),gain(m),R2[0],gain(m_(R2[1]))))
    # straight clock, fixed shape: period and time refit to the survey itself
    P=20.8561399;ph=lambda P,t0:(t-t0+P/2)%P-P/2
    sector=TP[0];o=traj(x0,TP[0]+np.linspace(-.3,.3,241),.05);best=[]
    for lab,sec in(('2018 shape',0),('2023 shape',2)):
        z=np.linspace(-.3,.3,241);y=-2.5*np.log10(flux(traj(x0,TP[sec]+z,.05),x0[15],K*x0[15],u=(.58,.18)));H=max((gain(np.interp(ph(P_,t_),z,y,0,0)),P_,t_) for P_ in P+np.linspace(-.004,.004,41) for t_ in TP[2]+np.linspace(-.12,.12,49));pr('fixed',lab,'best gain %.0f at P %.5f'%H[:2])
    # secondaries
    o=traj(x0,t,.08);d=np.hypot(o[:,0],o[:,1])*RS;R=x0[15];q=(o[:,2]>0)&(d<R*(1-K));w=1/s[q]**2;pr('secondaries: n %d mean %.4f +- %.4f mag'%(q.sum(),(w*r[q]).sum()/w.sum(),w.sum()**-.5))
    # dips outside
    e=G[(m<=0)&~((o[:,2]>0)&(d<R*(1+K)))];n=night(e).agg(bjd=('bjd','mean'),n=('r','size'),r=('r','median'),s=('s',lambda v:(1/v**2).sum()**-.5));n=n[n.n>=3];pr('quiet nights with 3+ images %d; fainter than .05: %d'%(len(n),(n.r>.05).sum()));pr(n[n.r>.04].round(4).to_string())
