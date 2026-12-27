import pickle,glob,numpy as np
from scipy.ndimage import median_filter;from scipy.optimize import brentq
c=299792.458
for n,rng,P0,ms in(('B1',{'Z':(8400,8850),'R':(6000,6800),'B':(4900,5750)},.77661,(.85,.93)),('B2',{'Z':(7800,9000),'R':(6000,7550)},.4079338,(.58,))):
    E=[]
    for f in sorted(glob.glob(n+'_*.pkl')):
        O=pickle.load(open(f,'rb'))
        for i,m in enumerate(O.get('fm',[])):E.append((m[2]+m[3]/2/86400,{b:(O[b+'_WAVELENGTH'],O[b+'_FLUX'][i],O[b+'_IVAR'][i]) for b in rng}))
    t=np.array([e[0] for e in E]);out={}
    for b,(a,z) in rng.items():
        g=np.arange(np.log(a),np.log(z),12/c);F=[];I=[]
        for _,s in E:
            x,f,iv=s[b];cont=median_filter(f,151);y=np.where((iv>0)&(cont>0),f/cont,1);y=np.clip(y,0,1.3);F.append((x,y,iv*cont**2))
        v=np.zeros(len(E));V=np.arange(-420,421,4.)
        # Start: Schwerpunkt gegen beste Belichtung, dann Mittelspektrum iterieren
        k0=np.argmax([np.nanmedian(q[2]) for q in F])
        T=np.interp(g,np.log(F[k0][0]),F[k0][1]);err=np.zeros(len(E))
        for it in range(6):
            for i,(x,y,w) in enumerate(F):
                q=(x>a*1.003)&(x<z*.997);C=[]
                for s in V:
                    m=np.interp(np.log(x[q])-s/c,g,T);wq=w[q];C.append((wq*(y[q]-m)**2).sum())
                C=np.array(C);j=C[1:-1].argmin()+1;p=np.polyfit(V[max(j-3,0):j+4],C[max(j-3,0):j+4],2);v[i]=-p[1]/2/p[0];err[i]=np.sqrt(max(C.min()/q.sum(),1)/p[0]) if p[0]>0 else 99
            S=np.zeros(len(g));N=S.copy()
            for i,(x,y,w) in enumerate(F):S+=np.interp(g+(v[i]-0)/c,np.log(x),y*w);N+=np.interp(g+v[i]/c,np.log(x),w)
            T=S/N
        out[b]=(v.copy(),err.copy())
    vv=np.array([out[b][0]-np.average(out[b][0]) for b in rng]);ee=np.array([np.hypot(out[b][1],2) for b in rng]);w=1/ee**2;V1=(vv*w).sum(0)/w.sum(0);e1=np.hypot(w.sum(0)**-.5,1.5)
    best=None
    for P in P0*np.linspace(.99,1.01,20001):
        A=np.c_[np.cos(2*np.pi*(t-t.mean())/P),np.sin(2*np.pi*(t-t.mean())/P),np.ones(len(t))]/e1[:,None];s,_,_,_=np.linalg.lstsq(A,V1/e1,rcond=None);X=((A@s-V1/e1)**2).sum()
        if best is None or X<best[0]:best=(X,P,s,np.linalg.inv(A.T@A))
    X,P,s,Cv=best;K=np.hypot(*s[:2]);dK=np.sqrt(Cv[0,0]);fm=1.0361e-7*K**3*P;print(n,len(t),'Belichtungen, chi2',round(X,1),'P',round(P,5),'K %.1f+-%.1f'%(K,dK),'f(m) %.3f'%fm,[('M1',m,'M2min %.2f'%brentq(lambda q:q**3/(m+q)**2-fm,.01,9)) for m in ms])
    for i in np.argsort(t):print('  %.4f'%t[i],*[f'{b}:{vv[k][i]:+.1f}' for k,b in enumerate(rng)],'-> %+.1f+-%.1f'%(V1[i],e1[i]))
