"""Remove the scattered light (only from quick changes of the sky, without ZTF), then compare with ZTF and with control stars"""
import pandas as pd,numpy as np,json
d=pd.read_csv('tess_curves.csv').dropna();ID=1972391373387368064;z=pd.read_csv('ztf_dr24_photometry.csv');r=z[z.band=='r'];r=r.groupby(r.heliocentric_mjd.round()).agg(t=('heliocentric_mjd','mean'),m=('fading_mag','median'))
def coef(x):
    # robust slope of the steps between neighbouring bins (0.25 d) against the step of the sky
    dt=np.diff(x.mjd);a=np.diff(x.sky)[dt<.4];b=np.diff(x.df)[dt<.4];w=np.ones(len(a))
    for _ in range(30):
        A=np.c_[a,np.ones(len(a))];c=np.linalg.lstsq(A*w[:,None]**.5,b*w**.5,rcond=None)[0];e=b-A@c;s=1.48*np.median(abs(e));w=1/np.maximum(1,abs(e)/(1.5*s))
    return c[0]
K=.80;out=[]
def nights(x,q):return np.array([x[abs(x.mjd-t)<.4].f.median() if (abs(x.mjd-t)<.4).any() else np.nan for t in q.t])
P={}
for s in(55,56):
    X={i:y.sort_values('mjd').copy() for i,y in d[d.sector==s].groupby('source_id')}
    for i in X:X[i]['f']=X[i].df-coef(X[i])*(X[i].sky-X[i].sky.quantile(.1))
    x=X[ID];q=r[(r.t>x.mjd.min()-.3)&(r.t<x.mjd.max()+.3)];l=10**(-.4*K*q.m.values);f=nights(x,q);k=np.isfinite(f);A=np.c_[l,np.ones(len(l))][k];c=np.linalg.lstsq(A,f[k],rcond=None)[0];e=f[k]-A@c;cor=np.corrcoef(l[k],f[k])[0,1]
    print('sector %d: sky coefficient %.3f; against ZTF r on %d nights: slope %.1f e/s, correlation %.3f, scatter %.1f e/s'%(s,coef(x),k.sum(),c[0],cor,e.std()))
    C=[]
    for i,y in X.items():
        if i==ID:continue
        v=nights(y,q);j=np.isfinite(v)&k
        if j.sum()<5:continue
        h=np.linalg.lstsq(np.c_[l,np.ones(len(l))][j],v[j],rcond=None)[0];C.append((h[0],np.corrcoef(l[j],v[j])[0,1],y.f.std(),y.expected.iloc[0]))
    C=np.array(C);print('   controls %d: standard deviation of the curve, median %.1f e/s (star: %.1f); slope median %.1f; both slope >= star and correlation > .9: %d'%(len(C),np.median(C[:,2]),x.f.std(),np.median(C[:,0]),((C[:,0]>=c[0])&(C[:,1]>.9)).sum()))
    # scale: light = (f - zero)/F with F from the fit in sector 56 and 55
    x['light']=(x.f-c[1])/c[0];P[s]=x;print('   ',[(round(a,1),round(b,2)) for a,b in zip(x.mjd[::3],x.light.rolling(3,center=True,min_periods=1).median()[::3])])
    sm=x.light.rolling(5,center=True,min_periods=3).median();hf=(x.light-sm);print('   scatter of 0.25 d bins about a 1.25 d running median: %.3f of the light; median light error scale'%(1.48*np.median(abs(hf-hf.median()))))
    g=[(x.mjd.values[i:i+5].mean(),np.polyfit(x.mjd.values[i:i+5],x.light.values[i:i+5],1)[0]) for i in range(len(x)-4) if x.mjd.values[i+4]-x.mjd.values[i]<1.2];g=np.array(g);print('   steepest change over 1 d: %.3f per day at %.1f, +%.3f at %.1f'%(g[:,1].min(),g[g[:,1].argmin(),0],g[:,1].max(),g[g[:,1].argmax(),0]))
Z=pd.concat(P.values());Z[['sector','mjd','df','sky','f','light']].round(4).to_csv('tess_clean.csv',index=False)
json.dump(dict(T=[[round(a,2),round(b,3)] for a,b in zip(Z.mjd,Z.light)],R=[[round(a,2),round(10**(-.4*b),3)] for a,b in zip(r.t,r.m) if 59770<a<59930]),open('plot.json','w'))
