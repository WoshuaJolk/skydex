"""Speed swing K from all raw Gaia spectra of a star at once, orbit shape and dates from the raw passes alone. K below 0 = the star moves the other way."""
import sys,csv,glob,re,numpy as np
from multiprocessing import Pool
from halo import best,S as ST,lin,size,mass,Kof
from orbit import kepler
import swing2 as W2
from swing2 import setup,cost,conts,par,scan,CK
from spec import prep
KN={'c':15.,'h1':22.,'h2':22.,'h3':22.,'h4':22.}
for k in KN:W2.KN[k]=KN[k]
def load(k):
    R={r['transit_id']:r for r in csv.DictReader(open(f'rv_{ST[k][0]}.csv'))};o=[]
    for f in glob.glob(f'sp_{k}/*.csv'):
        i=re.search(r'-(\d+)\.csv',f)[1]
        if i not in R or not R[i]['obs_time_rv']:continue
        a=np.array([(float(r['wavelength']),float(r['flux'] or 'nan'),float(r['flux_error'] or 'nan')) for r in csv.DictReader(open(f))]);o.append((float(R[i]['obs_time_rv']),float(R[i]['radial_velocity'] or 'nan'),float(R[i]['radial_velocity_error'] or 'nan'),a))
    o.sort(key=lambda x:x[0]);return np.array([x[0] for x in o]),np.array([x[1] for x in o]),np.array([x[2] for x in o]),o[0][3][:,0],np.array([x[3][:,1] for x in o]),np.array([x[3][:,2] for x in o])
def shape(q,p,t):
    A,B,F,G=p[5:9];s=np.arctan2(B-F,A+G);m=np.arctan2(-(B+F),A-G);w=(s+m)/2      # angle of the star's orbit, known up to 180 degrees
    y=2010+t/365.25-2017.5;E=kepler(2*np.pi*((y-q[2])/q[0]%1),q[1]);nu=2*np.arctan2(np.sqrt(1+q[1])*np.sin(E/2),np.sqrt(1-q[1])*np.cos(E/2));return np.cos(nu+w)+q[1]*np.cos(w)
def job(a):
    kind,Sx,h,Ks,C,arg=a
    if kind=='drop':return par(Ks,scan(Sx,h,Ks,np.delete(np.arange(len(h)),arg),C))[0]
    if kind=='shuf':c=scan(Sx,arg,Ks,None,C);return par(Ks,c)[0],np.interp(0,Ks,c)-c.min()
    K,seed,co,ns=arg;r=np.random.default_rng(seed);Sx=dict(Sx);Sx['F']=np.array([(W2.basis(Sx['x']-K*h[i]/CK,Sx['lo'],Sx['hi'],Sx['dk'])@co)*C[i]+r.normal(0,1,len(Sx['x']))*ns/Sx['W'][i] for i in range(len(h))]);c=scan(Sx,h,Ks,None,C);return par(Ks,c)[0],np.interp(0,Ks,c)-c.min()
if __name__=='__main__':
    for n in sys.argv[1:]:
        d,ja,q,nd=best(n);_,p,_=lin(q,d,ja);m,a0,inc,plx=mass(q,d,ja,.05,ST[n][1]);Kd=Kof(m,n,q,inc);t,v,ev,lam,F,E=load(n);X,F,E=prep(lam,F,E);h=shape(q,p,t);sn=np.median(1/E,1)
        Sx=setup(X,F,E,n,120.);Ks=np.arange(-60,60.1,4.);C=conts(Sx,0*h);c=scan(Sx,h,Ks,None,C);K0,e0=par(Ks,c);C=conts(Sx,K0*h);c=scan(Sx,h,Ks,None,C);K0,e0=par(Ks,c)
        mm,co,_=cost(Sx,K0*h,out=True,cont=C);npx=np.sum(E<100)-len(co);ns=np.sqrt(mm/npx);print('=====',n,ST[n][0],'spectra',len(t),'S/N per pixel %.1f'%np.median(sn),'dates cover speed factor %.2f to %.2f'%(h.min(),h.max()),'| K if dark %.1f'%Kd);print('  best K %.1f +- %.1f, no swing costs %.1f, dark (+) costs %.1f, dark (-) costs %.1f, chi2/pixel %.2f'%(K0,e0*ns,(np.interp(0,Ks,c)-c.min())/ns**2,((abs(K0)-Kd)/e0/ns)**2 if K0>0 else -1,((abs(K0)-Kd)/e0/ns)**2 if K0<0 else -1,mm/npx));print('  curve',dict(zip(Ks.astype(int).tolist(),((c-c.min())/ns**2).round(1).tolist())))
        if np.isfinite(v).sum()>5:
            k=np.isfinite(v);A=np.c_[np.ones(k.sum()),h[k]]/ev[k][:,None];cv=np.linalg.inv(A.T@A);s=cv@A.T@(v[k]/ev[k]);print('  Gaia speed table: K %.1f +- %.1f'%(s[1],cv[1,1]**.5))
        r=np.random.default_rng(1);L=len(h);J=[('drop',Sx,h,Ks,C,i) for i in range(L)]+[('shuf',Sx,h,Ks,C,r.permutation(h)) for _ in range(60)]+[('pl',Sx,h,Ks,C,(K,s,co,ns)) for K in(0.,Kd*np.sign(K0)) for s in range(40)]
        with Pool(9) as pp:Z=pp.map(job,J,chunksize=3)
        D=np.array(Z[:L]);sh=np.array(Z[L:L+60]);z=np.array(Z[L+60:L+100]);y=np.array(Z[L+100:]);print('  leave-out error %.1f, range %.1f to %.1f | shuffled dates: K scatter %.1f, cost of no swing above the real one in %d of 60 | planted 0: %.1f +- %.1f, planted dark: %.1f +- %.1f'%(np.sqrt((L-1)/L*np.sum((D-D.mean())**2)),D.min(),D.max(),sh[:,0].std(),(sh[:,1]/ns**2>=(np.interp(0,Ks,c)-c.min())/ns**2).sum(),z[:,0].mean(),z[:,0].std(),y[:,0].mean(),y[:,0].std()),flush=True)
