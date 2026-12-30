# what new speeds would show: orbit samples against a straight line, change from 2024.8 at one instrument
import numpy as np, orb as O, slope as SL
A=np.load('mc2_tied.npy'); h=np.random.default_rng(1); A=A[h.choice(len(A),4000)]
def rv(q,yr):
    P=10**q[0]; m=10**q[1]; E=O.M.ecc(2*np.pi*(yr-2017.5)/P+q[6],q[2]); f=2*np.arctan2(np.sqrt(1+q[2])*np.sin(E/2),np.sqrt(1-q[2])*np.cos(E/2)); K=28.4329*m*np.sqrt(1-q[4]**2)*P**(-1/3)*(O.M.M1+m*O.M.MJ)**(-2/3)/np.sqrt(1-q[2]**2); return K*(np.cos(f+q[3])+q[2]*np.cos(q[3]))
Y=np.array([2022.6,2027.8,2030.,2035.]); V=np.array([rv(q,Y) for q in A]); L,q,c,n,j=SL.fit(SL.table(),1,True)
for k in(1,2,3): d=V[:,k]-V[:,0]; T=Y[k]-Y[0]; print('%.1f minus %.1f: line %.0f +- %.0f, orbit %.0f (68%%: %.0f to %.0f)'%(Y[k],Y[0],q[n]/10*T,c[n,n]**.5/10*T,*np.percentile(d,[50,16,84])))
P=10**A[:,0]; m=10**A[:,1]; 
for lo,hi in((2.5,20),(20,30),(30,50),(50,1000)): i=(P>=lo)&(P<hi); print('period %g-%g: %.0f%% mass %.1f'%(lo,hi,100*i.mean(),np.median(m[i])), 'change to 2030 %.0f'%np.median((V[:,2]-V[:,0])[i]))
g=np.linspace(2001,2032,63); W=np.array([rv(q_,g) for q_ in A[:800]]); W-=0
np.save('fc.npy',W)
