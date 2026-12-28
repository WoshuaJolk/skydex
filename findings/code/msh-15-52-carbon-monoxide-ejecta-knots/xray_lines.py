"""Test T2c: speeds and chemical make-up from Chandra spectra. SPECTRA_DIR holds, per knot, KNOT_all.pi, KNOT_all_bkg.pi, .rmf and .arf:
sums of observations 19299, 19300, 20910, 20932 and 20933, radius 3 arcsec, background ring 8 to 14 arcsec, made with CIAO
(asphist, dmextract, mkacisrmf, mkarf).   python3 xray_lines.py SPECTRA_DIR"""
import sys,numpy as np; from astropy.io import fits; from scipy.optimize import nnls
D=sys.argv[1].rstrip('/')+'/'; c=299792.458
LN={'Ne IX':.9148,'Ne X':1.0218,'Ne IXb':1.0740,'Ne Xb':1.2110,'Mg XI':1.3447,'Mg XII':1.4723,'Mg XIb':1.5793,'Si XIII':1.8590,'Si XIV':2.0055,'S XV':2.4540,'Ar XVII':3.1290}
def rmf(f):
    h=fits.open(f); m=[x for x in h if x.name in('MATRIX','SPECRESP MATRIX')][0]; d=m.data; eb=h['EBOUNDS'].data; off=m.header.get('TLMIN%d'%([m.header['TTYPE%d'%i] for i in range(1,7)].index('F_CHAN')+1),1); R=np.zeros((len(d),len(eb)))
    for i,r in enumerate(d):
        k=0
        for a,n in zip(np.atleast_1d(r['F_CHAN']),np.atleast_1d(r['N_CHAN'])):
            if n>0: R[i,a-off:a-off+n]=r['MATRIX'][k:k+n]; k+=n
    return d['ENERG_LO'],d['ENERG_HI'],R,(eb['E_MIN']+eb['E_MAX'])/2
for k in '345ABCN':
    lo,hi,R,ch=rmf(D+f'{k}_all.rmf'); A=fits.open(D+f'{k}_all.arf')['SPECRESP'].data['SPECRESP']; s=fits.open(D+f'{k}_all.pi')[1]; b=fits.open(D+f'{k}_all_bkg.pi')[1]; T=s.header['EXPOSURE']; al=9/(14**2-8**2); E=(lo+hi)/2
    S,B=s.data['COUNTS'].astype(float),b.data['COUNTS'].astype(float)*al; m=(ch>.85)&(ch<5); g=np.arange(len(ch))//3; bn=lambda x:np.bincount(g[m]-g[m][0],x[m]); y=bn(S-B); va=bn(S)+al*bn(B)+1
    fold=lambda f:bn((f*A*T)@R); C=[fold((hi-lo)*np.exp(-1.3*2.0*E**-2.6)*np.exp(-E/t)/E) for t in (.3,.6,1.2,4.)]
    P=[]; V=np.arange(-9000,9001,100.)
    def tm(v):
        o=[]
        for e in LN.values():
            x=e*(1-v/c); i=np.searchsorted(hi,x); f=np.zeros(len(E)); w=(x-E[i-1])/(E[i]-E[i-1]) if x>E[i] else (x-E[i-1])/(E[i]-E[i-1]); w=np.clip(w,0,1); f[i]=w; f[i-1]=1-w; o.append(fold(f))
        return o
    sg=np.sqrt(va)
    for v in V: q,r=nnls(np.stack(tm(v)+C,1)/sg[:,None],y/sg); P.append(r*r)
    P=np.array(P); v=V[P.argmin()]; red=max(1,P.min()/(len(y)-16)); ok=V[P<P.min()+red]; X=np.stack(tm(v)+C,1)/sg[:,None]; q,_=nnls(X,y/sg); up={}
    for n in ('S XV','Ar XVII'):
        j=list(LN).index(n); o=[i for i in range(X.shape[1]) if i!=j]; xs=np.linspace(0,q[4]*.3,601); z=np.array([nnls(X[:,o],y/sg-X[:,j]*x)[1]**2 for x in xs[::6]]); xs=xs[::6]; u=xs[(z<P.min()+9*red)]; up[n]=(q[j],u.min(),u.max())
    print(f'{k}: chi2 {P.min():.0f}/{len(y)-16}; speed {v:+.0f} ({ok.min():+.0f} to {ok.max():+.0f}) km/s; photons/cm2/s: Mg XI {q[4]:.2e}; ratio to Mg: Si {q[7]/q[4]:.3f}, S {up["S XV"][0]/q[4]:.4f} (3 sigma {up["S XV"][1]/q[4]:.4f}-{up["S XV"][2]/q[4]:.4f}), Ar {up["Ar XVII"][0]/q[4]:.4f} (3 sigma up to {up["Ar XVII"][2]/q[4]:.4f})')
