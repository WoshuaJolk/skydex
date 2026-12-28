"""Two stars that eclipse each other: joint fit of the light in g, r, i, G, W1 and W2"""
import csv,numpy as np,sys
from astropy.io import ascii
from scipy.optimize import least_squares
LD=dict(g=(.80,.03),r=(.60,.16),i=(.45,.21),G=(.58,.17),W1=(.12,.20),W2=(.08,.17))   # edge darkening of giants near 4700 K
N=80;RR=(np.arange(N)+.5)/N;MU=np.sqrt(1-RR*RR)
W={b:(lambda w:w/w.sum())((1-u*(1-MU)-v*(1-MU)**2)*RR) for b,(u,v) in LD.items()}
def cover(d,p,w):   # part of the light of a star (radius 1) covered by a disc of radius p at distance d
    d=np.maximum(d,1e-6)[:,None];c=np.clip((d*d+RR*RR-p*p)/(2*d*RR),-1,1);return (np.arccos(c)/np.pi)@w
def sky(t,P,T,es,ec,ci):   # T = time of main eclipse (star 2 in front of star 1)
    e=np.hypot(es,ec);om=np.arctan2(es,ec);f0=np.pi/2-om;q=np.sqrt((1-e)/(1+e))
    E0=2*np.arctan(q*np.tan(f0/2));M=2*np.pi*(t-T)/P+E0-e*np.sin(E0);E=M.copy()
    for _ in range(12):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sin(E/2),q*np.cos(E/2));r=1-e*np.cos(E);s=np.sin(f+om)
    return r*np.sqrt(np.maximum(0,1-s*s*(1-ci*ci))),s>0
def fade(t,b,p,J):   # p: P,T,es,ec,ci,rs,k ; J = surface brightness star 2 / star 1
    P,T,es,ec,ci,rs,k=p;r1=rs/(1+k);r2=rs-r1;d,front=sky(t,P,T,es,ec,ci);L=J*k*k;f=np.zeros(len(t));m=front&(d<rs);n=~front&(d<rs)
    f[m]=cover(d[m]/r1,k,W[b])/(1+L);f[n]=cover(d[n]/r2,1/k,W[b])*L/(1+L);return -2.5*np.log10(1-f)
P0,T0=865.43,59025.56
def load():
    D={}
    for r in csv.DictReader(open('ztf_dr24_photometry.csv')):D.setdefault(r['band'],[]).append((float(r['heliocentric_mjd']),float(r['fading_mag']),float(r['err_mag'])))
    D['G']=[(float(r['mjd']),float(r['fading_mag']),float(r['err_mag'])) for r in csv.DictReader(open('gaia_epochs.csv')) if r['band']=='G']
    a=ascii.read('irsa1.tbl',format='ipac')
    for b in'12':
        t=np.array(a['mjd'],float);m=np.ma.filled(np.ma.asarray(a[f'w{b}mpro'],float),np.nan);ok=np.isfinite(m);t,m=t[ok],m[ok];t0=np.median(m);D['W'+b]=[]
        for k in np.unique(np.round(t/8)):
            s=np.round(t/8)==k
            if s.sum()>7:D['W'+b].append((t[s].mean(),np.median(m[s])-t0,max(1.25*1.48*np.median(abs(m[s]-np.median(m[s])))/s.sum()**.5,.005)))
    out={}
    for b,x in D.items():
        x=np.array(sorted(x));f=.011 if b=='W2' else .007 if b=='W1' else {'g':.008,'r':.006,'i':.008,'G':.002}[b];x[:,2]=np.hypot(x[:,2],f)
        h=(x[:,0]-T0)/P0;near=(abs(((h+.5)%1)-.5)*P0<25)|(abs(((h-.716+.5)%1)-.5)*P0<28);out[b]=x if b[0] in'WG' else x[near]
    return out
B=['g','r','i','G','W1','W2']
def res(q,D,k=None):
    p=list(q[:6])+[q[6] if k is None else k];o=[]
    for j,b in enumerate(B):x=D[b];o.append((x[:,1]-q[13+j]-fade(x[:,0],b,p,np.exp(q[7+j])))/x[:,2])
    return np.nan_to_num(np.concatenate(o),nan=1e3)
lo=[860,59020,-.8,-.8,0,.01,.2]+[-2]*6+[-.05]*6;hi=[870,59030,.8,.8,.2,.12,5]+[2]*6+[.05]*6
XS=[.05,.05,.02,.005,.005,.002,.1]+[.05]*6+[.003]*6
def fit(D,k=None,es=(.25,),ci=(.02,.035),ks=(.7,1.4)):
    best=None
    for e in es:
        for c in ci:
            for kk in((k,) if k else ks):
                x0=[P0,T0,e,.33,c,.05,kk]+[0]*6+[0]*6
                try:q=least_squares(res,x0,bounds=(lo,hi),x_scale=XS,args=(D,k),loss='soft_l1',f_scale=2,diff_step=1e-5,max_nfev=60)
                except Exception as E:print(E);continue
                if best is None or q.cost<best.cost:best=q
    return best
def show(q,k=None,nm=''):
    x=q.x;K=k or x[6];rs=x[5];r1=rs/(1+K);e=np.hypot(x[2],x[3]);om=np.degrees(np.arctan2(x[2],x[3]))
    b1=x[4]*(1-e*e)/(1+x[2]);b2=x[4]*(1-e*e)/(1-x[2])
    print('%s cost2 %.1f k %.2f P %.3f T %.3f e %.3f w %.1f inc %.2f r1 %.4f r2 %.4f sep/rs main %.2f second %.2f J '%(nm,2*q.cost,K,x[0],x[1],e,om,90-np.degrees(np.arcsin(x[4])),r1,rs-r1,b1/rs,b2/rs)+' '.join('%s %.3f'%(b,np.exp(v)) for b,v in zip(B,x[7:13])),flush=True)
if __name__=='__main__':
    from multiprocessing import Pool
    D=load();print({b:len(x) for b,x in D.items()})
    def go(k):return k,fit(D,k)
    with Pool(8) as pool:
        R=pool.map(go,[None,.3,.4,.5,.6,.7,.8,.9,1.,1.1,1.25,1.4,1.7,2.,2.5,3.])
    for k,q in R:show(q,k)
