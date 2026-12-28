"""Does colour, brightness or place fake the offset? Single plates; speeds; plot data."""
from load import load
import pandas as pd,numpy as np,json
from pos2 import av
from orb import *
TG=5601383548728752128
R=load();R=R[(R.sx<1.6)&(R.sy<1.6)];q=R[(R.series=='a')];g=q[~q.blend&(q.src!=TG)].groupby('src').filter(lambda x:len(x)>=8);t=q[q.src==TG]
N=g.groupby('src').apply(lambda x:pd.Series([*np.array(av(x))[[0,2]],x.G.iloc[0],x.col.iloc[0],x.gx.iloc[0],x.gy.iloc[0]],index=['e','n','G','col','gx','gy']),include_groups=False);T=t.iloc[0]
print(len(N),'neighbours; star G %.2f colour %.2f'%(T.G,T.col))
for c in('G','col','gx','gy'):
    for v in('e','n'):
        w=np.ones(len(N));A=np.c_[np.ones(len(N)),N[c].values-T[c]]
        for _ in range(10):z=np.linalg.lstsq(A*w[:,None],N[v].values*w,rcond=None)[0];r=N[v].values-A@z;w=1/np.sqrt(1+(r/.25)**2)
        print(f'  {c:3s} {v}: a neighbour like the star would show {1e3*z[0]:.0f} mas; slope {1e3*z[1]:.0f}')
l=N[(abs(N.G-T.G)<.4)&(abs(N.col-T.col)<.25)];print('most similar neighbours',len(l),'offsets',(1e3*np.hypot(l.e,l.n)).round().astype(int).tolist())
O={round(x[0],1):np.array(x[2]) for x in json.load(open('orb_all_plates.json'))}
P={m:pred(O[m],t.yr.values)[0] for m in(8.,1.4)};d={m:np.hypot(1e3*t.dx-P[m][0],1e3*t.dy-P[m][1]) for m in P};print('series a plates nearer to the 8 Msun orbit than to 1.4: %d of %d'%((d[8.]<d[1.4]).sum(),len(t)))
for m in(6.,7.,8.,9.5,11.5,14.):
    v=pos(O[m],np.r_[np.linspace(2014.57,2020.05,45),2027.05])[2];s=np.sign(v[40]-v[5]);print('m2 %.1f: speed in January 2027 = Gaia DR4 mean + %.1f = %.0f km/s if it still rises'%(m,s*(v[-1]-v[:-1].mean()),29.2+s*(v[-1]-v[:-1].mean())))
yy=np.arange(1890,2022,2.);J={}
for m in(8.,1.4):
    E,N_=pred(O[m],yy)[0];J[str(m)]=[[float(a),round(float(np.hypot(b,c)))] for a,b,c in zip(yy,E,N_)]
import orb;J['a']=[[x[0],round(float(np.hypot(x[1],x[2]))),round(float(np.hypot(x[1]*x[3],x[2]*x[4])/np.hypot(x[1],x[2])))] for x in orb.A];J['b']=[[x[0],round(float(np.hypot(x[1],x[2]))),round(float(np.hypot(x[1]*x[3],x[2]*x[4])/np.hypot(x[1],x[2])))] for x in orb.B]
json.dump(J,open('plot.json','w'));print(J['a'],J['b'])
