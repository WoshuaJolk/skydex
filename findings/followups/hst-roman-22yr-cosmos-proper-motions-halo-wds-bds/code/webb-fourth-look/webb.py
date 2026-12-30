"""Position and color of the page's moving stars in Webb's own source lists.
webb.py practice | exam | known | open   (open = the 76 stars and every star of the page's classes WD, FAST, UCD)
Frame: compact galaxies of Hubble's list within 90 arcsec (at least 15), 3-sigma-clipped mean of Webb minus Hubble. Hubble's own star position cancels in the motion Webb -> Roman."""
import csv,json,gzip,glob,os,sys,zlib
import numpy as np
W=os.path.join(os.environ.get('WORK','.'),'skydex/findings/code/roman-hst-cosmos-faint-proper-motion-candidates/')
R=np.pi/180; KNOWN=('J095941.57+020659.9','J100049.61+022217.0'); SW=['f150w','f115w','f277w','f444w']; TIE=float(os.environ.get('TIE','60')); NMIN=15; NMAX=int(os.environ.get('NMAX','60'))
fl=lambda x: float(x) if x not in('','nan','None') else np.nan
def stars(mode):
    P=list(csv.DictReader(open(W+'cosmos_pm_catalog.csv'))); C=list(csv.DictReader(open(W+'cosmos_candidates.csv'))); cn={c['name'] for c in C}; cp=np.array([(fl(c['ra_roman']),fl(c['dec_roman'])) for c in C]); out=[]
    for p in P:
        ra,de=fl(p['ra_roman']),fl(p['dec_roman']); near=np.min(np.hypot((cp[:,0]-ra)*np.cos(de*R),cp[:,1]-de))*3600<1.5; closed=near or p['name'] in cn or any(p[k] in('1','True') for k in('cls_WD','cls_FAST','cls_UCD'))
        half=zlib.crc32(p['name'].encode())%2
        if mode=='open' and closed or mode=='practice' and not closed and half==0 or mode=='exam' and not closed and half==1 or mode=='known' and p['name'] in KNOWN: out.append(dict(name=p['name'],ra=ra,de=de,tR=fl(p['t_roman']),tA=fl(p['t_acs']),pmra=fl(p['pmra_cosdec']),pmde=fl(p['pmdec']),epm=fl(p['pm_err']),i=fl(p['F814W']),f062=fl(p['F062']),f158=fl(p['F158']),gaia=p['gaia_dr3'],gpm=(fl(p['gaia_pmra']),fl(p['gaia_pmdec'])),src='catalog'))
    if mode=='open':
        have={o['name'] for o in out}
        for c in C:
            if c['name'] in have: continue
            out.append(dict(name=c['name'],ra=fl(c['ra_roman']),de=fl(c['dec_roman']),tR=fl(c['t_roman']),tA=fl(c['t_acs']),pmra=fl(c['pmra_cosdec']),pmde=fl(c['pmdec']),epm=fl(c.get('pm_err','nan') or 'nan'),i=fl(c.get('F814W','nan') or 'nan'),f062=fl(c.get('F062','nan') or 'nan'),f158=fl(c.get('F158','nan') or 'nan'),gaia='',gpm=(np.nan,np.nan),src='wide'))
    return out
def acs():
    a=np.load('data/acs.npz'); return a['gal'],a['star']
def tiles():
    T={}
    for p in('1727','1837'):
        for x in json.load(open(f'data/mast-{p}.json'))['data']:
            f=f"data/cat/{x['obs_id']}.csv.gz"
            if os.path.exists(f): T.setdefault(x['filters'].lower(),[]).append((f,2000+((x['t_min']+x['t_max'])/2-51544.5)/365.25,x['t_max']-x['t_min'],p))
    return T
def read(f): return np.array([[fl(v) if v not in('True','False') else float(v=='True') for v in l.rstrip('\n').split(',')] for l in list(gzip.open(f,'rt'))[1:]])
def grid(P,c=2/3600.):
    G={}
    for k,(a,d) in enumerate(P): G.setdefault((int(a/c),int(d/c)),[]).append(k)
    return G
def near(P,G,a,d,r,c=2/3600.):
    i,j=int(a/c),int(d/c); L=[k for x in(-1,0,1) for y in(-1,0,1) for k in G.get((i+x,j+y),())]
    if not L: return []
    L=np.array(L); s=np.hypot((P[L,0]-a)*np.cos(d*R),P[L,1]-d)*3600; o=np.argsort(s); return [(int(L[q]),float(s[q])) for q in o if s[q]<=r]
def clip(D,n=3.):
    k=np.ones(len(D),bool)
    for _ in range(10):
        m=np.median(D[k],0); s=np.maximum(1.4826*np.median(abs(D[k]-m),0),1.); q=(abs(D-m)<n*s).all(1)
        if (q==k).all(): break
        k=q
    return D[k].mean(0),D[k].std(0,ddof=1),int(k.sum())
def run(mode):
    S=stars(mode); gal,ast=acs(); AG=grid(ast[:,:2]); T=tiles(); print(mode,len(S),'stars',{k:len(v) for k,v in T.items()},flush=True); sp=np.array([(s['ra'],s['de']) for s in S])
    for s in S: s['w']=[]
    for f in SW:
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
                s=S[j]; dt=t-s['tR']; pa,pd=s['ra']+s['pmra']*dt/3.6e6/np.cos(s['de']*R),s['de']+s['pmde']*dt/3.6e6
                r=np.hypot((M[:,0]-pa)*np.cos(pd*R),M[:,1]-pd)*3600; k=np.where((r<TIE)&(r>.5))[0]; k=k[np.argsort(r[k])[:NMAX]]
                if len(k)<NMIN: continue
                m,sd,n=clip(M[k][:,2:]); D=s['tR']-s['tA']; aa,ad=s['ra']-s['pmra']*D/3.6e6/np.cos(s['de']*R),s['de']-s['pmde']*D/3.6e6
                A=near(ast[:,:2],AG,aa,ad,.35); q=near(Q[:,:2],QG,pa,pd,.35)
                if not A or not q: s['w'].append(dict(f=f,t=t,miss=('hubble' if not A else 'webb'))); continue
                A=ast[A[0][0]]; q=Q[q[0][0]]; d=np.array([(q[0]-A[0])*np.cos(A[1]*R),q[1]-A[1]])*3.6e6-m
                s['w'].append(dict(f=f,t=round(t,4),span=round(span,2),prog=prog,n=n,tie=(sd/np.sqrt(n)).round(2).tolist(),d=d.round(2).tolist(),mag=float(q[2]),emag=float(q[3]),m50=float(q[4]),e50=float(q[5]),ci=float(q[6]),ci2=float(q[7]),ext=float(q[8]),sharp=float(q[9]),nn=float(q[10])))
        print(f,sum(1 for s in S for w in s['w'] if w['f']==f and 'd' in w),flush=True)
    json.dump(S,open(f'out/{mode}'+os.environ.get('TAG','')+'.json','w'))
if __name__=='__main__': os.makedirs('out',exist_ok=True); run(sys.argv[1])
