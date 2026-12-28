"""Uncertainties of the orbit from the spectra. usage: mc.py common|two seconds"""
from orb import *
import multiprocessing as mp,time,sys
two=sys.argv[1]=='two'
def lp(z):
    K1,K2,a,b,l=z;e=np.hypot(a,b)
    if e>.96 or not(5<K1<200 and 5<K2<200 and .2<l<.8):return -np.inf
    return -.5*like([K1,K2,e,np.arctan2(b,a),23.,l],two=two)-np.log(max(e,.01))
def mass(K1,K2,e):q=1.0361e-7*(1-e*e)**1.5*(K1+K2)**2*P;return q*K2,q*K1
if __name__=='__main__':
    t0=time.time();g=np.random.default_rng(4);n=30;X=np.array([40.7,42.6,.558,.55,.477])+g.normal(size=(n,5))*[1.5,1.5,.01,.01,.02];S=[]
    with mp.Pool(5) as q:
        L=np.array(q.map(lp,X));
        while time.time()-t0<float(sys.argv[2]):
            for h in(0,1):
                a,b=np.arange(h,n,2),np.arange(1-h,n,2);z=(1+g.random(len(a)))**2/2;Yn=X[g.choice(b,len(a))]
                Yn=Yn+z[:,None]*(X[a]-Yn);l=np.array(q.map(lp,Yn,chunksize=1));k=np.log(g.random(len(a)))<4*np.log(z)+l-L[a];X[a[k]]=Yn[k];L[a[k]]=l[k]
            S.append(X.copy())
    S=np.array(S);np.save(f'mc_{sys.argv[1]}.npy',S);c=S[len(S)//4:].reshape(-1,5);e=np.hypot(c[:,2],c[:,3]);M=mass(c[:,0],c[:,1],e);pr=lambda n,v:print('  %-8s'%n,np.round(np.percentile(v,[2.5,16,50,84,97.5]),4))
    print(sys.argv[1],S.shape);[pr(a,b) for a,b in zip(('K1','K2','e','w','light 2','M1sin3i','M2sin3i','ratio'),(c[:,0],c[:,1],e,np.degrees(np.arctan2(c[:,3],c[:,2])),c[:,4],*M,c[:,0]/c[:,1]))];print('  share with M1 over 1.5:',(M[0]>1.5).mean())
