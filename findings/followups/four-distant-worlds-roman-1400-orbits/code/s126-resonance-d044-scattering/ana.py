# analysis, written before any result on the three was read.  ana.py ctl | num | obj D044 [Myr]
import sys,json,numpy as np,math; from numpy import degrees
M=dict(Sun=0.000295912208284+4.9125e-11+7.2434e-10+8.9970e-10+9.5495e-11,J=2.825345825225792e-07,S=8.459705993376290e-08,U=1.292026564968240e-08,N=1.524357347885110e-08); FAC=(sum(M.values())/(M['Sun']+M['N']))**(1/3)
def load(f): z=np.load(f); e=z['el'].astype(float); return z['t']/1e6,e,(z['lamN'] if 'lamN' in z.files else np.repeat(z['nep'][:,:1],e.shape[1],1),z['nep'][:,1]),z['dE']
def lam(e): ec=np.clip(e[...,1],0,.999999); f=e[...,5]; E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f/2)); vp=e[...,3]+e[...,4]; return E-ec*np.sin(E)+vp,vp
def gap(ph): p=np.sort(degrees(ph)%360,axis=0); return np.maximum(np.diff(p,axis=0).max(0),p[0]+360-p[-1])
def sect(t,e,nep,m,n,lo,wid=10): k=(t>=lo-1e-6)&(t<=lo+wid+1e-3); L,vp=lam(e[k]); return gap(m*L-n*nep[k]-(m-n)*vp)
def aN(nep): return nep[1].mean()
def reslist(a,w,nmax,omax,an): return [(m,n,an*FAC*(m/n)**(2/3)) for n in range(1,nmax+1) for m in range(n+1,400) if math.gcd(m,n)==1 and (omax is None or m-n<=omax) and abs(an*FAC*(m/n)**(2/3)-a)<w]
def aser(t,e,far):   # change-of-a series: far orbits only beyond 100 au; others 100,000-yr means
    if far: a=e[:,:,0].copy(); a[e[:,:,6]<100]=np.nan; return t,a,np.array([c[~np.isnan(c)][0] for c in a.T])
    b=max(1,round(.1/(t[1]-t[0]))); n=len(t)//b; a=e[:n*b,:,0].reshape(n,b,-1).mean(1); return t[:n*b].reshape(n,b).mean(1),a,a[0]
def exc(t,a,a0,T): return np.nanmax(np.abs(a[t<=T+1e-3]-a0),axis=0)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='ctl':
        N=json.load(open('data/ctl_names.json'))[::5]; X={'2011 US411':(3,1),'2013 UB17':(3,1),'2004 VU130':(3,1),'2013 SU100':(5,3),'1999 CX131':(5,3),'2001 YH140':(5,3),'2003 YW179':(5,3),'2007 TC434':(9,1)}; C={}
        for f in ('m','i'):
            t,e,nep,dE=load(f'data/ctl_{f}.npz'); an=aN(nep); print('==',f,'to',t[-1],'Myr; Neptune a',round(an,4),'5:3 at',round(an*FAC*(5/3)**(2/3),3),'3:1 at',round(an*FAC*3**(2/3),3),'| dE max %.1e'%np.abs(dE).max(),'mean first/last tenth %.1e %.1e'%(dE[:len(dE)//10].mean(),dE[-len(dE)//10:].mean()))
            for j,n in enumerate(N):
                s=slice(5*j,5*j+5); far=n in('2007 LH38','2007 TC434'); tt,a,a0=aser(t,e[:,s],far); x=exc(tt,a,a0,10); r=X.get(n,(5,3) if j<10 else (3,1)); g=sect(t,e[:,s],nep[0][:,s],*r,0); cl='resonant' if g[0]>=40 else 'scattering' if x[0]>1.5 else 'neither'; C[f,n]=cl; print(f'{n:11s} {cl:10s} {r[0]}:{r[1]} empty sector',g.round().astype(int).tolist(),'| change of a',x.round(2).tolist())
        print('same class with both integrators:',sum(C['m',n]==C['i',n] for n in N),'of',len(N),[n for n in N if C['m',n]!=C['i',n]])
    if c=='num':
        N=json.load(open('data/ctl_names.json')); S=np.load('data/n_s.npz')['el'].astype(float)
        for f in 'hi':
            d=np.load(f'data/n_{f}.npz')['el'].astype(float); da=np.abs(d[...,0]-S[...,0]).max(0); dq=np.abs(d[...,0]*(1-d[...,1])-S[...,0]*(1-S[...,1])).max(0); print({'h':'half step','i':'IAS15'}[f]); [print('  ',N[15+5*j],'a',da[5*j:5*j+5].max().round(4),'q',dq[5*j:5*j+5].max().round(4)) for j in range(10)]
    if c=='obj':
        o=sys.argv[2]; TT=float(sys.argv[3]) if len(sys.argv)>3 else 10.; far=o=='D026'
        for st in ('P','O','S','B')+(('P100','O100') if o=='D044' else ()):
            try: t,e,nep,dE=load(f'data/{o}_{st}.npz')
            except FileNotFoundError: print(o,st,'missing'); continue
            an=aN(nep); T1=min(TT,t[-1]); tt,a,a0=aser(t,e,far); x10=exc(tt,a,a0,10); xT=exc(tt,a,a0,T1); n=e.shape[1]; q=e[...,0]*(1-e[...,1]); RL=reslist(np.median(a0),1.5,5 if far else 7,None if far else 12,an); G={(m,k):np.array([sect(t,e,nep[0],m,k,lo) for lo in range(0,int(T1),10)]) for m,k,_ in RL}; h10=np.any([g[0]>=40 for g in G.values()],0); sc=~h10&(x10>1.5); P=lambda z:np.round(np.percentile(z,[0,16,50,84,100]),2).tolist()
            print(f'=== {o} {st}: {n} orbits, to {t[-1]:.1f} Myr, Neptune a {an:.4f}, dE {np.abs(dE).max():.1e}; a0 {P(a0)}'); print('  first 10 Myr: resonant',int(h10.sum()),'| scattering',int(sc.sum()),'| neither',int((~h10&~sc).sum()),'| copy 0:','resonant' if h10[0] else 'scattering' if sc[0] else 'neither','change of a',x10[0].round(2),'| change of a 10 Myr',P(x10),f'| to {T1:.0f}',P(xT),'| q min/max',q.min().round(2),q.max().round(2))
            if far: print('  Khain 100 Myr (>3.75%):',int((xT/a0>.0375).sum()),'of',n)
            for (m,k,c) in sorted(RL,key=lambda r:-(G[r[0],r[1]]>=40).sum()):
                g=G[m,k]
                if (g>=40).any() or (m,k) in((3,1),(5,3),(15,2)): print(f'   {m}:{k} centre {c:.2f} held per 10-Myr window',(g>=40).sum(1).tolist(),'| copy 0 sectors',g[:,0].round().astype(int).tolist(),'| all first 10 Myr sector of held',P(g[0][g[0]>=40]) if (g[0]>=40).any() else '-')
            if st=='S': print('  scan a: class',[(round(float(z),2),'R' if h else 's' if s else '-') for z,h,s in zip(e[0,:,0],h10,sc)])
