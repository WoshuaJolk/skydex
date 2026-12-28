"""Controls for the Gaia clock: the right orbit started at 19 wrong dates; orbits of the other stars; delays of known size planted in shuffled residuals"""
from clock import *
NH={'355971237':8,'66955501':6,'83624200':6};G=np.arange(-30,31,2.)
def size(t,f,e,k,z,n):
    c=np.array([best(t,f,e,k,n,z,A)[0] for A in G]);j=c.argmin();l,h=max(0,j-2),min(len(G),j+3);q=np.polyfit(G[l:h]-G[j],c[l:h],2);return c,(G[j]-q[1]/2/q[0] if q[0]>0 else G[j])
def run(k):
    o=orb(k);n=NH[k];t,f,e=phot(k);z=z1(t,o);r=chi(t,f,e,o['Pin'],-14*z,n);q=abs(r-np.median(r))<5*1.4826*np.median(abs(r));t,f,e=t[q],f[q],e[q];z=z1(t,o);c,A=size(t,f,e,k,z,n);s2=c.min()/(len(t)-2*n-3);L=[]
    L.append(f'== {k}: delay size {A:.1f} min; gain over no delay {(c[15]-c.min())/s2:.0f}');g=[]
    for j in range(1,20):
        p=dict(o);p['T']=o['T']+o['P']*j/20;cc,_=size(t,f,e,k,z1(t,p),n);m=G<0;g.append((cc[15]-min(cc[m].min(),cc[15]))/s2)
    L.append('   same orbit at 19 wrong dates, gain with pair opposite to star: '+' '.join('%.0f'%x for x in g))
    for k2 in S:
        if k2!=k:cc,_=size(t,f,e,k,z1(t,orb(k2)),n);L.append(f'   orbit of {k2}: gain {(cc[15]-cc.min())/s2:.0f}')
    P=best(t,f,e,k,n,z,A)[1];M=H((t-A*z/1440-2900)/P,n);b=np.linalg.lstsq(M/e[:,None],f/e,rcond=None)[0];res=(f-M@b)/e;R=np.random.default_rng(5);o_=[]
    for D in(0,-8,-16):
        x=[size(t,H((t-D*z/1440-2900)/P,n)@b+R.permutation(res)*e*np.sqrt(len(t)/(len(t)-2*n-3)),e,k,z,n)[1] for _ in range(16)];o_.append('%d -> %.1f +- %.1f'%(D,np.mean(x),np.std(x)))
    L.append('   planted delays (min): '+'; '.join(o_));return '\n'.join(L)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        for x in p.imap(run,list(S)):print(x,flush=True)
