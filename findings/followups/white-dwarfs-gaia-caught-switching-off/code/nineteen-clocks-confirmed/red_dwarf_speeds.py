"""Speeds and masses of the 5.85-hour pair from SDSS single exposures.

For reading: these are the working scripts, joined in one file. They need the downloaded images, spectra and
light curves, which are too large to keep here. check.py runs on the tables beside it.
"""

# ----- spec.py
import glob,json,sys,numpy as np
from astropy.io import fits;from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
F={5569113672717935104:['105783-60699-63050395962690127'],6491800015151849984:['106150-60558-63050396476694526','106150-60559-63050396476694526'],6394026463344744448:['109654-60505-63050396468503486','109654-60506-63050396468503486'],6703185008242300416:['106540-60493-63050396494542491','106540-60494-63050396494542491']}
S={s:(r,d) for s,r,d in json.load(open('work/stars.json'))};LCO=EarthLocation.from_geodetic(-70.692*u.deg,-29.015*u.deg,2380*u.m)
PUB={int(x['gaia_dr4']):x for x in json.load(open('systems.json'))}
NEW={k:json.load(open(f'work/ef_{k}.json')) for k in (5569113672717935104,)}
def clock(s):
    if s in NEW:return NEW[s]['P_h'],NEW[s]['Tm']
    return (PUB[s]['period_h'],PUB[s]['t0_bmjd_utc']) if s in PUB else (None,None)
def load(s):
    O=[]
    for f in F[s]:
        for x in fits.open(f'work/sp/spec-{f}.fits')[1:]:
            if not x.name.startswith('MJD_EXP'):continue
            t=(x.header['TAI-BEG']+x.header['EXPTIME']/2-37)/86400;T=Time(t,format='mjd',scale='utc',location=LCO);b=t+T.light_travel_time(SkyCoord(*S[s],unit='deg')).to_value('d');P,T0=clock(s)
            d=x.data;O.append(dict(name=x.name,t=b,ph=None if P is None else ((b-T0)*24/P)%1,w=10**d['LOGLAM'].astype(float),f=d['FLUX'].astype(float),iv=d['IVAR'].astype(float),sky=d['SKY'].astype(float)))
    return sorted(O,key=lambda o:o['t'])
if __name__=='__main__':
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as p
    for s in F:
        O=load(s);f,a=p.subplots(len(O)+1,1,figsize=(17,3*len(O)+3),squeeze=False);a=a[:,0];w=O[0]['w'];W=sum(o['iv'] for o in O);c=sum(o['iv']*o['f'] for o in O)/np.maximum(W,1e-9)
        def bn(w,f,iv,n):m=len(w)//n*n;I=iv[:m].reshape(-1,n).sum(1);return w[:m].reshape(-1,n).mean(1),(f*iv)[:m].reshape(-1,n).sum(1)/np.maximum(I,1e-9)
        for A,(ff,iv,t) in zip(a,[(c,W,f'{s} sum')]+[(o['f'],o['iv'],f"{o['t']:.4f} phase {o['ph']}") for o in O]):
            x,y=bn(w,ff,iv,4 if s!=5569113672717935104 else 2);A.plot(x,y,lw=.7);A.set_title(t,fontsize=9);A.set_ylim(0,np.percentile(y,99.3)*1.2);A.set_xlim(3650,10200)
            for l in (4102.9,4341.7,4862.7,6564.6,8185.5,8197.1,5877.2,4687):A.axvline(l,c='r',lw=.4)
        p.tight_layout();p.savefig(f'work/sp_{s}.png',dpi=60);p.close();print(s,[(o['name'],round(o['t'],4),o['ph']) for o in O])

# ----- rv.py
# speed of the red dwarf in 5569113672717935104 (and any other star) from template spectra with known Gaia speeds
import sys,os,requests,numpy as np,pandas as pd;sys.path.insert(0,'work')
from astropy.io import fits;from spec import load
c=299792.458;B='https://dr20.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/full'
T=pd.read_csv('work/mtemp.csv');T=T.sort_values('snr',ascending=False).drop_duplicates('gaia_dr3_source_id').sort_values('bprp',ascending=False)
T=T[T.gaia_dr3_source_id!=1435275923117125760].head(14)
def tget(r):
    p=f'work/sp/{r.spec_file}'
    if not os.path.exists(p):
        f=f'{int(r.fieldid):06d}'
        for k in range(4):
            try:
                x=requests.get(f'{B}/{f[:3]}XXX/{f}/{r.mjd}/{r.spec_file}',timeout=90)
                if x.ok:open(p,'wb').write(x.content);break
            except Exception:pass
    d=fits.open(p)[1].data;k=d['IVAR']>0;return 10**d['LOGLAM'].astype(float),np.where(k,d['FLUX'],np.nan).astype(float)
REG=dict(all=[(6600,6860),(6960,7560),(7720,8100),(8168,8900)],TiO=[(7030,7180),(7500,7580),(7720,8100),(8400,8900)],sodium=[(8150,8240)],early=[(6600,7560)])
def fit(o,tw,tf,vt,reg,V=np.arange(-600,601,5.)):
    w,f,iv=o['w'],o['f'],o['iv'].copy();m=np.zeros(len(w),bool)
    for a,b in REG[reg]:m|=(w>a)&(w<b)
    m&=iv>0;x=(w[m]-7800)/1200;f=f[m];s=np.sqrt(iv[m]);n=1 if reg=='sodium' else 3;ok=np.isfinite(tf);C=[];mask=np.ones(len(x),bool)
    for it in range(2):
        C=[]
        for v in V:
            t=np.interp(w[m]/(1+(v-vt)/c),tw[ok],tf[ok]);M=np.stack([t*x**i for i in range(n)]+[x**i for i in range(n)])*s;A=M[:,mask];co=np.linalg.lstsq(A.T,(f*s)[mask],rcond=None)[0];C.append((((f*s)[mask]-co@A)**2).sum())
            if v==0 or it==0 and C[-1]==min(C):res=f*s-co@M
        if it==0:mask=abs(res)<5*max(1,1.4826*np.median(abs(res)))
    C=np.array(C);i=C.argmin();sc=max(1,C[i]/(mask.sum()-2*n))
    if 0<i<len(V)-1:
        a=(C[i-1]+C[i+1]-2*C[i])/2/25;v=V[i]-(C[i+1]-C[i-1])/(4*5*a);e=np.sqrt(sc/a)
    else:v,e=V[i],np.nan
    return v,e,C[i]/(mask.sum()-2*n)
if __name__=='__main__':
    s=int(sys.argv[1]);O=load(s);R=[]
    for r in T.itertuples():
        try:tw,tf=tget(r)
        except Exception as e:print(r.spec_file,repr(e)[:80]);continue
        for reg in REG:
            z=[fit(o,tw,tf,r.gaia_v_rad,reg) for o in O];R.append((round(r.bprp,2),round(r.snr),reg,*[f'{a:.0f}+-{b:.0f}({c_:.2f})' for a,b,c_ in z],sum(q[2] for q in z)))
    d=pd.DataFrame(R,columns=['bprp','snr','reg']+[f"ph{o['ph']:.3f}" for o in O]+['chi']);
    for g,q in d.groupby('reg'):print(q.sort_values('chi').head(6).to_string())

# ----- mass5569.py
import sys;sys.path.insert(0,'work');import numpy as np,pandas as pd
from rv import *;from spec import load,clock
s=5569113672717935104;O=load(s);P,T0=clock(s)
ph=np.array([((o['t']-T0)*24/P)%1 for o in O]);print('phase',ph.round(4))
V=[];E=[]
for r in T.itertuples():
    try:tw,tf=tget(r)
    except Exception:continue
    for reg in('all','TiO','sodium'):
        z=[fit(o,tw,tf,r.gaia_v_rad,reg) for o in O];V.append((r.bprp,reg,*[a[0] for a in z],*[a[1] for a in z],sum(a[2] for a in z)))
d=pd.DataFrame(V,columns='bprp reg v0 v1 v2 e0 e1 e2 chi'.split());q=d[d.reg=='all'];q=q[q.bprp>3.0];v=q[['v0','v1','v2']].values;print(d.groupby('reg')[['v0','v1','v2','e0','e1','e2','chi']].median().round(1))
m=np.median(v,0);tm=v-v.mean(1,keepdims=True);e=np.sqrt(np.median(q[['e0','e1','e2']].values,0)**2+tm.std(0)**2+10**2);print('speeds',m.round(1),'+-',e.round(1))
S=np.sin(2*np.pi*ph)*np.sinc(900/(P*3600));A=np.stack([np.ones(3),S]);C=np.linalg.inv((A/e**2)@A.T);x=C@(A/e**2)@m;print('gamma %.0f +- %.0f  K %.0f +- %.0f km/s  chi2 %.2f (1 free)'%(x[0],C[0,0]**.5,x[1],C[1,1]**.5,(((m-x@A)/e)**2).sum()))
# free phase check: does the best amplitude/phase agree with the eclipse clock
b=[]
for dp in np.arange(-.25,.25,.005):
    S=np.sin(2*np.pi*(ph+dp));A=np.stack([np.ones(3),S]);co,re,_,_=np.linalg.lstsq((A/e).T,m/e,rcond=None);b.append((dp,((m/e-co@(A/e))**2).sum(),co[1],co[0]))
b=np.array(b);k=b[:,1]<b[:,1].min()+4;print('allowed clock offset (2 sigma): %.3f to %.3f of an orbit'%(b[k,0].min(),b[k,0].max()))
rng=np.random.default_rng(0);N=400000;K=rng.normal(x[1],C[1,1]**.5,N);G=6.674e-11;Ms=1.989e30;Rs=6.957e8;Ps=P*3600
plx=rng.normal(8.28,.09,N);MK=14.496+rng.normal(0,.085,N)-5*np.log10(100/plx)+.03;a=np.array([-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4]);z=MK-7.5;M2=10**sum(a[i]*z**i for i in range(6))*rng.normal(1,.03,N);R2=(1.9515-.3520*MK+.01680*MK**2)*rng.normal(1,.05,N)
print('red dwarf: M_K %.2f+-%.2f mass %.3f+-%.3f radius %.3f+-%.3f'%(MK.mean(),MK.std(),M2.mean(),M2.std(),R2.mean(),R2.std()))
f=Ps*(K*1e3)**3/(2*np.pi*G)/Ms;D=rng.normal(292.8,4,N);h=rng.normal(32,2.4,N)
M1=np.full(N,.6);i=np.ones(N)*np.pi/2
for _ in range(60):
    aa=(G*(M1+M2)*Ms*Ps**2/4/np.pi**2)**(1/3)/Rs;c=np.sqrt(np.clip((R2/aa)**2-np.sin(np.pi*2*D/Ps)**2,0,1))/np.cos(np.pi*2*D/Ps)*1.;si=np.sqrt(1-np.clip(c,0,.9)**2);M1=(f*(M1+M2)**2/si**3)**(1/3)
ok=(R2/aa>np.sin(np.pi*2*D/Ps));print('share with a possible geometry %.2f'%ok.mean())
p=lambda x:'%.3f (%.3f to %.3f)'%tuple(np.percentile(x,[50,16,84]));print('white dwarf mass',p(M1[ok]),'95%% %.2f to %.2f'%tuple(np.percentile(M1[ok],[2.5,97.5])),'| separation',p(aa[ok]),'R_sun | tilt',p(np.degrees(np.arccos(np.clip(c[ok],0,1)))),'| K_wd expected',p(K[ok]*M2[ok]/M1[ok]))
# white dwarf radius from crossing time: chord geometry
v=2*np.pi*aa/Ps*Rs;b_=aa*c;path=np.sqrt(np.clip(R2**2-b_**2,1e-6,None));R1=h*v/Rs*path/R2;print('white dwarf radius',p(R1[ok]*109.1),'Earth radii')
