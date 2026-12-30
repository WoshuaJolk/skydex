# speeds of the B star's narrow lines; zero point = air lines in the same VIS exposure
import glob,json
import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit,minimize_scalar
C=299792.458
S={}
for f in sorted(glob.glob('xs/*.fits')):
    h=fits.open(f); H=h[0].header; d=h[1].data
    S.setdefault(round(H['MJD-OBS'],3),{})[H['HIERARCH ESO SEQ ARM']]=(d['WAVE'][0].astype(float),d['FLUX_REDUCED'][0].astype(float),H['MJD-OBS']+H['EXPTIME']/2/86400,H['HIERARCH ESO QC VRAD BARYCOR'])
ks=sorted(S)
def norm(w,f,lo,hi):
    m=(w>lo)&(w<hi); x,y=w[m],f[m]; u=(x-x.mean())/(x[-1]-x[0]); k=np.ones(len(x),bool)
    for _ in range(6):
        p=np.polyfit(u[k],y[k],2); r=y/np.polyval(p,u); s=1.48*np.median(abs(r[k]-1)); k=(r>1-1.5*s)&(r<1+3*s)
    return x,y/np.polyval(p,u)
def shift(w0,f0,w1,f1,vs=np.arange(-60,60.1,.5)):
    c=[]
    for v in vs:
        g=np.interp(w0,w1*(1+v/C),f1); m=slice(20,-20)
        A=np.vstack([f0[m]-1,np.ones_like(f0[m])]).T; q=np.linalg.lstsq(A,g[m]-1,rcond=None); r=g[m]-1-A@q[0]; c.append((r**2).sum())
    c=np.array(c); i=int(np.clip(c.argmin(),1,len(c)-2)); a,b,e=c[i-1:i+2]; return -(vs[i]+.25*(a-e)/(a-2*b+e)*1.0)
air=[('VIS',627.6,631.5),('VIS',686.8,692.5),('VIS',759.5,768.5),('VIS',716.5,731.0)]
G=lambda x,a,m,s,c:c-a*np.exp(-.5*((x-m)/s)**2)
star={'HeI5876':('VIS',587.562,.35),'HeI6678':('VIS',667.815,.35),'SiII6347':('VIS',634.710,.3),'SiII6371':('VIS',637.137,.3),'Ha':('VIS',656.280,.12),
 'MgII4481':('UVB',448.121,.2),'HeI4471':('UVB',447.148,.25),'HeI5016':('UVB',501.568,.15),'FeII5018':('UVB',501.844,.15),'SiII4128':('UVB',412.805,.1),'SiII4131':('UVB',413.089,.1),'CaK':('UVB',393.366,.1)}
out=[]
ref=S[ks[-1]]
for k in ks:
    r={}; a=S[k]; t=a['VIS'][2]; b=a['VIS'][3]
    z=[shift(*norm(ref['VIS'][0],ref['VIS'][1],lo,hi),*norm(a['VIS'][0],a['VIS'][1],lo,hi)) for _,lo,hi in air]
    row=dict(mjd=t,phase=((t-56999.5-3155.554)/1.147471)%1,bary=b,air=z)
    for n,(arm,l,hw) in star.items():
        w,f=a[arm][:2]; m=abs(w-l*(1-a[arm][3]/C))<hw; x,y=w[m],f[m]/np.median(f[m])
        try:
            p,c=curve_fit(G,x,y,[y.max()-y.min(),x[y.argmin()],.05,y.max()]); row[n]=(p[1]/l-1)*C+a[arm][3]; row['s_'+n]=abs(p[2])/l*C
        except Exception as e: row[n]=np.nan; row['s_'+n]=np.nan
    out.append(row)
print('air shifts vs last'); 
for r in out: print('%.3f %.3f'%(r['mjd'],r['phase']),np.round(r['air'],1))
print('%-10s'%'line',*['%6.3f'%r['phase'] for r in out])
for n in star: print('%-10s'%n,*['%6.1f'%r[n] for r in out],'  sig',*['%4.0f'%r['s_'+n] for r in out])
json.dump(out,open('spd.json','w'),default=float,indent=1)
