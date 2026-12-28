"""TIC 60649942: velocities at the dip clock, chance level, free period, Gaia and ASAS-SN dips"""
import numpy as np
from multiprocessing import Pool
from rvfit import rv
from kep import best,mass
from ecl import asn
T,P=2799.6257,20.37054;d=rv('1768638601593132032');t,v,e=d.t.values,d.v.values,d.e.values
def sh(s):
    r=np.random.default_rng(s);k=r.permutation(len(v));return (lambda c:c[4]/c[5])(best(t,v[k],e[k],T,P,False)[0])
def lg(s):
    k=np.random.default_rng(s).permutation(len(v));return best(t,v[k],e[k],T,P)[1][0]
def fr(p):return best(t,v,e,T,p,False)[0]
if __name__=='__main__':
    w=e**-2.;c,b=best(t,v,e,T,P);print('constant chi2 %.1f, circular %.1f (K %.2f +- %.2f), long %.1f (e %.2f w %.0f K %.2f +- %.2f), %d velocities'%((w*(v-np.average(v,weights=w))**2).sum(),c[0],c[4],c[5],b[0],b[1],np.degrees(b[2]),b[4],b[5],len(v)))
    with Pool(8) as p:
        S=np.array(p.map(sh,range(20000),chunksize=500));U=np.array(p.map(lg,range(200),chunksize=5));print('shuffled velocities: K/error above the real one in %d of 20000, highest %.1f (real %.1f); long orbit chi2 lowest %.1f of 200 (real %.1f)'%((S>=c[4]/c[5]).sum(),S.max(),c[4]/c[5],U.min(),b[0]))
        Q=np.exp(np.linspace(np.log(3),np.log(200),8000));R=p.map(fr,Q,chunksize=200);q=np.array([r[0] for r in R]);o=np.argsort(q)[:8];print('circular orbits with a dip at the first TESS dip, any period 3-200 d: best',[(round(Q[i],3),round(q[i],1)) for i in o],'at 20.37: %.1f'%c[0])
    # range of e
    ok=[]
    from kep import basis,lin
    for ec in np.arange(0,.86,.02):
        g=min((lin(basis(t,T,P,ec,om),v,w)[2],lin(basis(t,T,P,ec,om),v,w)[0][1],om) for om in np.radians(np.arange(0,360,4)));ok.append((ec,g[0],g[1]))
    ok=np.array(ok);k=ok[:,1]<ok[:,1].min()+1;K=ok[k];print('68%% range: e %.2f to %.2f, K %.1f to %.1f'%(K[:,0].min(),K[:,0].max(),K[:,2].min(),K[:,2].max()));k=ok[ok[:,1]<ok[:,1].min()+4];print('95%% range: e %.2f to %.2f, K %.1f to %.1f'%(k[:,0].min(),k[:,0].max(),k[:,2].min(),k[:,2].max()))
    for M in(1.0,1.1,1.2):print('  star %.1f Suns: companion circular %.3f (%.3f-%.3f), long %.3f, 95%% %.3f to %.3f'%(M,mass(c[4],P,0,M),mass(c[4]-c[5],P,0,M),mass(c[4]+c[5],P,0,M),mass(b[4],P,b[1],M),min(mass(a[2],P,a[0],M) for a in k),max(mass(a[2],P,a[0],M) for a in k)))
    x=asn('as6.csv');h=(((x.t-T)/P+.5)%1-.5)*P*24;st=.0121;print('ASAS-SN at the dips: %.4f +- %.4f (%d points)'%(x.r[abs(h)<2.7].median(),1.25*st/np.sqrt((abs(h)<2.7).sum()),(abs(h)<2.7).sum()));r=np.random.default_rng(1);B=[x.r[abs((((x.t-T)/P-a+.5)%1-.5)*P*24)<2.7].median() for a in r.uniform(.02,.98,3000)];print('  random phases: this low in %.2f%%'%(100*np.mean(np.array(B)<=x.r[abs(h)<2.7].median())))
    print('size if the star has 1.55 Suns: %.3f Suns'%(1.55*np.sqrt(.0114)))
