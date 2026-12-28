"""ATO J252.7030-13.8665: Gaia clock in three colours, wrong dates, planted delays, Gaia speeds of the pair, mass of the third star"""
from six_ import *
from multiprocessing import Pool
k='ato252';o=orb(k);AG=np.arange(-14,14.1,1.);DP=o['Pin']**2/1900*np.linspace(-.15,.15,49)
def curve(t,f,e,n,z,G=AG):return np.array([min((chi(t,f,e,o['Pin']+x,A*z,n)**2).sum() for x in DP) for A in G])
def par(c,s2,G=AG):j=int(c.argmin());l,h=max(0,j-3),min(len(G),j+4);p=np.polyfit(G[l:h]-G[j],c[l:h]/s2,2);return G[j]-p[1]/2/p[0],1/np.sqrt(max(p[0],1e-9))
def clean(b,n):
    t,f,e=phot(k,b);z=z1(t,o);P=o['Pin']+DP[np.argmin([(chi(t,f,e,o['Pin']+x,-6.5*z,n)**2).sum() for x in DP])];r=chi(t,f,e,P,-6.5*z,n);q=abs(r-np.median(r))<5*1.4826*np.median(abs(r));return t[q],f[q],e[q],P
N_=8
t,f,e,P=clean('g',N_)
def wrong(j):
    p=dict(o);p['T']=o['T']+o['P']*j/24;return j,*(lambda c:(c.min(),AG[c.argmin()]))(curve(t,f,e,N_,z1(t,p)))
def plant(a):
    D,s=a;R=np.random.default_rng(s);z=z1(t,o);A=lambda d:H((t-d/1440-2900)/P,N_);c=np.linalg.lstsq(A(-6.6*z)/e[:,None],f/e,rcond=None)[0];r=(f-A(-6.6*z)@c)/e;y=A(D*z)@c+R.permutation(r)*e*np.sqrt(len(t)/(len(t)-2*N_-3));cc=curve(t,y,e,N_,z);return D,par(cc,1)[0]
if __name__=='__main__':
    for b in('g','bp','rp'):
        for n in((6,8,10) if b=='g' else (6,)):tt,ff,ee,_=clean(b,n);c=curve(tt,ff,ee,n,z1(tt,o));s2=c.min()/(len(tt)-2*n-3);print(b,n,'n %d size %.1f +- %.1f min, gain over none %.0f, over reversed %.0f, chi2/dof %.1f'%(len(tt),*par(c,s2),(c[14]-c.min())/s2,(np.interp(-par(c,s2)[0],AG,c)-c.min())/s2,s2),flush=True)
    c=curve(t,f,e,N_,z1(t,o));s2=c.min()/(len(t)-2*N_-3)
    with Pool(9) as p:
        w=p.map(wrong,range(24));print('24 starting dates (53 d steps): gain over none with the sign of the real one:',' '.join('%.0f'%((c[14]-x[1])/s2 if x[2]<0 else 0) for x in w))
        q=pd.DataFrame(p.map(plant,[(D,i) for D in(0,-4,-8) for i in range(18)]));print('planted:',q.groupby(0)[1].agg(['mean','std']).round(2).to_dict('index'))
    # speeds: pair's inner swing + outer motion (known shape)
    d=pd.read_csv(f'rv_{S[k]}.csv');d=d[d.rv_validity_flag.astype(str).eq('True')&d.radial_velocity.notna()];tr=d.obs_time_rv.values-1802.5;v=d.radial_velocity.values;ev=np.hypot(d.radial_velocity_error.values,3);x=2*np.pi*(tr-2900)/P;h=.05;dz=(z1(tr+h,o)-z1(tr-h,o))/(2*h)   # per day, unit path
    unit=dz*6.6*60*299792.458/86400
    for nm,A in(('no outer motion',np.c_[np.ones(len(v)),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x)]),('with',np.c_[np.ones(len(v)),np.cos(x),np.sin(x),np.cos(2*x),np.sin(2*x),-unit])):
        W=1/ev;p_,*_=np.linalg.lstsq(A*W[:,None],v*W,rcond=None);r=(v-A@p_)*W;cv=np.linalg.inv((A*W[:,None]).T@(A*W[:,None]));print('speeds',nm,'chi2 %.0f n %d'%(r@r,len(v)),'inner swing %.0f km/s'%np.hypot(*p_[1:3]),('share of the motion expected for the pair %.2f +- %.2f (expected half-swing %.1f km/s)'%(p_[5],np.sqrt(cv[5,5]*max(1,r@r/(len(v)-6))),np.ptp(unit)/2)) if len(p_)>5 else '')
    R=np.random.default_rng(0);A=np.abs(R.normal(-6.6,.55,20000))/8.3168/np.sin(o['i']);ph=o['a']/o['plx']
    for Mb in(1.5,1.92,2.4):
        m=np.linspace(.05,6,1200);ap=((Mb+m)*(o['P']/365.25)**2)**(1/3)*m/(Mb+m);m3=np.interp(A,ap,m);at=A*(Mb+m3)/m3;b3=(A-ph)/at;print('pair of %.2f suns: third star %.2f (%.2f to %.2f) suns, gives %.0f%% (%.0f to %.0f) of the light; distance %.2f au'%(Mb,*np.quantile(m3,(.5,.16,.84)),*(100*np.quantile(b3,(.5,.16,.84))),np.median(at)))
    print('dark third star would give %.1f min'%(ph*np.sin(o['i'])*8.3168))
