"""Shared code: data rows, linear algebra, and the competing models (straight path, curves, sudden change of motion, orbit)."""
import os,numpy as np,pandas as pd
from scipy.optimize import minimize
os.chdir(os.path.dirname(os.path.abspath(__file__)))                     # all tables sit next to the scripts
from orbit_model import *
import sampler as S
RA0,DE0=257.41594959,-7.25850239;ZP=-.0346
PUB=os.environ.get('PUBDIR','../../../../code/gaia-dr4-4360749599221880320-dark-companion')
def raw_gaia(f='epoch_astrometry_raw.csv',smax=3.):
    d=load(f);d['w']-=ZP*d['pf'];return d[d['s']<smax]                     # remove the parallax zero point used by the finding
def pf(t):
    """parallax factors in RA, Dec for decimal-year times"""
    n=(np.asarray(t)-2000)*365.25;L=np.radians(280.46+.9856474*n);g=np.radians(357.528+.9856003*n);lam=L+np.radians(1.915*np.sin(g)+.02*np.sin(2*g));R=1.00014-.01671*np.cos(g);ep=np.radians(23.439);x,y,q=-R*np.cos(lam),-R*np.sin(lam)*np.cos(ep),-R*np.sin(lam)*np.sin(ep);a,d=np.radians(RA0),np.radians(DE0);return x*np.sin(a)-y*np.cos(a),x*np.cos(a)*np.sin(d)+y*np.sin(a)*np.sin(d)-q*np.cos(d)
def joint(d,parts=()):
    """Gaia transits d plus ground tables; each part = (table with sv t x y ex ey, {prefix: shared offset prior in mas})"""
    G=gaia_data(d);n0=len(d);b=[(G.t,G.ce,G.cn,G.pf,G.y,G.sig,G.L)];wid=[]
    if parts:
        R=pd.concat([p[0] for p in parts],ignore_index=True);off={k:v for p in parts for k,v in p[1].items()};n=len(R);o,z=np.ones(n),np.zeros(n);pa,pd_=pf(R.t.values);t=R.t.values-2017.5;L=[np.r_[o,z],np.r_[z,o],np.r_[t,z],np.r_[z,t]]
        for k,s in off.items():
            m=R.sv.str.startswith(k).values*1.;L+=[np.r_[m,z],np.r_[z,m]];wid+=[s,s]
        b.append((np.r_[t,t],np.r_[o,z],np.r_[z,o],np.r_[pa,pd_],np.r_[R.x,R.y],np.r_[R.ex,R.ey],np.column_stack(L)))
    q=len(wid);L=np.zeros((sum(len(x[0]) for x in b),4+q));L[:n0,:4]=G.L
    if parts:L[n0:]=b[1][6]
    return Data(*[np.concatenate([x[i] for x in b]) for i in range(6)],L,[1000,1000,500,500.]+wid,np.arange(len(L))<n0)
def lsq(D,extra=None,cov=False):
    """chi-squared with every linear term (zero point, motion, shared offsets, parallax, extra columns) free"""
    X=np.column_stack([D.L,D.pf]+([] if extra is None else [extra]));H=(X/D.sig[:,None]).T@(X/D.sig[:,None])+np.diag(1/np.r_[np.array(D.wid,float),10,np.full(X.shape[1]-D.L.shape[1]-1,1e4)]**2);c=(X/D.sig[:,None]).T@(D.y/D.sig);q=np.linalg.solve(H,c);r=((D.y/D.sig)**2).sum()-c@q
    return (r,q,np.linalg.inv(H)) if cov else (r,q)
def xpoly(D,k,t=None,ce=None,cn=None):
    t,ce,cn=(D.t,D.ce,D.cn) if t is None else (t,ce,cn);return np.column_stack([v for j in range(2,k+1) for v in(ce*(t/3)**j,cn*(t/3)**j)])
def xkink(D,tk,t=None,ce=None,cn=None):
    t,ce,cn=(D.t,D.ce,D.cn) if t is None else (t,ce,cn);h=np.maximum(0,t-tk);return np.column_stack([ce*h,cn*h])
def xorb(D,P,e,tp,t=None,ce=None,cn=None):
    t,ce,cn=(D.t,D.ce,D.cn) if t is None else (t,ce,cn);E=kep(2*np.pi*(t-tp)/P,e);X=np.cos(E)-e;Y=np.sqrt(1-e*e)*np.sin(E);return np.column_stack([X*cn,X*ce,Y*cn,Y*ce])
def best_kink(D):
    g=np.arange(-2.3,2.3,.05);c=[lsq(D,xkink(D,k))[0] for k in g];k=g[np.argmin(c)];r=minimize(lambda q:lsq(D,xkink(D,q[0]))[0],[k],method='Nelder-Mead');return r.fun,r.x[0]
def best_orbit(D,full=False):
    f=lambda q:lsq(D,xorb(D,np.exp(q[0]),q[1],q[2]))[0] if 0<q[0]<np.log(500) and 0<=q[1]<.97 else 1e9
    rs=[minimize(f,[np.log(P),e,tp],method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-5,fatol=1e-4)) for P,e,tp in((6.5,.33,-1.6),(10,.5,-1.2),(14.6,.6,-1.1),(25,.75,-1.),(60,.85,-1.))];r=min(rs,key=lambda r:r.fun);return r.fun,np.exp(r.x[0]),r.x[1],r.x[2]
def table(D,lab=''):
    o=dict(data=lab,n=len(D.y),straight=lsq(D)[0]);
    for k in(2,3,4,5):o[f'poly{k}']=lsq(D,xpoly(D,k))[0]
    c,k=best_kink(D);o['sudden']=c;o['sudden_t']=k+2017.5;c,P,e,tp=best_orbit(D);o.update(orbit=c,P=P,e=e,tp=tp+2017.5);return o
def pub_ground(use=('ps1','ztf')):
    """the finding's own ground positions, averaged per survey and season with its published shared errors"""
    q=pd.read_csv(PUB+'/ground_positions.csv');q=q[q.survey.isin(use)];o=[]
    SH=dict(ps1=(2.9,2.2),ztf=(5.8,4.8))
    for (s,y),r in q.groupby(['survey','season']):
        W=1/r.sig_mas**2;v=[(r[c]*W).sum()/W.sum() for c in('t_jyear','x_mas','y_mas')];nn,nb=r.night.nunique(),r.band.nunique();e=np.sqrt(1/W.sum()+SH[s][0]**2/nn+(SH[s][1]**2/nb if s=='ps1' else SH[s][1]**2));o.append((s,*v,e,e))
    return pd.DataFrame(o,columns='sv t x y ex ey'.split()),{'ps1':2.7,'ztf':6.9}
def pub_gaia():
    d=pd.read_csv(PUB+'/gaia_transits.csv');a=np.zeros(len(d),dtype=[(k,float) for k in 't th w s pf'.split()]);a['t'],a['th'],a['w'],a['s'],a['pf']=d.t_jyear,np.radians(d.scan_angle_deg),d.w_mas,d.sig_mas,d.parallax_factor;return np.sort(a,order='t')
if __name__=='__main__':
    R=[table(joint(pub_gaia()),'their Gaia'),table(joint(pub_gaia(),[pub_ground()]),'their Gaia+PS1+ZTF seasons')]
    if os.path.exists('epoch_astrometry_raw.csv'):R=[table(joint(raw_gaia()),'my Gaia'),table(joint(raw_gaia(),[pub_ground()]),'my Gaia + their ground')]+R
    print(pd.DataFrame(R).round(2).T.to_string())
