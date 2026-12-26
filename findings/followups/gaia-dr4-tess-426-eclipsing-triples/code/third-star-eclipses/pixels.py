"""Where does the missing light come from? Pixel map of the extra dip and of the pair's own changes; neighbours; comparison stars."""
import numpy as np,pandas as pd,glob
from scipy.optimize import least_squares
from pair_removal import basis,resid,lc,Y
EV={441738417:(54,2786.02,.35),455325454:(65,3080.65,.15),464629838:(64,3043.90,.12),444847320:(36,2299.69,.12)};np.set_printoptions(linewidth=150,suppress=True)
def series(f,step=1/72):
    a=np.load(f);t,F,q=a['t'],a['F'],a['q'];g=np.isfinite(t)&(q==0)&(t>0)&np.isfinite(F).all((1,2))&(np.nansum(F,(1,2))!=0);t,F=t[g],F[g];d=np.median(np.diff(t));w=max(1,round(step/d));k,i,n=np.unique(np.floor(t/(w*d)).astype(int),return_inverse=True,return_counts=True)
    G=np.zeros((len(k),)+F.shape[1:]);np.add.at(G,i,F);return np.bincount(i,t)/n,G/n[:,None,None],a
def gauss(p,x,y):return p[0]*np.exp(-((x-p[1])**2+(y-p[2])**2)/2/p[3]**2)+p[4]
def fit(D,E,x0,y0):
    y,x=np.indices(D.shape);m=np.hypot(x-x0,y-y0)<=3.2;b=None
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            r=least_squares(lambda p:((D-gauss(p,x,y))/E)[m],[D[int(round(y0)),int(round(x0))],x0+dx,y0+dy,.9,0],bounds=([-np.inf,x0-4,y0-4,.5,-np.inf],[np.inf,x0+4,y0+4,1.8,np.inf]),x_scale=[abs(D).max()+1e-9,.3,.3,.2,abs(D).max()*.1+1e-9])
            if b is None or r.cost<b.cost:b=r
    C=np.linalg.pinv(b.jac.T@b.jac)*max(1,2*b.cost/(m.sum()-5));return b.x,np.sqrt(np.diag(C))
if __name__=='__main__':
    for tic,(k,c,h) in EV.items():
        t,F,a=series(f'near/{tic}_{k}.npz');yy,xx=np.indices(F.shape[1:]);F=F-np.median(F[:,np.hypot(xx-a['me'][0],yy-a['me'][1])>4],1)[:,None,None];P=Y.Pin[tic];n=F.shape[1];ev=abs(t-c)<h;near=(abs(t-c)<3)
        X=basis(t[near],P,8,1.5,2);e=ev[near];W=~(abs(t[near]-c)<2.2*h);V=F[near].reshape(near.sum(),-1);q=np.linalg.lstsq(X[W],V[W],rcond=None)[0];R=V-X@q;D=-R[e].mean(0).reshape(n,n);sd=1.4826*np.median(abs(R[W]-np.median(R[W],0)),0).reshape(n,n)/np.sqrt(max(1,e.sum()/3))+1e-6
        nb=8;p=2*np.pi*t[near]/P;pr=-(q[:2*nb]);PH=np.linspace(0,1,200);M=np.hstack([np.cos(2*np.pi*np.outer(PH,np.arange(1,9))),np.sin(2*np.pi*np.outer(PH,np.arange(1,9)))])@q[:16];s=M.sum(1);D2=(M[s.argmax()]-M[s.argmin()]).reshape(n,n)
        me=a['me'];xy,G=a['xy'],a['G'];p1,e1=fit(D,sd,*me);p2,e2=fit(D2,sd,*me);tot=np.nanmedian(F,0)
        print(f'\n## {tic} S{k} star at {me.round(2)}  extra dip at {p1[1:3].round(2)} +- {e1[1:3].round(2)} (amp/err {p1[0]/e1[0]:.0f})  pair changes at {p2[1:3].round(2)} +- {e2[1:3].round(2)} | dip minus pair {(p1[1:3]-p2[1:3]).round(2)} px')
        o=np.argsort(np.hypot(*(xy-me).T));print('   neighbours (dx,dy,G):',[(round(float(xy[j,0]-me[0]),1),round(float(xy[j,1]-me[1]),1),round(float(G[j]),1)) for j in o if np.hypot(*(xy[j]-me))<3.2 and G[j]<16.8][:10])
        v=[]
        for f in sorted(glob.glob(f'near/{tic}_c*_{k}.npz')):
            try:
                tt,y,b=lc(f);X=basis(tt,3.,3,1.2,1);i=abs(tt-c)<2.5;w=i&(abs(tt-c)>2*h);ee=abs(tt-c)<h;pp=np.polyfit(tt[w]-c,y[w],3);r=y-np.polyval(pp,tt-c);v.append((round(r[ee].mean(),4),round(r[w].std(),4)))
            except Exception as er:v.append(repr(er)[:30])
        print('   other stars, light change in the same window (and scatter):',v)
        if tic!=441738417:print((D/abs(D).max()*100).round(0).astype(int)[2:11,2:11])
