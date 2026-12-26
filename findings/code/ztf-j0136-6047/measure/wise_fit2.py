"""Change of the target in WISE from epoch to epoch. Within one season the telescope sits the same way round, so halo and constant stars are one fixed picture; each epoch gets its own extra point source at the target. Same fit at empty places. usage: wise_diff.py FOLDER"""
import pickle,sys,numpy as np,pandas as pd; from scipy.interpolate import BSpline
B=sys.argv[1]; Q=pickle.load(open(B+'/data/wise_prep.pkl','rb')); FS={1:309.54e6*10**(-.4*10.62),2:171.79e6*10**(-.4*10.71)}
KN=np.arange(-11,12,1.); NB=len(KN)-4; Y,X=np.mgrid[0:91,0:91].astype(float)
SAT=(1<<9)|(1<<10)|(1<<11)|(1<<12)|(1<<13)|(1<<14)|(1<<15)|(1<<16)|(1<<17)|(1<<18)|(1<<21)|(1<<28)|1|2|4|8|16|32|64|(1<<30)
def bas(u,v): a=BSpline.design_matrix(np.clip(u,-7.999,7.999),KN,3).toarray(); b=BSpline.design_matrix(np.clip(v,-7.999,7.999),KN,3).toarray(); return (a[:,:,None]*b[:,None,:]).reshape(len(u),-1)
d2=np.diff(np.eye(NB),2,axis=0); LL=np.kron(d2.T@d2,np.eye(NB))+np.kron(np.eye(NB),d2.T@d2)
off=lambda q,a,d: q['b']+q['M']@np.array([a-22.684,d-5.056])   # sky offset from the target position -> pixel
def psfmodel(band):
    F=[];Yv=[];W=[]
    for q in Q:
        if q['band']!=band: continue
        x0,y0=off(q,15.484,45.083); r=np.hypot(X-x0,Y-y0); m=(r<6.5)&np.isfinite(q['im'])&((q['ms']&SAT)==0); an=(r>8)&(r<11)&np.isfinite(q['im'])
        if m.sum()<110 or an.sum()<60: continue
        s=np.median(q['im'][an]); z=q['im'][m]-s; F.append(bas(X[m]-x0,Y[m]-y0)); Yv.append(z*10**(-.4*(q['zp']-20.5))); W.append(1/(np.maximum(z,0)*.3+30))
    N=LL*1e-6*0; b=0
    for f,z,w in zip(F,Yv,W): N=N+(f*w[:,None]).T@f; b=b+f.T@(w*z)
    c=np.linalg.solve(N+LL*np.trace(N)/NB**2*1e-4+np.eye(NB*NB)*1e-9*np.trace(N),b); return c,len(F)
def fit(band,season,sites,niter=4,verbose=False,refrange=(56600,59300)):
    P,_=psfmodel_c[band]; D=[]
    for q in Q:
        s=0 if abs(q['pa'])>90 else 1
        if q['band']!=band or s!=season: continue
        ep=int((q['mjd']-55200)//182.6); D.append((q,ep))
    eps=sorted({e for _,e in D}); res=[]
    for a,d in sites:
        rows=[]
        for q,ep in D:
            x0,y0=off(q,a,d); r=np.hypot(X-x0,Y-y0); m=(r<6.)&np.isfinite(q['im'])&((q['ms']&SAT)==0)
            if m.sum()<100: continue
            pp=np.where(r[m]<6.4,bas(X[m]-x0,Y[m]-y0)@P,0.); rows.append([q,ep,bas(X[m]-x0,Y[m]-y0),q['im'][m]*10**(-.4*(q['zp']-20.5)),pp,np.ones(m.sum(),bool),1.0])
        n=len(rows); nh=NB*NB; ne=len(eps); H=None; var=[None]*n
        for it in range(niter):
            p=nh+2*n+ne; N=np.zeros((p,p)); b=np.zeros(p)
            for i,(q,ep,F,z,pp,k,A) in enumerate(rows):
                if var[i] is None: s=np.median(abs(np.diff(np.sort(z))))*0+np.std(z)*.15; w=np.full(len(z),1/max(s,1)**2)
                else: w=var[i]
                w=w*k; M=np.zeros((len(z),2*n+ne)); M[:,i]=1; M[:,n+i]=(F@H-np.mean(F@H)) if H is not None else 0; M[:,2*n+eps.index(ep)]=pp; G=np.hstack([F*A,M]); N+=(G*w[:,None]).T@G; b+=G.T@(w*z)
            PR=np.zeros((p,p)); t=np.trace(N[:nh,:nh])/nh; PR[:nh,:nh]=LL*t*1e-5+np.eye(nh)*t*1e-9; i0=np.arange(nh,nh+n); PR[i0,i0]+=1e-10*t; i1=np.arange(nh+n,nh+2*n); PR[i1,i1]+=1e2 if H is None else 1/.2**2
            # epochs measured against the mean of the reference years
            mj={e:np.median([r[0]['mjd'] for r in rows if r[1]==e]) for e in eps if any(r[1]==e for r in rows)}; rv=np.array([1. if e in mj and refrange[0]<mj[e]<refrange[1] else 0. for e in eps]); rv/=rv.sum(); PR[nh+2*n:,nh+2*n:]+=np.outer(rv,rv)*N[nh+2*n,nh+2*n]*1e6+np.eye(ne)*1e-12*t
            c=np.linalg.solve(N+PR,b); H=c[:nh]; tot=[]
            for i,(q,ep,F,z,pp,k,A) in enumerate(rows):
                mod=F@H*A+c[nh+i]+c[nh+2*n+eps.index(ep)]*pp+(c[nh+n+i]*(F@H-np.mean(F@H)) if it>0 else 0); rs=z-mod; sg=1.4826*np.median(abs(rs-np.median(rs))); rows[i][5]=abs(rs)<4.5*sg; tot.append(sg); var[i]=np.full(len(z),1/(sg**2)); rows[i][6]=A*(1+(c[nh+n+i] if it>0 else 0)) if it<niter-1 else A
        cov=np.linalg.inv(N+PR); f=c[nh+2*n:]*FS[band]; e=np.sqrt(np.diag(cov)[nh+2*n:])*FS[band]; res.append((f,e,[mj.get(x,np.nan) for x in eps],[sum(r[1]==x for r in rows) for x in eps])); 
    return res
if __name__=='__main__':
    psfmodel_c={b:psfmodel(b) for b in (1,2)}; 
    for b in (1,2):
        g=np.arange(-6,7.); u,v=np.meshgrid(g,g); im=(bas(u.ravel(),v.ravel())@psfmodel_c[b][0]).reshape(13,13); print('W',b,'PSF star frames',psfmodel_c[b][1],'sum in 13x13',im.sum().round(0),'peak',im.max().round(0),'mag from sum (zp 20.5)',round(20.5-2.5*np.log10(im.sum()),2)); 
    r0=np.hypot(22.684,5.056); S=[(0.,0.)]; pas=[]
    G=pd.read_csv(B+'/data/icatwise.csv'); 
    for pa in range(0,360,20):
        a,d=22.684+r0*np.sin(np.radians(pa)),5.056+r0*np.cos(np.radians(pa))
        if np.hypot(a,d)>11: S.append((a,d)); pas.append(pa)
    out={}
    for b in (1,2):
        for s in (0,1):
            r=fit(b,s,S); out[(b,s)]=r; f,e,mj,n=r[0]; Z=np.array([x[0] for x in r[1:]]); print('W%d season %s'%(b,'Jan-Feb' if s==0 else 'Aug'))
            for k in range(len(f)): print('   MJD %.0f n %d  target change %7.1f +- %5.1f uJy   other places: median %6.1f rms %6.1f'%(mj[k],n[k],f[k],e[k],np.median(Z[:,k]),1.4826*np.median(abs(Z[:,k]))),flush=True)
    pickle.dump((S,pas,out),open(B+'/out/wise_diff.pkl','wb'))
