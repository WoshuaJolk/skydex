"""Rotation period from quiet ZTF nights; phases of the dips in ZTF and TESS on the same clock; random tests"""
import pandas as pd,numpy as np,json
from astropy.timeseries import LombScargle
rng=np.random.default_rng(1);z=pd.read_csv('ztf_dr24_photometry.csv');N={}
for b in'gr':
    y=z[z['filter']==b];y=y.groupby(y.mjd.round()).agg(t=('mjd','mean'),m=('fading_mag','median')).reset_index(drop=True);y['v']=y.m-y.m.rolling(31,center=True,min_periods=8).median();N[b]=y
F=np.linspace(1/4.78,1/4.72,3000);Q={b:y[abs(y.v)<.15] for b,y in N.items()}
pw=lambda q:sum(LombScargle(x.t,x.v).power(F) for x in q.values())
P=1/F[pw(Q).argmax()];B=[1/F[pw({b:x.sample(frac=1,replace=True,random_state=i) for b,x in Q.items()}).argmax()] for i in range(200)];print('spin period %.4f +- %.4f d'%(P,np.std(B)))
def fit(t,v):A=np.c_[np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),np.ones(len(t))];return np.linalg.lstsq(A,v,rcond=None)[0]
T0=0
for b in'rg':
    c=fit(Q[b].t,Q[b].v);f=np.arctan2(c[1],c[0])/2/np.pi%1
    if b=='r':T0=f*P
    print(b,'half range %.3f, faintest at phase %.2f (0 = faintest in r)'%(np.hypot(*c[:2]),(f-T0/P+.5)%1-.5))
yr=lambda t:2018+(t-58119)/365.25
for b in'gr':
    x=Q[b]
    print(b,'spot phase by year:',[(a,int(k.sum()),round(np.hypot(*fit(x.t[k],x.v[k])[:2]),3),round((np.arctan2(*fit(x.t[k],x.v[k])[[1,0]])/2/np.pi-T0/P+.5)%1-.5,2)) for a in range(2018,2026) for k in [yr(x.t).astype(int)==a] if k.sum()>20])
ph=lambda t:((t-T0)/P+.5)%1-.5
W=N['r'].v.values;D={}
for b,y in N.items():
    c=fit(Q[b].t,Q[b].v);r=y.v-(np.c_[np.cos(2*np.pi*y.t/P),np.sin(2*np.pi*y.t/P)]@c[:2]);lim={'g':.2,'r':.12}[b];k=r>lim
    print(b,'dips over',lim,'n',k.sum(),[(round(t),round(ph(t),2),round(v,2)) for t,v in zip(y.t[k],r[k])])
    for t,v in zip(y.t[k],r[k]):D.setdefault(round(t),(t,v,b))
t=np.array([v[0] for v in D.values()]);R=abs(np.exp(2j*np.pi*ph(t)).mean());al=np.concatenate([N['g'].t,N['r'].t]);h=[abs(np.exp(2j*np.pi*ph(rng.choice(al,len(t)))).mean()) for _ in range(20000)];print('ZTF dip nights %d: bunching R %.2f at phase %.2f; random nights reach this in %.4f'%(len(t),R,np.angle(np.exp(2j*np.pi*ph(t)).mean())/2/np.pi,np.mean(np.array(h)>=R)))
d=pd.read_csv('tess_ffi_hourly.csv')
for s,y in d.groupby('sector'):
    y=y.sort_values('mjd');y=y[y.background<y.background.median()*2.5];t=y.mjd.values;f=y.relative_flux.values
    A=lambda t:np.c_[np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P),np.cos(4*np.pi*t/P),np.sin(4*np.pi*t/P),np.ones(len(t)),t-t.mean()]
    w=np.ones(len(t))
    for _ in range(40):c=np.linalg.lstsq(A(t)*w[:,None],f*w,rcond=None)[0];e=f-A(t)@c;w=np.where(e<-.006,.05,1.)   # upper envelope
    G=pd.Series(e).rolling(7,center=True,min_periods=3).median().values;M=[]
    H=G.copy()
    while True:
        i=np.nanargmin(H)
        if H[i]>-.015 or len(M)>30:break
        M.append((t[i],H[i]));H[abs(t-t[i])<.6]=0
    print('TESS',s,'spot wave faintest phase %.2f'%ph(t[np.argmin((A(t)[:,:4]@c[:4]))]),'dips',sorted((round(a,1),round(ph(a),2),round(b,3)) for a,b in M));b_=np.arange(-.5,.5,.1);print('   mean loss by phase',[(round(u+.05,2),round(float(np.mean(-G[(ph(t)>=u)&(ph(t)<u+.1)])),3)) for u in b_])
    if s==98:
        L=np.clip(-G,0,None);L[L<.01]=0;o=abs((L*np.exp(2j*np.pi*ph(t))).sum()/L.sum());PP=np.linspace(2.5,12,800);q=np.array([abs((L*np.exp(2j*np.pi*t/p)).sum()/L.sum()) for p in PP]);print('   loss-weighted bunching at the spin period %.2f, phase %.2f; share of periods 2.5 to 12 d with more: %.2f; best P %.2f (%.2f)'%(o,np.angle((L*np.exp(2j*np.pi*ph(t))).sum())/2/np.pi,(q>=o).mean(),PP[q.argmax()],q.max()))
