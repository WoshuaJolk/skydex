# which hidden companions fit both the size of the light's orbit and the light in eight bands (G, BP, RP, J, H, Ks, W1, W2)?
import re,csv,glob,numpy as np
L=[l.split() for l in open('eem.txt') if re.match(r'^[KGM]\d(\.5)?V ',l)]; H=[l for l in open('eem.txt') if l.startswith('#SpT')][0].split(); f=lambda x:float(x.rstrip(':')) if re.match(r'^-?[\d.]+:?$',x) and x!='...' else np.nan
L=[l for l in L if len(l)==len(H) and np.isfinite(f(l[H.index('Msun')]))]; T={k:np.array([f(l[H.index(k)]) for l in L]) for k in('Msun','M_G','Bp-Rp','G-Rp','M_J','M_Ks','H-Ks','Ks-W1','W1-W2')}; o=np.argsort(T['Msun']); T={k:v[o] for k,v in T.items()}
def col(k): g=np.isfinite(T[k])&np.isfinite(T['Msun']); return lambda m:np.interp(m,T['Msun'][g],T[k][g])
c={k:col(k) for k in T if k!='Msun'}
def mags(m): G,K=c['M_G'](m),c['M_Ks'](m); r=G-c['G-Rp'](m); W1=K-c['Ks-W1'](m); return np.array([G,r+c['Bp-Rp'](m),r,c['M_J'](m),K+c['H-Ks'](m),K,W1,W1-(c['W1-W2'](m))])
OBS=np.array([16.572,17.277,15.732,14.673,14.065,13.867,13.88,13.98]); ERR=np.hypot([.003,.01,.005,.036,.033,.046,.03,.04],[.03,.05,.03,.03,.03,.03,.03,.04]); EXT=np.array([.79,1.0,.59,.28,.18,.115,.065,.05])
S=np.concatenate([np.load(g) for g in sorted(glob.glob('orb?.npy'))]); rng=np.random.default_rng(1); S=S[rng.choice(len(S),4000,replace=False)]; Pyr=np.exp(S[:,0]); a0=np.exp(S[:,1]); PL=S[:,9]
def need(M1,beta,plx,P=Pyr,a=a0):
    # total companion mass so that the light's orbit has the observed size; beta: share of the G light from the companion
    lo,hi=np.zeros(len(P)),np.full(len(P),200.)
    for _ in range(50): m=(lo+hi)/2; k=plx*(P**2*(M1+m))**(1/3)*(m/(M1+m)-beta)<a; lo=np.where(k,m,lo); hi=np.where(k,hi,m)
    return (lo+hi)/2
def sed(M1,x,x2=0):
    # best chi-square over dust and a common brightness offset (metals, distance), prior: dust 0.3+-0.15 mag, offset 0+-0.2 mag
    m=mags(M1); F=10**(-.4*m)+(10**(-.4*mags(x)) if x else 0)+(10**(-.4*mags(x2)) if x2 else 0); tot=-2.5*np.log10(F); b=1-10**(-.4*m[0])/F[0]; r=OBS-tot-5*np.log10(100/1.56); A=np.c_[EXT/ERR,1/ERR]; A=np.r_[A,[[1/.15,0]],[[0,1/.2]]]; y=np.r_[r/ERR,.3/.15,0]; q=np.linalg.lstsq(A,y,rcond=None)[0]; return ((y-A@q)**2).sum(),b,q
if __name__=='__main__':
    G=np.arange(.5,.761,.01); z=[(sed(m,0)[0],m) for m in G]; best=min(z); ok=[m for q,m in z if q<best[0]+1]; ok2=[m for q,m in z if q<best[0]+4]; print('visible star alone: chi2 %.1f for 8 bands, mass %.2f (%.2f-%.2f, 2 sigma %.2f-%.2f), dust and offset'%(*best,min(ok),max(ok),min(ok2),max(ok2)),np.round(sed(best[1],0)[2],2))
    wt=lambda x,x2=0:np.array([np.exp(-.5*(sed(m,x,x2)[0]-best[0])) for m in G]); h=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),2).tolist()
    for bias in(0,.059):
        print('parallax bias',bias)
        for x in(0,.1,.2,.3,.4,.5,.6):
            w=wt(x); q=min(sed(m,x)[0] for m in G)-best[0]; w/=w.sum(); D=np.concatenate([need(m,sed(m,x)[1],PL+bias)[rng.random(len(PL))<w[i]/w.max()]-x for i,m in enumerate(G)]); print('  red dwarf %.1f: chi2 %+.1f, dark mass needed %s, above 1.38: %.2f, below 1.0: %.3f'%(x,q,h(D),(D>1.38).mean(),(D<1.).mean()))
    print('two ordinary stars, no dark mass:'); R=[]
    for m in np.arange(.5,.761,.02):
        for x in np.arange(.1,.76,.02):
            for x2 in np.arange(.1,x+.001,.02):
                q,b,_=sed(m,x,x2); n=np.median(PL+.03)*(np.median(Pyr)**2*(m+x+x2))**(1/3)*((x+x2)/(m+x+x2)-b); R.append((q-best[0]+((n-np.median(a0))/.12)**2,q-best[0],n,m,x,x2))
    print('  best',np.round(min(R),2),'| largest light orbit of any pair %.2f mas (observed 3.77)'%max(r[2] for r in R))
