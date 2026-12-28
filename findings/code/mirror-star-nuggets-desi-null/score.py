"""Score spectra against the thin mirror-star models score.py <dir with npz blocks> <out.parquet> [plant]
D  = chi2(5th order polynomial) - min over models chi2(model x cubic); W = H-alpha equivalent width (A, + emission); P = Paschen step ln(blue/red).
Controls in the same pass: Dinv with 1/T templates; Pf = the step measured at a fake edge (7,000 A) with the same code.
Noise: errors multiplied by a factor from pixel-to-pixel scatter (robust), never below 1."""
import numpy as np,pandas as pd,glob,sys,os,json
np.seterr(all='ignore')
W0=os.path.dirname(os.path.abspath(__file__)); z=np.load(W0+'/data/templates.npz'); LAM=z['lam']; T=z['T'].astype(np.float32); INFO=json.loads(str(z['info']))
nT=T.shape[0]*T.shape[1]; TT=T.reshape(nT,-1)
GOOD=(LAM>3700)&(LAM<9750)&~((LAM>5560)&(LAM<5595))&~((LAM>6860)&(LAM<6950))&~((LAM>7580)&(LAM<7710)); x=(LAM-6700)/3100.; Q=np.array([x**k for k in range(6)]); PC=Q[:4]
iu=[(i,j) for i in range(4) for j in range(i,4)]
class Bank:
    def __init__(s,TT): s.TT=(TT*GOOD).astype(np.float32); s.A2=[(s.TT**2*PC[i]*PC[j]).T.astype(np.float32) for i,j in iu]; s.B=[(s.TT*PC[i]).T.astype(np.float32) for i in range(4)]
    def chi2(s,f,w,ff):
        n=len(f); A=np.zeros((n,s.TT.shape[0],4,4)); b=np.zeros((n,s.TT.shape[0],4)); wf=w*f
        for (i,j),M in zip(iu,s.A2): A[:,:,i,j]=A[:,:,j,i]=w@M
        for i,M in enumerate(s.B): b[:,:,i]=wf@M
        A+=np.eye(4)*(1e-9*np.trace(A,axis1=2,axis2=3)[...,None,None]+1e-20); c=np.linalg.solve(A,b[...,None])[...,0]; return ff[:,None]-(b*c).sum(-1),c
BK=Bank(TT); BI=Bank(1/np.clip(TT,1e-3,None))
def smooth(f,w,order=6):
    q=Q[:order]*GOOD; A=np.einsum('nl,il,jl->nij',w,q,q,optimize=True); b=np.einsum('nl,il->ni',w*f,q,optimize=True); A+=np.eye(order)*(1e-10*np.trace(A,axis1=1,axis2=2)[:,None,None]+1e-20)
    c=np.linalg.solve(A,b[...,None])[...,0]; return c@Q[:order],c
def noise(f,w):
    e=np.zeros(len(f))
    for i in range(len(f)):
        k=np.where(GOOD[1:-1]&(w[i,:-2]>0)&(w[i,1:-1]>0)&(w[i,2:]>0))[0]+1
        if len(k)<300: e[i]=np.nan; continue
        r=(f[i,k]-(f[i,k-1]+f[i,k+1])/2)/np.sqrt(1/w[i,k]+(1/w[i,k-1]+1/w[i,k+1])/4); e[i]=1.4826*np.median(abs(r-np.median(r)))
    return np.clip(e,1,None)
def linfit(f,w,m,x0,deg=1):
    X=np.array([((LAM-x0)/300.)**k for k in range(deg+1)])*m; A=np.einsum('nl,il,jl->nij',w,X,X,optimize=True)+1e-20*np.eye(deg+1); C=np.linalg.pinv(A); c=np.einsum('nij,nj->ni',C,np.einsum('nl,il->ni',w*f,X)); return c,C
def ew(f,w,l0,h=15,c1=(-125,-50),c2=(35,95)):
    m=((LAM>l0+c1[0])&(LAM<l0+c1[1]))|((LAM>l0+c2[0])&(LAM<l0+c2[1])); c,C=linfit(f,w,m,l0); k=c[:,[0]]+c[:,[1]]*((LAM-l0)/300.)[None]
    s=(abs(LAM-l0)<h); g=(w[:,s]>0); r=(f[:,s]/k[:,s]-1)*g; v=np.where(g,1/np.where(g,w[:,s],1),0)/k[:,s]**2; fr=g.mean(1); W=r.sum(1)*2/np.clip(fr,.3,1); e=np.sqrt(v.sum(1)*4/np.clip(fr,.3,1)**2+(2*h)**2*C[:,0,0]/k[:,s].mean(1)**2); return np.where(fr>.6,W,np.nan),e
PL=[1e10/(1.09677583e7*(1/9-1/n**2)) for n in range(9,18)]+[8500.4,8544.4,8664.5]
def step(f,w,edge):
    d=edge-8206.; b=(LAM>7750+d)&(LAM<8190+d); r=(LAM>8400+d)&(LAM<9100+d)
    if d==0:
        for l in PL: r&=~(abs(LAM-l)<14)
        b&=~(abs(LAM-7775)<10)
    out=[]
    for m in (b,r): c,C=linfit(f,w,m,edge); out.append((c[:,0],C[:,0,0]))
    (a,va),(g,vg)=out; ok=(a>0)&(g>0); P=np.where(ok,np.log(np.where(ok,a,1)/np.where(ok,g,1)),np.nan); return P,np.sqrt(va/a**2+vg/g**2)
def score(f,iv):
    f=np.where(iv>0,f,0).astype(float); w=np.where(np.isfinite(iv),iv,0).astype(float); nf=noise(f,w); w=w/np.where(np.isfinite(nf),nf,1)[:,None]**2; wg=w*GOOD
    med=np.array([np.median(a[(b>0)&(LAM>5700)&(LAM<7500)]) if ((b>0)&(LAM>5700)&(LAM<7500)).sum()>100 else np.nan for a,b in zip(f,w)]); s=np.where(np.isfinite(med)&(med>0),med,1.); f=f/s[:,None]; w=w*s[:,None]**2; wg=wg*s[:,None]**2
    sm,c=smooth(f,wg); c0=(wg*(f-sm)**2).sum(1); ff=(wg*f**2).sum(1); dof=(wg>0).sum(1); cm,_=BK.chi2(f.astype(np.float32),wg.astype(np.float32),ff); ci,_=BI.chi2(f.astype(np.float32),wg.astype(np.float32),ff)
    b=cm.argmin(1); o=dict(npix=dof,noise=nf,sn=np.sqrt(np.median(np.where(w>0,w,0)[:,(LAM>5700)&(LAM<7500)],1)),c0=c0,D=c0-cm.min(1),cbest=cm.min(1),best=b//T.shape[1],wid=z['wid'][b%T.shape[1]],Dinv=c0-ci.min(1))
    o['W'],o['eW']=ew(f,w,6564.6); o['Wb'],o['eWb']=ew(f,w,4862.7,h=15,c1=(-125,-50),c2=(50,125)); o['P'],o['eP']=step(f,w,8206.); o['Pf'],o['ePf']=step(f,w,7000.)
    return o
def hits(d): return (d.D>25)&(d.W>3*d.eW)&(d.P>3*d.eP)&(d.P>.08)
def hits2(d): return (d.D>25)&(d.D-d.Dinv>25)&((d.W/d.eW+d.P/d.eP)/2**.5>3)&(d.W>-2*d.eW)&(d.P>-2*d.eP)
if __name__=='__main__':
    R=[]
    for p in sorted(glob.glob(sys.argv[1]+'/[0-9]*.npz')):
        if '.tmp.' in p: continue
        q=np.load(p); 
        if len(q['f'])==0: continue
        o=pd.DataFrame(score(q['f'],q['iv'])); o.insert(0,'tid',q['tid']); i=q['info']; o['sp'],o['z'],o['survey'],o['program'],o['prim']=i[:,0],i[:,1].astype(float),i[:,2],i[:,3],i[:,4]; o['file']=os.path.basename(p); o['row']=np.arange(len(o)); R.append(o)
    d=pd.concat(R,ignore_index=True); d['hit']=hits(d); d['hit2']=hits2(d); d.to_parquet(sys.argv[2]); print(len(d),'spectra; hits',int(d.hit.sum()),'rule 2',int(d.hit2.sum()))
