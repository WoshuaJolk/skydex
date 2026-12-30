"""Orbit with and without the 1998 position (UCAC5): period scan, kinds of companion, light ratio, all orbits that fit"""
import walk as W_
from walk import *
def pred(x,d):r=res(x,d,'dark',PR,full=True);u=ures(x,d,r);return u[0]*UC[2]+UC[0],u[1]*UC[3]+UC[1]
if __name__=='__main__':
    d,x=data(0);print('extra speed noise %.2f'%d['jv'])
    Ps=(6,7,8,9,10,11,12,13.4,15,17,20,25,30,40,60,100,200)
    with Pool(9) as p:
        for uc in(0,1):
            Z=p.map(L,[((d,[x]+starts(4,P),uc),dict(P=P)) for P in Ps],chunksize=1);b=lsq(d,[z[1] for z in Z if z[0]<min(q[0] for q in Z)+6],uc);Z=[(max(z[0],b[0]),z[1]) for z in Z];print('1998 position',bool(uc),'best chi2 %.1f P %.2f e %.2f companion %.2f star %.2f'%(b[0],np.exp(b[1][0]),b[1][1],b[1][6],b[1][7]))
            for P,z in zip(Ps,Z):
                m=pred(z[1],d);print('   P %5.1f chi2 %+6.1f companion %.2f e %.2f | motion 1998.5-2015 expected %.2f %.2f, seen %.2f %.2f'%(P,z[0]-b[0],z[1][6],z[1][1],*m,*UC[:2]))
            for lab,k,w in(('two equal normal stars','pair',0),('one normal star','single',0),('normal star + white dwarf 0.6','wdms',.6),('normal star + white dwarf 1.0','wdms',1.)):
                z=min(p.map(L,[((d,[np.r_[b[1][:6],m,q]],uc,k,w),{}) for m in(1.2,1.5,1.8,2.2) for q in(1.,1.5)],chunksize=1),key=lambda v:v[0]);print('   %-30s chi2 %+.1f P %.1f companion %.2f star %.2f'%(lab,z[0]-b[0],np.exp(z[1][0]),z[1][6],z[1][7]),flush=True)
            X0=np.array([z[1] for z in Z if z[0]<b[0]+5]);A=p.map(walk,[(s,d,X0,uc,700) for s in range(9)],chunksize=1);m=[np.median(a[:,6]) for a in A];A=np.concatenate(A);np.save('A%d.npy'%uc,A)
            print('   all orbits: P',pc(np.exp(A[:,0]),'%.1f'),'\n      companion',pc(A[:,6]),'e',pc(A[:,1]),'\n      companion / star',pc(A[:,6]/A[:,7]),'star',pc(A[:,7]),'| chain spread %.2f, above 1.38: %.1f%%, below 1.2: %.1f%%, P above 20: %.1f%%, companion lighter than the star: %.1f%%'%(np.std(m),100*np.mean(A[:,6]>1.38),100*np.mean(A[:,6]<1.2),100*np.mean(np.exp(A[:,0])>20),100*np.mean(A[:,6]<A[:,7])),flush=True)
