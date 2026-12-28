"""Eclipse of ZTF J195301.46+260113.1: depth per band, timing tests, random phases, two-star model, dates"""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
from astropy.time import Time
from fit import shape,day,go,B
D=pd.read_csv('all_points.csv');J=json.load(open('fit.json'));V=np.array(J['x']);rng=np.random.default_rng(1);iso=lambda t:Time(t,format='mjd').iso[:10]
def fitr(D,free=True):  # own small fit: middle, period, widths, roundness, one depth per band
    b=[x for x in('zr','G','z','W1','W2','RP') if (D.b==x).any()];D=D[D.b.isin(b)];ix=D.b.map({x:i for i,x in enumerate(b)}).values;t,m,e=D.t.values,D.m.values,D.e.values
    f=lambda v:(shape(day(t,v[1],v[0]),v[2],v[3],v[4])*v[5:][ix]-m)/e
    s=least_squares(f,list(V[:5])+[.3]*len(b),loss='soft_l1',bounds=([59430,488,5,5,.6]+[-1]*len(b),[59452,496,40,40,6]+[2]*len(b)));return dict(zip(['T','P','a','b','q']+b,s.x))
# errors: resample inside eclipse-blocks per band so that single points stay, and add the measured scatter
F=fitr(D);sd=D.b.map({b:1.48*np.median(abs(k.m[abs(day(k.t,F['P'],F['T']))>30])) for b,k in D.groupby('b')}).values
sh=lambda q:shape(day(q.t.values,F['P'],F['T']),F['a'],F['b'],F['q']);r0=D.m.values-np.array([F.get(b,0) for b in D.b])*sh(D)
R=[]
for _ in range(60):
    X=D.copy();mod=X.m.values-r0
    # residual bootstrap per band; in-eclipse residuals from in-eclipse r points are larger, so take the larger of the two
    new=np.zeros(len(X))
    for b in X.b.unique():
        i=np.where((X.b==b).values)[0];pool=np.clip(r0[i],-.15,.15);new[i]=rng.choice(pool,len(i))+rng.normal(0,.012,len(i))
    X['m']=mod+new;R.append(fitr(X))
R=pd.DataFrame(R)
print('ONE SHAPE, ALL BANDS');[print('  %-3s %.3f +- %.3f'%(k,F[k],R[k].std())) for k in F]
print('  depth ratio to r:',{b:(round(F[b]/F['zr'],2),round((R[b]/R.zr).std(),2)) for b in('G','z','W1','W2')})
Z=D[(D.b=='zr')&(D.t>58000)];z=fitr(Z);print('ZTF r ONLY: middle %.2f period %.2f width %.1f+%.1f'%(z['T'],z['P'],z['a'],z['b']))
E=D[~((D.b=='zr')&(D.t>58000))];print('WITHOUT ZTF, old eclipses against the ZTF-only clock:')
for _,q in E[abs(day(E.t,z['P'],z['T']))<16].iterrows():print('   ',iso(q.t),q.b,'day %.1f'%day(q.t,z['P'],z['T']),'fainter by %.2f'%q.m)
print('NO MODEL: r nights 0-3.5 d after the middle',[(iso(q.t),round(day(q.t,F['P'],F['T']),1),round(q.m,2)) for _,q in Z.iterrows() if 0<=day(q.t,F['P'],F['T'])<=3.5])
w=D[D.b.isin(['W1','W2'])];print('WISE:',[(b,'eclipse',k[abs(day(k.t,F['P'],F['T']))<16][['t','m']].round(3).values.tolist(),'others: n %d rms %.3f max %.3f'%(len(k)-(abs(day(k.t,F['P'],F['T']))<16).sum(),k.m[abs(day(k.t,F['P'],F['T']))>16].std(),k.m[abs(day(k.t,F['P'],F['T']))>16].max())) for b,k in w.groupby('b')])
print('WISE visits nearest the opposite side:',sorted([(round(((t-F['T'])/F['P'])%1,3),iso(t),round(m,3)) for t,m in zip(w[w.b=='W1'].t,w[w.b=='W1'].m)],key=lambda x:abs(x[0]-.52))[:4])
# random phase / period test without ZTF
def score(P,T):q=E[E.b!='zi'];s=shape(day(q.t.values,P,T),F['a'],F['b'],F['q']);return ((q.m.values/q.e.values)*s).sum()/np.sqrt((s**2).sum()+1e-9)
best=score(z['P'],z['T']);rn=[score(z['P'],z['T']+x) for x in np.arange(30,z['P']-30,2)];print('OLD+OTHER DATA at the ZTF clock: score %.1f; %d shifted clocks: highest %.1f'%(best,len(rn),max(rn)))
c={k:go(D,fixP=F['P']*k).cost for k in(.5,1,2)};print('period half/same/double cost',{k:round(v) for k,v in c.items()})
# two stars: S = covered part of the giant, J_b = surface brightness ratio, k = radius ratio
print('TWO PLAIN STARS (circular orbit, covered area same in both eclipses)')
for lab,b,lim in(('r','zr',.034),):
    for k in(1.,1.5,2.,3.):
        # covered part of giant S<=min(1,k^2); depth_b flux
        fr=1-10**(-.4*F['zr']);fw=1-10**(-.4*F['W1'])
        for Jr in(.0,.05):
            S=fr*(1+k*k*Jr)
            if S>min(1,k*k):continue
            Jw=(S/fw-1)/(k*k);print('   radius ratio %.1f, surface in r %.2f: covered %.2f, needs W1 surface ratio %.2f, second eclipse r %.3f W1 %.3f mag'%(k,Jr,S,Jw,-2.5*np.log10(1-S*Jr/(1+k*k*Jr)),-2.5*np.log10(1-S*Jw/(1+k*k*Jw))))
print('NEXT');
for k in(4,5):
    c=F['T']+k*F['P'];e=np.std(R['T']+k*R.P);print('  middle',iso(c),'+-%.1f d'%e,'start',iso(c-F['a']),'end',iso(c+F['b']),'MJD %.1f'%c,'opposite side',iso(c+.5*F['P']))
print('  old clock (492.3, 59441.5):',iso(59441.5+4*492.3))
x=day(D.t.values,F['P'],F['T']);out={}
for n,b in(('r','zr'),('G','G'),('W1','W1'),('z','z')):q=(D.b==b)&(abs(x)<60);out[n]=[[round(a,2),round(m,3)] for a,m in sorted(zip(x[q],D.m[q]))]
json.dump(out,open('plot.json','w'));print({k:len(v) for k,v in out.items()})
