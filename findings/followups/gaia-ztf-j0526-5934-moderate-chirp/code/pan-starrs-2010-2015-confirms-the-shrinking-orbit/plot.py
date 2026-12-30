"""Points of the plot: how late the wave comes against the best constant clock"""
from joint import *
S,PS=load('mean');ST=[(a,b,c,0.) for a in(-250,-150,-50,50,150,250) for b in(1.,2.,3.) for c in(-4.,-8.)];z,_=go(S,{},'rate',ST);S=scale(S,z.x);z,_=go(S,PS,'rate',[tuple(z.x)+(0,)]+ST[:6]);q=z.x;zc,_=go(S,PS,'const',ST);qc=np.r_[zc.x[:2],0.]
dl=lambda t:(lambda d:(d-np.round(np.median(d)*2)/2)*P0*86400)(cyc(np.asarray(t,float),qc)-cyc(np.asarray(t,float),q))
yr=lambda t:2014.94+np.asarray(t)/365.25;a=lin(*S['zr'],cyc(S['zr'][0],q))[1]
x=np.linspace(-1800,4500,64);csv.writer(open('pts_curve.csv','w')).writerows([('year','s')]+[(round(float(u),3),round(float(v),2)) for u,v in zip(yr(x),dl(x))])
def late(X,lo,hi):
    G=np.arange(-150,151,2.);c=[];n=0;tt=[]
    for d in G:
        s=0
        for t,y,e in X:
            k=(t>lo)&(t<hi)
            if k.sum()<2:continue
            p=2*np.pi*cyc(t[k]-d/86400,q);m=1+a[1]/a[0]*np.cos(2*p)+a[2]/a[0]*np.sin(p)+a[3]/a[0]*np.cos(p);w=1/e[k]**2;f=(w*m*y[k]).sum()/(w*m*m).sum();s+=(((y[k]-f*m)/e[k])**2).sum()
        c.append(s)
    c=np.array(c);i=c.argmin();h=G[c<c[i]+1];tt=np.concatenate([t[(t>lo)&(t<hi)] for t,_,_ in X]);return tt.mean(),G[i],np.ptp(h)/2,len(tt)
for f,X,B in(('pts_ps1.csv',list(PS.values()),[(-1900,-600),(-600,100)]),('pts_gaia.csv',[S['G']],[(-100,600),(600,1205),(1205,1860)]),('pts_ztf.csv',[S['zg'],S['zr']],[(1205,1860),(1860,2230),(2230,2600),(2600,2950),(2950,3300),(3300,3650),(3650,4000)])):
    o=[]
    for lo,hi in B:t,d,e,n=late(X,lo,hi);v=float(dl(np.array([t]))[0]) if 0 else float(np.interp(t,x,dl(x)))+d;o.append((round(float(yr(t)),2),round(v,1)));print(f,'%.2f late by %.0f s against the constant clock, %+.0f +- %.0f s against the final clock, %d points'%(yr(t),v,d,e,n))
    csv.writer(open(f,'w')).writerows([('year','s')]+o)
