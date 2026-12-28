from joint import *
from multiprocessing import Pool
jit=tuple(np.loadtxt('jit.txt'))
J=[('no parallax shift, free period',0.,None,None),('parallax +0.02',.02,None,None),('parallax +0.04',.04,None,None),
('entry period 5888+-32',0.,(5888,32),None),('entry period, parallax +0.02',.02,(5888,32),None),('entry period, parallax +0.04',.04,(5888,32),None),
('DARK companion',0.,(5888,32),1.),('DARK companion, parallax +0.02',.02,(5888,32),1.),('DARK companion, parallax +0.04',.04,(5888,32),1.)]
def go(j):
    n,zp,pp,q=j;s=fit(zp,pp,jit,q,n=12,seed=3);return n,s,zp
if __name__=='__main__':
    ref=None
    with Pool(9) as p:
        for n,s,zp in p.imap(go,J):
            pp,e=show(n,s,zp,jit);P,ec,K,i,q=pp[0],pp[1],pp[3],pp[6],pp[8]
            fm=1.0361e-7*K**3*P*365.25*(1-ec**2)**1.5
            for M1 in(1.89,2.36):
                m2=2.;
                for _ in range(200):m2=(fm*(M1+m2)**2)**(1/3)/np.sin(i)
                B=m2/(M1+m2);print(f"     giant {M1}: companion {m2:.2f} Msun, light share {100*(1-q)*B:.1f}+-{100*e[8]*B:.1f} %")
