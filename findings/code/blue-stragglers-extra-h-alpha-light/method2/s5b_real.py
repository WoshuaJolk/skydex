import sys; sys.path.insert(0,'.')
from model import *
import pickle
q=pickle.load(open('data/m3.pkl','rb')); M,fold,grp,S,P=q['M'],q['fold'],q['grp'],q['S'],q['P']; df,d=load('sample'); n=len(df); assert (df.TARGETID.values==q['df'].TARGETID.values).all(); Y,YV=d['Ha'],d['Ha_v']; star=grp!='WD'
cs,cd=load('cool'); WID=(1.5,3.); loc={}
for w in WID:
    b,e,_=core(Y,YV,P,dil=False,sig=w); m,s=local_sigma(df,b[:,-1],star); loc[w]=(m,np.maximum(s,e[:,-1]))
rough=np.abs(np.diff(P,2,axis=1))[:,abs(oa[1:-1])>5].mean(1); far=(np.abs(M.Z/M.sc)>5).sum(1); qual=(rough<.010)&(np.abs(M.Z/M.sc).max(1)<4); print('quality cut keeps',{g:(int((qual&(grp==g)).sum()),int((grp==g).sum())) for g in ('BS','HB')})
def stage1(ix,dd,scale=1.):
    X,V=cat(dd); PP=M.pred(M.lat(X,V),fold[ix]); s=[];E=[]
    for w in WID: b,e,_=core(dd['Ha'],dd['Ha_v'],PP,dil=False,sig=w); m,sg=loc[w][0][ix],loc[w][1][ix]; s.append((b[:,-1]-m)*scale/sg); E.append((b[:,-1]-m)*w*2.5066)
    s,E=np.array(s),np.array(E); k=s.argmax(0); a=np.arange(len(ix)); return s[k,a],E[k,a],s.min(0),PP
JJ=[]
for lo in range(3600,6200,400):
    for gr in (0,1): J=np.where((cs.TEFF>=lo)&(cs.TEFF<lo+400)&((cs.LOGG>3.75)==bool(gr)))[0]; JJ+=list(J[np.argsort(-cs.SN_R.values[J])[:2]])
hs0=star&(df.SN_R>60).values&(abs(df.LOGG)<5.25).values&qual; R0=Y-P; IV=np.maximum((1.4826*np.median(abs(R0[hs0]-np.median(R0[hs0],0)),0))**2-np.median(YV[hs0],0),0.004**2)
X0,V0=cat(d); B0=X0-M.mu-M.Z@M.W.T; IB=np.maximum((1.4826*np.median(abs(B0[hs0]),0))**2-np.median(V0[hs0]-FLOOR**2,0),0.003**2); print('intrinsic Ha rms: core %.4f wing %.4f; blue %.4f'%(np.sqrt(IV[40]),np.sqrt(IV[10]),np.sqrt(np.median(IB))))
def chi_all(ix,u,scale,em=False):
    X,V=cat(u); Z=M.lat(X,V); PP=M.pred(Z,fold[ix]); cb=((X-M.mu-Z@M.W.T)**2/(V-FLOOR**2+IB/scale**2)).sum(1)
    v=u['Ha_v']+IV/scale**2; R=u['Ha']-PP; T=[np.ones_like(PP),np.broadcast_to(oa/32,PP.shape),np.gradient(PP,STEP,axis=1)]; best=np.full(len(ix),np.inf)
    for w in ((None,) if not em else (1.,1.5,2.,3.,4.)):
        for c0 in ((0,) if not em else (-1.6,-.8,0,.8,1.6)):
            t=np.stack(T+([] if w is None else [np.broadcast_to(np.exp(-.5*((oa-c0)/w)**2),PP.shape)]),2); G=np.einsum('npi,np,npj->nij',t,1/v,t,optimize=True)+1e-9*np.eye(t.shape[2]); h=np.einsum('npi,np->ni',t,R/v); bb=np.linalg.solve(G,h[...,None])[...,0]
            c=((R-np.einsum('npi,ni->np',t,bb))**2/v).sum(1); 
            if em: c=np.where(bb[:,-1]>0,c,np.inf)
            best=np.minimum(best,c)
    return cb+best
def stage2(ix,dd):
    """chi-square of the best companion-only explanation minus chi-square of the best core-emission explanation, over all lines"""
    ce=chi_all(ix,dd,1.,True); chi=chi_all(ix,dd,1.); fb=np.zeros(len(ix)); tb=np.zeros(len(ix)); sb=np.full(len(ix),np.nan)
    for j in JJ:
        for fa in (.05,.1,.15,.2,.3,.4,.5,.6):
            u={}
            for l in LINES:
                f=np.minimum(fa*(cd[l+'_c'][j]/cd['Ha_c'][j])/(dd[l+'_c']/dd['Ha_c']),.9)[:,None]; u[l]=(dd[l]-f*cd[l][j])/(1-f); u[l+'_v']=dd[l+'_v']/(1-f)**2
            c2=chi_all(ix,u,1-fa); k=c2<chi; chi[k]=c2[k]; fb[k]=fa; tb[k]=cs.TEFF.values[j]
    return chi-ce,sb,fb,tb,chi
CUT=float(sys.argv[1])
rng=np.random.default_rng(3); sub=lambda ix:{k:v[ix].copy() for k,v in d.items()}
al=np.arange(n); s1,E1,smn,_=stage1(al,d); neg=np.zeros(n)
s_n=np.array([(b-loc[w][0])/loc[w][1] for w in WID for b in [core(Y,YV,P,dil=False,sig=w)[0][:,-1]]]); En=np.array([(b-loc[w][0])*w*2.5066 for w in WID for b in [core(Y,YV,P,dil=False,sig=w)[0][:,-1]]]); k=s_n.argmin(0); neg=s_n[k,al]; En=En[k,al]
df['group']=grp; df['s1']=s1; df['EW']=E1; df['neg']=neg; df['qual']=qual; p1=(s1>5)&(E1>.1)&qual; ng=(neg<-5)&(En<-.1)&qual
fl=np.where(p1&np.isin(grp,['BS','HB']))[0]; r=stage2(fl,sub(fl)); 
for c,v in zip(('dchi','sbest','fbest','Tbest','chib'),r): df[c]=np.nan; df.loc[fl,c]=v
# free centre and width of the extra light
cen=np.arange(-6,6.01,.4); bb=np.full(len(fl),np.inf); bc=np.zeros(len(fl)); bw=np.zeros(len(fl))
for w in (.7,1.,1.5,2.,3.,4.,5.):
    for c0 in cen: _,_,ch=core(Y[fl],YV[fl],P[fl],dil=False,sig=w,cen=np.full(len(fl),c0)); u=ch<bb; bb[u]=ch[u]; bc[u]=c0; bw[u]=w
df['cen']=np.nan; df['wid']=np.nan; df.loc[fl,'cen']=bc; df.loc[fl,'wid']=bw; v0=-df.VRAD/C*LINES['Ha'][0]; df['off_v0']=df.cen-v0
df['neb']=(df.wid<=1.)&(df.off_v0.abs()<=.8); br,er,_=core(Y,YV,P,rot=True,dil=False,sig=1.5); mr,sr=local_sigma(df,br[:,-1],star); df['s_rot']=(br[:,-1]-mr)/np.maximum(sr,er[:,-1])
df['final']=p1&(df.dchi>CUT)&~df.neb; df.to_parquet('data/final.parquet')
for g in ('BS','HB'):
    m=grp==g; N=m.sum(); mq=(m&qual).sum(); f=(m&df.final).sum(); print(g,'N',N,'stage 1:',(m&p1).sum(),'negative side:',(m&ng).sum(),'| dchi>0,4,9,16,25,50:',[(int((m&p1&(df.dchi>c)).sum())) for c in (0,4,9,16,25,50)],'| nebula-like',(m&p1&df.neb).sum(),'| FINAL %d = %.2f%%'%(f,100*f/mq),'| rotation term free >5',(m&df.final&(df.s_rot>5)).sum(),'>3',(m&df.final&(df.s_rot>3)).sum())
    for a,b in ((10,20),(20,40),(40,80),(80,999)): x=m&qual&(df.SN_R>a)&(df.SN_R<=b); print('   S/N',a,b,x.sum(),'final',(x&df.final).sum(),'%.2f%%'%(100*(x&df.final).sum()/x.sum()),'neg',(x&ng).sum())
    for a,b in ((6800,7200),(7200,7600),(7600,8000),(8000,8500),(8500,9500)): x=m&qual&(df.TEFF>=a)&(df.TEFF<b); print('   Teff',a,b,x.sum(),'final',(x&df.final).sum(),'%.2f%%'%(100*(x&df.final).sum()/x.sum()))
hv=df.final&(df.VRAD.abs()>100); print('stars with |v|>100 km/s: centre of the extra light relative to the star: median %.2f A, |off|<2: %d of %d; relative to v=0 |off|<2: %d'%(df.cen[hv].median(),(df.cen[hv].abs()<2).sum(),hv.sum(),(df.off_v0[hv].abs()<2).sum()))
print('ultra-short check: neb-like by group',df[df.neb&p1].groupby('group').size().to_dict()); sys.stdout.flush()
