"""Speeds of the central Halpha part with a smooth line shape (no noise in the template); spin of the magnetic star as a possible cause."""
import csv,numpy as np
from scipy.optimize import least_squares
from tell import stack,R,Z,C
P=764.23617/86400; L0=np.log(6562.8)
for r in R: r['ph']=(float(r['bjd'])/P)%1
a=[r for r in R if r['night']=='Nov06']; b=[r for r in R if r['night']=='Nov13' and r['who']=='wd']
def raw(r,w):
    k=r['key']; x=(np.log(Z[k+'_w'])-L0)*C+float(r['bary']); f,e=Z[k+'_f'],Z[k+'_e']; m=abs(x)<w+400; md=np.median(f[m]); q=m&(abs(x)<w); y=f[q]/md; ee=e[q]/md; from_=np.ones(q.sum(),bool); return x[q],y,ee
def shape(x,p): a1,ls1,a2,ls2,d=p; return a1*np.exp(-.5*(x/np.exp(ls1))**2)+a2*np.exp(-.5*((x-d)/np.exp(ls2))**2)
def model_fit(sets,w,share=True):
    """sets: list of lists of spectra (one speed per list); one line shape for all; quadratic continuum per spectrum"""
    D=[[raw(r,w) for r in s] for s in sets]; n=len(sets)
    def res(p):
        o=[]
        for i,s in enumerate(D):
            for x,y,e in s:
                t=1-shape(x-p[i],p[n:]); u=x/w; A=np.c_[t,t*u,t*u*u]/e[:,None]; o.append(A@np.linalg.lstsq(A,y/e,rcond=None)[0]-y/e)
        return np.concatenate(o)
    r=least_squares(res,[0.]*n+[.12,4.7,.08,6.2,0.],loss='soft_l1',f_scale=2.5,x_scale=[20.]*n+[.05,.3,.05,.3,50.],bounds=([-300.]*n+[0,3.7,0,5.5,-300],[300.]*n+[.5,5.6,.4,7.3,300]))
    cv=np.linalg.inv(r.jac.T@r.jac); return r.x[:n],np.sqrt(np.diag(cv))[:n],r.x[n:],2*r.cost/(len(r.fun)-len(r.x))
if __name__=='__main__':
    for w in(1500,2500,3500):
        v,e,p,c=model_fit([a,b],w); print(f'half width {w}: Nov 6 {v[0]:.1f}±{e[0]:.1f}, Nov 13 {v[1]:.1f}±{e[1]:.1f}, difference {v[1]-v[0]:.1f}±{np.hypot(*e):.1f} km/s, chi2/n {c:.2f}; shape',np.round(p,2)) 
    w=2500; pa,pb=[model_fit([s],w) for s in(a,b)]; print('own shape per night: Nov 6 core %.1f±%.1f depth %.3f width %.0f | wide %.3f %.0f; Nov 13 core %.1f±%.1f depth %.3f width %.0f | wide %.3f %.0f'%(pa[0][0],pa[1][0],pa[2][0],np.exp(pa[2][1]),pa[2][2],np.exp(pa[2][3]),pb[0][0],pb[1][0],pb[2][0],np.exp(pb[2][1]),pb[2][2],np.exp(pb[2][3])))
    v,e,p,c=model_fit([a,b],w)
    def one(r):
        x,y,ee=raw(r,w); V=np.arange(-300,301,2.); u=x/w; c2=[]
        for q in V: t=1-shape(x-q,p); A=np.c_[t,t*u,t*u*u]/ee[:,None]; s=A@np.linalg.lstsq(A,y/ee,rcond=None)[0]-y/ee; c2.append(np.minimum(s**2,16).sum())
        c2=np.array(c2); i=min(max(c2.argmin(),4),len(V)-5); z=np.polyfit(V[i-4:i+5],c2[i-4:i+5],2); return -z[1]/2/z[0],1/np.sqrt(max(z[0],1e-6))
    va=np.array([one(r) for r in a]); vb=np.array([one(r) for r in b])
    print('Nov 6 :',[(round(r['ph'],2),int(round(q[0])),int(round(q[1]))) for r,q in zip(a,va)]); print('Nov 13:',[(round(r['ph'],2),int(round(q[0])),int(round(q[1]))) for r,q in zip(b,vb)])
    ph=np.array([r['ph'] for r in a+b]); V=np.r_[va[:,0],vb[:,0]]; E=np.r_[va[:,1],vb[:,1]]; n=np.r_[np.zeros(len(a)),np.ones(len(b))]
    for h in(0,1,2):
        A=np.c_[tuple([1-n,n]+[f(2*np.pi*k*ph) for k in range(1,h+1) for f in(np.cos,np.sin)])]; W=1/E; c=np.linalg.lstsq(A*W[:,None],V*W,rcond=None)[0]; r=(A@c-V)*W; dof=len(V)-A.shape[1]; red=(r**2).sum()/dof; Cv=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]))*max(red,1); d=c[1]-c[0]; print(f'spin waves {h}: Nov 13 minus Nov 6 {d:.1f} ± {np.sqrt(Cv[0,0]+Cv[1,1]-2*Cv[0,1]):.1f}; Nov 6 {c[0]:.1f}, Nov 13 {c[1]:.1f}; wave sizes',[round(float(np.hypot(*c[2+2*k:4+2*k])),1) for k in range(h)],'chi2/dof %.2f'%red)
    np.savetxt('speeds.csv',np.c_[n,[float(r['bjd']) for r in a+b],ph,V,E],delimiter=',',header='nov13,bjd,spin,v,err',comments='',fmt='%.5f')
    for nm,q in(('Nov 6',va),('Nov 13',vb)): h=len(q)//2; m=lambda z:((z[:,0]/z[:,1]**2).sum()/(1/z[:,1]**2).sum(),(1/z[:,1]**2).sum()**-.5); print(nm,'halves: %.1f±%.1f, %.1f±%.1f'%(*m(q[:h]),*m(q[h:])))
