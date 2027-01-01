"""Simulated companions with my epochs and errors: what mass does the same analysis return? Uses the finding's fast importance sampler (fit_orbit.py) on my data.
Gaia noise: residuals of the real transits, reshuffled. Ground noise: Gaussian with my epoch errors, 5 percent of values three times larger, plus shared offsets."""
import sys,time;sys.path.insert(0,__import__('os').environ.get('PUBDIR','../../../../code/gaia-dr4-4360749599221880320-dark-companion'));import fit_orbit as F;from fitall import *
raw=raw_gaia();R,off=new();D0=joint(raw,[(R,off)]);n0=len(raw)
def blocks(y):
    G=gaia_data(raw);B=[dict(name='gaia',t=G.t,y=y[:n0],F=G.L,plx=G.pf,east=G.ce,north=G.cn,sig=G.sig,U=np.zeros((n0,1)))];n=len(R);b=slice(n0,None);U=D0.L[b,4:]*np.array(D0.wid[4:])
    return B+[dict(name='ground',t=D0.t[b],y=y[b],F=D0.L[b,:4],plx=D0.pf[b],east=D0.ce[b],north=D0.cn[b],sig=D0.sig[b],U=U)]
def post(y,seed,k=15,each=16):
    # the finding's class gives each block its own zero point and motion only through the common F, as here
    d=F.posterior(F.Model(blocks(y)),seed=seed,k=k,each=each);w=d['w'];return [round(v,2) for v in F.quantiles(d['m2'],w)]+[round(F.quantiles(d['P'],w)[2],1),int(1/(w@w))]
if __name__=='__main__':
    part=int(sys.argv[1]);T0=time.time();rng=np.random.default_rng(900+part)
    if part==0:print('real data',post(D0.y,3),post(D0.y,4),flush=True)
    c,P,e,tp=best_orbit(D0);_,q=lsq(D0,xorb(D0,P,e,tp));res=((D0.y-np.column_stack([D0.L,D0.pf,xorb(D0,P,e,tp)])@q)/D0.sig)[:n0];res/=res.std();f=open(f'inj_{part}.csv','w');j=0
    while time.time()-T0<float(sys.argv[2]):
        M=[1.4,3.,5.,10.,20.,40.][j%6];j+=1;P=np.exp(rng.uniform(np.log(5),np.log(50)));e=rng.uniform(.1,.85);tp=rng.uniform(2015.3,2017.2)-2017.5;x=np.array([[np.log(P),e,tp,np.log(M),rng.uniform(-1,1),rng.uniform(-np.pi,np.pi),rng.uniform(0,np.pi),np.clip(rng.normal(.52,.06),.38,.68),0]])
        n=rng.normal(size=len(D0.y));n[:n0]=rng.choice(res,n0);m=rng.random(len(n))<.05;m[:n0]=False;n[m]*=3;y=signal(x,D0)[0]+D0.sig*n+D0.L[:,4:]@(rng.normal(size=D0.L.shape[1]-4)*np.array(D0.wid[4:]))
        D=Data(D0.t,D0.ce,D0.cn,D0.pf,y,D0.sig,D0.L,D0.wid,D0.isg)
        try:p=post(y,j,k=14)
        except Exception as ex:print('fail',repr(ex)[:80],flush=True);continue
        print(M,round(P,2),round(e,2),round(tp+2017.5,2),round(x[0,4],2),round(lsq(D)[0],1),*p,sep=',',file=f,flush=True)
    print(part,j,'done')
