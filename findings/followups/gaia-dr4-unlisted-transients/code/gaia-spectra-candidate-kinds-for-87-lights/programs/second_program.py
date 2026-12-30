"""The second program, written by another agent on nameless practice lights, without knowing the first one. second.py calls it."""
import os
H=os.path.dirname(os.path.abspath(__file__))
ROOM=H+'/room'      # room/models: the files of tmpl.py and tmpl2.py with INDEX.csv (file, type) and dust.npz (wave, A for A_V = 1)
import numpy as np,glob,time,csv
from scipy.special import logsumexp
np.set_printoptions(linewidth=230,precision=1,suppress=True)
T0=time.time()
W=np.load(H+'/matrix.npz')['W']; nW=len(W)   # only the wavelengths are taken from this file
rbf=lambda x,l:np.exp(-0.5*((x[:,None]-x[None])/l)**2)
Ksm=rbf(W,180.); Kany=Ksm+0.35**2*rbf(W,15.); Kmis=0.08**2*rbf(W,30.)+0.15**2*rbf(W,200.)
gx=[330,350,400,450,500,550,600,650,700,750,800,850,900,950,1000,1050]; gt=[0,.02,.35,.52,.60,.66,.70,.70,.69,.65,.58,.48,.37,.25,.12,.03]
gw=np.interp(W,gx,gt,0,0)*W; gw/=gw.sum(); g32=gw.astype(np.float32)
STD=dict(sc=6.,sg=2.5,cont=.12); STR=dict(sc=15.,sg=6.,cont=.3)
def base(p,y,o,fm=.03):
    j=np.arange(len(y)); yh=np.convolve(np.pad(y,2,'edge'),np.ones(5)/5,'valid'); C=np.diag(p['s']**2+(fm*yh)**2)
    for b in (0,1):
        m=(p['band']==b).astype(float); C+=np.outer(m,m)*(o['sc']**2+o['sg']**2*rbf(j,12.)+0.04**2*np.outer(yh,yh)*rbf(j,15.))
    return C
def amp(p):
    R=p['Q'].sum(1); m=R>0.3*R.max(); return max(np.median(p['y'][m]/R[m]),0.005)
def groups(P,gap=1.5):
    g=[[0]]
    for i in range(1,len(P)):
        if P[i]['day']-P[g[-1][0]]['day']<gap: g[-1].append(i)
        else: g.append([i])
    return g
def mask(p):
    ok=np.isfinite(p['y'])&(p['s']>0); a=amp(p); C=base(p,p['y'],STD)+p['Q']@(a**2*Kany)@p['Q'].T
    for it in range(12):
        ix=np.where(ok)[0]; Ci=np.linalg.inv(C[np.ix_(ix,ix)]); r=(Ci@p['y'][ix])/np.sqrt(np.diag(Ci)); j=np.argmax(abs(r))
        if abs(r[j])<5.5: break
        for q in (ix[j]-1,ix[j],ix[j]+1):
            if 0<=q<len(ok) and p['band'][q]==p['band'][ix[j]]: ok[q]=False
    return ok
def gain(v,M,S):
    A=np.eye(nW)+S@M; return 0.5*v@np.linalg.solve(A,S@v)-0.5*np.linalg.slogdet(A)[1]
TT=[]
for r in csv.DictReader(open(ROOM+'/models/INDEX.csv')):
    d=np.load(ROOM+'/models/'+r['file'],allow_pickle=False); f=d['flux'].astype(np.float32); ph=d['phase']; w=d['wave']; ty=r['type']
    lc=f@np.interp(w,gx,gt,0,0); f=np.nan_to_num(f/np.nanmax(lc)); lc=f@np.interp(w,gx,gt,0,0); good=lc>0.002
    TT.append(dict(name=r['file'][:-4],type=ty,ph=ph[good],f=f[good],w=w,cls='Ia' if ty=='SN Ia' else 'other'))
nT=len(TT); off=np.cumsum([0]+[len(t['ph']) for t in TT])
d=np.load(ROOM+'/models/dust.npz'); dustW=np.interp(W,d['wave'],d['A'])
AVs=[0,.6,1.5]; lpA=np.array([-a/0.6 for a in AVs]); lpA-=logsumexp(lpA)
def shift(t,z,sel=slice(None)):
    x=W/(1+z); j=np.clip(np.searchsorted(t['w'],x)-1,0,len(t['w'])-2); u=np.clip((x-t['w'][j])/(t['w'][j+1]-t['w'][j]),0,1).astype(np.float32)
    f=t['f'][sel]; return f[...,j]*(1-u)+f[...,j+1]*u
def zset(Zs):
    SP=[np.vstack([shift(t,z) for t in TT]).astype(np.float32) for z in Zs]
    return Zs,SP,[np.array([(S[a:b]@g32).max() for a,b in zip(off[:-1],off[1:])]) for S in SP]
CO=zset(np.arange(0,0.1551,0.01)); FI=zset(np.arange(0,0.0801,0.0025))
def prep(P,ms,o):
    V=[]
    for g in groups(P):
        v=np.zeros(nW);M=np.zeros((nW,nW)); a=np.median([amp(P[i]) for i in g]); B={i:base(P[i],P[i]['y'],o) for i in g}
        for i in g:
            ok=ms[i]; Ci=np.linalg.inv(B[i][np.ix_(ok,ok)]); Q=P[i]['Q'][ok]; v+=Q.T@Ci@P[i]['y'][ok]; M+=Q.T@Ci@Q
        L=np.clip(np.linalg.solve(np.eye(nW)+a**2*Kany@M,a**2*Kany@v),0.1*a,None)
        V.append(dict(day=np.mean([P[i]['day'] for i in g]),g=g,L=L,G=np.mean([P[i]['G'] for i in g]),a=a,B=B))
    Am=np.median([x['a'] for x in V])
    for x in V:
        v=np.zeros(nW);M=np.zeros((nW,nW)); n=len(x['g'])
        for i in x['g']:
            ok=ms[i]; Q=P[i]['Q'][ok]; C=x['B'][i][np.ix_(ok,ok)]+Q@(np.outer(x['L'],x['L'])*Kmis*n+(o['cont']*Am)**2*Ksm)@Q.T
            Ci=np.linalg.inv(C); v+=Q.T@Ci@P[i]['y'][ok]; M+=Q.T@Ci@Q
        x['v']=v.astype(np.float32); e,U=np.linalg.eigh((M+M.T)/2); keep=e>1e-6*e.max(); x['U']=(U[:,keep]*np.sqrt(e[keep])).astype(np.float32)
        x['a0']=max(x['G'] if np.isfinite(x['G']) else gw@x['L'],0.003); x['sa']=.12 if np.isfinite(x['G']) else .45; x['any']=gain(v,M,max(x['a0'],.01)**2*Kany)
    return V
def vis(x,S,syn):
    p=S@x['v']; Y=S@x['U']; q=np.einsum('ij,ij->i',Y,Y); m=x['a0']/syn; t2=(x['sa']*m)**2
    return (m*p-.5*m*m*q)+.5*t2*(p-m*q)**2/(1+t2*q)-.5*np.log1p(t2*q)
def lines(cs,fw,am): return sum([np.exp(-0.5*((W-c)/np.hypot(fw,2.5)*2.355)**2)*a for c,a in zip(cs,am) if 330<c<1050],np.zeros(nW))
QL=(121.6,154.9,190.9,279.8,486.1,500.7,656.3); QA=np.array([3,1.2,.5,.5,.5,.3,1.8])
ALF=np.arange(-4,1.6,.5); PL=np.array([(W/600.)**a for a in ALF])
NF=[np.zeros((1,nW)),np.array([lines([656.3,486.1,434,410.2,587.6,854,866],3.,np.array([2,1,.7,.5,.3,.3,.3])*k) for k in (-.15,.15,.4,1.,2.)]),
 np.array([lines([(1+z)*l for l in QL],fw,QA*k) for z in np.arange(0,.2,.01) for fw in (5.,13.) for k in (.2,.6)]),
 np.array([lines([(1+z)*l for l in QL],8*(1+z)**.5,QA*k*(1+z)**.3) for z in np.arange(.2,3.5,.03) for k in (.15,.45)])]
def none(V):
    o=[]
    for Ls in NF:
        S=(PL[None]+Ls[:,None]).reshape(-1,nW).astype(np.float32); syn=S@g32; tot=0
        for x in V: tot=tot+logsumexp(np.logaddexp(vis(x,S,syn)+np.log(.996),x['any']+np.log(.004)).reshape(len(Ls),len(ALF)),axis=1)-np.log(len(ALF))
        o.append(logsumexp(tot)-np.log(len(Ls)))
    return logsumexp(o)-np.log(len(o))
DM=lambda z:5*np.log10(max(z,0.002)*2.998e5/70*(1+0.75*z)*1e5)
def M0(t):
    n=t['name']
    if '91bg' in n: return -17.8,.6
    if '91t' in n: return -19.4,.5
    if t['cls']=='Ia': return -19.1,.45
    return {'SN IIn':(-18.6,1.3),'SN II':(-16.9,1.2),'SN IIP':(-16.9,1.2),'SN IIL':(-17.8,1.),'SN Ic-BL':(-18.6,.9)}.get(t['type'],(-17.4,1.))
MM=[M0(t) for t in TT]; clsI=np.array([t['cls']=='Ia' for t in TT])
def fit(V,ZZ):
    Zs,SP,synpk=ZZ
    days=np.array([x['day'] for x in V]); nv=len(V); a0=np.array([x['a0'] for x in V]); sa=np.array([x['sa'] for x in V]); anyg=np.array([x['any'] for x in V]); fmin=a0.min(); res=[]
    for iz,z in enumerate(Zs):
        t0s=np.arange(-170,days[-1]+16,3.*(1+z))
        for ia,av in enumerate(AVs):
            S=SP[iz]*(10**(-0.4*av*dustW)).astype(np.float32); syn=np.maximum(S@g32,1e-6); GA=np.logaddexp(np.array([vis(x,S,syn) for x in V])+np.log(.996),anyg[:,None]+np.log(.004))
            for it,t in enumerate(TT):
                ph=(days[None]-t0s[:,None])/(1+z); pp=t['ph']; a=off[it]
                k=np.clip(np.searchsorted(pp,ph-(pp[1]-pp[0])/2),0,len(pp)-1); late=ph>pp[-1]+3; early=ph<pp[0]-3
                gg=np.where(ph>pp[-1]+15,anyg[None]-1,GA[np.arange(nv)[None],a+k]); gg=np.where(early,-2.,gg)
                ls=np.log(syn[a+k]); ls=np.where(late,ls-.012*(ph-pp[-1]),ls); sl=np.sqrt(np.where(late,.7,.3 if t['cls']=='Ia' else .4)**2+sa**2+(.3*fmin/a0)**2)
                w=np.where(early,0,1/sl**2); mu=(w*(np.log(a0)-ls)).sum(1)/np.maximum(w.sum(1),1e-9)
                lcp=-.5*np.minimum(w*(np.log(a0)-ls-mu[:,None])**2,12).sum(1)-np.where(early,np.minimum(6,18*a0/a0.max()),0).sum(1)
                lcp=np.where((~early&~late).sum(1)==0,-1e4,lcp); tot=gg.sum(1)
                Mp=16.-2.5*np.log10(np.maximum(np.exp(mu)*synpk[iz][it],1e-9))-DM(z); m0,sm=MM[it]; sm=np.hypot(sm,2.17*.002/max(z,.002)); lum=-.5*np.minimum(((Mp-m0)/sm)**2,16)
                e=tot+lcp+lum; j=e.argmax(); res.append((it,z,logsumexp(e)-np.log(len(t0s))+lpA[ia],t0s[j],gg[j].sum()))
    return np.array(res)
def abc(V):
    R=fit(V,CO); s=[]
    for sel in (clsI,~clsI): r=R[sel[R[:,0].astype(int)]]; s.append(logsumexp(r[:,2])-np.log(sel.sum()*len(CO[0])))
    return np.array(s+[none(V)])
m=lambda s:np.array([s[0]-max(s[1],s[2]),s[1]-max(s[0],s[2]),s[2]-max(s[0],s[1])])
