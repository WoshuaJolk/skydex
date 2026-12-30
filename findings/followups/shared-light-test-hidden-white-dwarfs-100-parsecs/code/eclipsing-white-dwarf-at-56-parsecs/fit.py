# 6803255276634099456: one ephemeris for all TESS sectors: time, period, length, depth; per-sector depth; transit half an orbit later
import sys,json
from tdip import *
s='6803255276634099456'; o=orbit(s); P0,D0=o['P'],o['D']; T=load(s); Tc0=o['Tbehind']; N=round((2900-Tc0)/P0); Tc0+=N*P0
def events(half):
    E=[]
    for k,t,y in T:
        c=Tc0+half*P0; n=np.round((t-c)/P0); u=t-c-n*P0; w=.11
        for j in np.unique(n):
            q=(n==j)&(abs(u)<w); 
            if q.sum()<20: continue
            st=np.median(np.diff(t)); E.append((k,j,u[q],y[q],st))
    return E
def trap(z,w,ing): return np.clip((w/2+ing/2-abs(z))/ing,0,1)
SH=np.arange(-.05,.05001,.5/1440); WG=np.arange(.012,.0361,.001); TB={}
def tables(E):  # per eclipse and per trial length: products of the dip with the data, at every trial time
    L=[]
    for k,j,u,y,st in E:
        g,sd=E0[(id(E),k,j)]; 
        if g.sum()<15: continue
        Q=np.linalg.qr(np.vander(u[g]/.11,6))[0]; r=y[g]-Q@(Q.T@y[g]); X=np.empty((len(WG),len(SH),2))
        for i,w in enumerate(WG):
            M=trap(u[g][:,None]-SH[None],w,max(st,.0012)); ok=(M>.5).sum(0)>=1; M=-(M-Q@(Q.T@M)); X[i,:,0]=(r@M)/sd**2*ok; X[i,:,1]=(M*M).sum(0)/sd**2*ok
        L.append((k,j,X))
    return L
def model(E,dT,dP,w,dep=None):
    if id(E) not in TB: TB[id(E)]=tables(E)
    iw=int(round((w-WG[0])/(WG[1]-WG[0]))); a=b=0; out=[]
    for k,j,X in TB[id(E)]:
        i=int(round((dT+j*dP-SH[0])/(SH[1]-SH[0])))
        if not 0<=i<len(SH): continue
        p,q=X[iw,i]
        if q>0: a+=p; b+=q; out.append((k,p/q,q**-.5))
    return (a*a/b if a>0 else -a*a/b,a/b,b**-.5,out) if b>0 else (0,0,9,[])
E0={}
def noise(E):
    for k,j,u,y,st in E:
        m=abs(u)>.035; p=np.polyfit(u[m]/.11,y[m],4) if m.sum()>12 else [np.median(y)]; r=y-np.polyval(p,u/.11); sd=1.4826*np.median(abs(r[m]-np.median(r[m]))) if m.sum()>5 else 1.; g=r<3.5*sd; E0[(id(E),k,j)]=(g,sd)
if __name__=='__main__':
    E=events(0); noise(E); g=[(a,b,w) for a in np.arange(-.03,.0101,.001) for b in np.arange(-6e-5,6.01e-5,2e-6) for w in np.arange(.012,.036,.001)]
    G=np.array([model(E,*x)[0] for x in g]); g=np.array(g); w=np.exp((G-G.max())/2); w/=w.sum(); m=(w[:,None]*g).sum(0); sd=np.sqrt((w[:,None]*(g-m)**2).sum(0)); G_,d,e,out=model(E,*m); P=P0+m[1]; T0=Tc0+m[0]; print('gain %.0f; shift %.1f+-%.1f min, period %.7f+-%.7f (Gaia %.7f+-%.7f), length %.1f+-%.1f min, depth %.0f+-%.0f ppm, events %d'%(G_,m[0]*1440,sd[0]*1440,P,sd[1],P0,o['eP'],m[2]*1440,sd[2]*1440,d*1e6,e*1e6,len(out))); print('BJD %.4f+-%.4f + n x %.6f+-%.6f'%(2457000+T0,sd[0],P,sd[1]))
    for k in sorted({x[0] for x in out}): q=[(a,b) for K,a,b in out if K==k]; W=np.array([b**-2 for a,b in q]); a=np.array([a for a,b in q]); print('  sector',k,'%.0f+-%.0f ppm from %d eclipses'%(1e6*(a*W).sum()/W.sum(),1e6*W.sum()**-.5,len(q)))
    sel=np.array([a/b for K,a,b in out]); print('  single eclipses, depth over error:',np.round(sel,1).tolist())
    F=events(.5); noise(F); 
    for nm,sh in(('half an orbit later (circular)',0.),):
        L=[model(F,m[0]+x/1440,m[1],m[2]) for x in range(-60,61,10)]; print('  transit side, shifts -60..60 min:',[(round(1e6*l[1]),round(1e6*l[2])) for l in L])
    nul=[]
    for h in np.linspace(.08,.92,40):
        H=events(h); noise(H); nul.append(max(model(H,a,b,m[2])[0] for a in np.arange(-.03,.01,.004) for b in(m[1]-1e-5,m[1],m[1]+1e-5)))
    print('  same search at 40 other phases: largest gain %.0f, median %.0f'%(max(nul),np.median(nul))); json.dump(dict(P=P,eP=sd[1],T0=T0,eT0=sd[0],w=m[2],ew=sd[2],depth=d,edepth=e),open('fit.json','w'))
