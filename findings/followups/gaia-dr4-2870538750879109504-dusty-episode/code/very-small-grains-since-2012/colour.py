"""Colour of the dust: slope of the fade in one filter against another, against real dust laws"""
import pandas as pd,numpy as np,warnings;warnings.filterwarnings('ignore')
rng=np.random.default_rng(2)
z=pd.read_csv('ztf_dr24_photometry.csv');N={b:z[z.band==b].groupby(z.heliocentric_mjd.round()).agg(t=('heliocentric_mjd','mean'),m=('fading_mag','median')) for b in'gri'}
e=pd.read_csv('gaia_panstarrs_epochs.csv');d=pd.read_csv('gaia_visits.csv')
def tls(x,y,free=True):
    # same errors on both axes, straight line with free zero point
    X=x-x.mean() if free else x;Y=y-y.mean() if free else y;a,b,c=(X*X).sum(),(X*Y).sum(),(Y*Y).sum();return (c-a+np.hypot(c-a,2*b))/(2*b)
def slope(nm,x,y,rx=1.,free=True):
    x,y=np.asarray(x),np.asarray(y);k=np.isfinite(x+y);x,y=x[k],y[k]
    for _ in range(4):
        s=tls(x*rx,y,free)*rx;r=y-s*x;r=r-np.median(r) if free else r;q=abs(r)<4*1.48*np.median(abs(r))+1e-9;x,y=x[q],y[q]
    B=[];
    for _ in range(300):i=rng.integers(0,len(x),len(x));B.append(tls(x[i]*rx,y[i],free)*rx)
    print('%-34s %.2f +- %.2f (n %d)'%(nm,s,np.std(B),len(x)));return s,np.std(B)
g,r=N['g'],N['r'];j=g.join(r,lsuffix='g',rsuffix='r',how='inner')
slow=j[(j.tg<59105)];dip=j[(j.tg>59111)&(j.tg<59122)];dip2=j[(j.tg>59148)&(j.tg<59172)]
O={}
O['slow']=slope('g/r slow phase, ZTF 2018 to 2020',slow.mr,slow.mg);O['dip']=slope('g/r deep dip, nights',dip.mr-.09,dip.mg-.17,1,False);O['dip2']=slope('g/r second group, Nov 2020',dip2.mr,dip2.mg)
raw=z[(z.heliocentric_mjd>59111)&(z.heliocentric_mjd<59122)];print('pairs of g and r within 0.15 d in the deep dip:')
a,b=raw[raw.band=='g'],raw[raw.band=='r']
for q in a.itertuples():
    k=b.iloc[(abs(b.heliocentric_mjd-q.heliocentric_mjd)).argsort()[:1]].iloc[0]
    if abs(k.heliocentric_mjd-q.heliocentric_mjd)<.15:print('   %.3f g %.2f(%.2f) r %.2f at %+.3f d ratio %.2f'%(q.heliocentric_mjd,q.fading_mag,q.err_mag,k.fading_mag,k.heliocentric_mjd-q.heliocentric_mjd,q.fading_mag/k.fading_mag))
G=pd.DataFrame({c:-2.5*np.log10(d[f'{c}_flux'].where(d[f'{c}_flux']>0)) for c in('g','bp','rp')});G['v']=(d.mjd/3).round();G['ok']=(1.0857*d.g_flux_error/d.g_flux)<.02
for c in('bp','rp'):m=np.nanmedian(G[c]);G.loc[abs(G[c]-m-0)>.7,c]=np.nan
V=G[G.ok].groupby('v')[['g','bp','rp']].median().dropna();print('Gaia groups of visits',len(V));slope('BP/RP Gaia 2014 to 2020',V.rp,V.bp,1.);slope('BP/G',V.g,V.bp);slope('G/RP',V.rp,V.g)
# expected ratios, star of 4450 K
def ccm(l,Rv):
    x=1000/l;y=x-1.82;o=np.zeros_like(x);k=x>=1.1
    a=np.where(k,np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y),.574*x**1.61);b=np.where(k,np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y),-.527*x**1.61);return a+b/Rv
FI={b:np.loadtxt(f) for b,f in(('G','f_G.txt'),('BP','f_Gbp.txt'),('RP','f_Grp.txt'),('g','z_g.txt'),('r','z_r.txt'))};L=np.arange(330.,1090.);S=L**-5/(np.exp(1.43878e7/L/4450)-1)*L
def A(b,k,am):
    T=np.interp(L,FI[b][:,0]/10,FI[b][:,1],0,0);return -2.5*np.log10((S*T*10**(-.4*am*k)).sum()/(S*T).sum())
print('expected: law | g/r small, g/r at r=2.5 | BP/RP, G/RP, BP/G small')
for nm,f in(('grey',lambda l:l*0+1),('1/wavelength (soot)',lambda l:650/l),('interstellar R 5.5',lambda l:ccm(l,5.5)),('interstellar R 3.1',lambda l:ccm(l,3.1)),('interstellar R 2.1',lambda l:ccm(l,2.1)),('wavelength^-2',lambda l:(650/l)**2),('smallest grains, wavelength^-4',lambda l:(650/l)**4)):
    k=f(L);q={b:A(b,k,.25) for b in FI};h={b:A(b,k,2.9) for b in'gr'};print('%-32s %.2f %.2f | %.2f %.2f %.2f'%(nm,q['g']/q['r'],h['g']/h['r'],q['BP']/q['RP'],q['G']/q['RP'],q['BP']/q['G']))
