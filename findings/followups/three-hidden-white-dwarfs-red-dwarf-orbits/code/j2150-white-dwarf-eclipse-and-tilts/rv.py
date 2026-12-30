# orbits from Gaia's per-visit velocities: blind period search, circular and eccentric fits, time of conjunction
import csv,json,numpy as np
from scipy.optimize import least_squares
S={'J0037':('2374484527999034112',1.1752527277),'J2150':('6843893501273424768',.3133413514),'J0925':('1144918507362353664',.92981799)}
def load(n):
    t,v,e,b=[],[],[],[]
    for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+S[n][0])):
        if r['radial_velocity'] and r['rv_validity_flag']=='true': t.append(float(r['obs_time_rv'])-1802.5); v.append(float(r['radial_velocity'])); e.append(float(r['radial_velocity_error'])); b.append(float(r['vbroad'] or 'nan'))
    return map(np.array,(t,v,e,b))   # t = BJD - 2457000
def lin(P,t,v,w,h=1):
    a=2*np.pi*t/P; A=np.c_[np.ones(len(t)),np.sin(a),np.cos(a)]; c=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0]; return c,v-A@c
if __name__=='__main__':
    out={}; NOTE='two passes: visits more than 5 sigma and 25 km/s from the first fit are dropped'
    for n,(g,P0) in S.items():
        t,v,e,b=load(n); j=5.; w=1/np.hypot(e,j); f=np.arange(.02,12,2e-5); x=2*np.pi*np.outer(f,np.ones(1))
        best=[]
        for k in range(0,len(f),4000):
            F=f[k:k+4000,None]*t*2*np.pi; A=np.stack([np.ones_like(F),np.sin(F),np.cos(F)],2)*w[None,:,None]; M=np.einsum('kni,knj->kij',A,A); B=np.einsum('kni,n->ki',A,v*w); c=np.linalg.solve(M+1e-9*np.eye(3),B[...,None])[...,0]; best.append(((v*w)**2).sum()-(B*c).sum(1))
        X=np.concatenate(best); i=X.argmin(); far=abs(f-f[i])>.01; q=X[far].argmin(); print(f'{n}: {len(t)} velocities; blind best period {1/f[i]:.5f} d chi2 {X[i]:.1f}, next {1/f[far][q]:.5f} d chi2 {X[far][q]:.1f}')
        Tm=t.mean(); c,_=lin(P0,t,v,w); K=np.hypot(c[1],c[2]); a0=np.arctan2(c[2],c[1])
        # v = v0 + K cos(2pi (t-Ta)/P): Ta = receding fastest; companion behind the star a quarter orbit BEFORE Ta... see note
        T=P0*(.25-a0/2/np.pi); T+=round((Tm-T)/P0)*P0
        def mod(p): return p[0]+p[1]*np.cos(2*np.pi*(t-p[3])/(P0+p[2]*1e-6))
        bad=0
        for it in range(12):
            s=np.hypot(e,j); R=least_squares(lambda p:(v-mod(p))/s,[c[0],K,0,T],x_scale=[1,1,1,.001]); r=v-mod(R.x); 
            if it in(3,6):
                sd=1.4826*np.median(abs(r)); g=abs(r)<max(25,5*sd); bad+=int((~g).sum()); t,v,e=t[g],v[g],e[g]; j=3.; continue
            j=max(.1,j*np.sqrt((r**2/s**2).sum()/(len(t)-4)))
        C=np.linalg.inv(R.jac.T@R.jac); er=np.sqrt(np.diag(C)); rng=np.random.default_rng(1); 
        def ecc(p): 
            M=2*np.pi*(t-p[3])/(P0+p[2]*1e-6); h,k=p[4],p[5]; return p[0]+p[1]*(np.cos(M)+k*np.cos(2*M)+h*np.sin(2*M))
        E=least_squares(lambda p:(v-ecc(p))/s,[*R.x,0,0],x_scale=[1,1,1,.001,.1,.1]); ee=np.sqrt(np.diag(np.linalg.inv(E.jac.T@E.jac)))
        out[n]=dict(P=P0+R.x[2]*1e-6,eP=er[2]*1e-6,Ta=R.x[3],eTa=er[3],K=R.x[1],eK=er[1],v0=R.x[0],jit=j,n=len(t),cov=C[3,2]*1e-6); print(f' dropped {bad}, kept {len(t)};',' circular: P %.7f+-%.7f d, receding fastest at BJD 2457000+%.5f+-%.5f, K %.1f+-%.1f, v0 %.1f+-%.1f, extra noise %.1f km/s, rms %.1f'%(out[n]['P'],er[2]*1e-6,R.x[3],er[3],R.x[1],er[1],R.x[0],er[0],j,r.std()),'| ecc terms %.3f+-%.3f %.3f+-%.3f'%(E.x[4],ee[4],E.x[5],ee[5]))
    json.dump(out,open('rv.json','w'))
