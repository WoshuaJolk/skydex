"""Displacement of a line of KNOWN shape. The RP profile of an unresolved line is taken from the strongest emission-line stars; per visit the fit is
flux = visit gain x mean spectrum + shift + slow changes + line strength + c x (-d(profile)/du).   c / A = displacement in samples, A = line height over the local continuum (needed only for the scale, not for the significance).
lsffit.py profile            -> dl/lsf_rp.npz from stars with height > 2.5 in dl/em_*.jsonl
lsffit.py OUT.jsonl IDS.csv"""
import os,sys,json,csv,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sa2 import *
import emfit as em
BAND=os.environ.get('BAND','rp'); X0=dict(rp=15.85,bp=14.6)[BAND]; NPZ='dl/lsf_%s.npz'%BAND; SIDE=dict(rp=(3.5,5.),bp=(3.5,5.))[BAND]; LO,HI=dict(rp=(7,11),bp=(6,10))[BAND]; G=np.arange(-6,6.01,.05); LS=None
def profile():
    S=[]
    for f in glob.glob('dl/em_*.jsonl'):
        for l in open(f):
            r=json.loads(l); x=r.get(BAND,{})
            if x.get('h',0)>2.5: S.append(r['t'])
    P_=[];ids=[]
    for i in sorted(set(S)):
        d=pd.read_parquet(P+f'dl/xp/{i}.parquet',filters=[('source_id','==',int(i))]); T=load(d,int(i),BAND); sp,s,F,k=mean(T); g,C,e,rs=em.emission(sp,BAND,X0); u=np.arange(X0-3.4,X0+3.4,.05); y=sp(u)-np.interp(u,g,C); j=y.argmax(); x0=u[j]; z=sp(x0+G)-np.interp(x0+G,g,C); P_.append(z/y.max()); ids.append((i,round(float(x0),2)))
    P_=np.array(P_); m=np.median(P_,0); w=np.clip(3.6-np.abs(G),0,1); m=m*w; np.savez(NPZ,G=G,L=m,all=P_,x0=np.median([x for _,x in ids])); print(len(ids),'stars; peak place',np.median([x for _,x in ids]),'spread',np.std([x for _,x in ids])); h=G[m>.5]; print('FWHM %.2f samples, area %.2f samples; scatter of the shape at +-1, +-2: '%(h.max()-h.min(),m.sum()*.05),[round(float(np.std(P_[:,np.abs(G-q).argmin()])),3) for q in (-2,-1,1,2)]); print(ids)
def lsf():
    global LS
    if LS is None: z=np.load(P+NPZ); LS=(z['G'],z['L'],float(z['x0'])+float(os.environ.get('XOFF','0')))   # XOFF: the same fit at a false place, in samples
    g,L,x0=LS; return (lambda u:np.interp(u-x0,g,L,left=0,right=0)),x0
def coef(T,sp,s,F,keep,W=HI):
    """per visit: c (units: local continuum x sample; mas = c/A x sample size), its error"""
    L,x0=lsf(); d1=sp.derivative(); C=float(np.median(sp(np.r_[np.arange(x0+SIDE[0],x0+SIDE[1],.1)]))); o=[]
    for i,v in enumerate(T):
        if not keep[i]: continue
        x=v.u-s[i]; k=(x>x0-LO)&(x<x0+W)
        if k.sum()<12: continue
        x=x[k]; z=(x-x0)/W; w=1/v.e[k]; m=sp(x); N=np.c_[m,d1(x),z*m,z*z*m,np.ones(len(x)),L(x)]*w[:,None]; Q,_=np.linalg.qr(N/np.sqrt((N**2).sum(0)+1e-30)); y=v.f[k]*w; y=y-Q@(Q.T@y); f=-(L(x+.05)-L(x-.05))/.1*C*F[i]*w; f=f-Q@(Q.T@f); hh=f@f
        if hh<=0: continue
        pm=PIX/np.median(np.diff(v.u)); o.append((i,float(f@y/hh*pm),float(hh**-.5*pm)))
    return o,C
def one(sid,mod=None,tg=None):
    d=pd.read_parquet(P+f'dl/xp/{tg or sid}.parquet',filters=[('source_id','==',int(sid))]); T=load(d,int(sid),BAND); r=dict(t=str(sid),s=str(sid))
    if len(T)<15: r['err']='few'; return r
    sp,s,F,keep=mean(T)
    if mod: mod(T,sp,s,F); sp,s,F,keep=mean(T)
    o,C=coef(T,sp,s,F,keep); g,Cn,e,rs=em.emission(sp,BAND,lsf()[1]); L=lsf()[0](g); r.update(A=float((e*L).sum()/(L*L).sum()/C),cont=C,flux=float(np.median([v.f.sum() for v in T])),i=[a for a,_,_ in o],d=[round(b,4) for _,b,_ in o],e=[round(c,4) for _,_,c in o],meta=[[round(float(x),4) for x in (T[i].a,T[i].fov,T[i].rate,T[i].ac,T[i].t,T[i].row,T[i].gate if T[i].gate is not None else 0)] for i,_,_ in o]); return r
if __name__=='__main__':
    if sys.argv[1]=='profile': profile()
    else:
        O=sys.argv[1]; done={json.loads(l)['t'] for l in open(O)} if os.path.exists(O) else set(); J=[(r.get('star') or r['source_id'],r.get('target') or r['source_id']) for r in csv.DictReader(open(sys.argv[2]))]; J=list(dict.fromkeys(J)); ids=[j for j in J if j[0] not in done and os.path.exists(P+'dl/xp/'+j[1]+'.parquet')]; print(len(ids),flush=True)
        with open(O,'a') as f:
            for k,(i,tg) in enumerate(ids):
                try: f.write(json.dumps(one(i,tg=tg))+'\n'); f.flush()
                except Exception as e: print(i,type(e).__name__,str(e)[:80],flush=True)
                if k%50==0: print(k,flush=True)
        print('DONE',flush=True)
