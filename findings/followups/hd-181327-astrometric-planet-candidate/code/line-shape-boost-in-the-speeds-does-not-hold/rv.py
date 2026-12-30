# does the Gaia orbit help the HARPS speeds? odds for real nights, shuffled nights and planted planets
import sys; sys.argv=['x','g','1']
import numpy as np, csv
from post import kep,MS,MJ
L=[l.rstrip('\n').split('\t') for l in open('rvb.tsv') if l.strip() and l[0]!='#']; h=L[0]; D=[dict(zip(h,[x.strip() for x in r])) for r in L[3:]]
g=lambda k:np.array([float(d[k]) for d in D]); T0=2457936.875
bj=g('BJD'); N=np.floor(bj-.2); un=np.unique(N); m=lambda v:np.array([v[N==n].mean() for n in un])
t=m(bj); V={'mlc':m(g('DRVmlcnzp')),'drs':m(g('RVdrsnzp'))}; B=m(g('BIS')); F=m(g('FWHMDRS')); X=m(g('CRX')); W_=m(g('dLW')); post=(t>2457173)*1.
nn=len(t); JG=np.exp(np.linspace(np.log(4),np.log(60),25))
def curves(p,t,k=6000,seed=5):
    q=p[np.random.default_rng(seed).choice(len(p),k,replace=False)]; P,mm,e=np.exp(q[:,0:1]),np.exp(q[:,1:2])*MJ,q[:,2:3]
    E=kep(2*np.pi*((t-T0)/365.25/P)-q[:,6:7],e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); K=28.4329*(mm/MJ)*np.sqrt(1-q[:,3:4]**2)*P**(-1/3)*(MS+mm)**(-2/3)/np.sqrt(1-e*e)
    w=q[:,4:5]; return K*(np.cos(nu+w)+e*np.cos(w)),K[:,0],q
def lnl(Y,M): # Y (...,n) speeds; M nuisance columns; flat priors on them; jitter marginalised log-uniform
    Q=np.linalg.qr(M)[0]; c=(Y*Y).sum(-1)-((Y@Q)**2).sum(-1); n=Y.shape[-1]-M.shape[1]
    a=-.5*c[...,None]/JG**2-n*np.log(JG); mx=a.max(-1); return mx+np.log(np.exp(a-mx[...,None]).mean(-1))
def odds(v,C,M):
    a=lnl(v-C,M); b=a.max(); return b+np.log(np.exp(a-b).mean())-lnl(v,M),np.exp(a-b)
def mats(B): z=lambda x:(x-x.mean())/x.std(); o=np.c_[1-post,post]; return {'plain':o,'shape':np.c_[o,z(B)]}
if __name__=='__main__':
    print('nights',nn,'before/after fibre change',int((1-post).sum()),int(post.sum()))
    for h_ in 'gh':
        P=np.concatenate([np.load(f'post_{h_}{s}.npy') for s in(1,2,3)]); C,K,q=curves(P,t); print('==',h_,'K',np.round(np.percentile(K,[16,50,84]),1),'curve rms after 2 offsets',round(float(np.median(np.std(C-np.where(post,C[:,post>0].mean(1)[:,None],C[:,post<1].mean(1)[:,None]),axis=1))),1))
        rng=np.random.default_rng(3); C2=C[:1500]
        for dn,v in V.items():
            for mn in('plain','shape'):
                M=mats(B)[mn]; lo,w=odds(v,C,M); w/=w.sum(); o=np.argsort(K); kq=np.round(np.interp([.16,.5,.84],np.cumsum(w[o]),K[o]),1); r=v-M@np.linalg.lstsq(M,v,rcond=None)[0]; s=r.std(ddof=M.shape[1])
                nul,pla=[],[]
                for i in range(300):
                    k=np.arange(nn); 
                    for G in(0,1): j=np.where(post==G)[0]; k[j]=rng.permutation(j)
                    base=v[k]; Mn=M if mn=='plain' else mats(B[k])[mn]
                    nul.append(odds(base,C2,Mn)[0]); pla.append(odds(base+C[1500+rng.integers(4500)],C2,Mn)[0])
                nul,pla=map(np.array,(nul,pla)); print(dn,mn,'scatter %.1f lnBF %.2f K_with %s | shuffled: median %.2f, share>=real %.3f | planted: 16/50/84 %s share<=real %.3f'%(s,lo,kq,np.median(nul),(nul>=lo).mean(),np.round(np.percentile(pla,[16,50,84]),2),(pla<=lo).mean()),flush=True)
