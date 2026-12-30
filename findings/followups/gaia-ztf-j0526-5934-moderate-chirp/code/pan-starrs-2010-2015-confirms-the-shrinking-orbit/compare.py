"""Catalogue against own photometry of the same Pan-STARRS exposures; which points pull the time"""
from joint import *
S,PC=load('catalogue');_,PI=load('images');q=[0,0,0]
ST=[(a,b,c,0.) for a in(-250,-150,-50,50,150,250) for b in(1.,2.,3.) for c in(-4.,-8.)];z,_=go(S,{},'rate',ST);q=z.x;a=lin(*S['zr'],cyc(S['zr'][0],q))[1];M=lambda p:1+a[1]/a[0]*np.cos(4*np.pi*p)+a[2]/a[0]*np.sin(2*np.pi*p)+a[3]/a[0]*np.cos(2*np.pi*p)
def shift(PS):
    G=np.arange(-150,151,1.);c=[]
    for o in G:
        s=0
        for n,(t,y,e) in PS.items():m=M(cyc(t-o/86400,q));w=1/e**2;k=(w*m*y).sum()/(w*m*m).sum();s+=(((y-k*m)/e)**2).sum()
        c.append(s)
    c=np.array(c);i=c.argmin();h=G[c<c[i]+1];return '%d points, late by %.0f +- %.0f s, chi2 %.1f'%(sum(len(v[0]) for v in PS.values()),G[i],np.ptp(h)/2,c[i])
A,B={},{}
print('all: catalogue',shift(PC),'| images',shift(PI))
for b in 'griz':
    tc,yc,ec=PC['P'+b];ti,yi,ei=PI['I'+b];j=[(k,np.argmin(abs(tc-t))) for k,t in enumerate(ti) if abs(tc-t).min()<5/86400];i,c=np.array(j).T;A['P'+b]=(tc[c],yc[c],ec[c]);B['I'+b]=(ti[i],yi[i],ei[i]);un=[k for k in range(len(tc)) if k not in c];ui=[k for k in range(len(ti)) if k not in i]
    print(b,'common',len(c),'only in catalogue',len(un),'only in images',len(ui),'| difference images-catalogue scatter %.3f'%np.std(yi[i]/np.median(yi[i])-yc[c]/np.median(yc[c])))
    for k,d in zip(i,c):print('   day %.4f phase %.2f model %.3f catalogue %.3f image %.3f'%(ti[k],cyc(ti[k:k+1],q)[0]%1,M(cyc(ti[k:k+1],q))[0],yc[d]/np.median(yc[c]),yi[k]/np.median(yi[i])))
print('same exposures: catalogue',shift(A),'| images',shift(B));print('catalogue without y',shift({k:v for k,v in PC.items() if k!='Py'}),'; y alone',shift({'Py':PC['Py']}))
for b in 'griz':print('  ',b,'catalogue',shift({'P'+b:A['P'+b]}),'images',shift({'I'+b:B['I'+b]}))
