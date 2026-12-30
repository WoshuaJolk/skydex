# one Kepler orbit for the Gaia visits, the eclipse clock and Hipparcos
import csv,json,sys
import numpy as np
from scipy.optimize import least_squares
import orbit as O
d=O.reduce_epochs(list(csv.DictReader(open('ea.csv')))); sg=np.hypot(d['s'],.13)
S,C=np.sin(d['psi']),np.cos(d['psi']); tg=d['t']
ev=json.load(open('etv.json')); te=np.array([2010+(e['t']+2457000-2455197.5)/365.25-2017.5 for e in ev]); oc=np.array([e['oc_min'] for e in ev]); se=np.hypot([e['err'] for e in ev],.2)
cd=np.cos(np.radians(-32.142)); th=1991.25-2017.5
H=np.array([(338.52175043-338.52179104523594)*cd*3.6e6,(-32.14209695+32.14217635176142)*3.6e6,9.27,-10.77]); sH=np.array([1.,1.,.8,.7])
LM=499.005/60
def orb(t,P,e,Tp,w,W,i):
    E=O.kepler(2*np.pi*(((t-Tp)/P)%1),e); X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
    x=X*np.cos(w)-Y*np.sin(w); y=X*np.sin(w)+Y*np.cos(w)
    return np.sin(W)*x+np.cos(W)*np.cos(i)*y, np.cos(W)*x-np.sin(W)*np.cos(i)*y, np.sin(i)*y   # east, north, away
# q: lnP,e,phase,w,W,i,ln a_phot(AU), ln a_pair(AU)
def design(q,use):
    P,e=np.exp(q[0]),q[1]; Tp=q[2]*P; a,ap=np.exp(q[6]),np.exp(q[7]); g=lambda t:orb(t,P,e,Tp,*q[3:6])
    rows=[];y=[];s=[]
    # linear: ra0,dec0,pmra,pmde,plx, c0,c1 
    if 'G' in use:
        x,n,_=g(tg); rows.append(np.c_[S,C,S*tg,C*tg,d['f']+a*(S*x+C*n),0*tg,0*tg]); y.append(d['y']); s.append(sg)
    if 'E' in use:
        z=-g(te)[2]*ap*LM; o=0*te; rows.append(np.c_[o,o,o,o,o,o+1,te]); y.append(oc-z); s.append(se)
    if 'H' in use:
        x,n,_=g(np.array([th])); x2,n2,_=g(np.array([th-1.2,th+1.2])); v=np.array([(x2[1]-x2[0])/2.4,(n2[1]-n2[0])/2.4])
        rows.append(np.array([[1,0,th,0,a*x[0],0,0],[0,1,0,th,a*n[0],0,0],[0,0,1,0,a*v[0],0,0],[0,0,0,1,a*v[1],0,0]])); y.append(H); s.append(sH)
    return np.vstack(rows),np.concatenate(y),np.concatenate(s)
def solve(q,use,full=False):
    A,y,s=design(q,use); 
    A=np.vstack([A/s[:,None],1e-6*np.eye(7)]); p=np.linalg.lstsq(A,np.r_[y/s,np.zeros(7)],rcond=None)[0]; r=(A@p)[:len(y)]-y/s
    return (r,p) if full else r
def massterm(q):   # soft: B star 3.5-5 Msun; M_B/M_pair = a_pair/a_B
    a=np.exp(q[6])+np.exp(q[7]); M=a**3/np.exp(2*q[0]); return M*np.exp(q[7])/a   # M_B if photocentre = B star
def run(use,n,seed,mb=None):
    r=np.random.default_rng(seed); out=[]
    lo=np.array([np.log(4),0,-np.inf,-np.inf,-np.inf,-np.inf,np.log(.3),np.log(.3)]); hi=np.array([np.log(200),.97,np.inf,np.inf,np.inf,np.inf,np.log(60),np.log(60)])
    f=lambda q:np.r_[solve(q,use),[] if mb is None else [(np.log(massterm(q))-np.log(mb))/.15]]
    for _ in range(n):
        q=[np.log(r.uniform(7,60)),r.uniform(.05,.85),r.uniform(0,1),*r.uniform(0,2*np.pi,2),np.arccos(r.uniform(-1,1)),np.log(r.uniform(2,10)),np.log(r.uniform(2,10))]
        try: b=least_squares(f,q,bounds=(lo,hi),x_scale=[.1,.1,.05,.2,.2,.2,.2,.2],max_nfev=150)
        except Exception: continue
        out.append((2*b.cost,*b.x))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    use=sys.argv[1]; mb=float(sys.argv[2]) if len(sys.argv)>2 and float(sys.argv[2])>0 else None
    with Pool(8) as p: o=sum(p.starmap(run,[(use,int(sys.argv[3]) if len(sys.argv)>3 else 12,k,mb) for k in range(8)]),[])
    o.sort(); 
    for x in o[:8]:
        q=x[1:]; P=np.exp(q[0]); r,p=solve(q,use,True); a=np.exp(q[6]);b=np.exp(q[7]); M=(a+b)**3/P**2
        print('chi2 %.1f (%d pts) P %.1f e %.2f Tp %.2f i %.0f a_ph %.2f a_pair %.2f Mtot %.1f MB %.1f Mpair %.1f plx %.3f'%(x[0],len(r),P,q[1],2017.5+((q[2]*P+P/2)%P)-P/2,np.degrees(q[5])%360,a,b,M,M*b/(a+b),M*a/(a+b),p[4]))
