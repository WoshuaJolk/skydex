"""When eclipses start, stop and return; depths per year."""
from fore import *
def one(x):
    R=x[15];S=R*(1+K);tc,b,p=ecl(x,-22000,30000,.1);a,ab=tc[p],b[p]/R;s,sb=tc[~p],b[~p]/R;f=lambda t,y,lim:yr(t[abs(y)<lim])
    pt=f(a,ab,1+K);st=f(s,sb,1+K);L=traj(x,a,.1);dep=1-flux(L,R,K*R,u=(.38,.10));big=yr(a[dep>=.005])
    def seg(y):
        k=np.flatnonzero(np.diff(y)>1.5);A=np.r_[y[0],y[k+1]];B=np.r_[y[k],y[-1]];return [(u,v) for u,v in zip(A,B)]
    q=seg(pt);now=[i for i,(u,v) in enumerate(q) if u<2020<v][0];z=seg(st);nz=[i for i,(u,v) in enumerate(z) if u<2020<v][0];y=yr(a);G=lambda lo,hi:(lambda j:y[j][np.argmin(abs(ab[j]))])((y>lo)&(y<hi));w=(y>2013)&(y<2021)
    im=np.degrees(np.arccos(np.cos(x[5]*D2)*np.cos(x[11]*D2)+np.sin(x[5]*D2)*np.sin(x[11]*D2)*np.cos((x[6]-x[12])*D2)));dd=np.interp([2010.5,2014.68,2018.66,2023.7],y,dep*1e3)
    return [q[now][0],q[now][1],big[(big<2035)].max(),z[nz][0],z[nz][1],q[now+1][0] if now+1<len(q) else np.nan,q[now-1][1] if now else np.nan,G(2007,2013),G(2022,2027),y[w][np.argmax(abs(ab[w]))],abs(ab[w]).max(),im,*dd]
if __name__=='__main__':
    C=np.loadtxt('chain.txt').reshape(-1,16);X=C[np.random.default_rng(4).choice(len(C),120)];x0=np.loadtxt('best.txt')
    with mp.Pool(10) as p:Z=np.array(p.map(one,X),float);b=one(x0)
    for i,n in enumerate('first primary of season|last primary|last primary >=5 ppt|first secondary|last secondary|next primary season|earlier season ended|central 1|central 2|shallowest|b/R1 then|tilt|TESS ppt 2010.5|2014.68|2018.66|2023.7'.split('|')):print('%-26s best %.3f  median %.3f  16-84%% %.3f %.3f  2.5-97.5%% %.3f %.3f'%(n,b[i],*np.nanpercentile(Z[:,i],[50,16,84,2.5,97.5])))
    from astropy.time import Time
    def tab(x):
        tc,b,q=ecl(x,3500,4200,.05);tc,b=tc[q],b[q];return tc,b/x[15],1e3*(1-flux(traj(x,tc),x[15],K*x[15],u=(.38,.10)))
    r0=tab(x0);R_=[tab(x) for x in X[:60]]
    for i,a in enumerate(r0[0]):
        j=[(q[0][k],q[2][k]) for q in R_ for k in [abs(q[0]-a).argmin()]];j=np.array(j);print(Time(a+T0,format='jd').iso[:16],'TDB +- %.1f min  b/R1 %.2f  TESS depth %.1f +- %.1f ppt'%(j[:,0].std()*1440,abs(r0[1][i]),r0[2][i],j[:,1].std()))
