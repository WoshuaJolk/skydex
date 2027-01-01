"""Trace J1621 back in time through the Local Group and the nearby universe.
Star: pull of the Milky Way, LMC, M31, M33 (and heavy galaxy groups), cosmic expansion. Local Group galaxies: same forces.
Other galaxies: expansion plus their radial peculiar velocity, which shrinks into the past as linear theory says.
Gravity can be switched off: python backtrace.py free"""
import os,sys,io,numpy as np,pandas as pd,astropy.units as u,warnings; warnings.simplefilter('ignore')
from astropy.coordinates import SkyCoord,Galactocentric,galactocentric_frame_defaults
from scipy.integrate import cumulative_trapezoid as ct
galactocentric_frame_defaults.set('v4.0'); DATA=os.environ.get('DATA','data')+'/gal/'; FREE='free' in sys.argv
G=4.30091e-6; MYR=1/977.79; H0=.074; OM=.3; OL=.7   # kpc, km/s; time in kpc/(km/s)
def xv(ra,de,d,a=0,b=0,v=0):
    n=np.broadcast(ra,d,a,b,v).shape; f=lambda q:np.broadcast_to(np.asarray(q,float),n)
    c=SkyCoord(ra=f(ra)*u.deg,dec=f(de)*u.deg,distance=f(d)*u.kpc,pm_ra_cosdec=f(a)*u.mas/u.yr,pm_dec=f(b)*u.mas/u.yr,radial_velocity=f(v)*u.km/u.s).transform_to(Galactocentric()); return np.moveaxis(c.cartesian.xyz.to_value(u.kpc),0,-1),np.moveaxis(c.velocity.d_xyz.to_value(u.km/u.s),0,-1)
# time grid: fine for the last 1.2 Gyr, coarse before; lookback in Myr
TG=np.r_[np.arange(0,1200,2.),np.arange(1200,10001,20.)]
aa=np.linspace(1,.08,20000); E=np.sqrt(OM/aa**3+OL); lb=np.r_[0,ct(1/(aa*H0*E),-aa)]/MYR
gr=E*np.r_[0,ct(1/(aa*E)**3,aa)]; gr0=-np.trapezoid(1/(aa[::-1]*E[::-1])**3,aa[::-1]); g_=(gr-gr[-1]*E/E[-1]); g_=g_/g_[0]
A=lambda t:np.interp(t,lb,aa); GROW=lambda t:np.interp(t,lb,g_); F0=OM**.55
acc_bg=lambda a:H0**2*(OL-.5*OM/a**3)
# Local Group: ra dec D(kpc) pm vhel mass(Msun) scale(kpc)
LG={'Milky Way':None,'LMC':(80.9,-69.75,49.6,1.91,.23,262,1.5e11,15),'M31':(10.685,41.269,776,.049,-.038,-301,1.6e12,30),'M33':(23.462,30.66,859,.045,.021,-180,2e11,15),
'SMC':(13.16,-72.8,62.4,.80,-1.22,146),'Sgr dwarf':(283.8,-30.5,26.5,-2.69,-1.36,140),'Fornax dwarf':(39.96,-34.45,147,.38,-.36,55),'M32':(10.674,40.865,776,.049,-.038,-200),'NGC 205':(10.09,41.685,806,.049,-.038,-246),'IC 1613':(16.2,2.12,755,.03,0,-234),'NGC 6822':(296.24,-14.80,500,-.06,-.07,-55),'IC 10':(5.07,59.3,790,-.002,.02,-348)}
def halo(dx,m,rs):  # NFW inside 12 scale lengths, point mass outside
    r=np.sqrt((dx**2).sum(-1)+.25); c=12; mu=lambda x:np.log(1+x)-x/(1+x); return -G*(m*mu(np.minimum(r/rs,c))/mu(c)/r**3)[...,None]*dx
def load():
    def tab(f,t):
        L=open(DATA+f,encoding='utf8',errors='replace').read().split('#Table\t'+t+':\n')[1].split('#Table')[0].split('\n'); L=[l for l in L if l.strip() and l[0]!='#']; d=pd.read_csv(io.StringIO('\n'.join([L[0]]+L[3:])),sep='\t',dtype=str); d=d.apply(lambda s:s.str.strip()); return d
    K=tab('J_ApJ_843_16.tsv','J_ApJ_843_16_table3'); g=tab('J_ApJ_843_16.tsv','J_ApJ_843_16_table2'); num=lambda d,c:pd.to_numeric(d[c],errors='coerce')
    g=pd.DataFrame(dict(PGC1=g.PGC1,gv=num(g,'HRV'),gls=num(g,'VLS'),gd=num(g,'Dist'),gerr=num(g,'e_Dist'),gm=num(g,'logMK'),gra=num(g,'_RA.icrs'),gde=num(g,'_DE.icrs')))
    K=pd.DataFrame(dict(name=K.Name,PGC=K.PGC,PGC1=K.PGC1,ra=num(K,'RAJ2000'),de=num(K,'DEJ2000'),v=num(K,'HRV'),vls=num(K,'VLS'),d=num(K,'Dist'),ed=num(K,'e_Dist'),ks=num(K,'Ksmag'))).merge(g,on='PGC1',how='left')
    K['v']=K.gv.fillna(K.v); K['vls']=K.gls.fillna(K.vls); h=K.vls/74; K['dist']=K.d.fillna(K.gd).fillna(h); K['err']=(K.ed.fillna(K.gerr)/100*K.dist).where(K.d.notna()|K.gd.notna(),300/74)
    U=tab('J_AJ_145_101.tsv','J_AJ_145_101_catalog'); s=lambda c:U[c].str.split(expand=True).astype(float); r=s('RAJ2000'); q=s('DEJ2000'); sg=np.where(U.DEJ2000.str[0]=='-',-1,1)
    U=pd.DataFrame(dict(name=U.Name,ra=15*(r[0]+r[1]/60+r[2]/3600),de=sg*(q[0].abs()+q[1]/60+q[2]/3600),v=num(U,'HRV'),dist=num(U,'Dist'),L=num(U,'KLum'))); U['err']=.08*U.dist; U=U[(U.dist>.25)]; U=U[[min(np.hypot((r-g[0])*np.cos(np.radians(e)),e-g[1]) for g in LG.values() if g)>.3 for r,e in zip(U.ra,U.de)]]
    K['L']=-.4*(K.ks-5*np.log10(K.dist*1e5)-3.28); K=K[K.dist>11]; d=pd.concat([U[U.dist<=11.0],K[['name','ra','de','v','dist','err','L']]],ignore_index=True); d=d[d.dist<60].dropna(subset=['ra','de','dist']).reset_index(drop=True)
    g=g[(g.gm>13)&(g.gd>1.5)].reset_index(drop=True); return d,g
def setup():
    n=list(LG); X=[np.zeros(3)]; V=[np.zeros(3)]; M=[1.1e12]; R=[17.]
    for k in n[1:]: x,v=xv(*LG[k][:6]); X.append(x); V.append(v); M.append(LG[k][6] if len(LG[k])>6 else 0); R.append(LG[k][7] if len(LG[k])>6 else 1)
    return n,np.array(X),np.array(V),np.array(M),np.array(R)
class World:
    def __init__(s,groups=True):
        s.n,X,V,s.M,s.R=setup(); s.vb=(s.M[:,None]*V).sum(0)/s.M.sum(); s.xb=(s.M[:,None]*X).sum(0)/s.M.sum(); s.X0=X-s.xb; s.V0=V-s.vb
        s.cat,g=load(); s.cx,s.cv=s.far(s.cat.ra.values,s.cat.de.values,s.cat.dist.values*1e3,s.cat.v.values); s.gx,s.gv=s.far(g.gra.values,g.gde.values,g.gd.values*1e3,g.gv.values); s.gm=10**g.gm.values; s.groups=groups and not FREE
    def far(s,ra,de,d,v):
        x,w=xv(ra,de,d,0,0,np.nan_to_num(v)); x0,_=xv(ra,de,1e-6*np.ones(len(d))); n=(x-x0)/np.linalg.norm(x-x0,axis=1)[:,None]; r=x-s.xb; p=((w-s.vb)*n).sum(1)-H0*(r*n).sum(1); p=np.where(np.isfinite(v),np.clip(p,-600,600),0); return r,p[:,None]*n
    def pos(s,x,v,t): return A(t)*(x+v/(H0*F0)*(GROW(t)-1))   # physical kpc at lookback t
    def run(s,x,v,sgn=-1,t0=0,t1=None,LGstate=None):
        """leapfrog; stars (N,3) in the barycentre frame, stored at TG"""
        x=np.array(x,float); v=np.array(v,float); X,V=(s.X0.copy(),s.V0.copy()); S=[x.copy()]; W=[v.copy()]; Q=[X.copy()]; QV=[V.copy()]
        def acc(x,X,t):
            b=acc_bg(A(t)); a=np.zeros_like(x) if FREE else b*x; B=np.zeros_like(X)
            if not FREE:
                B=b*X
                for i in np.where(s.M>0)[0]:
                    a+=halo(x-X[i],s.M[i],s.R[i]); d=halo(X-X[i],s.M[i],s.R[i]); d[i]=0; B+=d
                if s.groups:
                    for p,m in zip(s.pos(s.gx,s.gv,t),s.gm): d=x-p; a-=G*m*d/((d**2).sum(1)+300.**2)[:,None]**1.5
            return a,B
        a,B=acc(x,X,0)
        for t,tn in zip(TG[:-1],TG[1:]):
            h=-(tn-t)*MYR; v+=a*h/2; V+=B*h/2; x+=v*h; X+=V*h; a,B=acc(x,X,tn); v+=a*h/2; V+=B*h/2; S.append(x.copy()); W.append(v.copy()); Q.append(X.copy()); QV.append(V.copy())
        return np.array(S),np.array(W),np.array(Q),np.array(QV)
    def star(s,D,a,b,v=1600.):
        x,w=xv(245.28999663,39.77571934,D,a,b,v); return x-s.xb,w-s.vb
PM=np.array([-.510,-.770]); S2=np.array([[.114**2,.54*.114*.171],[.54*.114*.171,.171**2]])*1.04**2
