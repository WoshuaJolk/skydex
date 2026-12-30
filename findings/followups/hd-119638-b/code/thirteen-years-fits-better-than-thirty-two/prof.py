# own joint fit: HARPS (our speeds), CORALIE, Gaia visits, Hipparcos-Gaia motion. Best orbit at each period for three limits on the shape.
import csv,json,sys,re
import numpy as np, orbit as O
from scipy.optimize import least_squares
from multiprocessing import Pool
MS=1.12
def entry(T): g=lambda k:np.array([float(r[k]) for r in T]); a=g('scan_pos_angle_rad'); return dict(t=g('dt_yr'),y=g('centroid_pos_al_mas'),s=g('centroid_pos_error_al_mas')/np.sqrt(1),psi=a,f=g('parallax_factor_al'))
SET=sys.argv[1] if len(sys.argv)>1 else 'own'
d=O.reduce_epochs(list(csv.DictReader(open('ea.csv'))))
if SET=='entry':
    T=list(csv.DictReader(open('entry_gaia_transit_astrometry.csv'))); d=entry(T)
sg=np.hypot(d['s'],.03); S,C,tg=np.sin(d['psi']),np.cos(d['psi']),d['t']
R=json.load(open('rvs.json')); E=[r for r in csv.DictReader(open('entry_radial_velocities.csv')) if r['inst']!='HARPS03' and 'outlier' not in r['note']]
tv=np.r_[[2000+(r['mjd']-51544.5)/365.25 for r in R],[2000+(float(r['bjd'])-2451545)/365.25 for r in E]]-2017.5
v=np.r_[[r['rv'] for r in R],[float(r['rv_ms']) for r in E]]; ins=np.array(['H']*len(R)+[r['inst'] for r in E]); J={'H':2.2,'COR98':9.,'COR07':7.,'COR14':5.}
e=np.hypot(np.r_[[r['err'] for r in R],[float(r['err_ms']) for r in E]],[J[i] for i in ins]); eras=[i for i in J]; off=np.array([[i==k for k in eras] for i in ins],float)
HG=np.array([-.391,-173.463]); eHG=np.array([.026,.017]); T1,T2=1991.0-2017.5,2016.25-2017.5
USE=np.ones(len(v),bool)
def kep(t,P,ec,ph): return O.kepler(2*np.pi*((t/P-ph)%1),ec)
def sky(q,t):   # q: lnP, e, phase, w, W, i, lnM ; orbit of the star in units of a0
    P,ec=np.exp(q[0]),q[1]; X=kep(t,P,ec,q[2]); x0,y0=np.cos(X)-ec,np.sqrt(1-ec*ec)*np.sin(X); x=x0*np.cos(q[3])-y0*np.sin(q[3]); y=x0*np.sin(q[3])+y0*np.cos(q[3]); ci=np.cos(q[5]); return np.sin(q[4])*x+np.cos(q[4])*ci*y,np.cos(q[4])*x-np.sin(q[4])*ci*y
def vel(q,t):
    P,ec=np.exp(q[0]),q[1]; X=kep(t,P,ec,q[2]); nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(X/2),np.sqrt(1-ec)*np.cos(X/2)); m=np.exp(q[6]); K=28.4329*m*np.sin(q[5])*P**(-1/3)*(MS+m/1047.57)**(-2/3)/np.sqrt(1-ec*ec); return K*(np.cos(nu+q[3])+ec*np.cos(q[3]))
BG=np.c_[S,C,S*tg,C*tg,d['f']]; hg=np.array([[0,0,1,0,0],[0,0,0,1,0]],float); AG=np.vstack([BG/sg[:,None],hg/eHG[:,None]])
def res(q,use='GHV',part=False):
    m=np.exp(q[6]); P=np.exp(q[0]); a0=(P*P*(MS+m/1047.57))**(1/3)*(m/1047.57)/(MS+m/1047.57)*29.63; o=[]
    if 'G' in use:
        x,n=sky(q,tg); y=(d['y']-a0*(S*x+C*n))/sg; A=BG/sg[:,None]
        if 'H' in use: xx,nn=sky(q,np.array([T1,T2])); z=(HG-a0*np.array([xx[1]-xx[0],nn[1]-nn[0]])/(T2-T1))/eHG; y=np.r_[y,z]; A=AG
        o.append(y-A@np.linalg.lstsq(A,y,rcond=None)[0])
    if 'V' in use: k=USE; A=(off/e[:,None])[k]; y=((v-vel(q,tv))/e)[k]; o.append(y-A@np.linalg.lstsq(A,y,rcond=None)[0])
    return o if part else np.concatenate(o)
def job(a):
    P,emax,seed,use,n=a; g=np.random.default_rng(seed); b=None; L=np.log(P)
    for _ in range(n):
        q=[g.uniform(.05,emax-.02),g.uniform(0,1),*g.uniform(0,6.28,2),np.arccos(g.uniform(-1,1)),np.log(g.uniform(.6,4)*(P/20)**.7)]
        try: r=least_squares(lambda y:res(np.r_[L,y],use),q,bounds=([0,-5,-20,-20,-9,-3],[emax,5,20,20,9,7]),x_scale=[.05,.05,.2,.2,.2,.2],max_nfev=70)
        except Exception: continue
        if b is None or r.cost<b.cost: b=r
    return P,emax,use,2*b.cost,np.r_[L,b.x].tolist()
def pol(a):
    P,emax,near=a; L=np.log(P); b=None
    for q0 in near:
        q0=np.array(q0); k=round(q0[2])
        for sc in(1,P/np.exp(q0[0])):
            y=q0[1:].copy(); y[0]=min(y[0],emax-1e-3); y[1]=y[1]*sc; y[5]+=.7*(L-q0[0])
            try: r=least_squares(lambda z:res(np.r_[L,z]),y,bounds=([0,-9,-30,-30,-15,-3],[emax,9,30,30,15,7]),x_scale=[.05,.05,.2,.2,.2,.2],max_nfev=60)
            except Exception: continue
            if b is None or r.cost<b.cost: b=r
    return P,emax,'GHV',2*b.cost if b else 1e9,np.r_[L,b.x].tolist() if b else near[0]
def poly(use='GHV',k=1,s=1):   # far companion: steady pull on the sky (s=1) and a straight (k=1) or curved (k=2) drift
    A=BG if s==0 else np.c_[BG,S*tg**2,C*tg**2]; r=((d['y']-A@np.linalg.lstsq(A/sg[:,None],d['y']/sg,rcond=None)[0])/sg); c=(r**2).sum()
    B=np.c_[off,*[tv**j for j in range(1,k+1)]]/e[:,None]; y=v/e; q=np.linalg.lstsq(B,y,rcond=None)[0]; return c,((y-B@q)**2).sum(),q
if __name__=='__main__':
    print('visits',len(tg),'speeds',len(v)); print('Gaia straight %.1f, bend %.1f'%(poly(s=0)[0],poly()[0])); 
    for k in(0,1,2): z=poly(k=k); print('speeds, drift of order %d: chi2 %.1f'%(k,z[1]),z[2][4:].round(2))
    G=[10,11,12,13,14,15,16,18,20,22,25,28,32,37,42,50,60,80,100,150,250]; out={}; SD={}
    def take(it):
        for P,em,u,c,q in it:
            if c<out.get((P,em),(1e9,))[0]: out[P,em]=(c,q)
    with Pool(9) as p:
        take(p.imap_unordered(job,[(P,.95,s,'GHV',9) for P in G for s in range(5)],chunksize=1))
        for rnd in range(3):   # carry good orbits to the neighbouring periods and to the tighter limits
            js=[]
            for i,P in enumerate(G):
                for em in(.45,.75,.95):
                    near=[out[k][1] for k in out if k[0] in G[max(0,i-1):i+2]]
                    js.append((P,em,near))
            take(p.imap_unordered(pol,js,chunksize=1))
    print('P    '+'   '.join('e<%.2f: chi2  e  mass'%em for em in(.45,.75,.95))+'   parts at e<0.95: Gaia, Hipparcos, speeds')
    for P in G:
        a,b=res(np.array(out[P,.95][1]),part=True); print('%4d '%P,'   '.join('%6.1f %.2f %6.2f'%(out[P,em][0],out[P,em][1][1],np.exp(out[P,em][1][6])) for em in(.45,.75,.95)),'  %.1f %.1f %.1f'%((a[:-2]**2).sum(),(a[-2:]**2).sum(),(b**2).sum()))
    json.dump([[P,em,*out[P,em]] for P,em in out],open('prof_%s.json'%SET,'w'),default=float)
