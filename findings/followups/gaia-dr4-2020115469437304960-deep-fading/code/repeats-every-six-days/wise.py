"""WISE sees the star and the red neighbour 6.3 arcsec to the south-east as one source. Light and place of this source by half year."""
import pandas as pd,numpy as np
f=lambda v:np.nan if v=='null' else float(v)
L=[l.split() for l in open('neowise.tbl') if l[0] not in'\\|']
a=pd.DataFrame([[f(l[0]),f(l[1])]+[f(v) for v in l[-7:]] for l in L],columns='ra dec mjd w1 e1 w2 e2 dist ang'.split());c=np.cos(np.radians(23.447));a['x']=(a.ra-295.893115)*c*3600;a['y']=(a.dec-23.446977)*3600
nx,ny=(295.8937040-295.8931145)*c*3600,(23.4453198-23.4469770)*3600;s=np.hypot(nx,ny);a['p']=(a.x*nx+a.y*ny)/s;print('neighbour at %.1f arcsec'%s)
a['k']=(a.mjd/60).round();a=a[a.w1.notna()];q=(a.mjd<59470)|(a.mjd>59900);Q=a[q];M1,M2,P0=Q.w1.median(),Q.w2.median(),Q.p.median();print('quiet: W1 %.3f W2 %.3f, place %.2f arcsec towards the neighbour'%(M1,M2,P0))
rng=np.random.default_rng(5);med=lambda v:(np.nanmedian(v),np.std([np.nanmedian(rng.choice(v,len(v))) for _ in range(500)]))
E=[]
for _,k in a.groupby('k'):
    r=[med(k[x].values-m) for x,m in(('w1',M1),('w2',M2),('p',0))];E.append((k.mjd.mean(),len(k),*[v for y in r for v in y]));print('%.0f n%2d  dW1 %+.2f+-%.2f dW2 %+.2f+-%.2f place %.1f+-%.1f'%E[-1])
E=np.array(E);u=(E[:,0]<59470)|(E[:,0]>59900);print('spread of the %d quiet half years: W1 %.3f, W2 %.3f, place %.2f'%(u.sum(),E[u,2].std(),E[u,4].std(),E[u,6].std()))
i=np.argmin(abs(E[:,0]-59693));sh=1-P0/s;print('share of the star in the quiet W1 light, from the place: %.2f'%sh)
for nm,j,m0,sq in(('W1',2,M1,sh),('W2',4,M2,sh)):
    er=np.hypot(E[i,j+1],E[u,j].std());g=lambda d:-2.5*np.log10(max(1e-3,(10**(-.4*d)-(1-sq))/sq));d=E[i,j];print('%s April 2022: together %.2f +- %.2f, star alone %.2f (%.2f to %.2f)'%(nm,d,er,g(d),g(d-er),g(d+er)))
fl=10**(-.4*E[i,2]);print('place expected from the loss of light: %.1f, seen %.1f'%(s*(1-sh)/fl,E[i,6]))
z=pd.read_csv('ztf_dr24_photometry.csv');r=z[(z.band=='r')&z.heliocentric_mjd.between(59660,59720)];print('ZTF r nights near it:',[(round(t),round(m,2)) for t,m in zip(r.heliocentric_mjd,r.fading_mag)])
def ccm(l,Rv):x=1/l;y=x-1.82;return (.574*x**1.61-.527*x**1.61/Rv) if x<1.1 else np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y)+np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y)/Rv
print('expected W1 fade / r fade:',{R:round(ccm(3.35,R)/ccm(.64,R),3) for R in(3.1,5.5)})
