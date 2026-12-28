"""Which normal hidden stars give the blue light? Uses real nearby A and F stars"""
import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    from blue import *
A=pd.read_csv('a_stars.csv');A=A[(A.ag<.12)|A.ag.isna()].dropna(subset=['u','g_','i_','mass']);A['MG']=A.gm+5*np.log10(A.parallax/100)-A.ag.fillna(0)
g=A.groupby((A.mass/.1).round()*.1);tab=pd.DataFrame(dict(n=g.size(),MG=g.MG.median(),ui=g.apply(lambda d:(d.u-d.i_).median()),gi=g.apply(lambda d:(d.g_-d.i_).median()),Gi=g.apply(lambda d:(d.gm-d.i_).median())));tab=tab[tab.n>=8];print(tab.round(2).to_string())
f=lambda c,m:np.interp(m,tab.index,tab[c]);out={}
par={'5597':(.2261+.0646,.0075,.7497,.2565),'1979':(.3302+.0568,.0051,.857,.2923)}
for _,q in T.iterrows():
    w,ew,ag,E=par[q['name']];MG=q.gm+5*np.log10(w/100)-ag;t=pd.DataFrame([q]);ex={}
    for c in('u-i','g-i'):
        y=col[c](C).values;X_=X(C,'iK');k=np.ones(len(C),bool)
        for _ in range(8):
            p=np.linalg.lstsq(X_[k],y[k],rcond=None)[0];r=y-X_@p;s=1.4826*np.median(abs(r[k]-np.median(r[k])));k=abs(r)<4*s
        pr=float((X(t,'iK')@p)[0]);ex[c]=(pr,float(col[c](t).iloc[0])-pr,s)
    print(q['name'],'giant M_G %.2f'%MG,{c:(round(v[0],2),round(v[1],3),round(float(v[2]),3)) for c,v in ex.items()});red={'u-i':(4.239-1.698)*.86*E,'g-i':(3.303-1.698)*.86*E}
    rows=[]
    for m in np.arange(1.4,2.51,.1):
        for n in(1,2):
            L=n*10**(-.4*(f('MG',m)-MG));fi=L*10**(-.4*(-f('Gi',m)))/10**(-.4*(-(q.gm-q.i_)-ag*0));o=[]
            fi=L*10**(.4*(f('Gi',m)-(q.gm-q.i_)+(2.5-1.698)*.86*E))
            for c,cc in(('u-i','ui'),('g-i','gi')):
                rat=fi*10**(.4*(ex[c][0]-red[c]-f(cc,m)));o.append(-2.5*np.log10((1+rat)/(1+fi)))
            rows.append((n,round(float(m),1),round(float(L),3),round(float(o[0]),2),round(float(o[1]),2)))
    out[q['name']]=rows
    for n in(1,2):print('  %d star(s): weight each, share of the giant G light, u-i change, g-i change:'%n,[r[1:] for r in rows if r[0]==n])
xx=(X(C,'iK'))
y=col['u-g'](C).values;p=np.linalg.lstsq(xx,y,rcond=None)[0]
for _ in range(8):
    r=y-xx@p;s=1.4826*np.median(abs(r));k=abs(r)<4*s;p=np.linalg.lstsq(xx[k],y[k],rcond=None)[0]
rs=np.random.default_rng(0).choice(len(C),700,replace=False);low=np.argsort(y-xx@p)[:10];ii=sorted(set(rs)|set(low));z=(col['g-i'](C).values);r=y-xx@p
k=np.ones(len(C),bool);y2=z
for _ in range(8):p2=np.linalg.lstsq(xx[k],y2[k],rcond=None)[0];r2=y2-xx@p2;s2=1.4826*np.median(abs(r2[k]));k=abs(r2)<4*s2
json.dump(dict(comp=[[round(float(r2[i]),3),round(float(r[i]),3)] for i in ii if abs(r2[i])<.3 and abs(r[i])<.5],**{n:[[round(float(a),3),round(float(b),3)]] for n,a,b in zip(T.name,col['g-i'](T).values-X(T,'iK')@p2,col['u-g'](T).values-X(T,'iK')@p)}),open('plot.json','w'))
