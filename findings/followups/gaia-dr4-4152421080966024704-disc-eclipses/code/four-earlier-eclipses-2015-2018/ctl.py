"""Controls: share of light in V, false dips, blind period, the 2023 eclipse."""
import ecl;from ecl import *;import multiprocessing as mp
def var(f):
    def r2(q):x=res(q);x[len(z)+len(a)]=(q[0]-f)/.001;return x
    q0=np.r_[f,.65,np.tile([0,1.3,5,5],9)].astype(float);q0[10]=-2;lo=np.r_[.4,.4,np.tile([-9,0,1.5,1.5],9)];hi=np.r_[1.01,1,np.tile([9,5,10,10],9)]
    r=least_squares(r2,q0,bounds=(lo,hi),loss='soft_l1',x_scale=np.r_[.05,.05,np.tile([.5,.1,.5,.5],9)]);C=np.linalg.pinv(r.jac.T@r.jac);er=np.sqrt(np.diag(C));_,_,E=unpack(r.x);o=[]
    for i,c in enumerate(CY):
        J=np.array([1,0,-.5,.5]);s=slice(2+4*i,6+4*i);tc,D,w1,w2=E[c];o.append((c,tc+(w2-w1)/2,np.sqrt(J@C[s,s]@J),D,er[3+4*i],w1+w2))
    return f,2*r.cost,o
if __name__=='__main__':
    with mp.Pool(5) as po:R=po.map(var,[.55,.6,.65,.7,.75])
    for f,c,o in R:
        print('V share %.2f chi2 %.1f'%(f,c),' | '.join('%d: %+.1f(%.1f) D %.2f(%.2f) w %.1f'%x for x in o if x[0]<4));x=np.array(o)[1:8];w=1/np.hypot(x[:,2],.7);p,cv=np.polyfit(x[:,0],T0+P*x[:,0]+x[:,1],1,w=w,cov='unscaled');print('    period 2016-2022 %.2f +- %.2f, T0 %.2f'%(p[0],cv[0,0]**.5,p[1]),'left',(T0+P*x[:,0]+x[:,1]-np.polyval(p,x[:,0])).round(1))
    # same distance from the middle: ASAS-SN 2018 g point against later years
    q=n[abs(n.dt)>18];print('quiet nights %d; below 0.80: %d; V only %d, below .80: %d'%(len(q),(q.rel<.8).sum(),(q.band=='V').sum(),((q.band=='V')&(q.rel<.8)).sum()));print(q[q.rel<.8][['mjd','camera','rel','e','n','q','dt']].to_string())
    v=n[n.band=='V'];t,y,e=v.mjd.values,v.rel.values,v.e.values
    def box(P_,y,W=9.):
        x=t%P_;o=np.argsort(x);x=x[o];X=np.r_[x,x+P_];w=1/e[o]**2;A=np.r_[0,np.cumsum(np.tile((1-y[o])*w,2))];B=np.r_[0,np.cumsum(np.tile(w,2))];i=np.arange(len(x));j=np.searchsorted(X,x+W);return ((A[j]-A[i])/np.sqrt(B[j]-B[i])).max()
    F=np.arange(1/700,1/100,2e-6);S=np.array([box(1/f_,y) for f_ in F]);print('V nights',len(v),v.mjd.min(),v.mjd.max());pk=[]
    for i in np.argsort(-S):
        if all(abs(F[i]-F[k])>1e-4 for k in pk):pk.append(i)
        if len(pk)>5:break
    print([(round(1/F[i],1),round(S[i],1)) for i in pk]);g=np.random.default_rng(1);print('shuffled',[round(max(box(1/f_,yy) for f_ in F[::4]),1) for yy in [g.permutation(y) for _ in range(10)]])
    b=S>.98*S.max();print('periods within 2%% of the best: %.1f to %.1f near main'%(1/F[b&(abs(1/F-385)<10)].max() if (b&(abs(1/F-385)<10)).any() else 0,1/F[b&(abs(1/F-385)<10)].min() if (b&(abs(1/F-385)<10)).any() else 0))
    c=n[n.cyc==4];print(c[abs(c.dt)<14].to_string())
