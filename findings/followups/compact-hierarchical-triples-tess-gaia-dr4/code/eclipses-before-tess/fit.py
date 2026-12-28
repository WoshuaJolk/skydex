"""Refit the author's model with ASAS-3 and ASAS-SN added. usage: fit.py PRO|RET steps"""
import sys,time;from model import *;import emcee,multiprocessing as mp
br=sys.argv[1];N=int(sys.argv[2]);bm=int(br=='RET')
d=pd.concat([asas3(),asn()]);d=d[d.t<2459800]           # eclipses are over by 2021
sc=d.src.map({'ASAS-3':.05,'ASAS-SN V':.01,'ASAS-SN g':.013});d['e']=np.hypot(d.err*(d.src=='ASAS-3'),sc)
d=d.sort_values('t');t,b,dm,e=d.t.values,d.b.values,d.dm.values,d.e.values
def lp(th,full=False):
    rc,o,f=ev(th,t,b,bm)
    if rc:return -1e30
    m=-2.5*np.log10(np.clip(f,1e-3,None));r=(dm-m)/e
    # 2% of points may be bad
    l=np.logaddexp(np.log(.98)-.5*r*r-np.log(e),np.log(.02)-.5*(dm/.3)**2-np.log(.3)).sum()
    return (o,l,m) if full else o[0]+l
if __name__=='__main__':
    q=S[br+'_gt90'];x0=np.array(q['map_polished']['theta']);fp=q['fitted_params'];sg=np.array([(v['lo']+v['hi'])/2 for v in fp.values()]);t0=time.time()
    lp(x0);print('eval s',time.time()-t0,'start logp',lp(x0),flush=True)
    rng=np.random.default_rng(1);nw=96
    # start: ridge between time and angle of periastron kept (r=+0.998)
    X=x0+sg*rng.normal(size=(nw,24))*.3;k=rng.normal(size=nw)*.8;X[:,10]=x0[10]+k*sg[10];X[:,13]=x0[13]+k*sg[13]
    L=0
    with mp.Pool(5) as po:
        X=np.array([x if lp(x)>-1e29 else x0+sg*1e-3*rng.normal(size=24) for x in X])
        s=emcee.EnsembleSampler(nw,24,lp,pool=po,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)])
        st=X
        for r in range(N//50):
            st=s.run_mcmc(st,50,skip_initial_state_check=True);l=s.get_log_prob()[-1];print(r,round(time.time()-t0),'max',round(s.get_log_prob().max(),1),'med',round(np.median(l),1),flush=True)
            np.savez(f'chain_{br}.npz',c=s.get_chain()[::5],l=s.get_log_prob()[::5])
