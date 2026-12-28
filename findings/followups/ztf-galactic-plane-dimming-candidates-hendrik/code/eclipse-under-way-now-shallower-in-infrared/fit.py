"""One eclipse shape for all bands and years: period, middle, shape, depth in each band; second eclipse search"""
import pandas as pd,numpy as np,json
from scipy.optimize import least_squares
from astropy.time import Time
P0,T0=492.3,59441.5;day=lambda t,P=P0,T=T0:(((t-T)/P+.5)%1-.5)*P
D=[]
d=pd.read_csv('ztf.csv');d=d[(d.catflags==0)]
for f in('zr','zi'):
    k=d[d.filtercode==f].copy();k['m']=k.mag-k.oid.map(k[abs(day(k.mjd))>30].groupby('oid').mag.median());n=k.groupby(k.mjd.round()).agg(t=('mjd','mean'),m=('m','median'),s=('m','size'));sd=1.48*np.median(abs(n.m[abs(day(n.t))>30]));D+=[(f,a,b,sd) for a,b in zip(n.t,n.m)];print(f,'nights',len(n),'scatter',round(sd,3))
g=pd.read_csv('gaia_visits.csv')
for f,c,lo in(('G','g_flux',.012),('RP','rp_flux',.04)):
    o=-2.5*np.log10(g[c]);o-=o[abs(day(g.mjd))>30].median();n=pd.DataFrame(dict(t=g.mjd,m=o)).dropna().groupby(g.mjd.round()).agg(t=('t','mean'),m=('m','median'));sd=1.48*np.median(abs(n.m[abs(day(n.t))>30]));print(f,'visits',len(n),'scatter',round(sd,4));D+=[(f,a,b,sd) for a,b in zip(n.t,n.m)]
p=pd.read_csv('ps1_clean.csv')
for f in'rizy':
    k=p[(p.f==f)&(abs(p.zp.fillna(0))<.1)&(p.k>=4)];n=k.groupby(k.obsTime.round()).agg(t=('obsTime','mean'),m=('fade','mean'));D+=[('zr' if f=='r' else f,a,b,.03 if f=='r' else .02) for a,b in zip(n.t,n.m)]
w=pd.read_csv('wise_visits.csv')
for s in('mep','neo'):
    k=w[w.set==s];
    for c in('w1','w2'):b=k[c][abs(k.day)>20].median();D+=[(c.upper(),a,x-b,.012) for a,x in zip(k.mjd,k[c])]
D=pd.DataFrame(D,columns='b t m e'.split());B=[x for x in D.b.unique()];D.round(4).to_csv('all_points.csv',index=False)
def shape(x,wl,wr,q):u=np.where(x<0,-x/wl,x/wr);return np.clip(1-u**q,0,None)
def model(v,t,b):
    T,P,wl,wr,q=v[:5];s=shape(day(t,P,T),wl,wr,q);return s*np.array([v[5+B.index(i)] for i in b])
def go(D,sym=False,fixP=None):
    def r(v):
        v=v.copy()
        if sym:v[3]=v[2]
        if fixP:v[1]=fixP
        return (model(v,D.t.values,D.b.values)-D.m.values)/D.e.values
    best=None
    for t0 in(59437,59441):
        for P in(491.3,492.3):
            s=least_squares(r,[t0,P,15,13,1.3]+[.3]*len(B),loss='soft_l1',bounds=([59430,488,5,5,.6]+[-1]*len(B),[59452,496,40,40,6]+[2]*len(B)))
            if best is None or s.cost<best.cost:best=s
    return best
if __name__=='__main__':
    s=go(D);rng=np.random.default_rng(0);BS=[]
    # resample whole eclipses/half years
    for _ in range(40):i=rng.integers(0,len(D),len(D));BS.append(go(D.iloc[i]).x)
    e=np.std(BS,0);n=['middle','period','start width','end width','roundness']+B
    for a,x,y in zip(n,s.x,e):print('%-12s %.3f +- %.3f'%(a,x,y))
    y=go(D,sym=True);print('cost free %.1f, symmetric %.1f'%(s.cost,y.cost));T,P=s.x[:2]
    for k in range(-9,5):
        c=T+k*P;q=D[abs(D.t-c)<16]
        if len(q):print(k,Time(c,format='mjd').iso[:10],[(b,round(t-c,1),round(m,2),round(float(model(s.x,np.array([t]),[b])[0]),2)) for b,t,m in zip(q.b,q.t,q.m)][:14])
    print('next',[(Time(T+k*P,format='mjd').iso[:10],round(np.hypot(e[0],k*e[1]),1)) for k in(4,5)],'starts',Time(T+4*P-s.x[2],format='mjd').iso[:10],'ends',Time(T+4*P+s.x[3],format='mjd').iso[:10])
    # second eclipse of the same shape at any phase
    for b in('zr','G','RP'):
        q=D[D.b==b];x=day(q.t.values,P,T);o=[]
        for c in np.arange(30,P-30,2):
            u=((x-c+P/2)%P)-P/2;sh=shape(u,s.x[2],s.x[3],s.x[4]);k=(sh>.3).sum()
            if k<3:continue
            w_=1/q.e.values**2;base=(abs(u)<60)&(abs(x)>25);z=np.c_[sh,np.ones(len(sh))][base];C=np.linalg.inv((z*w_[base][:,None]).T@z);v=C@((z*w_[base][:,None]).T@q.m.values[base]);o.append((c/P,v[0],C[0,0]**.5,k))
        o=np.array(o);h=o[abs(o[:,0]-.5)<.02];print(b,'second eclipse at phase .5:',h.round(3).tolist()[:3] if len(h) else None,'| deepest anywhere',o[o[:,1].argmax()].round(3),'largest significance',(o[:,1]/o[:,2]).max().round(1),'phases covered %.2f'%(len(o)/len(np.arange(30,P-30,2))))
    json.dump(dict(x=s.x.tolist(),e=e.tolist(),B=B),open('fit.json','w'))
