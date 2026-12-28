"""Joint period of ZTF g, r and Gaia; daily look-alikes; phase by year; brightenings before 2026"""
import io,contextlib,json,numpy as np,pandas as pd
from astropy.timeseries import LombScargle
from astropy.time import Time
with contextlib.redirect_stdout(io.StringIO()):
    from sp import nights
N={b:nights('star',b).astype(float).reset_index(drop=True) for b in'gr'};V={}
for b,n in N.items():
    v=n.m-n.m.rolling(21,center=True,min_periods=6).median();k=v.notna()&(abs(v)<4*1.48*v.abs().median());V[b]=(n.t[k].values,v[k].values)
e=pd.read_csv('gaia_visits.csv');e=e[(e.g_flux>0)&(e.g_flux_error/e.g_flux<.03)];m=-2.5*np.log10(e.g_flux);V['Gaia']=(e.mjd.values,(m-m.median()).values)
def pk(b,P,w=.0004):f=np.linspace(1/P-w,1/P+w,300);p=LombScargle(*V[b]).power(f);return p.max(),1/f[p.argmax()]
f=1/5.685
for nm,a in(('5.685',f),('1-f',1-f),('1+f',1+f),('2-f',2-f),('2+f',2+f),('half',2*f),('double',f/2)):r=[pk(b,1/a) for b in V];print('%-6s P %.4f strength g %.3f r %.3f Gaia %.3f sum %.3f'%(nm,1/a,r[0][0],r[1][0],r[2][0],sum(x[0] for x in r)))
F=np.linspace(1/5.72,1/5.65,4000);tot=lambda D:sum(LombScargle(*D[b]).power(F) for b in D);P=1/F[tot(V).argmax()];rng=np.random.default_rng(0);B=[]
for _ in range(200):
    D={}
    for b,(t,v) in V.items():i=rng.integers(0,len(t),len(t));D[b]=(t[i],v[i])
    B.append(1/F[tot(D).argmax()])
B=np.array(B);print('joint period %.4f, bootstrap median %.4f, 68%% %.4f to %.4f'%(P,np.median(B),*np.quantile(B,[.16,.84])))
FF=np.arange(1/40,2.2,1/2000/8);p=LombScargle(*V['Gaia']).power(FF);print('Gaia alone: best period %.3f (%.2f); share of trial periods stronger than at 5.685: %.4f'%(1/FF[p.argmax()],p.max(),(p>pk('Gaia',5.685)[0]).mean()))
def fit(t,v):A=np.c_[np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),np.ones(len(t))];c=np.linalg.lstsq(A,v,rcond=None)[0];return np.hypot(*c[:2]),np.arctan2(c[1],c[0])/2/np.pi%1
r0=fit(*V['r'])[1]
for b,(t,v) in V.items():
    a,h=fit(t,v);H=np.array([fit(t[i],v[i]) for i in rng.integers(0,len(t),(300,len(t)))]);print(b,'n',len(t),'half range %.3f +- %.3f, faintest at phase %.2f +- %.2f after r'%(a,H[:,0].std(),(h-r0+.5)%1-.5,np.std((H[:,1]-h+.5)%1-.5)))
t,v=V['r'];y=np.floor((t-58119-215)/365.25+2019).astype(int);print('r by season (ends July of the year)',[(a,int((y==a).sum()),*[round(x,2) for x in (lambda q:(q[0],(q[1]-r0+.5)%1-.5))(fit(t[y==a],v[y==a]))]) for a in sorted(set(y)) if (y==a).sum()>15])
for b,n in N.items():
    q=n.m-n.m.median();print(b,'all nights to Oct 2025: n',len(q),'5%% to 95%%: %.2f to %.2f; brightest %.2f, faintest %.2f'%(q.quantile(.05),q.quantile(.95),q.min(),q.max()));k=q<-.35 if b=='r' else q<-.6;print('   bright nights',[(Time(a,format='mjd').iso[:10],round(c,2)) for a,c in zip(n.t[k],q[k])])
j=N['g'].assign(k=N['g'].t.round()).merge(N['r'].assign(k=N['r'].t.round()),on='k');j=j[j.m_y-j.m_y.median()<-.25];print('colour of brightenings g/r',np.round(np.median((j.m_x-N['g'].m.median())/(j.m_y-N['r'].m.median())),2),len(j))
out={}
for b,(t,v) in V.items():ph=((t/P-r0)%1);out[b]=[[round((i+.5)/10+a,2),round(float(np.mean(v[(ph*10).astype(int)==i])),3)] for a in(0,1) for i in range(10)]
json.dump(out,open('plot.json','w'));pd.concat([pd.DataFrame(dict(set=b,mjd=t.round(4),change=v.round(4))) for b,(t,v) in V.items()]).to_csv('nights.csv',index=False)
