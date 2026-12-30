"""place.py: is the old place empty? For a star listed at Hubble's place A (2004) with a motion L, Webb (2023/24) must show a source on the way and none at A.
place.py rough / rough2 (practice / exam stars with the table's own error of motion) | empty / empty2 (standing stars with an invented empty old place) | twin / twin2 (close standing pairs known from program 1837, tested in 1727) | exam | still2 (the same with other lots) | close / close2 (all pairs 0.25 to 0.65 arcsec apart, halved by number) | practice (stars of the first page listed with a jump of 0.25 arcsec or more, all outside its classes) | still (made-up wrong pairs: Hubble's own star-like and compact sources with a second one 0.25 to 2.5 arcsec away, as if the first had become the second) | jordan (the list of 658)
Per Webb picture: frame as in webb.py. new = nearest Webb source to the expected place, old = nearest Webb source to A; both in arcsec."""
import csv,json,os,sys,zlib
import numpy as np
from webb import R,W,fl,acs,tiles,read,grid,near,clip,stars,NMIN,NMAX,TIE
J=os.path.join(W,'../hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cosmos_3epoch_confirmed_movers.csv'); FILT=('f115w','f150w','f277w')
NOISE=(.9,.5); SHIFT=(-.5,-.13)   # how far the table's motions differ from the first page's for 325 stars in both (cmp_tables.py, no Webb data)
def rough(S,seed):
    rng=np.random.default_rng(seed)
    for s in S: s['pmra']+=SHIFT[0]+rng.normal()*NOISE[0]; s['pmde']+=SHIFT[1]+rng.normal()*NOISE[1]
    return S
def items(mode):
    if mode in('rough','rough2'): return rough(items('practice' if mode=='rough' else 'exam'),31 if mode=='rough' else 32)
    if mode=='practice':
        S=stars('practice')+stars('exam'); return [dict(name=s['name'],ra=s['ra']-s['pmra']*(s['tR']-s['tA'])/3.6e6/np.cos(s['de']*R),de=s['de']-s['pmde']*(s['tR']-s['tA'])/3.6e6,tA=s['tA'],tR=s['tR'],pmra=s['pmra'],pmde=s['pmde'],i=s['i']) for s in S if np.hypot(s['pmra'],s['pmde'])*(s['tR']-s['tA'])>=250 and s['i']>=17.5]
    if mode=='exam':   # the first page's own candidates and classes: opened for their motion, never for this test
        S=stars('open'); return [dict(name=s['name'],ra=s['ra']-s['pmra']*(s['tR']-s['tA'])/3.6e6/np.cos(s['de']*R),de=s['de']-s['pmde']*(s['tR']-s['tA'])/3.6e6,tA=s['tA'],tR=s['tR'],pmra=s['pmra'],pmde=s['pmde'],i=s['i']) for s in S if np.hypot(s['pmra'],s['pmde'])*(s['tR']-s['tA'])>=250 and s['i']>=17.5]
    if mode=='jordan':
        return [dict(name=f"{r['hst_number']}_{r['rom_id']}",ra=fl(r['ra_hst_raw']),de=fl(r['dec_hst_raw']),tA=2004.35,tR=2026.84,pmra=fl(r['pmra']),pmde=fl(r['pmdec']),i=fl(r['i814']),gaia=r['in_gaia'],cls=r['final_class'],prov=r['skydex_provenance'],f062=fl(r['mag_f062']),f158=fl(r['mag_f158'])) for r in csv.DictReader(open(J))]
    if mode in('twin','twin2'):   # close standing pairs from the lists of Webb program 1837, tested only in the pictures of program 1727
        gal,ast=acs(); rng=np.random.default_rng(41 if mode=='twin' else 42); out=[]
        for fn,t,span,prog in tiles()['f150w']:
            if prog!='1837': continue
            Q=read(fn); Q=Q[(Q[:,2]>19)&(Q[:,2]<25)]; G=grid(Q[:,:2]); lo,hi=Q[:,:2].min(0),Q[:,:2].max(0); g=gal[(gal[:,0]>lo[0])&(gal[:,0]<hi[0])&(gal[:,1]>lo[1])&(gal[:,1]<hi[1])]; M=[]
            for a,d in g[:,:2]:
                n=near(Q[:,:2],G,a,d,.4)
                if len(n)==1: q=Q[n[0][0]]; M.append((q[0]-a,q[1]-d))
            if len(M)<30: continue
            m=np.median(M,0)
            for j,q in enumerate(Q):
                if zlib.crc32(f'{q[0]:.5f}{q[1]:.5f}'.encode())%2!=(mode=='twin2'): continue
                n=[k for k,s in near(Q[:,:2],G,q[0],q[1],.65) if s>=.25]
                if n and not any(abs(q[0]-m[0]-o['ra'])<1e-4 and abs(q[1]-m[1]-o['de'])<1e-4 for o in out[-4000:]):
                    b=Q[n[0]]; out.append(dict(name=f'{mode}{len(out)}',ra=q[0]-m[0],de=q[1]-m[1],tA=2004.35,tR=2026.84,pmra=(b[0]-q[0])*np.cos(q[1]*R)*3.6e6/22.49+rng.normal()*NOISE[0],pmde=(b[1]-q[1])*3.6e6/22.49+rng.normal()*NOISE[1],i=float(q[2]),made=1,only='1727'))
        return out
    if mode in('empty','empty2'):   # a star that stands at Roman's place, with an invented old place where nothing is: jumps drawn from the table itself
        gal,ast=acs(); rng=np.random.default_rng(21 if mode=='empty' else 22); A=ast[(ast[:,2]>19)&(ast[:,2]<25.5)]; D=np.array([fl(r['dtheta_arcsec']) for r in csv.DictReader(open(J))]); D=D[D>=.25]; out=[]
        for j in rng.permutation(len(A))[:2500]:
            a=A[j]; d=D[rng.integers(len(D))]; w=rng.uniform(0,2*np.pi); x,y=d*np.cos(w),d*np.sin(w); out.append(dict(name=f'{mode}{j}',ra=a[0]-x/3600/np.cos(a[1]*R),de=a[1]-y/3600,tA=2004.35,tR=2026.84,pmra=x*1000/22.49+rng.normal()*NOISE[0],pmde=y*1000/22.49+rng.normal()*NOISE[1],i=float(a[2]),made=1))
        return out
    gal,ast=acs(); A=np.vstack([gal,ast]); A=A[(A[:,2]>19)&(A[:,2]<25.5)]; G=grid(A[:,:2]); rng=np.random.default_rng(6 if mode=='still' else 77); out=[]
    for j in rng.permutation(len(A))[:60000 if mode[:5]!='close' else None]:
        if mode[:5]=='close' and j%2!=(mode=='close2'): continue
        a=A[j]; n=[k for k,s in near(A[:,:2],G,a[0],a[1],2.) if (.25<=s if mode[:5]!='close' else .25<=s<.65) and k!=j]
        if n: b=A[n[0]]; out.append(dict(name=f'still{j}',ra=a[0],de=a[1],tA=2004.35,tR=2026.84,pmra=(b[0]-a[0])*np.cos(a[1]*R)*3.6e6/22.49,pmde=(b[1]-a[1])*3.6e6/22.49,i=float(a[2]),star=int(a[4]==2)))
        if len(out)>=1500: break
    return out
def run(mode):
    S=items(mode); gal,ast=acs(); al=np.vstack([gal,ast]); AG=grid(al[:,:2]); T=tiles(); sp=np.array([(s['ra'],s['de']) for s in S]); print(mode,len(S),flush=True)
    for s in S:
        s['w']=[]
        if s.get('made'): s['hub']=0.; continue
        n=near(al[:,:2],AG,s['ra'],s['de'],.35)
        if n: s['ra'],s['de']=float(al[n[0][0],0]),float(al[n[0][0],1]); s['hub']=round(n[0][1],3)
        else: s['hub']=None
    for f in FILT:
        for fn,t,span,prog in T.get(f,[]):
            Q=read(fn); lo,hi=Q[:,:2].min(0),Q[:,:2].max(0); idx=np.where((sp>lo).all(1)&(sp<hi).all(1))[0]
            if not len(idx): continue
            QG=grid(Q[:,:2]); g=gal[(gal[:,0]>lo[0]-.001)&(gal[:,0]<hi[0]+.001)&(gal[:,1]>lo[1]-.001)&(gal[:,1]<hi[1]+.001)]; M=[]
            for a,d in g[:,:2]:
                n=near(Q[:,:2],QG,a,d,.4)
                if len(n)==1: q=Q[n[0][0]]; M.append((a,d,(q[0]-a)*np.cos(d*R)*3.6e6,(q[1]-d)*3.6e6))
            if len(M)<NMIN: continue
            M=np.array(M)
            for j in idx:
                s=S[j]
                if s.get('only',prog)!=prog: continue
                r=np.hypot((M[:,0]-s['ra'])*np.cos(s['de']*R),M[:,1]-s['de'])*3600; k=np.where((r<TIE)&(r>.5))[0]; k=k[np.argsort(r[k])[:NMAX]]
                if len(k)<NMIN: continue
                m,sd,n=clip(M[k][:,2:]); c=np.cos(s['de']*R); a0,d0=s['ra']+m[0]/3.6e6/c,s['de']+m[1]/3.6e6; dt=t-s['tA']; a1,d1=a0+s['pmra']*dt/3.6e6/c,d0+s['pmde']*dt/3.6e6
                N=near(Q[:,:2],QG,a1,d1,1.); O=near(Q[:,:2],QG,a0,d0,1.); rel=lambda q:[round(float(x),1) for x in((Q[q,0]-a0)*c*3.6e6,(Q[q,1]-d0)*3.6e6)]
                s['w'].append(dict(f=f,t=round(t,3),prog=prog,n=n,jump=round(float(np.hypot(s['pmra'],s['pmde'])*dt/1000),3),new=round(N[0][1],3) if N else None,at=rel(N[0][0]) if N else None,mag=float(Q[N[0][0],2]) if N else None,old=round(O[0][1],3) if O else None,oldmag=float(Q[O[0][0],2]) if O else None,same=bool(N and O and N[0][0]==O[0][0])))
        print(f,sum(1 for s in S for w in s['w'] if w['f']==f),flush=True)
    json.dump(S,open(f'out/place-{mode}.json','w'))
if __name__=='__main__': run(sys.argv[1])
