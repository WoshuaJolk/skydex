"""What would decide? Add made-up future data (no noise) from one weight to the real data and fit the other weight."""
from more import *
def add(q,m,years,gaia):
    o,z,z2=resid(q,2.,m,CFG,True);t=np.array(years,float);V=star(q,2.,m,t)[2]+z2[0]
    T=np.r_[tr,t];Y=np.r_[yr,V];S=np.array(list(sv)+['APOG']*len(t),dtype=object);E=np.r_[R.rv_err_kms.values,np.full(len(t),.08)];a=[ta,s,c,pf,ya,ea]
    if gaia:   # same scans again 5 years later, up to 2025.0
        t2=ta+5;k=t2<2025.05;e_,n_,_=star(q,2.,m,t2);y=q[6]*(e_*s+n_*c)+(q[6]+ZP)*pf+np.c_[s,c,s*(t2-TR),c*(t2-TR)]@z;a=[np.r_[u,w[k]] for u,w in zip(a,(t2,s,c,pf,y,ea))]
    return {**CFG,'data':(*a,T,Y,S,E)}
def job(a):
    nm,m,C,st,seed=a
    if seed<0:return nm,m,warm((m,st,C,None))[2]
    return nm,m,one((2.,m,seed+50,C))[2]
if __name__=='__main__':
    t0=time.time();B=json.load(open('best.json'));B={float(k):v for k,v in B.items()}
    C60={**CFG,'pmax':60.};mt=float(sys.argv[1])
    with mp.Pool(5) as po:
        r=[po.apply_async(one,((2.,mt,i,C60),)) for i in range(5)];r=min((x.get() for x in r),key=lambda x:x[2]);q=r[3]
        print('truth: weight %.1f, chi2 %.1f, P %.0f e %.2f closest %.1f, tilt %.0f; speeds 2027-30'%(mt,r[2],np.exp(q[0]),np.hypot(q[1],q[2]),q[3],np.degrees(np.arccos(q[4]))),(star(q,2.,mt,np.arange(2027.,2031))[2]+resid(q,2.,mt,CFG,True)[2][0]).round(1),flush=True)
        S={'2027.0':([2027.],0),'2027, 2028':([2027.,2028.],0),'2027 to 2030':([2027.,2028.,2029.,2030.],0),'Gaia to 2025':([],1),'Gaia to 2025, 2027':([2027.],1)};J=[]
        for nm,(y,g) in S.items():
            C=add(q,mt,y,g)
            for m in (1.75,2.5,3.,3.6,6.,8.5,12.,18.):J+=[po.apply_async(job,((nm,m,C,[B[m],q],-1),)),po.apply_async(job,((nm,m,C,None,0),))]
        o=[x.get() for x in J]
        for nm in S:
            d={m:min(x[2] for x in o if x[0]==nm and x[1]==m) for m in (1.75,2.5,3.,3.6,6.,8.5,12.,18.)};c0=min(d.values());print('  + %-20s extra chi2'%nm,{m:round(float(v-c0),1) for m,v in d.items()},flush=True)
    print(round(time.time()-t0))
