import sys; sys.argv=['x']; exec(open('sim.py').read().split("if __name__")[0])
for case,ok in (('VP113',(.1,.01)),('C34',(.5,.05))):
    res={}
    for tag,integ,dt in (('std','mercurius' if case=='C34' else 'whfast',.4),('half','mercurius' if case=='C34' else 'whfast',.2),('ias15','ias15',.4)):
        s=base(); copies(s,case,0,10); s.integrator=integ; s.dt=dt*YR; L=[]
        for t in range(0,30001,100):
            s.integrate(t*YR,exact_finish_time=1); s.synchronize(); x,v=XV(s); a,e,*_,r=el(x[5:],v[5:]); L.append((a,a*(1-e),r))
        res[tag]=np.array(L)
    for tag in('half','ias15'):
        d=np.abs(res[tag]-res['std']); far=res['std'][:,2]>100 if case!='VP113' else res['std'][:,2]>0; print(case,tag,'largest difference a',round(float(d[:,0][far].max()),4),'q',round(float(d[:,1][far].max()),5),'allowed',ok)
