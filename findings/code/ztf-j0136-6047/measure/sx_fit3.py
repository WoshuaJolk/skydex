"""Joint fit of all images of one SPHEREx detector: halo of the G 9.6 star fixed to the detector + sky + Gaia stars + target. usage: sphx_model.py FOLDER"""
import pickle,sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from scipy.ndimage import map_coordinates; from scipy.interpolate import BSpline,PchipInterpolator
B=sys.argv[1]; AR=sys.argv[2:]; sys.argv=['x',B]+AR; exec(open(B+'/measure/sx_fit3_expected.py').read().split("if __name__=='__main__':\n    t=G")[0].replace("if __name__=='__main__':\n    for b,v","if 0:\n    for b,v"))
S,IM=pickle.load(open(B+'/data/sphx_prep.pkl','rb')); BAD=sum(1<<b for b in [0,1,2,6,7,9,10,11,14,15,17,19,20,22,23,24,25,26,27,28])
iB=int(S.index[S.Source=='509914602045552768'][0]); iT=int(S.index[S.Source=='509914494660083584'][0])
Y,X=np.mgrid[0:81,0:81].astype(float)
def bright(l):  # 2MASS + CatWISE/AllWISE mean + Gaia RP
    return 10**PchipInterpolator(np.log10([.777,1.235,1.662,2.159,3.353,4.603]),np.log10([2554.95e6*10**(-.4*8.702),1594e6*10**(-.4*7.436),1024e6*10**(-.4*6.762),666.7e6*10**(-.4*6.581),309.54e6*10**(-.4*6.60),171.79e6*10**(-.4*6.60)]),extrapolate=True)(np.log10(l))
crowded=((S.BPmag-S.RPmag).values,S.RPmag.values.copy())
col=crowded[0]; rp=crowded[1]
# Gaia BP/RP of stars close to a bright star hold its light: use G and the field's usual colour when BP+RP flux is far above G
ex=(10**(-.4*S.BPmag)*3552.01*.0+10**(-.4*(S.BPmag-25.3385))+10**(-.4*(S.RPmag-24.7479)))/10**(-.4*(S.Gmag-25.6874)); fix=(ex>1.45+.05*np.nan_to_num(col))|~np.isfinite(col)|~np.isfinite(rp)
gr=np.polyfit(col[~fix&(col<2.5)],(S.Gmag-S.RPmag).values[~fix&(col<2.5)],2); med=1.25; col=np.where(fix,med,col); rp=np.where(fix,S.Gmag-np.polyval(gr,med),rp)
# the pair 0.2 arcsec apart at (8.8,27.6) has one BP/RP value for both: count it once
for sid,on in (('509914602033954304',1),('509914602045548672',0)):
    q=S.index[S.Source==sid][0]; col[q]=1.22; rp[q]=14.575 if on else 30.
def pr(j,l): return bright(l) if j==iB else flux(l,rp[j],np.clip(col[j],.6,3.))
def psf(q,x0,y0): return 25*map_coordinates(q['epsf'],[16+5*(Y-y0),16+5*(X-x0)],order=3,mode='constant',cval=0.)
R1,R2=2.3,9.0; KN=np.arange(-9-3,9+4,1.); NB=len(KN)-4
def bas(u):
    return np.array(BSpline.design_matrix(np.clip(u,-8.999,8.999),KN,3).todense())
def sky2off(q,a,d):  # arcsec east, north of the target -> pixel offset from the target at that date
    return np.linalg.solve(q['cdm'],np.array([a,d])/3600.)
bra,bdd=float(S.a[iB]),float(S.d[iB])
def build(det,extra,inject=None,frac=.03,lamdeg=2,ep=None,rmax=R2,free=()):
    """returns per image pixel blocks; extra = list of (a,d) sky positions (arcsec from target) for candidate columns"""
    Q=[q for q in IM if q['det']==det and (ep is None or ep(q['mjd']))]; l=np.array([q['lam'] for q in Q]); lc,lw=l.mean(),max((l.max()-l.min())/2,.01); out=[]
    for q in Q:
        xb,yb=float(q['px'][iB]),float(q['py'][iB]); u,v=X-xb,Y-yb; r=np.hypot(u,v); m=(r>R1)&(r<rmax)&((q['fl']&BAD)==0)&np.isfinite(q['im'])&(q['va']>0)
        st={}
        for j in range(len(S)):
            if j==iB: continue
            rr=np.hypot(q['px'][j]-xb,q['py'][j]-yb)
            if rr<rmax+3.5: st[j]=psf(q,float(q['px'][j]),float(q['py'][j]))*float(pr(j,q['lam']))
            if S.Gmag[j]<14.6 and rr<rmax+8: m&=np.hypot(X-q['px'][j],Y-q['py'][j])>3.6
        cand=np.array([psf(q,float(q['px'][iT])+o[0],float(q['py'][iT])+o[1])[m] for o in [sky2off(q,a,d) for a,d in extra]])*float(pr(iT,q['lam']))
        y=q['im'][m].copy()
        if inject is not None: y+=inject*cand.sum(0)
        out.append(dict(y=y,va=q['va'][m],u=u[m],v=v[m],r=r[m],t=(q['lam']-lc)/lw,lam=q['lam'],fb=float(bright(q['lam'])),st={j:s[m] for j,s in st.items() if m.any() and s[m].max()>0},cand=cand,mjd=q['mjd'],bright=[(np.hypot(X-q['px'][j],Y-q['py'][j])[m],float(pr(j,q['lam']))) for j in range(len(S)) if S.Gmag[j]<16.2 and j!=iB and np.hypot(q['px'][j]-xb,q['py'][j]-yb)<rmax+8]))
    return out
def fit(D,ncand,frac=.03,lamdeg=2,prior=.12,niter=4,smooth=.02,verbose=False,free=(),grp=None):
    D=[d for d in D if len(d['y'])>=60]; g_=np.array([0 if grp is None else grp(d) for d in D]); ng=g_.max()+1; n=len(D); js=sorted({j for d in D for j in d['st'] if j!=iT}); nh=NB*NB*(lamdeg+1); A=np.ones(n)
    rb=np.linspace(R1,18,34); prof=None; keep=[np.ones(len(d['y']),bool) for d in D]; sky=np.array([np.median(d['y'][d['r']>7]) for d in D])
    # first radial profile
    def radial():
        rr=np.concatenate([d['r'][k] for d,k in zip(D,keep)]); z=np.concatenate([((d['y']-s-sum(d['st'].values(),0))/(d['fb']*a))[k] for d,s,a,k in zip(D,sky,A,keep)]); e=np.arange(R1,9.01,.35); c=(e[1:]+e[:-1])/2; mm=np.array([np.median(z[(rr>=a)&(rr<b)]) if ((rr>=a)&(rr<b)).sum()>5 else np.nan for a,b in zip(e[:-1],e[1:])]); g=np.isfinite(mm)&(mm>1e-7); p=np.polyfit(np.log(c[g]),np.log(mm[g]),3); return lambda r: np.exp(np.polyval(p,np.log(np.clip(r,R1,14))))
    prof=radial(); ph=None; s_st={j:1. for j in js}
    # smoothness matrix for one lambda layer
    d2=np.diff(np.eye(NB),2,axis=0); L=np.kron(d2.T@d2,np.eye(NB))+np.kron(np.eye(NB),d2.T@d2); PH=np.kron(np.diag([1.,4.,10.][:lamdeg+1]),L)/smooth**2*.02+np.eye(nh)*1e-3
    PH+=np.kron(np.diag([0,1,1][:lamdeg+1]),np.eye(NB*NB))/ .5**2
    for it in range(niter):
        P=nh+2*n+len(js); N=np.zeros((P,P)); b=np.zeros(P); nc=(ncand+1)*ng; C=np.zeros((P,nc)); cc=np.zeros((nc,nc)); cy=np.zeros(nc); store=[]
        for i,(d,k) in enumerate(zip(D,keep)):
            h=prof(d['r'])*d['fb']*A[i]; Bu,Bv=bas(d['u']),bas(d['v']); T2=(Bu[:,:,None]*Bv[:,None,:]).reshape(len(h),-1); ts=[d['t']**q for q in range(lamdeg+1)]
            halo_now=h if ph is None else h*(np.hstack([T2*t for t in ts])@ph)
            w=k/(d['va']+(frac*np.abs(halo_now))**2+(.05*sum(d['st'].values(),0))**2)
            M=np.zeros((len(h),2*n+len(js))); M[:,i]=1; M[:,n+i]=halo_now
            for j,s in d['st'].items():
                if j!=iT: M[:,2*n+js.index(j)]=s
            far=sum((prof(np.maximum(rr,3.2))*f*(rr>3.2) for rr,f in d['bright']),0.)
            y=d['y']-far; F=np.hstack([h[:,None]*T2*t for t in ts]+[M]); tg=d['st'].get(iT,np.zeros(len(h))); allc=np.vstack([tg[None],d['cand']]); cols=np.zeros((len(h),nc)); cols[:,g_[i]*(ncand+1):(g_[i]+1)*(ncand+1)]=allc.T
            Fw=F*w[:,None]; N+=Fw.T@F; b+=Fw.T@y; C+=Fw.T@cols; cw=cols*w[:,None]; cc+=cw.T@cols; cy+=cw.T@y; store.append((halo_now,ts,Bu,Bv,M,cols,y,w,h))
        PP=np.zeros((P,P)); PP[:nh,:nh]=PH; bp=np.zeros(P); g=2*n; pr_=np.r_[np.full(n,1e-12),np.full(n,1/.3**2),[1/((.3 if S.Gmag[j]<17.2 and S.rb[j]>16 else prior) if j not in free else 50.)**2 for j in js]]; PP[nh:,nh:]=np.diag(pr_); 
        # prior: halo ratio 1 for the constant layer (partition of unity), amplitude offsets 0, star scales 1
        bp[nh+g:]=pr_[g:]; NN=N+PP; bb=b+bp; bb[:NB*NB]+=1e-3
        Ni=np.linalg.inv(NN); base=Ni@bb; NC=Ni@C; K=cc-C.T@NC; z=cy-C.T@base
        use=[k*(ncand+1) for k in range(ng)]; Kt=K[np.ix_(use,use)]; tt=np.linalg.solve(Kt,z[use]); et=np.sqrt(np.diag(np.linalg.inv(Kt))); full=base-NC[:,use]@tt
        # controls: each fitted together with the target
        ctl=[]
        for c in range(1,ncand+1):
            u2=use+[k*(ncand+1)+c for k in range(ng)]; Kc=K[np.ix_(u2,u2)]+np.eye(2*ng)*1e-9; q=np.linalg.solve(Kc,z[u2]); ctl.append(np.r_[q[ng:],np.sqrt(np.diag(np.linalg.inv(Kc)))[ng:]])
        chi=[]
        for i,(halo_now,ts,Bu,Bv,M,cols,y,w,h) in enumerate(store):
            T2=(Bu[:,:,None]*Bv[:,None,:]).reshape(len(h),-1); hal=h*(np.hstack([T2*t for t in ts])@full[:nh]); mod=hal+M@full[nh:]
            res=y-mod-cols[:,use]@tt; sg=1/np.sqrt(np.where(w>0,w,1)); s2=np.median(np.abs(res[w>0]))*1.4826 if (w>0).any() else 1
            zz=res*np.sqrt(np.where(w>0,w,0)); chi.append(np.mean(zz[w>0]**2)); lim=max(4*1.4826*np.median(abs(zz[w>0])),4.); vv=res/np.sqrt(D[i]['va']+(frac*np.abs(hal))**2+(.05*sum(D[i]['st'].values(),0))**2); keep[i]=np.abs(vv)<lim; D[i]['res']=res; D[i]['z']=vv
        ph=full[:nh]; sky=full[nh:nh+n]; dA=full[nh+n:nh+2*n]; A=A*(1+dA) if it<niter-1 else A
        s_st=dict(zip(js,full[nh+2*n:]))
        if verbose: print('  it',it,'chi2',round(np.mean(chi),2),'T',tt.round(3),et.round(3),'A',A.min().round(2),A.max().round(2),'kept',round(np.mean([k.mean() for k in keep]),3),flush=True)
    es=np.sqrt(np.diag(Ni)[nh+2*n:]); return dict(t=tt,et=et,ctl=ctl,stars={j:(s_st[j],es[i]) for i,j in enumerate(js)},chi=np.mean(chi),prof=prof,A=A,D=D)
# control positions: same separation from the bright star, every 15 deg
def controls(minsep=6.5,gl=19.6,step=12):
    kb=(flux(2.2,np.array([1.]),1.) if 0 else None); br_=S[(S.Gmag<16.6)&(np.arange(len(S))!=iB)]
    r0=np.hypot(bra,bdd); o=[]
    for pa in np.arange(0,360,step):
        a,d=bra+r0*np.sin(np.radians(pa)),bdd+r0*np.cos(np.radians(pa)); s=np.hypot(S.a-a,S.d-d); 
        if (s[(S.Gmag<gl)]>minsep).all() and np.hypot(a,d)>8 and (np.hypot(br_.a-a,br_.d-d)>15).all(): o.append((pa,a,d))
    return o
