"""Three windows per eclipse: before TESS, during TESS, after TESS. The eclipse may sit up to 6 h (or 12% of the period) off and may drift; the deepest solution is kept.
During TESS: constant depth against the TESS curve times one scale k. Before / after: mean depth divided by k. Errors: nights drawn again at random. False depth: same search at wrong phases."""
from depth import *
F=pd.read_csv('fit.csv',dtype={'n':str}).set_index('n')
def solve(x,D,f,e,tt,w,SH,DR,u):
    """best scale of template D*K over shift and drift"""
    b=None;y=(1-f)/e
    for s in SH:
        for dr in DR:
            A=K(x-s-dr*u,w);M=np.vstack([A*D,np.ones(len(A))])/e;g=(A>.6)
            if g.sum()<4:continue
            G=M@M.T;v=M@y;det=G[0,0]*G[1,1]-G[0,1]**2
            if det<=0:continue
            q0=(G[1,1]*v[0]-G[0,1]*v[1])/det;gain=q0**2*det/G[1,1]*np.sign(q0)
            if b is None or gain>b[0]:b=(gain,s,dr,q0)
    return b
def job(a):
    n,ec=a;r,m,s=prep(n);h=m if ec=='main' else s
    if len(h)<2 or h[:,1].max()<2:return None
    p2=0. if ec=='main' else r.phase_of_second_eclipse
    if not np.isfinite(p2):return None
    d=load(n);v=F.loc[n];P,t0,w=r.period_d,r.mid_eclipse_btjd,v.w;t=d.t.values;y=yr(t);lim=min(.25,.12*P);rng=np.random.default_rng(1);o={'n':n,'eclipse':ec,'G':r.g_mag,'P':P,'first':h[0,1],'efirst':h[0,2],'last':h[-1,1],'elast':h[-1,2],'y_first':h[0,0],'y_last':h[-1,0],'change':r.change}
    po=r.phase_of_second_eclipse if ec=='main' else 0.;po=po if np.isfinite(po) else .5
    W={'pre':(2010,h[0,0]-.4),'tess':(h[0,0]-.4,h[-1,0]+.35),'post':(h[-1,0]+.35,2030)}
    def data(lo,hi,ph0):
        k=(y>lo)&(y<hi);x=(((t-t0)/P-ph0+.5)%1-.5)*P;z=(((t-t0)/P-po+.5)%1-.5)*P;k&=(abs(x)<P*.5)&((abs(z)>min(2.5*w+lim*.5,.2*P)));return x[k],d.f.values[k],d.s.values[k],t[k]
    SH=np.arange(-lim,lim+1e-6,w*.4);DR=np.array([-1,-.5,0,.5,1])*lim*.6
    for nm,(lo,hi) in W.items():
        x,f,e,tt=data(lo,hi,p2)
        if len(x)<40:continue
        u=(tt-tt.mean())/max(np.ptp(tt),1);D=np.interp(yr(tt),h[:,0],h[:,1])/100 if nm=='tess' else np.ones(len(tt))
        b=solve(x,D,f,e,tt,w,SH,DR,u)
        if b is None:continue
        A=K(x-b[1]-b[2]*u,w);g=A>.6;cy=np.floor(tt/P+.5*0);cyc=np.round((tt-t0)/P-p2);nn=len(np.unique(cyc[g]))
        J=[];uc=np.unique(cyc[A>.05]);M=np.vstack([A*D,np.ones(len(A))])/e;Y=(1-f)/e;bg=A<=.05;Gb=M[:,bg]@M[:,bg].T;vb=M[:,bg]@Y[bg];GG=[(M[:,cyc==c][:,A[cyc==c]>.05]) for c in uc];YY=[Y[cyc==c][A[cyc==c]>.05] for c in uc];GM=np.array([q@q.T for q in GG]);VM=np.array([q@z for q,z in zip(GG,YY)])
        for _ in range(300):
            c=np.bincount(rng.integers(0,len(uc),len(uc)),minlength=len(uc));g2=Gb+np.tensordot(c,GM,1);v2=vb+c@VM
            if g2[0,0]>1e-9:J.append(np.linalg.lstsq(g2,v2,rcond=None)[0][0])
        sc=1. if nm=='tess' else 100;o.update({nm:b[3]*sc,'e_'+nm:np.std(J)*sc,'sh_'+nm:b[1]*24,'nights_'+nm:nn,'y_'+nm:yr(tt[g]).mean()})
        if nm=='tess':
            c=solve(x,np.ones(len(x)),f,e,tt,w,SH,DR,u);res=np.median(((1-f)/e-b[3]*A*D/e)**2)/.455;o['gain']=(b[0]-c[0])/max(1,res)
        fx=[]
        for off in(.15,.2,.25,.3,.35,.65,.7,.75,.8,.85):
            if min(abs((off-q+.5)%1-.5) for q in(0.,po if ec=='main' else p2,p2))*P<lim+2.5*w:continue
            x2,f2,e2,t2=data(lo,hi,off);u2=(t2-t2.mean())/max(np.ptp(t2),1)
            if len(x2)<40:continue
            z=solve(x2,np.ones(len(x2)),f2,e2,t2,w,SH,DR,u2)
            if z:fx.append(z[3]*100)
        o['false_'+nm]=np.median(fx) if fx else np.nan
    return o
if __name__=='__main__':
    with Pool(10) as p:R=pd.DataFrame([x for x in p.map(job,[(n,e) for n in F.index for e in('main','second')],chunksize=2) if x])
    for w in('pre','post'):R[w+'_s']=R[w]/R.tess;R['e_'+w+'_s']=np.hypot(R['e_'+w]/R.tess,R[w+'_s']*R.e_tess/R.tess)
    R.to_csv('windows.csv',index=False);pd.set_option('display.width',250)
    print(R[['n','eclipse','P','tess','e_tess','gain','nights_tess','first','y_pre','nights_pre','pre_s','e_pre_s','false_pre','last','y_last','y_post','nights_post','post_s','e_post_s','false_post']].round(2).to_string(index=False))
