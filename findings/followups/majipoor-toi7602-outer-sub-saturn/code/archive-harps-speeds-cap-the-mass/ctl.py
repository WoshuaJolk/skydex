# controls for wob.py. run: ctl.py ecc|plant|phase|fap
import sys,numpy as np; from wob import *
rng=np.random.default_rng(7); one=np.ones((n,1)); B=np.c_[one,tr(PI,TI)]; m=(sys.argv+["none"])[1]
def kep(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(40): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return E
def ecurve(P,T,ec,w): # transit at true anomaly 90 deg - w
    nu0=np.pi/2-w; E0=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu0/2)); M0=E0-ec*np.sin(E0); E=kep((2*np.pi*(t-T)/P+M0+np.pi)%(2*np.pi)-np.pi,ec); nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2)); return np.cos(nu+w)+ec*np.cos(w)
if m=='ecc': # mass limit with orbits that are not round; noise fixed at the values of the round fit
    f,p,C,q=fit(B,'corr'); print('noise',np.exp(q))
    for k in range(1,19):
        P=PS/k; o=[]
        for ec in(0,.2,.4,.6):
            z=[]
            for w in(np.linspace(0,2*np.pi,24,endpoint=False) if ec else [0]):
                _,pp,CC=like(q,np.c_[B,ecurve(P,T0,ec,w)],'corr'); z.append(me(max(pp[2],0)+3*CC[2,2]**.5,P,ec))
            o.append('e%.1f %.0f (worst %.0f)'%(ec,np.median(z),max(z)))
        print('k %d P %.1f'%(k,P),'3-sigma mass, Earths:',' | '.join(o))
if m=='plant': # planet of a given mass added to the real speeds, at every alias and 12 wrong transit times
    for M in(50,100,150):
        for ks in((5,6,7),tuple(range(8,19)),(2,3,4),(1,)):
            r=[];s_=[];f,p,C,q=fit(B,'corr')
            for k in ks:
                P=PS/k; K=M/me(1,P)
                for x in np.arange(12)/12*P: a=like(q,np.c_[B,tr(P,T0+x)],'corr',v+K*tr(P,T0+x)); r.append(a[1][2]/K); s_.append(a[1][2]/a[2][2,2]**.5)
            print('planted %d Mearth k %d-%d: recovered %.2f +- %.2f, median %.1f sigma, above 3 sigma %.2f'%(M,ks[0],ks[-1],np.mean(r),np.std(r),np.median(s_),(np.array(s_)>3).mean()))
if m=='phase': # inner planet and aliases with wrong transit times; best alias by luck
    for nm,P,T,BB in(('inner',PI,TI,one),):
        r0=fit(np.c_[BB,tr(P,T)],'corr'); q=r0[3]; z=np.array([(lambda a:a[1][-1]/a[2][-1,-1]**.5)(like(q,np.c_[BB,tr(P,T+x)],'corr')) for x in np.arange(0,P,P/200)]); PP=rng.uniform(8,13,400); z2=np.array([(lambda a:a[1][-1]/a[2][-1,-1]**.5)(like(q,np.c_[BB,tr(p_,T+rng.uniform(0,p_))],'corr')) for p_ in PP]); print(nm,'real %.2f sigma; other periods 8-13 d with random times: share as good %.3f'%(z[0],(z2>=z[0]).mean()),'best phase off by %.2f d'%((np.argmax(z)*P/200+P/2)%P-P/2))
    f,p,C,q=fit(B,'corr'); g=lambda dT:max((lambda a:a[1][2]/a[2][2,2]**.5)(like(q,np.c_[B,tr(PS/k,T0+dT)],'corr')) for k in range(1,19)); z0=g(0); z=np.array([g(x) for x in rng.uniform(5,PS-5,400)]); print('best alias %.2f sigma; wrong times as good %.3f'%(z0,(z>=z0).mean()))
if m=='fap': # is there any other period? shuffled speeds
    F=np.arange(1/600,.98,1/4000); e2=np.hypot(e,3); w=1/e2; 
    def prep(X): Q=np.linalg.qr(X*w[:,None])[0]; return Q
    Qs=np.array([prep(np.c_[one,np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]) for f in F]); r0=v-B@np.linalg.lstsq(B*w[:,None],v*w,rcond=None)[0]
    def best(y): y=y*w; a=((y@Qs)**2).sum(1) if Qs.ndim==2 else (np.einsum('i,fij->fj',y,Qs)**2).sum(1); i=a.argmax(); u=w/np.linalg.norm(w); c0=y@y-(y@u)**2; return (c0-(y@y-a[i]))/(y@y-a[i]),1/F[i],a,c0,y@y
    b=best(r0); z=np.array([best(rng.permutation(r0))[0] for _ in range(400)]); print('inner planet removed: best other period %.2f d, power %.2f, shuffles as good %.3f'%(b[1],b[0],(z>=b[0]).mean())); a=b[2]; o=np.argsort(-a); pk=[]
    for i in o:
        if all(abs(F[i]-F[j])>.002 for j in pk): pk.append(i)
        if len(pk)==8: break
    print([(round(1/F[i],2),round(b[4]-a[i])) for i in pk],'chi2 without',round(b[3]))
