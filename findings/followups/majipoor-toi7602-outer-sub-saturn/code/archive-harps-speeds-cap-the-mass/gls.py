# period search in the HARPS speeds
import numpy as np
d=np.genfromtxt('spd.csv',delimiter=',',names=True); d=d[d['snr50']>15]; t,v,e=d['bjd']-2457000,d['rv'],np.hypot(d['err'],3.)
def fit(M,j=0): w=1/np.hypot(e,j); p,*_=np.linalg.lstsq(M*w[:,None],v*w,rcond=None); return ((v-M@p)**2*w*w).sum(),p
def ph(P): return np.c_[np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]
b0=np.c_[np.ones(len(t)),t-t.mean()]; print('n',len(t),'line slope %.2f m/s/yr'%(fit(b0)[1][1]*365.25))
F=np.arange(1/900,.98,1/6000); base=np.ones((len(t),1))
for step in range(4):
    c0=fit(base)[0]; c=np.array([fit(np.c_[base,ph(1/f)])[0] for f in F]); o=np.argsort(c); pk=[]
    for i in o:
        if all(abs(F[i]-F[j])>.002 for j in pk): pk.append(i)
        if len(pk)==6: break
    print('step',step,'chi2 before %.0f'%c0,[(round(1/F[i],2),round(c[i])) for i in pk]); P=1/F[o[0]]; p=fit(np.c_[base,ph(P)])[1]; print('   take P %.3f K %.1f scatter left %.1f'%(P,np.hypot(*p[-2:]),(v-np.c_[base,ph(P)]@p).std())); base=np.c_[base,ph(P)]
for a in('bis','fwhm','contrast'): print(a,'corr with speed %.2f'%np.corrcoef(d[a],v)[0,1])
