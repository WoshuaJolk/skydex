"""Speed that the Gaia orbit predicts on the LAMOST dates."""
from lit import *
for k,D in(('ben',[(2455939.5+.6,'2012-01-13 LAMOST')]),('tyc2',[(2458108.5+.5,'2017-12-21 LAMOST')])):
    d,c,x=prep(k);r=res(x,d,'dark',MH[k],full=True)
    for jd,l in D:
        e=dict(d);e['tv']=np.array([(jd-2457936.875)/365.25]);print(k,l,'%.1f'%(r[3]+model(x[:7],e,x[7])[1][0]),'gamma %.1f K %.1f e %.2f P %.1f'%(r[3],r[4],x[1],np.exp(x[0])*365.25))
