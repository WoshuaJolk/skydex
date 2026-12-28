"""The outburst of 2MASS J09112980-3159182: timeline, lens test, colour, repeats, neighbours"""
import pandas as pd,numpy as np,glob
from scipy.optimize import least_squares
from scipy.stats import chi2 as X2
from astropy.time import Time
from nightsg import nights
iso=lambda t:Time(t,format='mjd').iso[:10];n=nights('g1.csv');n=n[~((n.t>58789.9)&(n.t<58790.2))];n=n.dropna();w=n[n.t.between(58450,59050)]
g=pd.read_csv('e_gaia.csv');Q=g[g.mjd<58590];ob=g[g.mjd>58450].copy();rel={}
for b in('g','bp','rp'):
    m0=Q[b].median();sd=1.48*np.nanmedian(abs(Q[b]-m0));k=ob[b].notna();rel[b]=(ob.mjd[k].values,10**(.4*(m0-ob[b][k].values)),np.full(k.sum(),max(sd,.012)));print('Gaia',b,'quiet %.3f, scatter %.3f'%(m0,sd))
# 1 timeline
def bins(a,b,s):return [(x+s/2,np.average(q.f,weights=1/q.e**2),(1/(1/q.e**2).sum())**.5) for x in np.arange(a,b,s) if len(q:=w[(w.t>=x)&(w.t<x+s)])>1]
bb=bins(58500,59050,10);pk=max(bb,key=lambda r:r[1]);print('ASAS-SN g, 10-day means:',' '.join('%s %.2f'%(iso(t),f) for t,f,e in bb))
up=[t for t,f,e in bb if t<pk[0] and f<1.05];print('peak bin',iso(pk[0]),'%.2f +- %.2f'%pk[1:],'| last bin below 1.05 before',iso(max(up)),'first below 1.05 after',iso(min(t for t,f,e in bb if t>pk[0] and f<1.05)))
for lev in(1.2,1.5):
    a=[t for t,f,e in bb if f>lev];print('  above %.1f: %s to %s; %d d before and %d d after the peak'%(lev,iso(a[0]),iso(a[-1]),pk[0]-a[0],a[-1]-pk[0]))
# 2 single lens
A=lambda t,t0,te,u0:(lambda u2:(u2+2)/np.sqrt(u2*(u2+4)))(u0**2+((t-t0)/te)**2)
S=[(w.t.values,w.f.values,w.e.values)]+[rel[b] for b in rel]
def model(v,free=False):
    r=[];
    for t,f,e in S:
        a=A(t,*v)-1;z=np.c_[np.ones(len(t)),a];W=1/np.hypot(e,.01*f);c=np.linalg.lstsq(z*W[:,None],f*W,rcond=None)[0];r.append((f-z@c)*W)
    return r
best=min((least_squares(lambda v:np.concatenate(model(v)),[t0,te,u0],bounds=([58650,20,1e-3],[58900,2000,3])) for t0 in(58760,58790) for te in(80,200) for u0 in(.2,.8)),key=lambda s:s.cost)
r=model(best.x);print('single lens: t0 %s tE %.0f u0 %.2f; chi2/n'%(iso(best.x[0]),*best.x[1:]),[(b,'%.0f/%d'%((x**2).sum(),len(x))) for b,x in zip(['ASAS-SN g','G','BP','RP'],r)])
# smooth free curve as yardstick for the noise
f=np.zeros(0)
q=w.copy();q['s']=[np.average(w.f[k],weights=1/w.e[k]**2) if (k:=(abs(w.t-t)<6)&(w.t!=t)).sum()>1 else np.nan for t in q.t];z=(q.f-q.s)/np.hypot(q.e,.01*q.f);z=z.dropna();print('running mean of the neighbouring nights: chi2/n %.0f/%d'%((z**2).sum(),len(z)))
# 3 colour of the extra light at equal brightness
for nm,k in(('rise, July 2019',ob.mjd.between(58690,58700)),('rise, Aug 2019',ob.mjd.between(58705,58715)),('peak, 7 Nov 2019',ob.mjd.between(58790,58800)),('fall, 13 Jan 2020',ob.mjd.between(58855,58870))):
    y=ob[k];F=lambda m,m0:10**(.4*(m0-m))-1;o=[]
    b=y.bp.dropna();p=y.rp.dropna();eb=F(b.median(),Q.bp.median());ep=F(p.median(),Q.rp.median());sb=np.hypot(.022*(1+eb)/len(b)**.5,.004);sp=np.hypot(.021*(1+ep)/len(p)**.5,.004);R=eb/ep;s=R*np.hypot(sb/eb,sp/ep);print('  %s: G %.3f BP %.3f RP %.3f; extra BP %.3f, extra RP %.3f, ratio %.2f +- %.2f, BP-RP of the extra light %.2f'%(nm,y.g.median(),b.median(),p.median(),eb,ep,R,s,Q.bp.median()-Q.rp.median()-2.5*np.log10(R)))
# 4 repeats
def scan(f,step=30):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].copy();d['mjd']=d.bjd-2400000.5;d=d.dropna(subset=['flux','flux_err']).reset_index(drop=True);d=d[d.flux_err.values<3*d.groupby('band')['flux_err'].transform('median').values];d['r']=d.flux/d.groupby(['band','camera']).flux.transform('median');d['mjd']=(d.mjd//step)*step;x=d.groupby(['mjd','band']).r.agg(['median','size','std']).reset_index();return x[(x['size']>=15)&x['median'].notna()]
x=scan('g1.csv');y=x[~x.mjd.between(58570,58950)];print('30-day means outside the outburst: %d from %s to %s; highest %.3f (%s), lowest %.3f, scatter %.3f'%(len(y),iso(y.mjd.min()),iso(min(y.mjd.max()+30,n.t.max())),y['median'].max(),iso(y.mjd[y['median'].idxmax()]),y['median'].min(),1.48*np.median(abs(y['median']-1))));print('  five highest',[(iso(a),b,round(c,3),d) for a,b,c,d in y.sort_values('median').tail(5)[['mjd','band','median','size']].values])
for f in sorted(glob.glob('k*.csv')):
    try:v=scan(f)
    except Exception as e:print(f,repr(e)[:60]);continue
    if len(v)<20:continue
    a=v[v.mjd.between(58570,58950)];b=v[~v.mjd.between(58570,58950)];print('neighbour',f[1:-4],'same months: %.3f to %.3f; other months highest %.3f scatter %.3f'%(a['median'].min(),a['median'].max(),b['median'].max(),1.48*np.median(abs(b['median']-1))))
import json
P=lambda t,m:[[round(2000+(a-51544.5)/365.25,3),round(float(c),3)] for a,c in zip(t,m)]
gg=ob;json.dump(dict(asn=P([b[0] for b in bins(58450,59050,5)],[b[1] for b in bins(58450,59050,5)]),bp=P(*rel['bp'][:2]),rp=P(*rel['rp'][:2]),g=P(*rel['g'][:2]),lens=P(np.arange(58450,59050,6),1+(lambda t,f,e:(lambda c:c)(np.linalg.lstsq(np.c_[np.ones(len(t)),A(t,*best.x)-1]/e[:,None],f/e,rcond=None)[0][1]))(*S[0])*(A(np.arange(58450,59050,6),*best.x)-1))),open('plot.json','w'))
# 5 the step in July 2019: ASAS-SN extra light against Gaia BP extra light
for nm,a,b in (('May 2019',58600,58612),('2 July (ASAS-SN) and 11 July (Gaia)',58666,58680),('Oct 2019',58763,58773),('peak',58791,58797),('Dec 2019',58819,58828),('Jan 2020',58857,58866)):
    x=w[w.t.between(a,b)];t,f,e=rel['bp'];k=(t>=a)&(t<=b)
    if len(x) and k.any():print('  %s: ASAS-SN g extra %.2f (last night %s), Gaia BP extra %.2f, ratio %.2f'%(nm,np.average(x.f,weights=1/x.e**2)-1,iso(x.t.max()),np.median(f[k])-1,(np.average(x.f,weights=1/x.e**2)-1)/(np.median(f[k])-1)))
# 6 energy of the extra light in G. The G/ASAS-SN factor is measured on visits with ASAS-SN nights within 6 days.
bt=np.array([b[0] for b in bb if 58590<b[0]<58930]);bf=np.array([b[1]-1 for b in bb if 58590<b[0]<58930]);gt,gf,_=rel['g'];R=[]
for a in np.unique(np.round(gt/3)*3):
    k=abs(gt-a)<2;x=w[abs(w.t-a)<6]
    if 58690<a<58900 and k.any() and len(x)>1:R.append((iso(a),(np.median(gf[k])-1)/(np.average(x.f,weights=1/x.e**2)-1)))
print('G extra / ASAS-SN g extra:',[(a,round(float(v),2)) for a,v in R]);r=np.median([v for a,v in R])
v=pd.DataFrame(dict(t=np.round(gt),f=gf-1)).groupby('t').f.median();v=v[(v.index>58590)&(v.index<58930)]
for nm,d in(('ASAS-SN g times this factor',r*np.trapezoid(bf,bt)),('Gaia G visits alone (%d)'%len(v),np.trapezoid(v.values,v.index))):
    print(nm+': extra light = %.0f days of the normal G light'%d)
    for dist in(5000,8000):
        L=10**(-.4*(Q.g.median()-5*np.log10(dist/10)-4.67));print('  at %d pc, no dust: star %.0f Suns in G, energy in G %.1e erg'%(dist,L,d*86400*L*3.83e33))
# 7 lens fit again from many starts and with a wide range
c=[least_squares(lambda v:np.concatenate(model(v)),[t0,te,u0],bounds=([58600,5,1e-3],[58950,3000,10])) for t0 in(58740,58775,58800) for te in(15,60,300) for u0 in(.05,.5,2)]
c=min(c,key=lambda s:s.cost);print('lens, wide search: t0 %s tE %.0f u0 %.2f chi2'%(iso(c.x[0]),*c.x[1:]),['%.0f'%(x**2).sum() for x in model(c.x)])
