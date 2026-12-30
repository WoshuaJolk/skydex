# does the orbit fitted to the paper's speeds predict the 1999-2007 CORALIE speeds, which the paper did not use?
import numpy as np
from fit import *
I,t,v,e,fw,S=load(PAP); v=v-23180; ins=[i for i in ALL if i in set(I)]
I2,t2,v2,e2,_,_=load(('C98',)); v2=v2-23150
yr=lambda x:2017.5+x/365.25
rng=np.random.default_rng(3)
def one(P,ec=0,fixK=None,verbose=True):
    L,b,cv,th=best(I,t,v,e,design(I,t,wave(t,P),ins),ins,tie=False); c=b[-2:]; K=np.hypot(*c); A=np.linalg.cholesky(cv[-2:,-2:])
    # amplitude of that wave in the early speeds, own zero point, same kind of noise; error includes the uncertain phase of the fit
    def amp(c):
        k=1 if fixK is None else fixK/np.hypot(*c); w=k*np.array(wave(t2,P)).T@c; L,b,cv,th=best(I2,t2,v2,e2,np.c_[np.ones(len(t2)),w],['C98'],tie=False); L0=like(th,I2,t2,v2-w,e2,np.ones((len(t2),1)),['C98'],False)[0]; Ln=best(I2,t2,v2,e2,np.ones((len(t2),1)),['C98'],tie=False)[0]; L1=best(I2,t2,v2-w,e2,np.ones((len(t2),1)),['C98'],tie=False)[0]
        return b[1],cv[1,1]**.5,L1-Ln
    a=amp(c); D=np.array([amp(c+A@rng.standard_normal(2)) for _ in range(40)])
    w=np.array(wave(t2,P)).T@c
    print('P %d K %.1f peak %.2f, earlier peak %.2f | early speeds: predicted change 1999-2000 to 2002-05 %.0f m/s'%(P,K,yr(np.arctan2(c[1],c[0])/2/np.pi*P),yr(np.arctan2(c[1],c[0])/2/np.pi*P)-P/365.25,w[(yr(t2)>2002)&(yr(t2)<2006)].mean()-w[yr(t2)<2000.6].mean()),'| amplitude found (1 = as predicted) %.2f+-%.2f; lnL(orbit)-lnL(flat) %.1f; over the fit error %.1f to %.1f'%(*a,*np.percentile(D[:,2],[5,95])))
if __name__=='__main__':
    y=yr(t2); o=v2; 
    for a,b in((1998.9,1999.5),(1999.8,2000.6),(2000.8,2001.5),(2002,2003.5),(2003.9,2005.5),(2006.9,2007.5)): m=(y>a)&(y<b); print('%.1f-%.1f'%(a,b),m.sum(),'mean %.1f sd %.1f'%(v2[m].mean(),v2[m].std()))
    m1=y<2000.6; m2=(y>2002)&(y<2006); print('observed change',round(v2[m2].mean()-v2[m1].mean(),1))
    for P in(4400,4650,4860): one(P)
    print('with the published K 19.8'); one(4650,fixK=19.8)
