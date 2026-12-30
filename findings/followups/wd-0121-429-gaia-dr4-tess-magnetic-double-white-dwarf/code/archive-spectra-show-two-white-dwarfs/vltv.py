"""Speeds from the VLT: Earth's-air lines in the star's light give the zero point of every spectrum; central Halpha gives the star."""
import csv,sys,numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
C=299792.458; Z=np.load('vlt.npz'); R=list(csv.DictReader(open('vlt_frames.csv'))); P=764.23617/86400; L0=np.log(6562.8)
def tell():
    """shift of the B band (6865-6945 A) of each spectrum against the mean of its beam"""
    g=np.arange(np.log(6855),np.log(6955),10/C); o={}
    for b in 'oe':
        q=[r for r in R if r['beam']==b]; F=[]
        for r in q: k=r['key']; m=np.median(Z[k+'_f'][(Z[k+'_w']>6830)&(Z[k+'_w']<6860)]); F.append(np.interp(g,np.log(Z[k+'_w']),Z[k+'_f'])/m)
        F=np.array(F); s=np.zeros(len(q))
        for _ in range(4):
            T=np.median([CubicSpline(g,f)(g+a/C) for f,a in zip(F,s)],0); S=CubicSpline(g,T)
            for i,f in enumerate(F):
                V=np.arange(-60,61,3.); c=[]
                for v in V: A=np.c_[S(g-v/C),np.ones(len(g)),(g-g.mean())*50][20:-20]; y=f[20:-20]; c.append(((A@np.linalg.lstsq(A,y,rcond=None)[0]-y)**2).sum())
                c=np.array(c); j=min(max(c.argmin(),2),len(V)-3); z=np.polyfit(V[j-2:j+3],c[j-2:j+3],2); s[i]=-z[1]/2/z[0]
        for r,a in zip(q,s): o[r['key']]=a
    return o
def skyline():
    """[O I] 6300.304 in the sky of each night (km/s against rest)"""
    from scipy.optimize import curve_fit
    g=lambda x,a,m,s,b:a*np.exp(-.5*((x-m)/s)**2)+b; o={}
    for n in sorted({r['night'] for r in R}):
        for b in 'oe':
            q=[r for r in R if r['night']==n and r['beam']==b]; w=Z[q[0]['key']+'_w']; y=np.mean([Z[r['key']+'_s'] for r in q],0); k=abs(w-6300.3)<6; p,_=curve_fit(g,w[k],y[k],[y[k].max()-np.median(y[k]),w[k][y[k].argmax()],.9,np.median(y[k])]); o[n+b]=(p[1]/6300.304-1)*C
    return o
def shape(x,p): a1,l1,a2,l2,d=p; return a1*np.exp(-.5*(x/np.exp(l1))**2)+a2*np.exp(-.5*((x-d)/np.exp(l2))**2)
def raw(r,w):
    k=r['key']; x=(np.log(Z[k+'_w'])-L0)*C+float(r['bary'])-r['z']; m=abs(x)<w; f,e=Z[k+'_f'][m],Z[k+'_e'][m]; md=np.median(f); return x[m],f/md,e/md
def model(sets,w):
    D=[[raw(r,w) for r in s] for s in sets];n=len(sets)
    def res(p):
        o=[]
        for i,s in enumerate(D):
            for x,y,e in s: t=1-shape(x-p[i],p[n:]);u=x/w;A=np.c_[t,t*u,t*u*u]/e[:,None];o.append(A@np.linalg.lstsq(A,y/e,rcond=None)[0]-y/e)
        return np.concatenate(o)
    r=least_squares(res,[-40.]*n+[.12,4.7,.08,6.2,0.],loss='soft_l1',f_scale=2.5,x_scale=[20.]*n+[.05,.3,.05,.3,50.],bounds=([-300.]*n+[0,3.7,0,5.5,-300],[300.]*n+[.5,5.7,.4,7.3,300])); return r.x[:n],np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))[:n],r.x[n:],2*r.cost/(len(r.fun)-len(r.x))
def one(r,p,w):
    x,y,ee=raw(r,w);V=np.arange(-250,201,3.);u=x/w;c=[]
    for q in V: t=1-shape(x-q,p);A=np.c_[t,t*u,t*u*u]/ee[:,None];s=A@np.linalg.lstsq(A,y/ee,rcond=None)[0]-y/ee;c.append(np.minimum(s**2,16).sum())
    c=np.array(c);i=min(max(c.argmin(),4),len(V)-5);z=np.polyfit(V[i-4:i+5],c[i-4:i+5],2);return -z[1]/2/z[0],1/np.sqrt(max(z[0],1e-6))
if __name__=='__main__':
    T=tell(); sk=skyline(); nights=sorted({r['night'] for r in R})
    for r in R: r['z']=T[r['key']]; r['ph']=(float(r['bjd'])/P)%1
    for n in nights: print(n,'air lines: beam o %.1f (scatter %.1f), beam e %.1f (%.1f) km/s; sky line 6300: %.1f, %.1f'%(*[f([r['z'] for r in R if r['night']==n and r['beam']==b]) for b in 'oe' for f in(np.median,np.std)],sk[n+'o'],sk[n+'e']))
    for w in(1500,2500):
        for b in('o','e','oe'): v,e,p,c=model([[r for r in R if r['night']==n and r['beam'] in b] for n in nights],w); print(f'half width {w} beam {b}:',', '.join(f'{n} {a:.1f}±{s:.1f}' for n,a,s in zip(nights,v,e)),f'| Oct 27 minus Oct 19: {v[2]-v[1]:.1f}±{np.hypot(e[2],e[1]):.1f}; chi2/n {c:.2f}',np.round(p,2),flush=True)
    for n in nights: v,e,p,c=model([[r for r in R if r['night']==n]],2500); print('own shape',n,'core %.1f±%.1f depth %.3f width %.0f | wide depth %.3f width %.0f at %.0f'%(v[0],e[0],p[0],np.exp(p[1]),p[2],np.exp(p[3]),p[4]))
    v,e,p,c=model([[r for r in R if r['night']==n] for n in nights],2500)
    with open('vlt_v.csv','w') as h:
        h.write('night,beam,bjd,spin,v,err,air\n')
        for r in R: a,s=one(r,p,2500); r['v'],r['ev']=a,s; h.write(f"{r['night']},{r['beam']},{r['bjd']},{r['ph']:.4f},{a:.1f},{s:.1f},{r['z']:.1f}\n")
    V=np.array([r['v'] for r in R]);E=np.array([r['ev'] for r in R]);ph=np.array([r['ph'] for r in R]);N=np.array([nights.index(r['night']) for r in R])
    for h_ in(0,1,2):
        A=np.c_[tuple([1.*(N==j) for j in range(3)]+[f(2*np.pi*k*ph) for k in range(1,h_+1) for f in(np.cos,np.sin)])];W=1/E;c=np.linalg.lstsq(A*W[:,None],V*W,rcond=None)[0];q=(A@c-V)*W;dof=len(V)-A.shape[1];red=(q**2).sum()/dof;Cv=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]))*max(red,1);s=np.sqrt(np.diag(Cv));print(f'spin waves {h_}:',', '.join(f'{n} {c[j]:.1f}±{s[j]:.1f}' for j,n in enumerate(nights)),'Oct 27 minus Oct 19 %.1f±%.1f'%(c[2]-c[1],np.sqrt(Cv[1,1]+Cv[2,2]-2*Cv[1,2])),'sizes',[round(float(np.hypot(*c[3+2*k:5+2*k])),1) for k in range(h_)],'chi2/dof %.2f'%red)
