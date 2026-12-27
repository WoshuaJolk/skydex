"""A. TIC 420736997: masses from the pair's clock and Gaia's velocity. B. TIC 385160546: line-up dates. C. Residuals per star."""
import numpy as np,pandas as pd
from entry import *
from joint import kep,ls
rng=np.random.default_rng(4);O=pd.read_csv('orb.csv',dtype={'source_id':str});i=IDS[0];b,_=means(i);r=O[(O.source_id==i)&(O.solution_type=='SB1')].iloc[0];g=O[(O.source_id==i)&(O.solution_type=='Orbital')].iloc[0]
b['e']=np.hypot(b.e,40.);R=[];CH=[]
for _ in range(4000):
    P=rng.normal(404.23,4.08);P2=rng.normal(409.05,1.44);P=(P/4.08**2+P2/1.44**2)/(1/4.08**2+1/1.44**2);e=abs(rng.normal(.17,.05));T=rng.uniform(0,P);y=b.r+rng.normal(0,1,len(b))*b.e
    # orbit shape: size free, direction free, eccentricity from Gaia
    best=None
    for T in np.arange(12)/12*P:
        a_,b_=kep(b.t.values,P,e,T);X=np.c_[(b.k==0)*1.,(b.k==1)*1.,b.t-2700,a_,b_];c,q=ls(X,y.values,b.e.values)
        if best is None or c<best[0]:best=(c,np.hypot(q[-2],q[-1]/(1-e*e)**.5))
    K_=rng.normal(r.semi_amplitude_primary,r.semi_amplitude_primary_error);a3=K_*P*86400*(1-e*e)**.5/2/np.pi/299792.458;ap=best[1];si=np.sin(np.radians(rng.normal(86.7,1.58)));M=((a3+ap)/499.005/si)**3/(P/365.25)**2;R.append((ap,a3,M*ap/(a3+ap),M*a3/(a3+ap),M))
    if _>=600:break
R=np.array(R);print('A. pair orbit (s), line orbit (s), third star, pair, total (suns)');print(np.percentile(R,[2.5,16,50,84,97.5],0).round(2))
P=409.05;a=(3.79*(P/365.25)**2)**(1/3)*499.005;print('Gaia nss_masses 1.33+2.46 predict: pair orbit %.0f s, third star %.0f s'%(a*1.33/3.79,a*2.46/3.79),'| share of draws with pair orbit below that: %.4f'%(R[:,0]<a*1.33/3.79).mean())
for nm,s in(('SB1',r),('Orbital',g)):
    z=lsq(40,means(i)[0],[shp(b.t,s.period,s.t_periastron+936.875,s.eccentricity,np.radians(s.arg_periastron))]);print(nm,'shape: amplitude %.0f +- %.0f, chi2 %.1f'%(z[1][-1],z[2][-1],z[0]))
# B
d=pd.read_csv(f'pts_{IDS[1]}.csv');from mc import setup
d,X=setup(IDS[1]);t,y,e=d.t.values,d.y.values,d.e.values;D=[];W=[]
for _ in range(60000):
    P=rng.uniform(1200,1460);ec=rng.normal(.175,.046);T=2700+rng.uniform()*P
    if not 0<ec<.9:continue
    a_,b_=kep(t,P,ec,T);c,q=ls(np.c_[X,a_,b_],y,e);W.append(-c/2-(P-1364.83)**2/2/41.15**2);w=np.arctan2(q[-2],q[-1]/(1-ec*ec)**.5);o=[]
    for ang in(np.pi/2,-np.pi/2):
        nu=ang-w;E_=2*np.arctan2((1-ec)**.5*np.sin(nu/2),(1+ec)**.5*np.cos(nu/2));tc=T+(E_-ec*np.sin(E_))/2/np.pi*P;o.append(tc+np.ceil((4400-tc)/P)*P)
    D.append((P,*o))
D=np.array(D);W=np.array(W);p=np.exp(W-W.max());p/=p.sum();j=rng.choice(len(D),4000,p=p);cal=lambda t:pd.to_datetime(t+2457000-2440587.5,unit='D').strftime('%Y-%m-%d')
print('B. effective draws %.0f'%(1/(p**2).sum()));
for n,c in(('pair behind the third star',1),('pair in front of the third star',2)):q=np.percentile(D[j,c],[2.5,16,50,84,97.5]);print(n,'BTJD %.0f [%.0f %.0f] 95%% %.0f %.0f'%(q[2],q[1],q[3],q[0],q[4]),cal(q[2]))
# C
for i in IDS[1:]:
    C=np.load(f'curve_{i}_full.npy');d,X=setup(i);m=np.interp(d.t,C[:,0],C[:,2]);c,q=ls(np.c_[X],d.y-m,d.e.values) if 0 else ls(X,(d.y-m).values,d.e.values);rs=(d.y-m-X@q);print(i,'TESS chi2 %.0f/%d'%(((rs/d.e)[~d.asn]**2).sum(),(~d.asn).sum()),'ASAS-SN %.0f/%d'%(((rs/d.e)[d.asn]**2).sum(),d.asn.sum()),[(round(a),round(v),round(s)) for a,v,s,k in zip(d.t,rs,d.e,d.asn) if k and abs(v)>2.5*s])
