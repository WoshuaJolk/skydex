"""Orbit errors by random walk (emcee), blind forecast of the last readings, and scrambled readings."""
import numpy as np,pandas as pd,emcee,sys
from multiprocessing import Pool
from joint import kep,ls,grid
def setup(i,cut=None):
    d=pd.read_csv(f'pts_{i}.csv');b=d[~d.asn];x=(d.t-2700)/1000
    # zero points: main and second eclipse of TESS were stored one after the other
    n1=int((~d.asn).sum());k=np.zeros(len(d));
    from entry import means
    mb,_=means(i);k[:n1]=mb.k.values;Z=np.c_[(k==0)*1.,(k==1)*1.];Z=Z[:,Z.any(0)];return d,np.c_[Z,x]
def lnp(p,t,y,e,X,k,pr):
    lP,ec,ph=p;P=np.exp(lP)
    if not(300<P<15000 and 0<=ec<.95 and -1<ph<2):return -np.inf
    a,b=kep(t,P,ec,2700+ph*P);c,q=ls(np.c_[X,a,b],y,e,k);A=np.hypot(q[-2],q[-1]/(1-ec*ec)**.5)
    v=-c/2-np.log(max(A,1.))*2
    if pr is not None:v-=((P-pr[0])/pr[1])**2/2+((ec-pr[2])/pr[3])**2/2
    return v
def job(a):
    i,mode=a;d,X=setup(i);t,y,e=d.t.values,d.y.values,d.e.values;rng=np.random.default_rng(2);k=np.ones(len(t),bool)
    if mode=='blind':k=~(d.asn&(t>3820)).values
    if mode=='scramble':j=np.where(d.asn)[0];y=y.copy();s=rng.permutation(j);y[j]=y[s];e=e.copy();e[j]=e[s]
    B=grid(t,y,e,X[:,:-1],np.geomspace(300,11000,160),k=k);B=B[B[:,0].argsort()]
    if mode=='scramble':return i,mode,B[0]
    pr=(1364.83,41.15,.175,.046) if i.startswith('531') and mode=='gaia' else None
    p0=np.array([[np.log(b[1]),max(b[2],.02),((b[3]-2700)/b[1])%1] for b in B[:16]]);p0=np.repeat(p0,2,0)+rng.normal(0,.004,(32,3));p0[:,1]=abs(p0[:,1]);r=np.std(e);sc=1.
    s=emcee.EnsembleSampler(32,3,lnp,args=(t,y,e,X,k,pr),moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);s.random_state=np.random.RandomState(3).get_state();s.run_mcmc(p0,1400);C=s.get_chain(discard=500,thin=9,flat=True);C=C[rng.choice(len(C),500)];tt=np.arange(-300,8000,20.);F=[];Q=[];H=[]
    for c in C:
        P=np.exp(c[0]);T=2700+c[2]*P;a_,b_=kep(t,P,c[1],T);M=np.c_[X,a_,b_];ch,q=ls(M,y,e,k);F.append(M@q);a2,b2=kep(tt,P,c[1],T);w=q[-2]*(a2+c[1]*0)+q[-1]*b2;H.append(w);A=np.hypot(q[-2],q[-1]/(1-c[1]**2)**.5);Q.append((P,c[1],A,ch,T))
    Q=np.array(Q);F=np.array(F);H=np.array(H);g=(d.asn&(t>3820)).values;L=None
    if mode=='blind':m=np.median(F,0);sd=F.std(0);x=(t-2700)/1000;c3=np.c_[X,x**2,x**3];u=~d.asn.values;_,q=ls(c3,y,e,u);L=[(round(t[j]),round(y[j]),round(e[j]),round(m[j]),round(sd[j]),round((c3@q)[j])) for j in np.where(g)[0]]
    ex=[]
    for w in H:
        z=tt>4400;w2=w[z];t2=tt[z];l=[t2[j] for j in range(1,len(w2)-1) if w2[j]>w2[j-1] and w2[j]>=w2[j+1]];s_=[t2[j] for j in range(1,len(w2)-1) if w2[j]<w2[j-1] and w2[j]<=w2[j+1]];ex.append((l[0] if l else np.nan,s_[0] if s_ else np.nan))
    if mode!='blind':np.save(f'curve_{i}_{mode}.npy',np.c_[tt,np.percentile(H,[16,50,84],0).T])
    return i,mode,Q,L,np.array(ex),np.median(F,0)
if __name__=='__main__':
    I=['5515988225810384384','5242718595136922368','5310112679343233792','5289872044643453312','5238115829002223744'];J=[(i,'full') for i in I]+[(i,'blind') for i in I[:3]]+[(I[2],'gaia')]
    cal=lambda t:pd.to_datetime(t+2457000-2440587.5,unit='D').strftime('%Y-%m') if np.isfinite(t) else '-'
    with Pool(9) as p:
        for r in p.imap(job,J):
            i,mode,Q,L,ex,_=r;f=lambda v:'%.4g [%.4g %.4g; 95%% %.4g %.4g]'%tuple(np.percentile(v,[50,16,84,2.5,97.5]));a=Q[:,2]/499.005;mf=a**3/(Q[:,0]/365.25)**2;print('\n##',i,mode,'P',f(Q[:,0]),'e',f(Q[:,1]),'size s',f(Q[:,2]),'mass function',f(mf),'chi2 min %.0f'%Q[:,3].min())
            if L:print('   blind (date, read, err, orbit forecast, err, cubic):',L,'chi2 orbit %.0f cubic %.0f'%(sum((l[1]-l[3])**2/(l[2]**2+l[4]**2) for l in L),sum((l[1]-l[5])**2/l[2]**2 for l in L)))
            for n,c in(('latest',ex[:,0]),('earliest',ex[:,1])):
                c=c[np.isfinite(c)]
                if len(c)>250:q=np.percentile(c,[16,50,84]);print('   next',n,'eclipses BTJD %.0f [%.0f %.0f] %s'%(q[1],q[0],q[2],cal(q[1])))
