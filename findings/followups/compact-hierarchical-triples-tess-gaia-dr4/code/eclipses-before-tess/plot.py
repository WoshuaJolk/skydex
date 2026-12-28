"""Main-eclipse depth by year: readings against both solutions."""
import warnings;warnings.filterwarnings('ignore')
from model import *
best=np.loadtxt(H+'/best_PRO.txt');ret=np.array(S['RET_gt90']['map_polished']['theta'])
g=np.arange(2443000,2459900,.02);out={}
for n,th,b in(('pro',best,0),('ret',ret,1)):
    rc,o,f=ev(th,g,np.full(len(g),2),b);m=-2.5*np.log10(f);k=((g-g[0])//90).astype(int);out[n]=[[round(2000+(g[k==i].mean()-2451544.5)/365.25,2),round(float(m[k==i].max()),3)] for i in np.unique(k)]
D0=np.array(out['pro']);a=pd.concat([asas3(),asn()]);a=a[a.t<2459800];rc,o,f=ev(best,a.t.values,a.b.values,0);a['mod']=-2.5*np.log10(f);a['yr']=2000+(a.t-2451544.5)/365.25
a['top']=np.interp(a.yr,D0[:,0],D0[:,1]);q=a[(a['mod']>.75*a.top)&(a.top>.02)];q['n']=q.t.round(1)
for s in('ASAS-3','ASAS-SN'):
    r=q[q.src.str.startswith(s)&~((s=='ASAS-3')&False)].groupby('n').agg(yr=('yr','mean'),dm=('dm','mean'),mod=('mod','mean'));out[s]=r[['yr','dm']].round(3).values.tolist();print(s);print(r.round(3).to_string())
out['pro']=[x for x in out['pro'] if x[0]>1979];out['ret']=[x for x in out['ret'] if x[0]>1979]
json.dump(out,open(H+'/plot.json','w'));print(len(out['pro']));print(out['pro'][::12]);print(out['ret'][::12])
