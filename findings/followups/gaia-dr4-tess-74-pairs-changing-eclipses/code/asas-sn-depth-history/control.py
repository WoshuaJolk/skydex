"""Control: the TESS history run backwards in time. A real match must prefer the true direction. Also a constant."""
from windows import *
def job(a):
    n,ec=a;r,m,s=prep(n);h=m if ec=='main' else s
    if len(h)<2 or h[:,1].max()<2:return None
    p2=0. if ec=='main' else r.phase_of_second_eclipse
    if not np.isfinite(p2):return None
    po=r.phase_of_second_eclipse if ec=='main' else 0.;po=po if np.isfinite(po) else .5
    d=load(n);v=F.loc[n];P,t0,w=r.period_d,r.mid_eclipse_btjd,v.w;t=d.t.values;y=yr(t);lim=min(.25,.12*P);x=(((t-t0)/P-p2+.5)%1-.5)*P;z=(((t-t0)/P-po+.5)%1-.5)*P
    k=(y>h[0,0]-.4)&(y<h[-1,0]+.35)&(abs(z)>min(2.5*w+lim*.5,.2*P))
    if k.sum()<40:return None
    x,f,e,tt,yy=x[k],d.f.values[k],d.s.values[k],t[k],y[k];u=(tt-tt.mean())/max(np.ptp(tt),1);SH=np.arange(-lim,lim+1e-6,w*.4);DR=np.array([-1,-.5,0,.5,1])*lim*.6
    D=np.interp(yy,h[:,0],h[:,1])/100;B=np.interp(h[0,0]+h[-1,0]-yy,h[:,0],h[:,1])/100;q=[solve(x,T,f,e,tt,w,SH,DR,u) for T in(D,np.ones(len(x)),B)]
    if any(i is None for i in q):return None
    b=q[0];A=K(x-b[1]-b[2]*u,w);res=max(1,np.median(((1-f)/e-b[3]*A*D/e)**2)/.455);cy=len(np.unique(np.round((tt-t0)/P-p2)[A>.6]));return n,ec,cy,(q[0][0]-q[1][0])/res,(q[2][0]-q[1][0])/res
if __name__=='__main__':
    with Pool(10) as p:R=pd.DataFrame([i for i in p.map(job,[(n,e) for n in F.index for e in('main','second')],chunksize=2) if i],columns='n eclipse nights true_gain reversed_gain'.split())
    R.to_csv('control.csv',index=False);R=R[R.nights>=4]
    for nm,q in(('74 list',R[~R.n.str.startswith('P')]),('21 list',R[R.n.str.startswith('P')])):
        g=q.groupby('n')[['true_gain','reversed_gain']].sum();print(nm,'tested',len(g),'| true: >9',(g.true_gain>9).sum(),'>25',(g.true_gain>25).sum(),'<-9',(g.true_gain<-9).sum(),'| reversed: >9',(g.reversed_gain>9).sum(),'<-9',(g.reversed_gain<-9).sum(),'| true beats reversed',(g.true_gain>g.reversed_gain).sum());print('  not >9:',g[g.true_gain<=9].round(1).T.to_dict());print('  reversed >9:',g[g.reversed_gain>9].round(1).T.to_dict())
    print('not tested:',[n for n in T.index if n not in set(R.n)])
