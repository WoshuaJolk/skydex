# sky orbits from Gaia's single-visit positions, with the period from the velocities. usage: sky.py star
import sys,os,csv,json,numpy as np,red
from geo import geo
O=json.load(open('rv.json')); G={'J0037':'2374484527999034112','J2150':'6843893501273424768','J0925':'1144918507362353664'}; PX={'J0037':40.531,'J2150':25.832,'J0925':26.284}
BMAX={'J0037':.10,'J2150':.03,'J0925':.07}  # largest share of the Gaia light the white dwarf may give (its ultraviolet limit)
H=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),3).tolist()
def base(d): s,c=np.sin(d['psi']),np.cos(d['psi']); return s,c,np.c_[s,c,d['f'],s*d['t'],c*d['t']],2455197.5+(d['t']+7.5)*365.25-2457000
def wls(Y,y,w): A=Y*w[:,None]; C=np.linalg.inv(A.T@A); p=C@(A.T@(y*w)); r=(y-Y@p)*w; return p,C,r
def terms(d,P,Ta):
    s,c,X,b=base(d); M=2*np.pi*(b-Ta)/P; return np.c_[X,s*np.sin(M),c*np.sin(M),s*np.cos(M),c*np.cos(M)]
def fit(d,P,Ta):
    Y=terms(d,P,Ta); y=d['y']; e=.05
    for _ in range(40):
        w=1/np.hypot(d['s'],e); p,C,r=wls(Y,y,w); g=abs(r)<4.5; w=w*g; p,C,r=wls(Y,y,w); e=max(1e-3,e*np.sqrt((r[g]**2).sum()/max(g.sum()-9,1)))
    return p,C,e,g,w
def tilt(q,C,a1,asini_err,rng,n=300000,tied=True,bmax=0.,ratio=1.5):
    # circular orbit: across = a*node direction; towards/away = a*cos i*perpendicular. flat in cos i and node
    I=np.linalg.inv(C); ci=rng.uniform(-1,1,n); W0=np.arctan2(q[2],q[3]); W=W0+rng.uniform(-.8,.8,n)
    a=a1*(1+asini_err*rng.normal(size=n))/np.sqrt(np.clip(1-ci**2,1e-3,1))*(1-rng.uniform(0,bmax,n)*ratio) if tied else rng.uniform(.03,1.2,n)
    m=np.c_[a*ci*np.cos(W),-a*ci*np.sin(W),a*np.sin(W),a*np.cos(W)]; l=-.5*np.einsum('ij,jk,ik->i',m-q,I,m-q); pr=np.exp(l-l.max()); k=rng.choice(n,4000,p=pr/pr.sum()); return a[k],np.degrees(np.arccos(ci[k])),-2*l.max(),W[k]
if __name__=='__main__':
    n=sys.argv[1]; os.makedirs('w_'+n,exist_ok=True); d,_=red.load('ep/EPOCH_ASTROMETRY.'+G[n]); o=O[n]; P,Ta=o['P'],o['Ta']; p,C,e,g,w=fit(d,P,Ta); q,Q=p[5:],C[5:,5:]; gg=geo(n,o); rng=np.random.default_rng(5); a1=o['K']*P*86400/2/np.pi/1.495979e8*PX[n]; rt=(gg['m1']+gg['m2'])/gg['m2']
    print(f"{n}: {g.sum()} of {len(g)} visits, median error {np.median(d['s']):.3f}, extra noise {e:.3f} mas, a1 sin i from velocities {a1:.3f}+-{a1*o['eK']/o['K']:.3f} mas")
    # 1 blind period search, noise fixed at the value without an orbit
    X=base(d)[2]; y=d['y']; e0=.05
    for _ in range(40): w0=1/np.hypot(d['s'],e0); p0,_,r0=wls(X,y,w0); g0=abs(r0)<5; w0=w0*g0; p0,_,r0=wls(X,y,w0); e0=max(1e-3,e0*np.sqrt((r0**2).sum()/(g0.sum()-5)))
    s,c,_,b=base(d); base2=(r0**2).sum(); f=np.arange(.25,5.,1/2900/6); Qx=np.linalg.qr(X*w0[:,None])[0]; ry=r0; gain=np.empty(len(f))
    for i in range(0,len(f),3000):
        M=2*np.pi*f[i:i+3000,None]*b; Z=np.stack([s*np.sin(M),c*np.sin(M),s*np.cos(M),c*np.cos(M)],2)*w0[None,:,None]; Z=Z-np.einsum('nj,kjt->knt',Qx,np.einsum('nj,knt->kjt',Qx,Z)); A=np.einsum('kni,knj->kij',Z,Z)+1e-9*np.eye(4); B=np.einsum('kni,n->ki',Z,ry); gain[i:i+3000]=(B*np.linalg.solve(A,B[...,None])[...,0]).sum(1)
    j=gain.argmax(); at=gain[abs(f-1/P)<1/2900].max(); far=abs(f-f[j])>.005; j2=np.where(far)[0][gain[far].argmax()]; print('  blind search 0.2-4 d (noise without orbit %.3f mas): best %.5f d gain %.1f; next %.5f d gain %.1f; at the velocity period gain %.1f, rank %d of independent peaks'%(e0,1/f[j],gain[j],1/f[j2],gain[j2],at,1+sum(1 for k in range(1,len(f)-1) if gain[k]>gain[k-1] and gain[k]>=gain[k+1] and gain[k]>at+1e-6)),'| at 1.29784 d %.1f'%gain[abs(f-1/1.29784)<1/2900].max() if n=='J0925' else '')
    # 2 phase from the sky alone (half-turn ambiguity): shift that makes the ellipse axes line up
    def ph(q): A=np.array([[q[0],q[2]],[q[1],q[3]]]); S=A[:,0]@A[:,0]; K=A[:,1]@A[:,1]; X_=A[:,0]@A[:,1]; return np.degrees(.5*np.arctan2(2*X_,K-S))
    sm=np.array([ph(x) for x in rng.multivariate_normal(q,Q,4000)]); print('  phase from the sky minus phase from velocities: %.0f deg, 68%% %.0f to %.0f'%(ph(q),*np.percentile(sm,[16,84])))
    # 3 size and tilt
    a,i,c2,_=tilt(q,Q,a1,o['eK']/o['K'],rng,tied=False); f2=lambda i:np.minimum(i,180-i); print('  size and tilt free: size',H(a),'tilt',H(f2(i)),'chi2 %.1f (1 free) | size expected at that tilt %.3f'%(c2,a1/np.sin(np.radians(np.median(i)))))
    for nm,bm in(('dark companion',0.),('white dwarf light up to %.0f%%'%(100*BMAX[n]),BMAX[n])):
        a,i,c2,W=tilt(q,Q,a1,o['eK']/o['K'],rng,bmax=bm,ratio=rt); m2=np.array([geo(n,dict(o,K=o['K']+o['eK']*rng.normal()),x)['m2'] for x in f2(i[:2000])]); print('  size tied to velocities,',nm,': tilt',H(f2(i)),'side',('one' if min(np.mean(i<90),np.mean(i>90))<.02 else 'both'),'companion mass',H(m2),'chi2 %.1f (2 free) | share that would pass in front %.3f'%(c2,np.mean(f2(i)>gg['imin'])))
    np.save('w_%s/i.npy'%n,f2(i))
    # 4 visits resampled, and halves of the mission
    B=[]
    for _ in range(300):
        k=rng.integers(0,len(y),len(y)); dd={x:d[x][k] for x in d}
        try: pp,CC,*_=fit(dd,P,Ta); B.append(np.median(f2(tilt(pp[5:],CC[5:,5:],a1,.02,rng,n=20000,bmax=BMAX[n],ratio=rt)[1])))
        except Exception: pass
    print('  300 resamplings of the visits: tilt',H(B)); T=np.median(d['t'])
    for nm,k in(('first half',d['t']<T),('second half',d['t']>=T)): dd={x:d[x][k] for x in d}; pp,CC,ee,*_=fit(dd,P,Ta); print('  ',nm,'vector',np.round(pp[5:],3).tolist(),'+-',np.round(np.diag(CC)[5:]**.5,3).tolist())
    # 5 planted orbits of known tilt: real visits, real errors, plus noise
    for it in(30,50,70,88):
        L=[]
        for _ in range(60): W=rng.uniform(0,2*np.pi); A=a1/np.sin(np.radians(it)); ci=np.cos(np.radians(it)); m=np.r_[p[:5],A*ci*np.cos(W),-A*ci*np.sin(W),A*np.sin(W),A*np.cos(W)]; dd=dict(d,y=terms(d,P,Ta)@m+rng.normal(size=len(y))*np.hypot(d['s'],e)); pp,CC,*_=fit(dd,P,Ta); L.append(np.median(f2(tilt(pp[5:],CC[5:,5:],a1,.02,rng,n=20000)[1])))
        print('  planted tilt %d: found'%it,H(L))
