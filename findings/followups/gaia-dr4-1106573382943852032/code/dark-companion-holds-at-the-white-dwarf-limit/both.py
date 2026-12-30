"""Joint orbit from raw Gaia passes and Gaia speeds. beta = orbit seen on the sky / orbit seen in the speeds (1 = dark companion, below 1 = light from the companion, or speeds too large)."""
import sys,csv,numpy as np,jf
from jf import load,solve,fit
jf.S.update({'tyc':('2133676466313603968',1.34,.1,2.518),'leo':('3798169910636154368',.622,.05,.13313)})
def tune(d,q,M1,b):
    for key,i,n in(('ja',0,len(d['y'])-11),('jv',1,len(d['v'])-3)):
        for j in np.r_[0,np.geomspace(.003,5,250)]:
            d[key]=j
            if np.sum(solve(q,d,M1,b)[i]**2)<=n:break
def fitb(d,M1,q0,betas):
    o=[]
    for b in betas:
        c,q=fit(d,M1,[q0],beta=b);o.append((c,b,q))
    return o
def starts(k,n=40):
    r=np.random.default_rng(2);P0=jf.S[k][3];return [[np.log(P0),r.uniform(.05,.5),r.uniform(-.5,.5)*P0,r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(-.8,.8),jf.S[k][1]*.6] for _ in range(n)]
if __name__=='__main__':
    for k in('tyc','leo'):
        d=load(k);M1=jf.S[k][1];n=len(d['v']);w=1/d['sv'];m=np.sum(d['v']*w*w)/np.sum(w*w);print('=====',k,'passes',len(d['y']),'speeds',n,'median speed error %.2f'%np.median(d['sv']),'constant speed chi2 %.1f'%np.sum(((d['v']-m)*w)**2))
        d['jv']=.5;c,q=fit(d,M1,starts(k),nf=40);tune(d,q,M1,1.);c,q=fit(d,M1,[q])
        B=np.arange(.3,1.5,.05);O=fitb(d,M1,q,B);j=min(range(len(O)),key=lambda i:O[i][0]);tune(d,O[j][2],M1,O[j][1]);O=fitb(d,M1,O[j][2],B);cs=np.array([o[0] for o in O]);j=cs.argmin();ok=B[cs<cs.min()+1];ok2=B[cs<cs.min()+4];c,b,q=O[j];s=solve(q,d,M1,b)
        print('best beta %.2f (1 sigma %.2f..%.2f, 2 sigma %.2f..%.2f); dark costs %.1f'%(b,ok.min(),ok.max(),ok2.min(),ok2.max(),cs[abs(B-1).argmin()]-cs.min()),'noise %.3f mas %.2f km/s'%(d['ja'],d['jv']))
        for bb in(b,1.):
            c,q=fit(d,M1,[q],beta=bb);s=solve(q,d,M1,bb);F=(1-bb)*q[6]/(q[6]+M1);print('  beta %.2f chi2 %.1f (sky %.1f speeds %.1f) P %.1f d e %.3f tilt %.1f K %.2f companion %.3f light share if one normal pair %.3f parallax %.3f+%.3f'%(bb,c,np.sum(s[0]**2),np.sum(s[1]**2),np.exp(q[0])*365.25,q[1],np.degrees(np.arccos(q[5])),s[4],q[6],F,s[2][4],d['zp']))
