# each flagged star: is its orbit the best one in the position data, and what else explains them? run: scan.py
import csv,sys,json,numpy as np,orbit as O,red
from multiprocessing import Pool
N={}
for r in csv.DictReader(open('nss.csv')):
    if r['source_id'] in N and r['solution_type'] not in('Orbital','OrbitalAlternative'): continue
    N[r['source_id']]=r
S={r['source_id']:r for r in csv.DictReader(open('src.csv'))}
def lsq(M,y,w): return float(((lambda p:(y-M@p)*w)(np.linalg.lstsq(M*w[:,None],y*w,rcond=None)[0])**2).sum())
def tib(d,P,e,ph): E=O.kepler(2*np.pi*((d['t']/P-ph)%1),e); X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); s,c=np.sin(d['psi']),np.cos(d['psi']); return np.c_[s*X,s*Y,c*X,c*Y]
def one(i):
    d,nc=red.load(f'ea/{i}.csv'); n=len(d['y'])
    if n<15: return i,None
    B=O.base(d); jit=0; w=1/np.hypot(d['s'],jit)
    r=N[i]; P=float(r['period'])/365.25; e=float(r['eccentricity'] or 0); tp=float(r['t_periastron'] or 0)/365.25
    for _ in range(30): # noise so that the published orbit has chi2 = freedom
        c=lsq(np.c_[B,tib(d,P,e,(tp/P)%1)],d['y'],w)
        if c<n-12: break
        jit=np.hypot(jit,.02 if jit==0 else jit*.25); w=1/np.hypot(d['s'],jit)
    c0=lsq(B,d['y'],w); cp=lsq(np.c_[B,tib(d,P,e,(tp/P)%1)],d['y'],w)
    f=np.arange(1/3.,365.25/1.2,1/(5*np.ptp(d['t']))); Q=np.linalg.qr(B*w[:,None])[0]; y=d['y']*w; y=y-Q@(Q.T@y); s,c=np.sin(d['psi'])*w,np.cos(d['psi'])*w; chi=[]
    for k in range(0,len(f),1024):
        a=2*np.pi*f[k:k+1024,None]*d['t']; C,Z=np.cos(a),np.sin(a); M=np.stack([s*C,s*Z,c*C,c*Z],2); M=M-np.einsum('ij,kjl->kil',Q@Q.T,M); g=np.einsum('kil,i->kl',M,y); H=np.einsum('kil,kim->klm',M,M)+1e-9*np.eye(4); chi.append(y@y-np.einsum('kl,kl->k',g,np.linalg.solve(H,g[...,None])[...,0]))
    chi=np.concatenate(chi); o=np.argsort(chi); fp=1/P; at=chi[abs(f-fp)<1.5/np.ptp(d['t'])].min(); pk=[]
    for k in o:
        if all(abs(f[k]-f[j])>2/np.ptp(d['t']) for j in pk): pk.append(k)
        if len(pk)==5: break
    rank=1+sum(1 for k in o if chi[k]<at-1e-6 and True)
    p=d['psi']; h2=lsq(np.c_[B,np.sin(2*p),np.cos(2*p)],d['y'],w); h3=lsq(np.c_[B,np.sin(3*p),np.cos(3*p)],d['y'],w); h=lsq(np.c_[B,np.sin(2*p),np.cos(2*p),np.sin(3*p),np.cos(3*p),np.ones(n)],d['y'],w); acc=lsq(O.base(d,2),d['y'],w); ph=lsq(np.c_[B,np.sin(2*p),np.cos(2*p),np.sin(3*p),np.cos(3*p),np.ones(n),tib(d,P,e,(tp/P)%1)],d['y'],w)
    return i,dict(n=n,G=float(S[i]['phot_g_mean_mag']),type=r['solution_type'],P=P*365.25,e=e,sig=float(r['significance'] or 0),a0=float(r['semi_major_axis'] or 0),jit=round(jit,3),line=c0-(n-5),dorb=c0-cp,dcirc_at=c0-at,dcirc_best=c0-chi.min(),peaks=[round(365.25/f[k],2) for k in pk],acc=c0-acc,h2=c0-h2,h3=c0-h3,h=c0-h,orb_after_h=h-ph,ruwe=float(S[i]['ruwe'] or 'nan'),mp=S[i]['ipd_frac_multi_peak'],ha=float(S[i]['ipd_gof_harmonic_amplitude'] or 'nan'))
if __name__=='__main__':
    ids=open('ids.txt').read().split(); 
    with Pool(8) as p: R=p.map(one,ids,chunksize=1)
    json.dump(dict(R),open('scan.json','w'))
    for i,r in R:
        if r is None: print(i,'too few'); continue
        print(i,r['type'][:12],'G%.1f n%d P %.2f e %.2f sig %.1f a0 %.3f | jit %.3f ruwe %.2f mp %s ha %.2f | dchi2 orbit %.0f circ at P %.0f best circ %.0f %s | accel %.0f scan2 %.0f scan3 %.0f scan all %.0f orbit after scan %.0f'%tuple(r[k] for k in('G','n','P','e','sig','a0','jit','ruwe','mp','ha','dorb','dcirc_at','dcirc_best','peaks','acc','h2','h3','h','orb_after_h')))
