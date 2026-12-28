"""Points for the plots: delay per survey and season after removing each survey's own mean clock, Gaia delays per season, joint curve"""
from joint import *
for k in S:
    n,p,pt,jr,sc=job((k,None,('sky','rv','gaia','ground')));s=Star(k);o=dict(P=p[0],e=p[1],w=p[2],T=p[3]);am=p[7]*np.sqrt(1-p[4]**2)*1.495979e8/299792.458/60;m=lambda t:-am*z1(np.asarray(t,float),o);yr=lambda t:2000+(np.asarray(t)+5455)/365.25;R=[]
    for nm,t,y,er in s.T:
        V=np.c_[np.ones(len(t)),(t-t.mean())/1000]/er[:,None];q=np.linalg.lstsq(V,(y-m(t))/er,rcond=None)[0];z=y-V@q*er
        for a,b,c in zip(yr(t),z,er):R.append((nm,round(float(a),2),round(float(b),2),round(float(c),2)))
    P=s.o['Pin']+p[10];A=lambda t,d:H((t-d/1440-2900)/P,NH[k]);c=np.linalg.lstsq(A(s.t,m(s.t))/s.e[:,None],s.f/s.e,rcond=None)[0];w=(((s.f-A(s.t,m(s.t))@c)/s.e)**2).sum()/(len(s.t)-2*NH[k]-3)
    D=np.arange(-40,40.1,.25);ph=(s.t-s.t.min())
    for a in np.arange(0,ph.max(),ph.max()/5+.01):
        j=(ph>=a)&(ph<a+ph.max()/5+.01);x=np.array([(((s.f[j]-A(s.t[j],m(s.t[j])+d)@c)/s.e[j])**2).sum()/w for d in D]);i=x.argmin();u=x<x.min()+1;R.append(('Gaia',round(float(yr(s.t[j].mean())),2),round(float(m(s.t[j].mean())+D[i]),2),round(float(np.ptp(D[u])/2+.1),2)))
    pd.DataFrame(R,columns='src year delay err'.split()).to_csv(f'points_{k}.csv',index=False);T=np.arange(-1000,4900,40.);pd.DataFrame(dict(year=yr(T).round(2),delay=m(T).round(2))).to_csv(f'curve_{k}.csv',index=False)
    print(k,'orbit half-size of delay %.1f'%am,[r for r in R if r[0]=='Gaia'])
